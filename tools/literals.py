#!/usr/bin/env python3
"""Find class names that Millennium rewrites but Steam still writes as they are, for tools/literal-names.txt.

    python3 tools/literals.py THEME STEAMUI TABLE.json [OUT.json]

THEME is this folder. STEAMUI is Steam's steamui folder. TABLE.json is Millennium's class table for the
current Steam build (src/class_maps/BUILD.json in its repo). Empty tools/literal-names.txt and run
tools/bundle.py first.
"""

import sys
import re
import json
import pathlib
import contextlib

theme, ui = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
names = json.loads(pathlib.Path(sys.argv[3]).read_text())['names']
used = set()
for b in ('libraryroot.custom.css', 'friends.custom.css'):
	t = re.sub(r'/\*.*?\*/', '', (theme / b).read_text(), flags=re.DOTALL)
	for m in re.finditer(r'([^{}]+)\{', t):
		used |= set(re.findall(r'\.(-?[A-Za-z_][\w-]*)', m.group(1)))
cand = sorted(n for n in used if n in names)
words = set()
for f in ui.rglob('*.js'):
	with contextlib.suppress(Exception):
		words |= set(re.findall(r'[A-Za-z_][\w-]*', f.read_text(errors='ignore')))
# a name that only CSS modules used is gone from the JS
lit = [n for n in cand if n in words]
print(f'theme class tokens {len(used)}, in table {len(cand)}, still in the build as words {len(lit)}')
print(' '.join(lit))
if len(sys.argv) > 4:
	pathlib.Path(sys.argv[4]).write_text(json.dumps(lit))
