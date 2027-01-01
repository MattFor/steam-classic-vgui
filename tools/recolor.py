#!/usr/bin/env python3
"""Build css/webkit/recolor.css from Steam's store and community stylesheets, in the theme's colours.

    uv run --with tinycss2 tools/recolor.py tools/recolor-sources.txt > css/webkit/recolor.css
    uv run --with tinycss2 tools/recolor.py CLIENT-LIST > css/client/recolor.css  (docs/editing.md, "After a Steam update")
    uv run --with tinycss2 tools/recolor.py --plain MAIN-LIST > css/client/recolor-main.css  (the same section)
    uv run --with tinycss2 tools/recolor.py --check

Only rules with a changed colour are written, with Steam's own selectors. They go in one @scope
block, which wins over Steam's unscoped rules of the same specificity. With --plain they stay outside a block:
loaded first, they win over Steam's rules, and every rule of the theme wins over them.
"""

import colorsys
import gzip
import hashlib
import os
import re
import sys
import urllib.parse
import urllib.request
import tinycss2

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.dont_write_bytecode = True  # keep __pycache__ out of the theme
import gate  # noqa: E402

PALETTE = {
	'dark': (0x3E, 0x46, 0x37),
	'mid': (0x4C, 0x58, 0x44),
	'light': (0x5A, 0x6A, 0x50),
	'border_dark': (0x28, 0x2E, 0x22),
	'border_bright': (0x80, 0x80, 0x80),
	'dim': (0x75, 0x86, 0x66),
	'label': (0xA0, 0xAA, 0x95),
	'white': (0xD8, 0xDE, 0xD3),
	'maize': (0xC4, 0xB5, 0x50),
	'maize_bg': (0x91, 0x86, 0x3C),
}
VARS = {
	PALETTE[k]: v
	for k, v in {
		'dark': '--DarkGreenBG',
		'mid': '--GreenBG',
		'light': '--LightGreenBG',
		'border_dark': '--BorderDark',
		'border_bright': '--BorderBright',
		'dim': '--DimListText',
		'label': '--Label',
		'white': '--OffWhite',
		'maize': '--Maize',
		'maize_bg': '--MaizeBG',
	}.items()
}
NAMED = {
	'white': (255, 255, 255),
	'black': (0, 0, 0),
	'gray': (128, 128, 128),
	'grey': (128, 128, 128),
	'silver': (192, 192, 192),
	'lightgray': (211, 211, 211),
	'lightgrey': (211, 211, 211),
	'darkgray': (169, 169, 169),
	'darkgrey': (169, 169, 169),
	'dimgray': (105, 105, 105),
	'dimgrey': (105, 105, 105),
	'gainsboro': (220, 220, 220),
	'whitesmoke': (245, 245, 245),
	'lightblue': (173, 216, 230),
	'skyblue': (135, 206, 235),
	'steelblue': (70, 130, 180),
	'navy': (0, 0, 128),
	'blue': (0, 0, 255),
	'dodgerblue': (30, 144, 255),
	'deepskyblue': (0, 191, 255),
	'lightskyblue': (135, 206, 250),
	'aliceblue': (240, 248, 255),
}
ROLES = (
	('text', re.compile(r'^(color|fill|stroke|caret-color|-webkit-text-fill-color|text-decoration(-color)?)$')),
	('bg', re.compile(r'^background(-color|-image)?$')),
	(
		'border',
		re.compile(
			r'^(border(-(top|right|bottom|left|inline|block)(-(start|end))?)?(-color)?|outline(-color)?|column-rule(-color)?)$'
		),
	),
	('shadow', re.compile(r'^(box-shadow|text-shadow|filter|-webkit-filter)$')),
)


BASE = ['']  # URL of the current stylesheet
ROOT_CLASSES = {'DesktopUI'}  # classes Steam puts on <html>


def remap(role, r, g, b, a):
	"""Theme colour for a Steam colour, or None to keep it."""
	if a == 0:
		return None
	h, lum, s = colorsys.rgb_to_hls(r / 255, g / 255, b / 255)
	neutral = max(r, g, b) - min(r, g, b) < 22
	bluish = 170 <= h * 360 <= 265 and not neutral
	if not (neutral or bluish):
		return None  # keep greens, reds and golds: sale tags, reviews
	if neutral and lum < 0.07 and not (role in ('bg', 'text') and a > 0.9):
		return None  # keep black: shadows, overlays, edges. Solid black is a surface, or text on one that was light
	accent = bluish and s > 0.45 and 0.38 <= lum <= 0.78
	if role == 'shadow':
		return (r, g, b, 0)  # drop coloured glows
	if role == 'bg':
		if neutral and lum > 0.8 and a < 0.5:
			return PALETTE['white'] + (a,)  # light translucent overlay
		return PALETTE['dark' if lum < 0.2 else 'mid' if lum < 0.33 else 'light'] + (a,)
	if role == 'border':
		return PALETTE['maize' if accent else 'border_dark' if lum < 0.3 else 'border_bright'] + (a,)
	if accent:  # dark accents in variables are button fills under light text
		return PALETTE['maize_bg' if role == 'var' and lum < 0.6 else 'maize'] + (a,)
	if role == 'var':  # dark variables are surfaces, light ones are text
		return PALETTE[
			'dark'
			if lum < 0.2
			else 'mid'
			if lum < 0.33
			else 'dim'
			if lum < 0.55
			else 'label'
			if lum < 0.72
			else 'white'
		] + (a,)
	# dark text was on light surfaces, which are now olive
	return PALETTE['white' if lum >= 0.72 or lum < 0.33 else 'label' if lum >= 0.5 else 'dim'] + (a,)


def parse_color(tok):
	if tok.type == 'hash':
		v = tok.value
		if len(v) in (3, 4):
			v = ''.join(c * 2 for c in v)
		if len(v) in (6, 8) and re.fullmatch(r'[0-9a-fA-F]+', v):
			return int(v[0:2], 16), int(v[2:4], 16), int(v[4:6], 16), (int(v[6:8], 16) / 255 if len(v) == 8 else 1)
	elif tok.type == 'ident' and tok.lower_value in NAMED:
		return NAMED[tok.lower_value] + (1,)
	elif tok.type == 'function' and tok.lower_name in ('rgb', 'rgba', 'hsl', 'hsla'):
		nums = [t for t in tok.arguments if t.type in ('number', 'percentage')]
		if len(nums) not in (3, 4) or any(t.type in ('function', 'ident') for t in tok.arguments):
			return None

		def val(t, full):
			return t.value / 100 * full if t.type == 'percentage' else t.value

		a = min(1, val(nums[3], 1)) if len(nums) == 4 else 1
		if tok.lower_name.startswith('rgb'):
			return (*tuple(max(0, min(255, round(val(n, 255)))) for n in nums[:3]), a)
		r, g, b = colorsys.hls_to_rgb(
			(nums[0].value % 360) / 360,
			val(nums[2], 1) if nums[2].type == 'number' else nums[2].value / 100,
			nums[1].value / 100,
		)
		return round(r * 255), round(g * 255), round(b * 255), a
	return None


def fmt(r, g, b, a):
	"""A palette colour as its variable, any other as it stands. The opacity is a number or a var()."""
	name = VARS.get((r, g, b))
	if not isinstance(a, str):
		if a >= 1:
			return f'var({name})' if name else f'#{r:02x}{g:02x}{b:02x}'
		a = f'{a:.3f}'.rstrip('0').rstrip('.')
	return f'rgb(from var({name}) r g b/{a})' if name else f'rgba({r},{g},{b},{a})'


def remap_var_alpha(role, tok):
	"""Theme colour for rgba(R, G, B, var(--x)), keeping the variable, or None."""
	if tok.type != 'function' or tok.lower_name not in ('rgb', 'rgba'):
		return None
	args = [t for t in tok.arguments if t.type != 'whitespace' and t != ',' and t != '/']
	if [t.type for t in args] != ['number'] * 3 + ['function']:
		return None
	n = remap(role, *(round(t.value) for t in args[:3]), 0.5)
	return n and fmt(*n[:3], args[3].serialize() if n[3] else 0)


def recolor_value(role, tokens):
	"""Return the value with Steam colours replaced, and whether it changed."""
	out, changed = [], False
	for t in tokens:
		# make image paths absolute
		if t.type == 'url' or (t.type == 'function' and t.lower_name == 'url'):
			ref = t.value if t.type == 'url' else next((a.value for a in t.arguments if a.type == 'string'), '')
			out.append(
				f'url("{urllib.parse.urljoin(BASE[0], ref)}")'
				if ref and not ref.startswith(('data:', '#'))
				else t.serialize()
			)
			continue
		c = parse_color(t)
		if c is not None:
			n = remap(role, *c)
			if n is not None:
				out.append(fmt(*n))
				changed = True
			else:
				out.append(t.serialize())
		elif v := remap_var_alpha(role, t):
			out.append(v)
			changed = True
		elif t.type == 'function':  # gradients, drop-shadow(), var() fallbacks
			inner, ch = recolor_value('shadow' if t.lower_name == 'drop-shadow' else role, t.arguments)
			out.append(t.name + '(' + inner + ')')
			changed |= ch
		elif t.type in ('() block', '[] block', '{} block'):
			inner, ch = recolor_value(role, t.content)
			out.append(t.serialize()[0] + inner + t.serialize()[-1])
			changed |= ch
		else:
			out.append(t.serialize())
	return ''.join(out), changed


# write border shorthands as a colour only: a restated width beats Steam's later rules and resizes boxes
BORDER_SHORTHAND = re.compile(r'^border(-(top|right|bottom|left|inline|block)(-(start|end))?)?$')
BORDER_WORDS = {
	'none',
	'hidden',
	'dotted',
	'dashed',
	'solid',
	'double',
	'groove',
	'ridge',
	'inset',
	'outset',
	'thin',
	'medium',
	'thick',
}


def border_color(value):
	"""Colour of a border shorthand value, or None."""
	parts, depth, cur = [], 0, ''
	for ch in value.strip():
		depth += ch == '('
		depth -= ch == ')'
		if ch.isspace() and depth == 0:
			if cur:
				parts.append(cur)
			cur = ''
		else:
			cur += ch
	rest = [
		p
		for p in parts + ([cur] if cur else [])
		if p.lower() not in BORDER_WORDS and not re.fullmatch(r'-?\d*\.?\d+([a-z%]+)?', p, re.IGNORECASE)
	]
	return rest[0] if len(rest) == 1 else None


# gradient text: recolour as text, and set the clip again after a new background shorthand
TEXT_CLIP = re.compile(
	r'(?:^|;)\s*(?:(?:-webkit-)?background-clip\s*:\s*text\b|background\s*:[^;]*[\s)]text\s*(?:[;!]|$))', re.IGNORECASE
)
BG_PAINT = re.compile(r'^background(-image)?$')


# Steam's own resets: without them, a recoloured rule they undo would win inside @scope
RESET_PROPS = re.compile(r'^(background(-color|-image)?|color)$')
RESET_WORDS = {'none', 'transparent', 'inherit', 'unset', 'initial'}


def is_reset(d):
	value = [t for t in d.value if t.type != 'whitespace']
	if not RESET_PROPS.match(d.lower_name) or len(value) != 1:
		return False
	if value[0].type == 'ident':
		return value[0].lower_value in RESET_WORDS
	colour = parse_color(value[0])
	return colour is not None and colour[3] == 0


def recolor_block(content, keep_all=False):
	decls, any_changed = [], False
	text_clip = bool(TEXT_CLIP.search(tinycss2.serialize(content)))
	for d in tinycss2.parse_blocks_contents(content, skip_comments=True, skip_whitespace=True):
		if d.type != 'declaration':
			continue
		if re.search(r'-(moz|o|ms)-|progid:', tinycss2.serialize(d.value)):
			continue  # other engines
		role = 'var' if d.name.startswith('--') else next((r for r, rx in ROLES if rx.match(d.lower_name)), None)
		if text_clip and BG_PAINT.match(d.lower_name):
			role = 'text'
		value, changed = recolor_value(role, d.value) if role else (tinycss2.serialize(d.value), False)
		if role == 'shadow' and d.lower_name.endswith('filter') and 'drop-shadow' not in value:
			changed = False
		reset = is_reset(d)
		any_changed |= changed or reset
		name = d.name
		if changed and not keep_all and BORDER_SHORTHAND.match(d.lower_name):
			colour = border_color(value)
			if colour:
				name, value = d.name + '-color', colour
			else:
				print(f'border shorthand kept whole: {d.name}:{value.strip()}', file=sys.stderr)
		if changed or reset or keep_all:
			decls.append('{}:{}{}'.format(name, value.strip(), '!important' if d.important else ''))
		if changed and text_clip and d.lower_name == 'background' and not TEXT_CLIP.search(f'background:{value}'):
			decls.append('-webkit-background-clip:text;background-clip:text')
	return ';'.join(decls) if any_changed else ''


def split_selectors(s):
	out, depth, cur = [], 0, ''
	for ch in s:
		depth += ch in '(['
		depth -= ch in ')]'
		if ch == ',' and depth == 0:
			out.append(cur)
			cur = ''
		else:
			cur += ch
	return [x.strip() for x in [*out, cur] if x.strip()]


def root_relative(sel):
	"""Start selectors that match <html> at :scope instead."""
	if re.match(r'(html|:root)(?![\w-])', sel):
		return [re.sub(r'^(html|:root)', ':scope', sel)]
	first = re.match(r'[^\s>+~]+', sel).group(0)
	if first.startswith('.') and ROOT_CLASSES & set(re.findall(r'\.([\w-]+)', first)):
		return [':scope' + sel, sel]
	return [sel]


# accent hover fills turn maize, like the link text: make that text dark
ACCENT_HOVER = re.compile(r'--hover-background\s*:\s*var\(--color-(accent|blue)-1[0-2]\)')


def flatten(rule):
	"""Rules nested in a rule, with their full selectors."""
	parents = split_selectors(tinycss2.serialize(rule.prelude))
	out = []
	for n in tinycss2.parse_blocks_contents(rule.content, skip_comments=True, skip_whitespace=True):
		if n.type == 'qualified-rule':
			sels = [
				s.replace('&', p) if '&' in s else f'{p} {s}'
				for s in split_selectors(tinycss2.serialize(n.prelude))
				for p in parents
			]
			out += tinycss2.parse_rule_list(
				','.join(sels) + '{' + tinycss2.serialize(n.content) + '}', skip_comments=True, skip_whitespace=True
			)
	return out


def recolor_rules(rules, keyframes):
	out = []
	for r in rules:
		if r.type == 'qualified-rule':
			body = recolor_block(r.content)
			accent = ACCENT_HOVER.search(tinycss2.serialize(r.content))
			sels = split_selectors(re.sub(r'\s+', ' ', tinycss2.serialize(r.prelude)))
			sels = [x for s in sels for x in root_relative(s)]
			if body:
				out.append(','.join(sels) + '{' + body + '}')
			hover = [s + ':hover' for s in sels if '::' not in s]
			if accent and hover:
				out.append(','.join(hover) + '{{color:{}}}'.format(fmt(*PALETTE['border_dark'], 1)))
			out += recolor_rules(flatten(r), keyframes)
		elif r.type == 'at-rule' and r.content is not None:
			kw, head = (
				r.lower_at_keyword,
				'@' + r.at_keyword + re.sub(r'\s+', ' ', tinycss2.serialize(r.prelude)).rstrip(),
			)
			narrow = re.search(r'max-width:\s*(\d+)px', head)
			if kw == 'media' and ('print' in head or (narrow and int(narrow.group(1)) < 1000)):
				continue  # the client is never that narrow
			if kw in ('media', 'supports', 'container', 'layer'):
				inner = recolor_rules(
					tinycss2.parse_rule_list(r.content, skip_comments=True, skip_whitespace=True), keyframes
				)
				if inner:
					out.append(head + '{' + ''.join(inner) + '}')
			elif kw.endswith('keyframes'):  # a redefinition replaces all frames
				frames = [
					f
					for f in tinycss2.parse_rule_list(r.content, skip_comments=True, skip_whitespace=True)
					if f.type == 'qualified-rule'
				]
				if any(recolor_block(f.content) for f in frames):
					keyframes.append(
						head
						+ '{'
						+ ''.join(
							tinycss2.serialize(f.prelude).strip()
							+ '{'
							+ (recolor_block(f.content, True) or tinycss2.serialize(f.content).strip())
							+ '}'
							for f in frames
						)
						+ '}'
					)
	return out


# sheets that no profile loads: tools/bundle.py leaves them out of webkit.css
NOT_PROFILE = re.compile(r'//(store|checkout|help)\.[^/]+/(?!public/shared/)|/store/ssr/')


def drop_repeats(layers):
	"""Keep only the last copy of each rule: it wins over the earlier ones anyway.

	The copy in a store sheet does not stand in for the one that a profile needs."""
	seen, out = {}, []
	for name, rules in reversed(layers):
		store = name.startswith('store: ')
		kept = []
		for r in reversed(rules):
			if r not in seen or (seen[r] and not store):
				seen[r] = store
				kept.append(r)
		out.append((name, kept[::-1]))
	return out[::-1]


def without_slow(rule):
	"""Drop the selectors that make Chromium restyle every element while a page scrolls.

	body:has(): the theme paints <body> itself. ::highlight(): Steam's own colour is a neutral grey.
	.STV_timelineSegment:hover div: a border in the video player, restyles every <div> on each wheel step."""
	at, head, body = re.match(r'(@[^{]*\{)?([^{]*)\{(.*)', rule, re.DOTALL).groups()
	kept = [
		s
		for s in split_selectors(head)
		if not s.startswith(('body:has(', '::highlight(', '.STV_timelineSegment:hover div'))
	]
	return (at or '') + ','.join(kept) + '{' + body if kept else ''


def without_big_picture(rule):
	"""Drop the selectors of Big Picture, which the theme leaves alone."""
	if rule.startswith('@'):
		return rule
	head, body = rule.split('{', 1)
	kept = [s for s in split_selectors(head) if 'GamepadMode' not in s]
	return ','.join(kept) + '{' + body if kept else ''


def fetch(src):
	if not re.match(r'https?://', src):
		with open(src, encoding='utf-8', errors='replace') as f:
			return f.read()
	cache = os.environ.get('RECOLOR_CACHE')  # optional download cache folder
	path = cache and os.path.join(cache, hashlib.sha1(src.encode()).hexdigest() + '.css')
	if path and os.path.exists(path):
		with open(path, encoding='utf-8', errors='replace') as f:
			return f.read()
	req = urllib.request.Request(src, headers={'User-Agent': 'Mozilla/5.0'})
	raw = urllib.request.urlopen(req, timeout=30).read()
	# the CDN sends gzip even unasked
	css = (gzip.decompress(raw) if raw[:2] == b'\x1f\x8b' else raw).decode('utf-8', 'replace')
	if path:
		with open(path, 'w', encoding='utf-8') as f:
			f.write(css)
	return css


def selfcheck():
	"""Test the colour mapping."""

	def rgb(h):
		return (int(h[1:3], 16), int(h[3:5], 16), int(h[5:7], 16), 1)

	for role, colour, want in [
		('bg', '#1b2838', 'dark'),
		('bg', '#2a475e', 'mid'),
		('bg', '#67c1f5', 'light'),
		('text', '#ffffff', 'white'),
		('text', '#c6d4df', 'white'),
		('text', '#66c0f4', 'maize'),
		('text', '#8f98a0', 'label'),
		('text', '#56707f', 'dim'),
		('text', '#1b2838', 'white'),
		('border', '#1a9fff', 'maize'),
		('border', '#000000', None),
		('bg', '#000000', 'dark'),
		('text', '#000000', 'white'),
		('bg', '#a4d007', None),
		('text', '#beee11', None),
		('var', '#1a9fff', 'maize_bg'),
		('var', '#56abff', 'maize'),
		('var', '#171d25', 'dark'),
		('var', '#8b929a', 'label'),
	]:
		got, exp = remap(role, *rgb(colour)), PALETTE[want] + (1,) if want else None
		assert got == exp, (role, colour, got, exp)
	assert remap('shadow', 26, 159, 255, 0.5)[3] == 0 and remap('shadow', 0, 0, 0, 0.5) is None
	rule = tinycss2.parse_stylesheet('.a:hover{color:#66c0f4;margin:0;background:url(i.png) #1b2838}')
	BASE[0] = 'https://example.test/css/x.css'
	rule += tinycss2.parse_stylesheet('html.x .b,:root{color:#fff} .onroot .c,.other .c{color:#2a475e}')
	ROOT_CLASSES.add('onroot')
	assert recolor_rules(rule, []) == [
		'.a:hover{color:var(--Maize);background:url("https://example.test/css/i.png") var(--DarkGreenBG)}',
		':scope.x .b,:scope{color:var(--OffWhite)}',
		':scope.onroot .c,.onroot .c,.other .c{color:var(--OffWhite)}',
	], recolor_rules(rule, [])
	ROOT_CLASSES.discard('onroot')
	assert remap('bg', 11, 16, 23, 1) == PALETTE['dark'] + (1,)
	assert remap('bg', 11, 16, 23, 0.5) is None
	assert remap('bg', 0, 0, 0, 0.5) is None
	glow = tinycss2.parse_stylesheet(
		'.i{background:rgba(94, 174, 255, var(--g,.35))} .j{background:rgb(0, 0, 0, var(--g))} .k{background:#67c1f580}'
	)
	assert recolor_rules(glow, []) == [
		'.i{background:rgb(from var(--LightGreenBG) r g b/var(--g,.35))}',
		'.k{background:rgb(from var(--LightGreenBG) r g b/0.502)}',
	], recolor_rules(glow, [])
	assert drop_repeats([('a', ['x', 'y', 'x']), ('b', ['y', 'z'])]) == [('a', ['x']), ('b', ['y', 'z'])]
	nested = tinycss2.parse_stylesheet(
		'.n,.m{margin:0;&::after{background:#1a9fff} b{color:#fff} &:hover{color:#66c0f4}}'
	)
	assert recolor_rules(nested, []) == [
		'.n::after,.m::after{background:var(--LightGreenBG)}',
		'.n b,.m b{color:var(--OffWhite)}',
		'.n:hover,.m:hover{color:var(--Maize)}',
	], recolor_rules(nested, [])
	resets = tinycss2.parse_stylesheet(
		'.f img{margin:0;background:none} .g{background-color:#0000} .h{background:0 0;color:#0f0}'
	)
	assert recolor_rules(resets, []) == ['.f img{background:none}', '.g{background-color:#0000}'], recolor_rules(
		resets, []
	)
	clip = tinycss2.parse_stylesheet(
		'.t{background:-webkit-linear-gradient(180deg, rgb(60,141,214), rgb(125,176,215));-webkit-background-clip:text;-webkit-text-fill-color:transparent}'
	)
	assert recolor_rules(clip, []) == [
		'.t{background:-webkit-linear-gradient(180deg, var(--Maize), var(--Maize));-webkit-background-clip:text;background-clip:text}'
	], recolor_rules(clip, [])
	clip = tinycss2.parse_stylesheet('.t{background:linear-gradient(180deg, rgb(60,141,214), rgb(125,176,215)) text}')
	assert recolor_rules(clip, []) == ['.t{background:linear-gradient(180deg, var(--Maize), var(--Maize)) text}'], (
		recolor_rules(clip, [])
	)
	assert without_big_picture('.GamepadMode .a,.b:is(.c,.d){x:y}') == '.b:is(.c,.d){x:y}'
	assert without_big_picture('.GamepadMode .a{x:y}') == ''
	assert without_slow('@media (a){body:has(.a),.b:has(.a){x:y}}') == '@media (a){.b:has(.a){x:y}}'
	assert without_slow('body:has(.a),::highlight(b){x:y}') == ''
	assert drop_repeats([('a', ['x', 'y']), ('store: b', ['x']), ('c', ['y'])]) == [
		('a', ['x']),
		('store: b', ['x']),
		('c', ['y']),
	]
	print('ok')


def main():
	if sys.argv[1:] == ['--check']:
		return selfcheck()
	plain = '--plain' in sys.argv
	with open(sys.argv[-1]) as f:
		sources = [line.strip() for line in f if line.strip() and not line.startswith('#')]
	print('/* Generated by tools/recolor.py. Do not edit. */')
	total, seen, keyframes = 0, set(), []
	sheets = []
	for src in sources:
		try:
			sheets.append((src, fetch(src)))
		except Exception as e:
			print(f'skipped {src}: {e}', file=sys.stderr)  # removed from the CDN
	for _, css in sheets:
		ROOT_CLASSES.update(re.findall(r'html\.([\w-]+)', css))
	themes = gate.themes('\n'.join(css for _, css in sheets))
	if not plain:
		print(gate.line(themes) if themes else '@scope (:root) {')  # the client's stylesheets have no profile themes
	layers = []
	profile = {css for src, css in sheets if not NOT_PROFILE.search(src)}
	for src, css in sheets:
		BASE[0] = src if re.match(r'https?://', src) else ''
		digest = hashlib.sha1(css.encode()).digest()
		if digest in seen:
			continue  # store and community serve some files twice
		seen.add(digest)
		name = re.sub(r'[?#].*', '', src).rsplit('/', 1)[-1]
		rules = recolor_rules(tinycss2.parse_stylesheet(css, skip_comments=True, skip_whitespace=True), keyframes)
		layers.append((name if css in profile else 'store: ' + name, rules))
		print(f'{name[:48]:<48} {len(rules):5d} rules', file=sys.stderr)
	for name, kept in drop_repeats(layers):
		rules = [r for r in map(without_slow, kept) if r]
		if plain:
			rules = [r.replace(':scope', ':root') for r in map(without_big_picture, rules) if r]
		total += len(rules)
		if rules:
			print('\n/* {} */\n{}'.format(name, '\n'.join(rules)))
	if not plain:
		print('}')
	print('\n/* keyframes are global: outside the scope */\n' + '\n'.join(keyframes))
	print('total', total, file=sys.stderr)


if __name__ == '__main__':
	main()
