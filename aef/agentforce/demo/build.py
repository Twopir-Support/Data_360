#!/usr/bin/env python3
"""Assemble the AEF Agentforce demo: src/shell.html + style.css + data.js + app.js -> index.html"""
import os
H = os.path.dirname(os.path.abspath(__file__))
r = lambda n: open(os.path.join(H, 'src', n), encoding='utf-8').read()
out = r('shell.html').replace('/*CSS*/', r('style.css')).replace('/*DATA*/', r('data.js')).replace('/*APP*/', r('app.js').replace('/*AGENTS*/', r('agents.js')))
open(os.path.join(H, 'index.html'), 'w', encoding='utf-8').write(out)
print('index.html', len(out.encode()), 'bytes')
