import html

LBL = {'KC': ('kc', 'Known Context'), 'AS': ('as', 'Assumption'), 'PR': ('pr', 'Proposed Requirement'),
       'TBV': ('tb', 'To Be Validated'), 'REC': ('rc', 'Recommendation')}
BT = {'OOB': ('oob', 'Out of the box'), 'CFG': ('cfg', 'Configuration'), 'CUS': ('cus', 'Custom development')}


def sc(t):
    for k, (c, n) in LBL.items():
        t = t.replace('[[%s]]' % k, '<span class="lb %s">%s</span>' % (c, n))
    for k, (c, n) in BT.items():
        t = t.replace('[[%s]]' % k, '<span class="bt %s">%s</span>' % (c, n))
    return t


def table(head, rows, cls='stack', idcol=True, rowid=None):
    h = ''.join('<th>%s</th>' % x for x in head)
    b = []
    for r in rows:
        tid = ' id="%s"' % rowid(r) if rowid else ''
        cells = ''.join(('<td class="id">%s</td>' if (i == 0 and idcol) else '<td>%s</td>') % c for i, c in enumerate(r))
        b.append('<tr%s>%s</tr>' % (tid, cells))
    return '<div class="tbl"><table class="%s"><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>' % (cls, h, ''.join(b))


def ul(items):
    return '<ul>' + ''.join('<li>%s</li>' % x for x in items) + '</ul>'


def code(lang, note, body):
    return ('<div class="codebox"><div class="bar"><span>%s · %s</span><button type="button" class="copy">Copy</button></div>'
            '<pre class="code"><code>%s</code></pre></div>') % (lang, note, html.escape(body))


def sec(id_, num, title, concl, inner):
    return '<section class="sec" id="%s"><div class="wrap"><h2><span class="num">%s</span>%s</h2><p class="concl">%s</p>%s</div></section>' % (id_, num, title, concl, inner)


def wrap(t, n):
    w, lines, cur = t.split(), [], ''
    for x in w:
        if len(cur) + len(x) + 1 > n and cur:
            lines.append(cur); cur = x
        else:
            cur = (cur + ' ' + x).strip()
    if cur: lines.append(cur)
    return lines


def flow_svg(title, lanes, steps, mid):
    LW, CW, BW, RH = 128, 150, 132, 92
    W = LW + CW * len(steps) + 16
    Hh = RH * len(lanes) + 8
    o = ['<svg viewBox="0 0 %d %d" width="%d" height="%d" role="img" aria-label="%s">' % (W, Hh, W, Hh, html.escape(title))]
    o.append('<defs><marker id="ah%s" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="var(--co)"/></marker></defs>' % mid)
    for i, ln in enumerate(lanes):
        y = 4 + i * RH
        o.append('<rect x="0" y="%d" width="%d" height="%d" fill="%s" stroke="var(--line)"/>' % (y, W, RH, 'var(--zone)' if i % 2 == 0 else 'var(--bg)'))
        for j, t in enumerate(wrap(ln, 15)):
            o.append('<text x="10" y="%d" font-size="13" font-weight="600" fill="var(--ink)">%s</text>' % (y + 22 + j * 16, html.escape(t)))
    pos = []
    for k, (li, t) in enumerate(steps):
        x = LW + k * CW + 8
        y = 4 + li * RH + 10
        pos.append((x, y))
        o.append('<rect x="%d" y="%d" width="%d" height="%d" rx="5" fill="var(--bg)" stroke="var(--co)" stroke-width="1.5"/>' % (x, y, BW, RH - 20))
        o.append('<text x="%d" y="%d" font-size="13" font-weight="700" fill="var(--co)">%d</text>' % (x + 8, y + 17, k + 1))
        for j, tl in enumerate(wrap(t, 17)[:4]):
            o.append('<text x="%d" y="%d" font-size="13" fill="var(--ink)">%s</text>' % (x + 22, y + 17 + j * 15, html.escape(tl)))
    for k in range(len(pos) - 1):
        (x1, y1), (x2, y2) = pos[k], pos[k + 1]
        a, b = x1 + BW, y1 + (RH - 20) / 2
        c, d = x2, y2 + (RH - 20) / 2
        if abs(b - d) < 1:
            o.append('<path d="M%d %d H%d" stroke="var(--co)" stroke-width="1.5" fill="none" marker-end="url(#ah%s)"/>' % (a, b, c - 2, mid))
        else:
            m = (a + c) / 2
            o.append('<path d="M%d %d H%d V%d H%d" stroke="var(--co)" stroke-width="1.5" fill="none" marker-end="url(#ah%s)"/>' % (a, b, m, d, c - 2, mid))
    o.append('</svg>')
    return '<div class="dgm"><p class="cap">%s · scroll sideways on small screens</p><div class="scroll">%s</div></div>' % (html.escape(title), ''.join(o))
