#!/usr/bin/env python3
"""Build the AEF Core CRM BRD: python3 aef/core-crm/brd/build.py -> aef/core-crm/brd/index.html"""
import os, re, html, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
from content import HERO, RELATED, OVERVIEW_A
from parts_rest import REST, SUMMARY
from parts_uc import SALES, SERVICE, EXPERIENCE, NBR
from parts_mock import SALES_MOCK, SERVICE_MOCK, EXP_MOCK

css = open(os.path.join(H, 'src', 'style.css'), encoding='utf-8').read()
js = open(os.path.join(H, 'src', 'app.js'), encoding='utf-8').read()
TITLE = 'AEF Core CRM – Business Requirements Document'
LBL = {'K': ('k', 'Known Context'), 'A': ('a', 'Assumption'), 'P': ('p', 'Proposed Requirement'),
       'V': ('v', 'To Be Validated'), 'R': ('r', 'Recommendation')}
SEC = re.compile(r'<section class="s[^"]*" id="([^"]+)" data-n="([^"]+)" data-t="([^"]+)"')

TABS = [
 ('overview', 'Overview', None, ''.join(OVERVIEW_A + REST) + SUMMARY),
 ('sales', 'Sales', ('var(--ind)', 'Sales Cloud · UC-S1 to UC-S3', 'Relationship managers and the Head of Sales in the AEF Sales app: the whole advisor relationship, stuck applications next to the deals they block, and a governed weekly pipeline and forecast.'), SALES + SALES_MOCK),
 ('service', 'Service', ('var(--red)', 'Service Cloud · UC-V1 to UC-V3', 'Advisor Service in the AEF Service Console: every request routed by skill with an entitlement, stalled applications as exception cases with milestones and a Slack swarm, and one governed knowledge base.'), SERVICE + SERVICE_MOCK),
 ('experience', 'Experience', ('var(--vio)', 'Experience Cloud · UC-X1 to UC-X3', 'Advisors and firm admins on Partner Gateway: application tracking with document upload, a help center with case self-service, and a firm workspace where firms manage their own advisors.'), EXPERIENCE + EXP_MOCK),
]

def rails(body):
    items = SEC.findall(body)
    rail = ''.join(f'<li><a href="#{i}"><span class="n">{n}</span><span>{html.escape(t)}</span></a></li>' for i, n, t in items)
    mrail = ''.join(f'<a href="#{i}"><b>{n}</b> {html.escape(t)}</a>' for i, n, t in items)
    return rail, mrail

panels = []
for key, label, head, body in TABS:
    rail, mrail = rails(body)
    top = HERO if head is None else (f'<header class="chead" style="--c:{head[0]}"><p class="small">{label} tab · Reference design, not a production implementation</p>'
                                     f'<h1>{head[1]}</h1><p>{head[2]}</p></header>')
    panels.append(f'<div class="tpanel" id="p-{key}" role="tabpanel" aria-labelledby="tab-{key}" data-tab="{key}"{"" if key == "overview" else " hidden"}>{top}'
                  f'<nav class="mrail" aria-label="{label} sections">{mrail}</nav><div class="wrap">'
                  f'<nav class="rail" aria-label="{label} sections"><p class="rt">{label} · sections</p><ol>{rail}</ol></nav>'
                  f'<main>{body}</main></div></div>')

whole = ''.join(panels)
counts = {k: len(re.findall('@%s@' % k, whole)) for k in LBL}
cstr = ' · '.join('%s %d' % (LBL[k][1], counts[k]) for k in 'KAPVR')
whole = re.sub(r'@([KAPVR])@', lambda m: '<span class="lb %s">%s</span>' % LBL[m.group(1)], whole)
whole = whole.replace('{{TBV}}', str(counts['V'])).replace('{{COUNTS}}', cstr).replace('{{NBR}}', str(NBR))

tbar = ''.join(f'<button type="button" role="tab" id="tab-{k}" data-tab="{k}" aria-controls="p-{k}" aria-selected="{"true" if k == "overview" else "false"}" tabindex="{0 if k == "overview" else -1}">{l}</button>' for k, l, _, _ in TABS)

page = f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<title>{TITLE}</title>
<meta name="claude:search" content="Business requirements document for a core CRM programme on Sales Cloud, Service Cloud and Experience Cloud at a donor-advised fund sponsor that works through financial advisors. Overview, Sales, Service and Experience tabs cover nine use cases with business rules, a transit-map future-state vision, data, KPIs, governance, stakeholder questions and clickable illustrative screen mock-ups. Reference design, not a production implementation.">
<meta name="viewport" content="width=device-width,initial-scale=1">
<style>{css}</style></head>
<body>
<div class="top"><span><b>Twopir Consulting</b> · AEF Core CRM (Sales · Service · Experience Cloud) · Business Requirements Document</span><span class="ref">Reference design, not a production implementation</span><span>Version 1.0 · 18 Dec 2026 · Draft for client review · Confidential <button type="button" class="thm" id="thm" aria-label="Colour theme: auto. Activate to change.">Theme: auto</button></span></div>
<div class="tbar" role="tablist" aria-label="Document tabs"><span class="ttl">AEF Core CRM · BRD</span>{tbar}</div>
{whole}
<footer class="foot">{RELATED}<p>Prepared by Twopir Consulting for AEF review. Reference design, not a production implementation. Builds on the Data 360 Advisor 360 and Agentforce sets, which are not changed by this document. Every substantive statement carries one evidence label. Label counts in this document: {cstr}.</p></footer>
<script>{js}</script>
</body></html>'''

open(os.path.join(H, 'index.html'), 'w', encoding='utf-8').write(page)
leftover = re.findall(r'@[A-Z]@|\{\{[A-Z]+\}\}', page)
print('bytes', len(page.encode()), 'labels', counts, 'leftover', leftover[:5])
