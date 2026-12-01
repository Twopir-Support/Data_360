#!/usr/bin/env python3
"""Assemble guide/src/*.html + guide/data/*.json into dist/index.html."""
import json, glob, os, re, sys
H = os.path.dirname(os.path.abspath(__file__))
tpl = open(os.path.join(H, 'template.html'), encoding='utf-8').read()
secs = []
for f in sorted(glob.glob(os.path.join(H, 'src', '*.html'))):
    t = open(f, encoding='utf-8').read().strip()
    if t.count('<section') > t.count('</section>'): t += '\n</section>'  # tolerate in-progress chapters
    secs.append(t)
qb = []
for f in sorted(glob.glob(os.path.join(H, 'data', 'qbank-*.json'))):
    try:
        qb += json.load(open(f, encoding='utf-8'))
    except Exception as e:
        sys.exit(f'Bad JSON in {f}: {e}')
ids = [q['id'] for q in qb]
dup = {i for i in ids if ids.count(i) > 1}
if dup: print('WARNING duplicate question ids:', sorted(dup))
sp = os.path.join(H, 'data', 'scenarios.json')
sc = json.load(open(sp, encoding='utf-8')) if os.path.exists(sp) else []
dump = lambda o: json.dumps(o, ensure_ascii=False).replace('</', '<\\/')
out = tpl.replace('{{SECTIONS}}', '\n'.join(secs)).replace('{{QBANK}}', dump(qb)).replace('{{SCENARIOS}}', dump(sc))
os.makedirs(os.path.join(H, 'dist'), exist_ok=True)
open(os.path.join(H, 'dist', 'index.html'), 'w', encoding='utf-8').write(out)
print(f'sections={len(secs)} questions={len(qb)} scenarios={len(sc)} bytes={len(out.encode())}')
