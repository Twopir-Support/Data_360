#!/usr/bin/env python3
"""Build AEF Core CRM – Solution Architecture -> index.html (self-contained, reference design).
Content: overview.py (a1-a3, a10-a15), sales.py / service.py / experience.py (a4, a7, a16 per cloud),
shared.py (a5, a6, a8, a9, permission cards)."""
import os, re, json, sys
H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, H)
from helpers import sc, LBL, BT
import overview, sales, service, experience, shared

SEARCH = ('Reference solution architecture for a donor-advised fund sponsor’s core CRM on Salesforce Sales Cloud, Service Cloud and Experience Cloud, '
          'covering nine use cases for relationship managers, an advisor service team and financial advisors on a partner portal. '
          'Tabs for Overview, Sales, Service, Experience and Shared hold decisions, a layered diagram, per-use-case designs and build cards for every Flow, Apex class, '
          'LWC, page, Omni-Channel routing, entitlement, site page, sharing set and permission set.')

SHELL = '''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>%s</title>
<meta name="claude:search" content="%s">
<meta name="viewport" content="width=device-width,initial-scale=1">
<style>
/*CSS*/
</style>
<script>new MutationObserver(()=>{for(const c of document.querySelectorAll('.stack td:not([data-l])')){let i=0,p=c;while(p=p.previousElementSibling)i+=p.colSpan;c.dataset.l=c.closest('table').rows[0].cells[i]?.textContent||''}}).observe(document,{childList:true,subtree:true})</script>
</head>
<body>
<!--BODY-->
<script>
/*JS*/
</script>
</body>
</html>''' % (overview.TITLE, SEARCH)


def build():
    body = overview.header() + overview.html() + sales.html() + service.html() + experience.html() + shared.html() + overview.FOOT
    tbv = body.count('[[TBV]]')
    body = body.replace('{{TBV_COUNT}}', str(tbv))
    left = re.findall(r'\{\{[A-Z0-9_]+\}\}', body)
    if left: raise SystemExit('Unfilled tokens: %s' % left)
    body = sc(body)
    left = re.findall(r'\[\[[A-Z]+\]\]', body)
    if left: raise SystemExit('Unknown tags: %s' % set(left))
    css = open(os.path.join(H, 'src', 'style.css'), encoding='utf-8').read()
    js = open(os.path.join(H, 'src', 'app.js'), encoding='utf-8').read()
    strip = lambda v: re.sub(r'\[\[(\w+)\]\]', lambda m: LBL.get(m.group(1), BT.get(m.group(1), ('', m.group(1))))[1], v)
    ints = [{k: strip(v) for k, v in i.items()} for i in shared.INTS]
    js = js.replace('{{INT_JSON}}', json.dumps(ints, ensure_ascii=False).replace('</', '<\\/'))
    page = SHELL.replace('/*CSS*/', css).replace('<!--BODY-->', body).replace('/*JS*/', js)
    ids = re.findall(r'\sid="([^"]+)"', page)
    dup = {i for i in ids if ids.count(i) > 1}
    if dup: raise SystemExit('Duplicate ids: %s' % dup)
    hrefs = set(re.findall(r'href="#([^"]+)"', page))
    missing = [h for h in hrefs if h not in ids and not h.startswith('row-')]
    if missing: print('WARN missing anchors:', missing)
    open(os.path.join(H, 'index.html'), 'w', encoding='utf-8').write(page)
    print('bytes=%d TBV=%d labels=%d cards=%d' % (len(page.encode()), tbv, page.count('class="lb '), page.count('<details class="spec"')))

if __name__ == '__main__':
    build()
