#!/usr/bin/env python3
"""Copy the @scope line of css/webkit/recolor.css into the hand-written web stylesheets.

The line turns the web styles off on profiles with their own background or theme.

    python3 tools/gate.py          update the files
    python3 tools/gate.py --check  exit 1 if a file has an old line
"""

import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
FILES = [
	'css/webkit/recolor.css',
	'css/webkit/webkit.css',
	'css/webkit/store.css',
	'css/webkit/game.css',
	'css/vgui-webkit.css',
]
OPEN = re.compile(r'^@scope \(html:not\(:has\(> body\.profile_page.*\{$', re.MULTILINE)


# name each class: [class*="Theme"] in :has() restyles the whole page on every class change
def themes(css):
	return sorted(set(re.findall(r'\.(\w+Theme)\b', css)) - {'DefaultTheme'})


def line(names):
	return '@scope (html:not(:has(> body.profile_page:is(.has_profile_background, {})))) {{'.format(
		', '.join('.' + n for n in names)
	)


def main():
	found = OPEN.findall((ROOT / FILES[0]).read_text())
	if len(found) != 1:
		sys.exit(f'{FILES[0]}: expected one @scope line')
	gate = found[0]
	bad = 0
	for f in FILES:
		p = ROOT / f
		text = p.read_text()
		if len(OPEN.findall(text)) != 1:
			sys.exit(f'{f}: expected one @scope line')
		if OPEN.search(text).group(0) == gate:
			continue
		bad += 1
		if '--check' not in sys.argv:
			p.write_text(OPEN.sub(lambda _m: gate, text, count=1))
			print('updated', f)
	if '--check' in sys.argv and bad:
		sys.exit(f'{bad} files carry an old gate: run tools/gate.py')


if __name__ == '__main__':
	main()
