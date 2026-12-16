#!/usr/bin/env python3
"""Build AEF Agentforce – Solution Architecture -> index.html (self-contained).
Content lives in c1.py (a1-a6), c2.py (a7 agents), c3.py (a8-a15)."""
import os, re, html, json, sys
H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, H)
from helpers import sc, LBL, BT
import c1, c2, c3

SHELL = '''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>AEF Agentforce – Solution Architecture</title>
<meta name="claude:search" content="Solution architecture for five Salesforce Agentforce agents built on a Data 360 advisor profile for a donor-advised fund sponsor: an RM assistant, an advisor-facing service agent on a partner portal, an operations agent, an SDR-style engagement agent and a sales manager coach. Readers explore a clickable layered diagram, decisions, topics, instructions, actions, prompt templates, Apex and Flow samples, test cases, security, Flex Credit sizing, deployment and traceability. Styled like an engineering datasheet with an indigo title strip.">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&family=Space+Grotesk:wght@600&display=swap" rel="stylesheet">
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
</html>'''

def build():
    body = c1.html() + c2.html() + c3.html()
    tbv = body.count('[[TBV]]')
    body = body.replace('{{TBV_COUNT}}', str(tbv))
    left = re.findall(r'\{\{[A-Z0-9_]+\}\}', body)
    if left: raise SystemExit('Unfilled tokens: %s' % left)
    body = sc(body)
    css = open(os.path.join(H, 'src', 'style.css'), encoding='utf-8').read()
    js = open(os.path.join(H, 'src', 'app.js'), encoding='utf-8').read()
    ints = [{k: re.sub(r'\[\[(\w+)\]\]', lambda m: LBL.get(m.group(1), BT.get(m.group(1), ('', m.group(1))))[1], v) for k, v in i.items()} for i in c1.INTS]
    js = js.replace('{{INT_JSON}}', json.dumps(ints, ensure_ascii=False).replace('</', '<\\/'))
    page = SHELL.replace('/*CSS*/', css).replace('<!--BODY-->', body).replace('/*JS*/', js)
    open(os.path.join(H, 'index.html'), 'w', encoding='utf-8').write(page)
    print('bytes=%d TBV=%d labels=%d' % (len(page.encode()), tbv, page.count('class="lb ')))

if __name__ == '__main__':
    build()
