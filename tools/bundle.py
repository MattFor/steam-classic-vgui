#!/usr/bin/env python3
"""Join the files listed in *.imports.css into the stylesheets Millennium loads.

python3 tools/bundle.py          write libraryroot.custom.css, friends.custom.css, controller.custom.css, webkit.css and
                                 webkit.pages.css
python3 tools/bundle.py --check  exit 1 if one is out of date
"""

import doctest
import json
import pathlib
import posixpath
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
BUNDLES = {
	'libraryroot.imports.css': 'libraryroot.custom.css',
	'friends.imports.css': 'friends.custom.css',
	'controller.imports.css': 'controller.custom.css',
	'webkit.imports.css': 'webkit.css',
}
# the same sheet without @scope, for all pages but profiles: @scope makes a page restyle itself on each hover
PLAIN = {'webkit.css': 'webkit.pages.css'}
# a profile never loads these sheets of css/webkit/recolor.css: a shorter file opens faster
STORE_ONLY = re.compile(r'^/\* store: .*\n(?:(?!/\* ).*\n)*', re.MULTILINE)
IMPORT = re.compile(r'@import\s+url\(\s*["\']?([^"\')]+)["\']?\s*\)\s*;')
# a quoted url() ends at its quote, so url() inside a data: SVG is skipped
URL = re.compile(r'url\(\s*(?:"([^"]*)"|\'([^\']*)\'|([^"\'\s)][^)]*?))\s*\)')


# a string, a comment, or one of the marks that split a stylesheet
TOKEN = re.compile(r'"(?:\\.|[^"\\])*"|\'(?:\\.|[^\'\\])*\'|/\*.*?\*/|\\.|[{};,()\[\]]', re.DOTALL)
TIED = re.compile(r'[.#]|:root|^(?:body|button|h[1-6]|input|option|select|textarea)\b')
PSEUDO_ELEMENT = re.compile(r'::[\w-]+|:(?:before|after|first-line|first-letter)\b')


def split(text, marks):
	"""Yield (piece, mark) for each mark outside strings, comments and brackets."""
	start = depth = 0
	for m in TOKEN.finditer(text):
		t = m.group()
		if t in marks and not depth:
			yield text[start : m.start()], t
			start = m.end()
		elif t in '([':
			depth += 1
		elif t in ')]':
			depth -= 1
	yield text[start:], ''


def wide_hovers(text):
	"""Return the hover rules that make Chromium restyle a whole window on each step of the mouse wheel.

	Chromium keeps one list for every :hover rule, so one such rule slows each element that the pointer enters.

	>>> wide_hovers('.a:hover *, .a:hover .b, .a *:hover, .c:hover > div::before { color: red }')
	['.a:hover *', '.c:hover > div::before']
	>>> wide_hovers('.a:hover svg { color: red } div:not(:hover) + div { color: red }')
	[]
	"""
	found = []
	for head in re.findall(r'([^{};]+)\{', re.sub(r'/\*.*?\*/', '', text, flags=re.DOTALL)):
		for selector, _ in split(head, ','):
			if re.search(r':hover[^+~]*[\s>](?:\*|div|span)(?:::?[\w-]+)*\s*$', selector):
				found.append(' '.join(selector.split()))
	return found


def raise_selector(selector):
	"""Add the weight of one tag name, so that a rule wins a tie with Steam's own as it does inside @scope.

	>>> raise_selector('.a > .b:hover')
	'.a > .b:hover:not(_)'
	>>> raise_selector(':scope.x .b:is(.c, .d)::before')
	':root.x .b:is(.c, .d):not(_)::before'
	>>> raise_selector('.a:after')
	'.a:not(_):after'

	Not on a bare tag, there it makes Chromium restyle everything below: the nearest class or id before it carries the
	weight. TIED lists the tags that can carry it.

	>>> raise_selector('.a > .b svg path')
	'.a > .b:not(_) svg path'
	>>> raise_selector('.a > button')
	'.a > button:not(_)'
	>>> raise_selector('div > img')
	'div > img'
	"""
	s = selector.replace(':scope', ':root').rstrip()
	depth = start = 0
	parts = []  # start and end of each compound
	for i, c in enumerate(s):
		depth += (c in '([') - (c in ')]')
		if depth:
			continue
		if c in ' \t\n>+~' and s[i - 1 : i] != '\\':
			parts.append((start, i))
			start = i + 1
		elif PSEUDO_ELEMENT.match(s, i):
			parts.append((start, i))
			break
	else:
		parts.append((start, len(s)))
	end = next((e for b, e in reversed(parts) if TIED.search(s[b:e])), None)
	return s if end is None else f'{s[:end]}:not(_){s[end:]}'


def unscope(css):
	"""Take the rules out of their @scope blocks.

	>>> unscope('.z{a:b} @scope (html) {.a,.b:is(.c,.d){x:y;&:hover{x:z}} @media all{.e{x:y}}} .f{a:b}')
	'.z{a:b} .a:not(_),.b:is(.c,.d):not(_){x:y;&:hover{x:z}} @media all{.e:not(_){x:y}} .f{a:b}'
	>>> unscope('@scope (html) {@keyframes k{from{x:y}}/* a, b */ .a{c:";}"}}')
	'@keyframes k{from{x:y}}/* a, b */ .a:not(_){c:";}"}'
	"""
	out, stack = [], []
	for piece, mark in split(css, '{};'):
		if mark != '{':
			closed = stack.pop() if mark == '}' else ''
			out.append(piece + ('' if closed == 'scope' else mark))
			continue
		lead = re.match(r'(?:\s|/\*.*?\*/)*', piece, re.DOTALL).group()
		head = piece[len(lead) :]
		if head.startswith('@scope'):
			stack.append('scope')
			out.append(lead)
			continue
		if head.startswith(('@media', '@supports', '@container', '@layer')):
			kind = 'group'
		elif head.startswith('@'):
			kind = 'other'
		else:
			kind = 'style'
			if 'scope' in stack and not {'style', 'other'} & set(stack):
				head = ','.join(raise_selector(s) for s, _ in split(head, ','))
				head += piece[len(piece.rstrip()) :]
		stack.append(kind)
		out.append(lead + head + '{')
	return ''.join(out)


def rebase(css, rel_dir):
	"""Make relative url() paths in a file from rel_dir resolve from the theme root."""

	def fix(m):
		quote = '"' if m.group(1) is not None else "'" if m.group(2) is not None else ''
		target = next(g for g in m.groups() if g is not None).strip()
		if re.match(r'([a-z][a-z0-9+.-]*:|/|#)', target, re.IGNORECASE):
			return m.group(0)
		return f'url({quote}{posixpath.normpath(posixpath.join(rel_dir, target))}{quote})'

	return URL.sub(fix, css)


def build(imports_file):
	version = json.loads((ROOT / 'skin.json').read_text())['version']
	lines = [f'/* Generated by tools/bundle.py from {imports_file}. Do not edit. */']
	for rel in IMPORT.findall((ROOT / imports_file).read_text()):
		css = (ROOT / rel).read_text().replace('{version}', version)
		if IMPORT.search(css):
			sys.exit(f'{rel}: nested @import is not supported')
		lines.append(f'\n/* {rel} */\n{rebase(css, posixpath.dirname(rel)).strip()}')
	return '\n'.join(lines) + '\n'


def last_copies(css):
	"""Keep only the last copy of each one-line rule, as the generated sheet writes them.

	>>> last_copies('.a{x:y}\\n.b{x:y}\\n.a{x:y}')
	'.b{x:y}\\n.a{x:y}'
	"""
	lines = css.split('\n')
	last = {line: i for i, line in enumerate(lines)}
	rule = re.compile(r'[^\s/}].*\{.*\}$')
	return '\n'.join(line for i, line in enumerate(lines) if last[line] == i or not rule.match(line))


def pair_classes(css):
	"""Match each class in tools/class-pairs.txt by its old and its new name."""
	pairs = ROOT / 'tools' / 'class-pairs.txt'
	if not pairs.exists():
		return css
	for line in pairs.read_text().splitlines():
		if not line.strip() or line.startswith('#'):
			continue
		old, new = line.split()[:2]
		# escape a leading digit
		new = re.sub(r'^(-?)(\d)', lambda m: m.group(1) + '\\3' + m.group(2) + ' ', new)
		both = f':is(.{old}, .{new})'
		css = re.sub(rf'\.{re.escape(old)}(?![\w-])', lambda _m, both=both: both, css)
	return css


def keep_literals(css):
	"""Also match the names in tools/literal-names.txt as they stand.

	Millennium rewrites .Name to hashes, but Steam still writes these names as they are. The escaped first letter
	hides the name from Millennium. [class~="Name"] would too, but it makes each hover restyle far more elements."""
	f = ROOT / 'tools' / 'literal-names.txt'
	names = [n for n in f.read_text().split('\n') if n.strip() and not n.startswith('#')] if f.exists() else []
	if not names:
		return css
	token = re.compile(r'\.({})(?![\w-])'.format('|'.join(sorted(map(re.escape, names), key=len, reverse=True))))

	def both(c):
		return f':is(.{c.group(1)}, .\\{ord(c.group(1)[0]):06x}{c.group(1)[1:]})'

	# selectors only
	return re.sub(r'[^{};]+(?=\{)', lambda m: token.sub(both, m.group(0)), css)


def main():
	if doctest.testmod().failed:
		sys.exit(1)
	stale = []
	texts = {}
	for src, out in BUNDLES.items():
		text = build(src)
		if out in PLAIN:
			texts[PLAIN[out]] = unscope(last_copies(text))
			text = STORE_ONLY.sub('', text)
		else:
			text = keep_literals(pair_classes(text))  # client only
			if wide := wide_hovers(text):
				sys.exit('{}: colour the element itself, not what is in it: {}'.format(out, '; '.join(wide)))
		texts[out] = text
	for out, text in texts.items():
		path = ROOT / out
		if path.exists() and path.read_text() == text:
			continue
		stale.append(out)
		if '--check' not in sys.argv:
			path.write_text(text)
			print('wrote', out)
	if '--check' in sys.argv and stale:
		sys.exit('stale: {} (run tools/bundle.py)'.format(', '.join(stale)))


if __name__ == '__main__':
	main()
