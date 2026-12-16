# -*- coding: utf-8 -*-
"""BRD content. Labels: @K@ Known Context, @A@ Assumption, @P@ Proposed Requirement, @V@ To Be Validated, @R@ Recommendation."""
from parts_uc import UCS
from parts_mock import MOCKS
from parts_rest import REST

URL = {
 'brd': 'https://claude.ai/artifact/GLAafQE5jh4kQxWJ3uQXGi',
 'arch': 'https://claude.ai/artifact/9eC81v6fAGgyxw1yJCMjdk',
 'demo': 'https://claude.ai/artifact/YMqQ7HoFNbgNxmhVhh5rKs',
 'guide': 'https://claude.ai/artifact/FP6DrWPrsYBpSThEu3wEkF',
 'issues': 'https://claude.ai/artifact/Pkk65Q8zUCE1doC9QUSnSV',
 'devops': 'https://claude.ai/artifact/PGYaTzisXyGaXKQjp9A2jL',
}

def S(sid, n, title, concl, inner):
    return (f'<section class="s" id="{sid}" data-n="{n}" data-t="{title}">'
            f'<h2><span class="n">{n}</span>{title}</h2><p class="concl">{concl}</p>{inner}</section>')

def T(head, rows, cls='stack'):
    h = ''.join(f'<th>{x}</th>' for x in head)
    b = ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in rows)
    return f'<div class="tbl {cls}"><table><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table></div>'

# ---------------- metro map (hero picture) ----------------
def metro():
    src = [('Sales Cloud', '#0a5cff', 'firms, advisors, opportunities'),
           ('Service Cloud', '#00a05a', 'advisor service cases'),
           ('Partner Gateway', '#ffb400', 'registrations, applications'),
           ('Pardot / Marketing Cloud', '#e6261f', 'email, web, events'),
           ('DAF platform → Snowflake', 'var(--blk)', 'funds, contributions, grants')]
    sy = [56, 112, 168, 224, 280]; ty = [140, 155, 170, 185, 200]
    out = []
    for (name, col, sub), y, t in zip(src, sy, ty):
        d = abs(t - y); x1 = 450 - d
        out.append(f'<path d="M206,{y} H{x1} L450,{t} H476" fill="none" stroke="{col}" stroke-width="10" stroke-linejoin="round" stroke-linecap="round"/>')
        out.append(f'<circle cx="206" cy="{y}" r="11" fill="var(--bg)" stroke="var(--blk)" stroke-width="5"/>')
        out.append(f'<text x="188" y="{y-2}" text-anchor="end" font-size="15" font-weight="800" fill="var(--ink)">{name}</text>')
        out.append(f'<text x="188" y="{y+15}" text-anchor="end" font-size="12.5" fill="var(--mut)">{sub}</text>')
    exp = [('RM workspace', 'Advisor 360 page, priority list', 66),
           ('Relationship assistant', 'Agentforce in Lightning and Slack', 134),
           ('Slack signals', 'stalled-application alerts, digests', 210),
           ('Advisor journeys', 'Marketing Cloud Next', 278)]
    oy = [146, 162, 178, 194]
    for (name, sub, ey), y in zip(exp, oy):
        d = abs(ey - y); x2 = 610 + d
        out.append(f'<path d="M544,{y} H610 L{x2},{ey} H912" fill="none" stroke="var(--blk)" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"/>')
        out.append(f'<circle cx="912" cy="{ey}" r="11" fill="var(--bg)" stroke="var(--blk)" stroke-width="5"/>')
        out.append(f'<text x="896" y="{ey-12}" text-anchor="end" font-size="15" font-weight="800" fill="var(--ink)">{name}</text>')
        out.append(f'<text x="896" y="{ey+24}" text-anchor="end" font-size="12.5" fill="var(--mut)">{sub}</text>')
    out.append('<rect x="470" y="118" width="80" height="104" rx="22" fill="var(--bg)" stroke="var(--blk)" stroke-width="7"/>')
    out.append('<text x="510" y="98" text-anchor="middle" font-size="17" font-weight="800" fill="var(--ink)">Advisor 360 platform</text>')
    out.append('<text x="510" y="244" text-anchor="middle" font-size="12.5" fill="var(--mut)">Data 360 unify · insights</text>')
    out.append('<text x="510" y="260" text-anchor="middle" font-size="12.5" fill="var(--mut)">Agentforce · Tableau Next</text>')
    out.append('<path d="M510,268 V372" stroke="var(--blk)" stroke-width="4" stroke-dasharray="3 7" stroke-linecap="round"/>')
    life = ['Prospect', 'Engaged', 'Application', 'Funded', 'Growing']
    xs = [90, 295, 500, 705, 910]
    out.append('<path d="M90,384 H910" stroke="#00a05a" stroke-width="12" stroke-linecap="round"/>')
    for name, x in zip(life, xs):
        out.append(f'<circle cx="{x}" cy="384" r="13" fill="var(--bg)" stroke="var(--blk)" stroke-width="6"/>')
        out.append(f'<text x="{x}" y="420" text-anchor="middle" font-size="15" font-weight="800" fill="var(--ink)">{name}</text>')
    out.append('<text x="90" y="354" font-size="12.5" fill="var(--mut)">Advisor lifecycle line: every station is fed by the platform above</text>')
    return ('<div class="mapw"><svg viewBox="0 0 1000 440" role="img" aria-labelledby="mt md">'
            '<title id="mt">Advisor 360 metro map</title><desc id="md">Five source-system lines converge on the Advisor 360 platform station, which feeds four experience lines and the advisor lifecycle line below.</desc>'
            + ''.join(out) + '</svg></div>')

HERO = f'''<header class="hero">
<p class="kick">American Endowment Foundation (AEF) · prepared by Twopir Consulting</p>
<h1>Advisor 360 Intelligence: one view of every advisor, acted on inside the tools AEF already uses</h1>
<p class="lede">AEF's growth runs through financial advisors, yet what an RM needs before a call is spread across five systems. We recommend AEF unify that picture in Data 360, put it to work through Agentforce, Slack and Marketing Cloud Next, and start with a thin Advisor 360 slice for one RM team. @R@</p>
<div class="ask">
<div><b>Decision needed</b>Approve the five use cases and the recommended first slice (UC-01 for one RM team).</div>
<div><b>Before build</b>Answer the 30 stakeholder questions in section 16, starting with the Partner Gateway platform and Snowflake data.</div>
<div><b>Readiness</b>Ready for discovery validation, not yet for build. See the Summary for review.</div>
</div>
{metro()}
<p class="mapcap">How the solution works: source lines converge on the Advisor 360 platform, which feeds the RM experience and every stage of the advisor lifecycle. Illustrative.</p>
</header>
<!--BODY-->'''

RELATED = ('<p><b>Related documents</b> · '
  f'<a href="{URL["arch"]}">B. Solution Architecture</a> · '
  f'<a href="{URL["demo"]}">C. Salesforce Demo</a> · '
  f'<a href="{URL["guide"]}">C. Demo learning and presentation guide</a> · '
  f'<a href="{URL["issues"]}">D. Potential Implementation Issues</a> · '
  f'<a href="{URL["devops"]}">E. DevOps & Copado Implementation</a></p>')

# ---------------- s1 ----------------
s1 = S('s1', '1', 'Document information',
 'This is version 1.0 of the requirements for AEF\'s Advisor 360 Intelligence programme, written for AEF\'s sales, marketing, IT and compliance leaders and for the delivery team.',
 '''<dl class="kv">
<dt>Purpose</dt><dd>Define what AEF needs from an Advisor 360 Intelligence platform: the business problems, five use cases, data, capabilities, measures and controls. This document says <i>what</i> is required. The Solution Architecture says <i>how</i>.</dd>
<dt>Client</dt><dd>American Endowment Foundation (AEF), www.aefonline.org. The identification comes from the supplied business context and must be checked against the project record. @V@</dd>
<dt>Audience</dt><dd>Mixed: AEF business leaders (Head of Sales, RM lead, Marketing lead), AEF Salesforce admin and IT, AEF Compliance, and the Twopir delivery team. Each section opens with a one-line conclusion. Detail follows for implementers.</dd>
<dt>Version</dt><dd>1.0 · 16 Dec 2026 · Draft for client review</dd>
<dt>Reviewers</dt><dd>No names were supplied, so reviewers are listed by role: AEF Head of Sales (business owner) · AEF Relationship Manager lead · AEF Marketing lead · AEF Salesforce admin / IT · AEF Compliance · Twopir solution architect. @V@</dd>
<dt>Modes</dt><dd><b>Client-specific</b> (client brief and aefonline.org) + <b>Feature-specific</b> (Sales Cloud, Service Cloud, Experience Cloud, Data 360, Agentforce, Marketing Cloud Next, Slack, Tableau Next) + <b>Financial Services industry playbook</b> to fill gaps. Everything from the playbook is labelled Assumption or Recommendation.</dd>
<dt>Product names</dt><dd>We use <b>Data 360</b>, formerly Data Cloud. Many Salesforce screens and documents still say "Data Cloud". Marketing Cloud Next is a different product from Marketing Cloud Engagement and Account Engagement (formerly Pardot).</dd>
<dt>Sources</dt><dd><ul>
<li>Client brief supplied to Twopir, 16 Dec 2026 (business model, entities, existing Salesforce context, capabilities, data sources, objective)</li>
<li><a href="https://www.aefonline.org/">aefonline.org home</a>, <a href="https://www.aefonline.org/about-aef/">About AEF</a>, <a href="https://www.aefonline.org/advisors/">Advisors</a>, <a href="https://www.aefonline.org/donors/">Donors</a>, <a href="https://www.aefonline.org/partner-gateway-welcome/">Partner Gateway</a>, <a href="https://www.aefonline.org/granting-guidelines/">Granting guidelines</a>, <a href="https://www.aefonline.org/news/">News</a> (read 16 Dec 2026)</li>
<li>Salesforce documentation linked in section 10 (product behaviour, verified December 2026; licence and edition details To Be Validated with Salesforce)</li></ul></dd>
</dl>
<h3>Evidence labels</h3>
<p>Every substantive statement carries exactly one label.</p>
<div class="legend">
<span><span class="lb k">Known Context</span> Stated by AEF (client brief) or on aefonline.org</span>
<span><span class="lb a">Assumption</span> Unconfirmed, including industry-typical patterns</span>
<span><span class="lb p">Proposed Requirement</span> What Twopir recommends AEF require</span>
<span><span class="lb v">To Be Validated</span> Must be confirmed before it is relied on</span>
<span><span class="lb r">Recommendation</span> Twopir's professional judgement</span>
</div>
<p class="small">Label counts in this document: {{COUNTS}}.</p>''')

# ---------------- s2 ----------------
s2 = S('s2', '2', 'Executive summary',
 'AEF should build one trusted advisor profile in Data 360 and use it in four places (the RM\'s Salesforce pages, an Agentforce assistant, Slack alerts and Marketing Cloud Next journeys), starting with a small first slice.',
 '''<div class="g2">
<div class="card line" style="--c:var(--blue)"><h4>Business model</h4><p>AEF is an independent sponsor of donor-advised funds, founded in 1993. Its growth comes from financial firms and their advisors, who bring donors, open the funds through Partner Gateway and manage the investments under AEF's Investment Policy Statement. AEF charges an asset-based administrative fee. @K@</p></div>
<div class="card line" style="--c:var(--red)"><h4>Problem</h4><p>RMs and sales reps cannot see an advisor's whole relationship in one place. Firm and advisor records, gateway applications, marketing engagement, service cases and fund performance sit in separate systems. So prioritisation, follow-up on stalled applications and marketing all rely on partial data. @A@</p></div>
<div class="card line" style="--c:var(--grn)"><h4>Proposed direction</h4><p>Unify advisor and firm data in Data 360 (Salesforce, Partner Gateway, marketing, and Snowflake without copying). Calculate engagement, business value and priority. Show them on the advisor page, explain them through an Agentforce assistant, raise stalled applications in Slack, and drive advisor journeys in Marketing Cloud Next. @R@</p></div>
<div class="card line" style="--c:var(--amb)"><h4>Decision needed</h4><p>(1) Approve UC-01 to UC-05 as the programme scope. (2) Approve UC-01 Advisor 360 for one RM team as the first slice. (3) Nominate owners for the questions in section 16. (4) Confirm licences for Data 360, Agentforce, Marketing Cloud Next, Tableau Next and Slack. @P@</p></div>
</div>
<h3>The five use cases</h3>
''' + T(['ID', 'Use case', 'Business outcome sought'], [
 ['UC-01', 'Advisor 360 Intelligence profile', 'Every RM sees one complete, trusted advisor and firm profile before any conversation. @P@'],
 ['UC-02', 'Advisor prioritisation and Next Best Action', 'RMs spend time on the advisors most likely to open or grow funds, with reasons they trust. @P@'],
 ['UC-03', 'Application-to-fund funnel and stalled-application alerts', 'Stalled applications are found in days, not weeks, and resolved before donors lose momentum. @P@'],
 ['UC-04', 'Agentforce relationship assistant for RMs', 'RMs prepare, follow up and log activity in minutes, with governed AI that cites its sources. @P@'],
 ['UC-05', 'Segment-driven advisor onboarding, nurture and re-engagement', 'Marketing reaches the right advisors at the right stage, coordinated with RMs. @P@'],
], 'stack fit'))

# ---------------- s3 ----------------
s3 = S('s3', '3', 'Business background',
 'AEF earns an asset-based fee on donor-advised funds that advisors bring and manage, so advisor relationships are the main growth lever.',
 '''<div class="g3">
<div class="card"><h4>Who AEF is</h4><ul>
<li>Independent DAF sponsor founded in 1993, based in Hudson, Ohio. It focuses only on DAF administration and is cause-neutral. @K@</li>
<li>Independent of brokerage benefits, commissions, proprietary products and financial, tax or legal advice. @K@</li>
<li>$1.79 billion granted in 2025, $7+ million each business day, to 47,000+ charities. $15 billion entrusted since 1993. @K@</li>
<li>Assets under administration, fund counts and advisor or firm counts are not published on the pages we read. @V@</li></ul></div>
<div class="card"><h4>Revenue model</h4><ul>
<li>Asset-based administrative fee, "typically below one percent" of the DAF's value. @K@</li>
<li>Minimums: $25,000 to open a fund, $1,000 for later contributions, $10,000 maintenance balance, $250 per grant. @K@</li>
<li>Revenue therefore grows with new funds, contributions and retained assets, and grants reduce assets. That is why business value in UC-02 counts all three. @A@</li></ul></div>
<div class="card"><h4>Channels</h4><ul>
<li>Financial firms and their advisors are the distribution partners. AEF hires the donor's advisor to manage the fund's investment account on the advisor's custodial platform. @K@</li>
<li>Firm-level programmes exist, for example the Rockefeller Charitable Giving Fund in partnership with AEF (2024). @K@</li>
<li>Partner Gateway is the advisor's digital channel: registration, the fund application, status, notifications and paperwork. @K@</li>
<li>Donors use the AEF DAF Platform and DonorCentral for granting. AEF moved onto Ren's technology platform in 2025–2026. @K@</li></ul></div>
</div>
<h3>Who uses Salesforce</h3>
''' + T(['User group', 'Role in Salesforce today', 'Role in the future state', 'Label'], [
 ['Sales representatives and relationship managers (RMs)', 'Primary users. They manage firms (Accounts), advisors (Contacts), opportunities and activity.', 'Work from the Advisor 360 page, the priority list and the assistant; get Slack alerts.', '@K@'],
 ['Sales leadership', 'Sales dashboards', 'Tableau Next manager dashboard; approves score weights.', '@K@'],
 ['Marketing', 'Pardot / Marketing Cloud for advisor engagement (product and edition not confirmed)', 'Builds Data 360 segments and Marketing Cloud Next journeys.', '@V@'],
 ['Service / operations', 'Service Cloud named as a data source. Its live use is not confirmed.', 'Handles advisor service cases and paperwork exceptions.', '@V@'],
 ['External advisors', 'Partner Gateway (platform not confirmed)', 'Same gateway. Application status stays the advisor\'s view.', '@V@'],
 ['Donors', 'Not Salesforce users. They use the AEF DAF Platform and DonorCentral.', 'Unchanged. Out of scope.', '@K@'],
]))

# ---------------- s4 ----------------
s4 = S('s4', '4', 'Current-state process',
 'The advisor lifecycle runs from prospecting to a funded, growing relationship. The hand-offs between systems are where visibility is lost.',
 '''<div class="life" aria-label="Advisor lifecycle">
<div class="st"><b>Prospect</b><small>P-01 firm and advisor prospecting</small></div>
<div class="st"><b>Engaged</b><small>P-02 education and engagement</small></div>
<div class="st"><b>Application</b><small>P-03 gateway application</small></div>
<div class="st"><b>Funded</b><small>P-04 fund and investment account</small></div>
<div class="st"><b>Growing</b><small>P-05 servicing · P-06 performance</small></div>
</div>
''' + T(['Process', 'What happens today', 'Systems', 'Unverified rules and gaps', 'Label'], [
 ['P-01 Prospecting and relationship development', 'Reps and RMs develop firm and advisor relationships. Opportunities track potential business. Prospecting and opportunity pipelines exist.', 'Sales Cloud', 'How opportunities are created, the stage definitions, and what "won" means for a DAF opportunity. @V@', '@K@'],
 ['P-02 Advisor engagement and education', 'Digital engagement is tracked. Segmentation and scoring exist. Marketing runs advisor communications.', 'Pardot / Marketing Cloud, Sales Cloud', 'Which marketing product and edition is used, and how scores are calculated today. @V@', '@K@'],
 ['P-03 Fund application', 'The advisor registers on Partner Gateway, completes the online fund application and exchanges documents. AEF reviews it, and status and notifications go back to the advisor.', 'Partner Gateway', 'Status values, review steps, service levels, and whether application data reaches Salesforce. @V@', '@K@'],
 ['P-04 Fund establishment', 'A won opportunity becomes a donor application fund, then a donor fund, then an investment account at the advisor\'s chosen custodian. Assets are then transferred.', 'Sales Cloud, DAF platform, custodians', 'Which steps are automated and where the investment account record of truth sits. @V@', '@K@'],
 ['P-05 Servicing', 'Contributions, grants and paperwork are handled. Advisor and donor service requests arise.', 'Service Cloud (named), AEF DAF Platform', 'Whether advisor service requests are logged as cases today. @V@', '@A@'],
 ['P-06 Performance monitoring', 'Sales dashboards track pipeline. Fund performance and contribution and grant data likely sit in the DAF platform and Snowflake.', 'Sales Cloud dashboards, Snowflake', 'Which Snowflake tables exist, their refresh, and their owner. @V@', '@A@'],
]))

# ---------------- s5 ----------------
CH = [
 ('CH-01', 'No single advisor view', 'Relationship, application, fund, performance and engagement data are spread across Sales Cloud, Partner Gateway, Pardot/Marketing Cloud, the DAF platform and Snowflake.', 'The client brief lists all these sources, and its objective is a 360 view.', 'A'),
 ('CH-02', 'Prioritisation uses CRM-only signals', 'Existing scoring and Next Best Action cannot see fund performance or gateway behaviour, so the busiest advisor is not always the most valuable one.', 'Scoring and NBA exist (brief), and the business data sits outside CRM.', 'A'),
 ('CH-03', 'Advisor identity is inconsistent', 'Advisors change firms, register on the gateway with a different email and appear separately in marketing lists. Counts and histories split.', 'Industry-typical. Needs data profiling.', 'V'),
 ('CH-04', 'Stalled applications surface too late', 'Incomplete applications and pending custodian paperwork are not raised to the RM while there is still time to help.', 'The gateway sends status and notifications to advisors (website). Nothing says RMs are alerted.', 'A'),
 ('CH-05', 'Marketing is not driven by behaviour', 'New registrants, dormant advisors and stalled applicants get the same communications as everyone else.', 'Segmentation exists (brief). Its inputs are unknown.', 'A'),
 ('CH-06', 'Business performance is invisible at the point of contact', 'Fund assets, contributions and grants per advisor and firm live in the DAF platform and Snowflake, not on the advisor page.', 'Snowflake is named as a source with availability to be validated (brief). AEF moved onto Ren\'s platform (news).', 'V'),
 ('CH-07', 'Service and relationship context are disconnected', 'An RM may call an advisor who has an open service issue the RM knows nothing about.', 'Service Cloud is named as a source (brief).', 'A'),
 ('CH-08', 'AI is not grounded or governed', 'Existing Agentforce prompts cannot draw on unified data, and they lack governed actions, testing and audit.', 'Agentforce and prompt templates exist (brief). Their configuration is unknown.', 'A'),
]
s5 = S('s5', '5', 'Current business challenges',
 'Eight hypotheses explain why advisor growth is harder than it should be. Each must be confirmed in discovery before targets are set.',
 '<div class="g2">' + ''.join(f'<div class="card"><h4>{i} · {t}</h4><p>{d} @{l}@</p><p class="meta"><b>Evidence:</b> {e}</p></div>' for i, t, d, e, l in CH) + '</div>')

# ---------------- s6 ----------------
s6 = S('s6', '6', 'Future-state vision',
 'RMs keep working in Salesforce and Slack. The difference is that every screen already knows the advisor\'s whole story and what to do next.',
 '''<div class="g2">
<div class="card"><h4>A morning for an RM (future state)</h4><ol>
<li>The RM opens Salesforce Home and sees a ranked list of advisors to contact, each with three plain-language reasons (UC-02). @P@</li>
<li>A Slack alert in the team channel flags an application stalled for 9 days at the custodian-paperwork step. One click opens the record (UC-03). @P@</li>
<li>Before the call, the RM asks the assistant for a meeting brief: funds, assets, recent engagement, open cases and the stalled application, with sources (UC-04). @P@</li>
<li>On the advisor page the RM checks the unified profile: three source records joined into one person, firm history and journey status (UC-01). @P@</li>
<li>After the call the assistant logs it and creates a follow-up task. The RM confirms both (UC-04). @P@</li>
<li>Overnight, the advisor joins the "stalled application assist" journey in Marketing Cloud Next. Engagement flows back to the profile (UC-05). @P@</li></ol></div>
<div class="card"><h4>Design principles</h4><ul>
<li>Inside existing tools: Lightning pages, Slack and the existing Partner Gateway. No new portal for RMs. @R@</li>
<li>Enhance before replacing: reuse existing scoring, NBA, dashboards and prompt templates where they work (section 11). @R@</li>
<li>Explainable: every score shows its reasons, and every number shows its source and as-of date (UC1-BR-04, UC2-BR-02). @P@</li>
<li>Human in control: the assistant drafts and proposes, and people confirm and send (UC4-BR-03). @P@</li>
<li>Reusable: the same Advisor 360 reference pattern can serve other financial-services clients, so AEF-specific settings are kept separate. @K@</li></ul></div>
</div>''')

SECTIONS_A = [s1, s2, s3, s4, s5, s6]
SECTIONS = SECTIONS_A + [UCS, MOCKS] + REST
from parts_rest import SUMMARY
