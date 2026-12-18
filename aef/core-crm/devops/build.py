#!/usr/bin/env python3
"""Assemble the AEF Core CRM DevOps & Copado guide into one self-contained index.html."""
import glob, os
H = os.path.dirname(os.path.abspath(__file__))
rd = lambda f: open(os.path.join(H, f), encoding='utf-8').read()
secs = '\n'.join(open(f, encoding='utf-8').read() for f in sorted(glob.glob(os.path.join(H, 'src', '[0-9]*.html'))))
html = f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<title>AEF Core CRM – Salesforce DevOps &amp; Copado Implementation</title>
<meta name="claude:search" content="A learning guide and delivery blueprint for releasing AEF's Sales Cloud, Service Cloud and Experience Cloud (Partner Gateway) changes. Readers learn DevOps, Git, GitHub, CI/CD and Copado, then follow the Core CRM plan: roles, nine use cases through the pipeline, slices C1 to C5, four component categories filtered by cloud, a sprint with a Lightning page conflict and a failed deployment, and a clickable Copado-style release simulation. Reference design, not a production implementation.">
<meta name="viewport" content="width=device-width,initial-scale=1">
<style>
{rd('src/style.css')}
</style>
<script>new MutationObserver(()=>{{for(const c of document.querySelectorAll('.stack td:not([data-l])')){{let i=0,p=c;while(p=p.previousElementSibling)i+=p.colSpan;c.dataset.l=c.closest('table').rows[0].cells[i]?.textContent||''}}}}).observe(document,{{childList:true,subtree:true}})</script>
</head><body>
<header class="top"><button id="menuBtn" aria-expanded="false" aria-controls="side">Modules</button><b>AEF · Core CRM DevOps &amp; Copado</b><span class="sub">Twopir Consulting · v1.0 · 18 Dec 2026</span><span class="grow"></span><span class="sub" id="curMod" aria-live="polite"></span></header>
<div class="rd" role="note">Reference design, not a production implementation · Sales, Service and Experience Cloud · sample records are fictional</div>
<div class="wrap">
<nav class="side" id="side" aria-label="Modules"></nav>
<main id="main">
{secs}
</main>
</div>
<div class="toast" id="toast" role="status"></div>
<script>
{rd('src/app.js')}
</script>
</body></html>
'''
open(os.path.join(H, 'index.html'), 'w', encoding='utf-8').write(html)
print('bytes', len(html.encode()))
