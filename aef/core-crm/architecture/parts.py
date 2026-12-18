from helpers import table, ul, kv, flow_svg, dl


def feat_table(rows):
    return table(['Feature', 'How AEF uses it', 'Use cases', 'Build type', 'Evidence'], rows, idcol=False)


def uc(d):
    o = ['<div class="uc" id="%s"><h3>%s %s</h3>' % (d['id'].lower(), d['id'], d['name'])]
    o.append('<div class="uc-head">' + ''.join('<div><b>%s</b>%s</div>' % x for x in d['head']) + '</div>')
    o.append('<h4>Objective</h4><p>%s</p>' % d['objective'])
    o.append('<h4>Salesforce products and build type</h4>' + table(['Product / feature', 'Role in this use case', 'Build type'], d['products'], idcol=False))
    o.append('<h4>Data</h4>' + ul(d['data']))
    o.append('<h4>Processing</h4>' + ul(d['processing']))
    o.append('<h4>Integrations</h4><p>%s</p>' % d['ints'])
    o.append('<h4>User interface</h4><p>%s</p>' % d['ui'])
    o.append('<h4>Dependencies and permissions</h4>' + ul(d['deps']))
    o.append('<h4>Standard vs custom</h4>' + table(['Component', 'Where', 'Build type'], d['std'], idcol=False))
    o.append('<h4>Implementation steps</h4><ol class="steps">' + ''.join('<li>%s</li>' % s for s in d['steps']) + '</ol>')
    t, lanes, steps = d['flow']
    o.append(flow_svg(t, lanes, steps, d['id'].lower().replace('-', '')))
    o.append('<p class="small">See it in the demo: %s · Related issues: %s</p>' % (d['demo'], d['issues']))
    o.append('</div>')
    return ''.join(o)
