#!/usr/bin/env python3
"""Lint fragments: tag balance, banned claims, section header."""
import glob, os, re, json
from html.parser import HTMLParser
H=os.path.dirname(os.path.abspath(__file__))
VOID={'br','img','input','hr','meta','link','wbr','col','source'}
class P(HTMLParser):
    def __init__(s): super().__init__(); s.st=[]; s.err=[]
    def handle_starttag(s,t,a):
        if t not in VOID: s.st.append((t,s.getpos()[0]))
    def handle_endtag(s,t):
        if t in VOID: return
        if s.st and s.st[-1][0]==t: s.st.pop(); return
        # find
        for i in range(len(s.st)-1,-1,-1):
            if s.st[i][0]==t:
                s.err.append(f'line {s.getpos()[0]}: </{t}> closes over {[x[0] for x in s.st[i+1:]]}'); del s.st[i:]; return
        s.err.append(f'line {s.getpos()[0]}: stray </{t}>')
BAN=[(r'__dll\b','__dll suffix (use __dlo)'),(r'(?<!not )\bTrino\b(?! dialect is not)','Trino mention (check)'),(r'fuzzy[^.]{0,40}only[^.]{0,20}first name','fuzzy-first-name-only claim'),(r'<script(?![^>]*>window\.SA_CATS)','script tag'),(r'style="[^"]*#[0-9a-fA-F]{3,6}','literal color')]
for f in sorted(glob.glob(os.path.join(H,'src','*.html'))):
    s=open(f,encoding='utf-8').read(); p=P(); p.feed(s); p.close()
    probs=p.err[:8]+([f'unclosed: {[x for x in p.st][:6]}'] if p.st else [])
    for rx,msg in BAN:
        for m in re.finditer(rx,s,re.I): probs.append(f'{msg}: …{s[max(0,m.start()-40):m.end()+20]!r}')
    if not re.match(r'\s*<section class="chapter" id="[\w-]+"',s): probs.append('bad section header')
    print(f'{os.path.basename(f):16} {len(s)//1024:4} KB', 'OK' if not probs else '')
    for x in probs[:12]: print('   ',x)
