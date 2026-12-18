"""Shared helpers for AEF Core CRM – Solution Architecture (reference design)."""
import html

LBL = {'KC': ('kc', 'Known Context'), 'AS': ('as', 'Assumption'), 'PR': ('pr', 'Proposed Requirement'),
       'TBV': ('tb', 'To Be Validated'), 'REC': ('rc', 'Recommendation')}
BT = {'OOB': ('oob', 'Out of the box'), 'CFG': ('cfg', 'Configuration'), 'CUS': ('cus', 'Custom development')}

# Verified official URLs (FOUNDATION-CORE §11)
U = {
 'pi': 'https://help.salesforce.com/s/articleView?language=en_US&id=sales.pipeline_inspection_metrics_and_fields.htm&type=5',
 'pi_ee': 'https://help.salesforce.com/s/articleView?id=release-notes.rn_sales_pipeline_inspection_enterprise_edition.htm&language=en_US&release=242&type=5',
 'fc': 'https://help.salesforce.com/apex/HTViewHelpDoc?id=forecasts3_forecast_types_overview.htm&language=en_us',
 'fc_def': 'https://help.salesforce.com/s/articleView?language=en_US&id=sales.forecasts3_definitions.htm&type=5',
 'path': 'https://help.salesforce.com/s/articleView?id=sf.path_create.htm&language=en_US&type=5',
 'dynf': 'https://help.salesforce.com/s/articleView?language=en_US&id=platform.dynamic_forms_overview.htm&type=5',
 'dyna': 'https://help.salesforce.com/s/articleView?id=sf.lightning_app_builder_create_dynamic_action.htm&language=en_US&type=5',
 'acr': 'https://help.salesforce.com/s/articleView?id=sales.shared_contacts_overview.htm&language=en_US&type=5',
 'acr_obj': 'https://developer.salesforce.com/docs/atlas.en-us.object_reference.meta/object_reference/sforce_api_objects_accountcontactrelation.htm',
 'plan': 'https://help.salesforce.com/s/articleView?language=en_US&id=sales.account_plans_setup.htm&type=5',
 'eac': 'https://help.salesforce.com/s/articleView?id=sales.einstein_sales_aac.htm&type=5',
 'eac_how': 'https://help.salesforce.com/s/articleView?id=sf.aac_how_it_works.htm&language=en_US&type=5',
 'se': 'https://help.salesforce.com/s/articleView?id=sales.high_velocity_sales.htm&type=5',
 'flowtype': 'https://help.salesforce.com/s/articleView?language=en_US&id=sf.flow_concepts_type.htm&type=5',
 'flowtrig': 'https://help.salesforce.com/s/articleView?id=platform.flow_concepts_trigger.htm&type=5',
 'dash': 'https://help.salesforce.com/s/articleView?id=analytics.dashboards_create_lex.htm&type=5',
 'dyndash': 'https://help.salesforce.com/s/articleView?id=analytics.dashboards_dynamic_lightning.htm&language=en_US&type=5',
 'slack': 'https://help.salesforce.com/s/articleView?id=platform.flow_ref_elements_actions_slack_send_message.htm&language=en_US&type=5',
 'elevate': 'https://slack.com/help/articles/4426294050451-Slack-feature-and-plan-retirements',
 'timeline': 'https://help.salesforce.com/s/articleView?id=sales.activity_timeline_parent.htm&type=5',
 'skills': 'https://help.salesforce.com/s/articleView?language=en_US&id=service.omnichannel_how_skills_based_routing_works.htm&type=5',
 'route': 'https://help.salesforce.com/s/articleView?id=service.omnichannel_add_route_action.htm&language=en&type=5',
 'omni_enh': 'https://help.salesforce.com/s/articleView?id=service.omnichannel_std_vs_enhanced.htm&language=en_US&type=5',
 'cmd': 'https://help.salesforce.com/s/articleView?id=sf.omnichannel_supervisor_intro.htm&language=en_US&type=5',
 'cmd_tabs': 'https://help.salesforce.com/s/articleView?language=en_US&id=service.omnichannel_supervisor_tabs_intro.htm&type=5',
 'ent': 'https://help.salesforce.com/s/articleView?language=en_US&id=service.entitlements_milestones_parent.htm&type=5',
 'ent_bp': 'https://help.salesforce.com/s/articleView?language=en_US&id=entitlements_best_practices.htm&type=5',
 'sla': 'https://help.salesforce.com/s/articleView?language=en_US&id=service.entitlements_simplified_sla_setup_parent.htm&type=5',
 'console': 'https://help.salesforce.com/s/articleView?id=service.console_lex_service_intro.htm&type=5',
 'util': 'https://help.salesforce.com/s/articleView?id=service.console_lex_custom_utilities.htm&language=en_US',
 'e2c': 'https://help.salesforce.com/s/articleView?id=service.setting_up_email-to-case.htm&language=en_US&type=5',
 'know': 'https://help.salesforce.com/s/articleView?id=service.knowledge_whatis.htm&language=en_US&type=5',
 'macro': 'https://help.salesforce.com/s/articleView?language=en_US&id=service.macros_create_lightning.htm&type=5',
 'qt': 'https://help.salesforce.com/s/articleView?id=service.quick_text_considerations.htm&language=en_US&type=5',
 'swarm': 'https://help.salesforce.com/s/articleView?id=release-notes.rn_swarming_ga.htm&language=en_US&release=240&type=5',
 'ar': 'https://help.salesforce.com/apex/HTViewHelpDoc?id=console_lex_guided_action_list_component.htm&language=en_us',
 'ar_dep': 'https://help.salesforce.com/apex/HTViewHelpDoc?id=console_lex_guided_action_deployment.htm',
 'ecc': 'https://help.salesforce.com/s/articleView?id=sf.cc_service_what_is.htm&language=en_US',
 'tmpl': 'https://help.salesforce.com/s/articleView?language=en_US&id=experience.siteforce_commtemp_intro.htm&type=5',
 'lwr': 'https://developer.salesforce.com/docs/platform/exp-cloud-lwr/guide/intro-overview.html',
 'ss': 'https://help.salesforce.com/s/articleView?id=sf.networks_setting_light_users.htm&type=5&language=en_US',
 'ss_cheat': 'https://help.salesforce.com/s/articleView?language=en_US&id=sf.networks_sharing_CRM_data_cheatsheet.htm&type=5',
 'sg': 'https://help.salesforce.com/s/articleView?language=en_US&id=sf.networks_sharing_light_users.htm&type=5',
 'deua': 'https://help.salesforce.com/s/articleView?id=networks_DPUA.htm&language=en_US&type=5',
 'acctmgmt': 'https://help.salesforce.com/s/articleView?id=sf.networks_account_management_overview.htm&language=en_US&type=5',
 'selfreg': 'https://help.salesforce.com/s/articleView?id=external_identity_login_discovery_create_config_self.htm&language=en_US&type=5',
 'selfreg_apex': 'https://developer.salesforce.com/docs/atlas.en-us.apexref.meta/apexref/apex_interface_Auth_ConfigurableSelfRegHandler.htm',
 'guest': 'https://help.salesforce.com/s/articleView?id=platform.networks_secure_community.htm&type=5',
 'guest_bp': 'https://help.salesforce.com/s/articleView?language=en_US&id=platform.networks_guest_profile_best_practices.htm&type=5',
 'lic': 'https://help.salesforce.com/s/articleView?id=platform.users_license_types_communities.htm&type=5',
 'lic_lim': 'https://help.salesforce.com/s/articleView?language=en_US&id=platform.networks_licenses_limitations.htm&type=5',
 'csf': 'https://help.salesforce.com/s/articleView?language=en_US&id=sf.rss_contact_support_form.htm&type=5',
 'kn_site': 'https://help.salesforce.com/s/articleView?id=experience.networks_knowledge_access.htm&language=en_US&type=5',
 'csf_lwr': 'https://help.salesforce.com/s/articleView?id=sf.networks_lwr_contact_support_form.htm&language=en_US&type=5',
 'aud': 'https://help.salesforce.com/s/articleView?language=en_US&id=sf.community_builder_page_visibilty_manage.htm&type=5',
 'aud_cmp': 'https://help.salesforce.com/s/articleView?id=sf.networks_audience_component.htm&language=en_US&type=5',
 'fu': 'https://help.salesforce.com/s/articleView?id=sf.flow_ref_elements_screencmp_fileupload.htm&language=en_US&type=5',
 'flow_site': 'https://help.salesforce.com/s/articleView?language=en_US&id=platform.flow_distribute_external_community.htm&type=5',
 'cms': 'https://help.salesforce.com/s/articleView?id=release-notes.rn_experiences_enhanced.htm&language=en_US&release=240&type=5',
 'login': 'https://help.salesforce.com/s/articleView?language=en_US&id=sf.external_identity_login_discovery_login_types.htm&type=5',
 'login_cfg': 'https://help.salesforce.com/s/articleView?language=en_US&id=xcloud.external_identity_login_pages_configure.htm&type=5',
 'cov': 'https://developer.salesforce.com/docs/platform/apex-dev/references/apex-dev/apex-code-coverage-intro.html',
 'cov_bp': 'https://developer.salesforce.com/docs/platform/apex-dev/references/apex-dev/apex-testing-best-practices.html',
 'copado': 'https://docs.copado.com/article/kyq5uyzluu-how-to-create-a-promotion',
}

ART = {
 'A': ('A · Core CRM BRD', 'Use cases, rules, requirements', 'https://claude.ai/artifact/3xot3QfL6fDCAH1d1gddtp'),
 'B': ('B · Solution Architecture', 'This document', 'https://claude.ai/artifact/Xg72ujvadbXcFMFYuHFzqq'),
 'C1': ('C · Salesforce Demo', 'One org: AEF Sales, Service Console, Partner Gateway', 'https://claude.ai/artifact/9JxU9dNTNQv9ncwk9bFmWD'),
 'C2': ('C · Demo guide', 'Learning and presentation guide', 'https://claude.ai/artifact/Wn61aEn9xDieFRusvhohC7'),
 'D': ('D · Potential Problems', 'PI-C01 to PI-C18 by cloud', 'https://claude.ai/artifact/21rnsyazaRfHeUDEaMKvJn'),
 'E': ('E · DevOps &amp; Copado', 'Pipeline, release and deployment steps', 'https://claude.ai/artifact/6m3eBSWL1XY5pSXSE63vey'),
}
DEMO = 'https://claude.ai/artifact/9JxU9dNTNQv9ncwk9bFmWD'
ISSUES = 'https://claude.ai/artifact/21rnsyazaRfHeUDEaMKvJn'
PRIOR = [('Data 360 BRD', 'https://claude.ai/artifact/GLAafQE5jh4kQxWJ3uQXGi'), ('Data 360 Architecture', 'https://claude.ai/artifact/9eC81v6fAGgyxw1yJCMjdk'),
         ('Data 360 Demo', 'https://claude.ai/artifact/YMqQ7HoFNbgNxmhVhh5rKs'), ('Agentforce BRD', 'https://claude.ai/artifact/3Jww41CEBuN5SNf4DgnAFk'),
         ('Agentforce Architecture', 'https://claude.ai/artifact/Xfcj1uWhwbFTfXPV2Ab25B'), ('Agentforce Demo', 'https://claude.ai/artifact/9iL2UYPFcJH4tJLbaRVDnn'),
         ('Agentforce Issues', 'https://claude.ai/artifact/Wh3vrraChTc9tQsxWoBLvV'), ('Agentforce DevOps', 'https://claude.ai/artifact/XCN94vqpweyvw96s1a7hvW')]


def L(key, text):
    return '<a href="%s">%s</a>' % (html.escape(U[key]), text)


def dl(route, text):
    """Deep link into the Core CRM demo (routes from FOUNDATION-CORE §10)."""
    return '<a href="%s#%s">%s</a>' % (DEMO, route, text)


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


def ol(items):
    return '<ol class="els">' + ''.join('<li>%s</li>' % x for x in items) + '</ol>'


def code(lang, note, body):
    return ('<div class="codebox"><div class="bar"><span>%s · %s</span><button type="button" class="copy">Copy</button></div>'
            '<pre class="code"><code>%s</code></pre></div>') % (lang, note, html.escape(body.strip('\n')))


def sec(id_, num, title, concl, inner):
    return '<section class="sec" id="%s"><h2><span class="num">%s</span>%s</h2><p class="concl">%s</p>%s</section>' % (id_, num, title, concl, inner)


def kv(rows):
    return '<dl class="kv">' + ''.join('<dt>%s</dt><dd>%s</dd>' % r for r in rows) + '</dl>'


def spec(cid, title, bt, rows=(), body='', deploy='', manual='', owner='', serves='', anchor=None):
    """Build-specification card (collapsible)."""
    a = anchor or cid
    head = '<summary><span class="sid">%s</span><span class="stt">%s</span><span class="sbt">%s</span></summary>' % (cid, title, bt)
    foot = kv([('Build type', bt), ('Deploys as', deploy), ('Manual post-deployment', manual), ('Owner role', owner), ('Serves', serves)])
    return '<details class="spec" id="%s">%s<div class="specb">%s%s<div class="foot">%s</div></div></details>' % (a, head, kv(rows) if rows else '', body, foot)


def flow(fid, label, api, ftype, trigger, ctx, vars_, elements, fault, tests, deploy, manual, owner, serves, note='', bt='[[CFG]]'):
    rows = [('Label', label), ('API name', '<code>%s</code> [[PR]]' % api), ('Type', ftype), ('Trigger and entry', trigger), ('Run context', ctx)]
    body = ''
    if vars_:
        body += '<h5>Variables and resources</h5>' + table(['Name', 'Type', 'In/Out', 'Purpose'], vars_, cls='stack mini', idcol=False)
    body += '<h5>Elements (in order)</h5>' + ol(elements)
    body += '<h5>Fault path</h5><p>%s</p>' % fault
    if note:
        body += note
    body += '<h5>Test scenarios</h5>' + table(['#', 'Scenario', 'Data', 'Expected result'], [(str(i + 1),) + t for i, t in enumerate(tests)], cls='stack mini')
    return spec(fid, label, bt, rows, body, deploy, manual, owner, serves)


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
        for j, tl in enumerate(wrap(t, 16)[:4]):
            o.append('<text x="%d" y="%d" font-size="12.5" fill="var(--ink)">%s</text>' % (x + 22, y + 17 + j * 15, html.escape(tl)))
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


def seq_svg(title, actors, msgs, mid='seq'):
    """Sequence diagram: actors = [name, ...]; msgs = [(from, to, text, tag)]."""
    CW, TOP, RH, M = 158, 58, 50, 20
    W = M * 2 + CW * len(actors)
    Hh = TOP + RH * len(msgs) + 30
    cx = lambda i: M + CW * i + CW / 2
    o = ['<svg viewBox="0 0 %d %d" width="%d" height="%d" role="img" aria-label="%s">' % (W, Hh, W, Hh, html.escape(title))]
    o.append('<defs><marker id="ah%s" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="var(--co)"/></marker></defs>' % mid)
    for i, a in enumerate(actors):
        x = cx(i)
        o.append('<rect x="%d" y="6" width="%d" height="40" rx="5" fill="var(--zone)" stroke="var(--co)" stroke-width="1.5"/>' % (x - CW / 2 + 6, CW - 12))
        for j, t in enumerate(wrap(a, 20)[:2]):
            o.append('<text x="%d" y="%d" font-size="12.5" font-weight="700" text-anchor="middle" fill="var(--ink)">%s</text>' % (x, 22 + j * 15, html.escape(t)))
        o.append('<line x1="%d" y1="46" x2="%d" y2="%d" stroke="var(--line)" stroke-width="1.5" stroke-dasharray="4 4"/>' % (x, x, Hh - 6))
    for k, (f, t, txt, tag) in enumerate(msgs):
        y = TOP + RH * k + 30
        x1, x2 = cx(f), cx(t)
        if f == t:
            o.append('<path d="M%d %d h34 v14 h-30" stroke="var(--co)" stroke-width="1.5" fill="none" marker-end="url(#ah%s)"/>' % (x1, y - 6, mid))
            tx, anc = x1 + 40, 'start'
        else:
            o.append('<path d="M%d %d H%d" stroke="var(--co)" stroke-width="1.5" fill="none" marker-end="url(#ah%s)"/>' % (x1, y, x2 + (-4 if x2 > x1 else 4), mid))
            tx, anc = (x1 + x2) / 2, 'middle'
        o.append('<text x="%d" y="%d" font-size="12" font-weight="700" fill="var(--co)" text-anchor="%s">%d · %s</text>' % (tx, y - 22 if f != t else y - 10, anc, k + 1, html.escape(tag)))
        o.append('<text x="%d" y="%d" font-size="12" fill="var(--ink)" text-anchor="%s">%s</text>' % (tx, y - 8 if f != t else y + 4, anc, html.escape(txt)))
    o.append('</svg>')
    return '<div class="dgm"><p class="cap">%s · scroll sideways on small screens</p><div class="scroll">%s</div></div>' % (html.escape(title), ''.join(o))


def subnav(items):
    return '<nav class="subnav" aria-label="On this tab">' + ''.join('<a href="#%s">%s</a>' % i for i in items) + '</nav>'


def specbar():
    return '<div class="specbar"><button type="button" data-x="open">Expand all cards</button><button type="button" data-x="close">Collapse all cards</button></div>'
