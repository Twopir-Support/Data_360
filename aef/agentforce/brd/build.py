#!/usr/bin/env python3
"""Build the AEF Agentforce BRD: python3 aef/agentforce/brd/build.py -> aef/agentforce/brd/index.html"""
import os, re, html
from content import SECTIONS, HERO, SUMMARY, RELATED

H = os.path.dirname(os.path.abspath(__file__))
css = open(os.path.join(H, 'src', 'style.css'), encoding='utf-8').read()
js = open(os.path.join(H, 'src', 'app.js'), encoding='utf-8').read()

LBL = {'K': ('k', 'Known Context'), 'A': ('a', 'Assumption'), 'P': ('p', 'Proposed Requirement'),
       'V': ('v', 'To Be Validated'), 'R': ('r', 'Recommendation')}

def labels(s):
    return re.sub(r'@([KAPVR])@', lambda m: '<span class="lb %s">%s</span>' % LBL[m.group(1)], s)

body = ''.join(SECTIONS)
whole = HERO + body + SUMMARY
counts = {k: len(re.findall('@%s@' % k, whole)) for k in LBL}
whole = labels(whole.replace('{{TBV}}', str(counts['V'])).replace('{{COUNTS}}',
    ' · '.join('%s %d' % (LBL[k][1], counts[k]) for k in 'KAPVR')))

rail = ''.join('<li><a href="#%s"><span class="n">%s</span><span>%s</span></a></li>' % (sid, n, html.escape(t))
               for sid, n, t in re.findall(r'<section class="s" id="(s\d+[a-z]?)" data-n="([^"]+)" data-t="([^"]+)"', body))
mrail = ''.join('<a href="#%s"><b>%s</b> %s</a>' % (sid, n, html.escape(t))
                for sid, n, t in re.findall(r'<section class="s" id="(s\d+[a-z]?)" data-n="([^"]+)" data-t="([^"]+)"', body))

page = f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>AEF Agentforce – Business Requirements Document</title>
<meta name="claude:search" content="Business requirements document for five Agentforce agents built on an Advisor 360 data foundation for a donor-advised fund sponsor. Readers follow nineteen numbered sections on a sticky rail: agent use cases with guardrails, autonomy levels and human approval points, eight clickable illustrative screen mock-ups with scripted agent conversations, data, KPIs, governance and questions. Also called an AI agent BRD or requirements specification.">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Figtree:wght@400;600;700;800&display=swap" rel="stylesheet">
<style>{css}</style></head>
<body>
<div class="top"><span><b>Twopir Consulting</b> · AEF Agentforce agent team · Business Requirements Document</span><span>Version 1.1 · 16 Dec 2026 · cast aligned with demo v2 · Draft for client review · Confidential</span></div>
{whole.split('<!--BODY-->')[0]}
<nav class="mrail" aria-label="Sections">{mrail}</nav>
<div class="wrap">
<nav class="rail" aria-label="Sections"><p class="rt">Sections</p><ol>{rail}</ol></nav>
<main>{whole.split('<!--BODY-->')[1]}</main>
</div>
<footer class="foot">{RELATED}<p>Prepared by Twopir Consulting for AEF review. Builds on the Data 360 Advisor 360 set, which is not changed by this document. Every substantive statement carries one evidence label. Label counts in this document: {' · '.join('%s %d' % (LBL[k][1], counts[k]) for k in 'KAPVR')}.</p></footer>
<script>{js}</script>
</body></html>'''

open(os.path.join(H, 'index.html'), 'w', encoding='utf-8').write(page)
leftover = re.findall(r'@[A-Z]@', page)
print('bytes', len(page.encode()), 'labels', counts, 'leftover', leftover[:5])
