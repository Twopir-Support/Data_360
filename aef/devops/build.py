#!/usr/bin/env python3
"""Assemble the AEF DevOps & Copado guide into one self-contained index.html."""
import glob, os
H = os.path.dirname(os.path.abspath(__file__))
rd = lambda f: open(os.path.join(H, f), encoding='utf-8').read()
secs = '\n'.join(open(f, encoding='utf-8').read() for f in sorted(glob.glob(os.path.join(H, 'src', '[0-9]*.html'))))
html = f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>AEF – Salesforce DevOps &amp; Copado Implementation</title>
<meta name="claude:search" content="A learning guide and delivery blueprint for releasing Salesforce changes for an advisor 360 programme. Readers move through modules on DevOps, Git, GitHub, CI/CD and Copado, then a team plan with a sprint timeline, merge conflict and failed deployment walkthroughs, and a clickable Copado-style release simulation. Stone and brick colours with a sidebar of modules; also called a DevOps handbook or release management playbook.">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Schibsted+Grotesk:wght@400;600;700&display=swap" rel="stylesheet">
<style>
{rd('src/style.css')}
</style>
<script>new MutationObserver(()=>{{for(const c of document.querySelectorAll('.stack td:not([data-l])')){{let i=0,p=c;while(p=p.previousElementSibling)i+=p.colSpan;c.dataset.l=c.closest('table').rows[0].cells[i]?.textContent||''}}}}).observe(document,{{childList:true,subtree:true}})</script>
</head><body>
<header class="top"><button id="menuBtn" aria-expanded="false" aria-controls="side">Modules</button><b>AEF · Salesforce DevOps &amp; Copado</b><span class="sub">Twopir Consulting · v1.0</span><span class="grow"></span><span class="sub" id="curMod" aria-live="polite"></span></header>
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
