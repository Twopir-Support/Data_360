# -*- coding: utf-8 -*-
"""Overview tab: hero and sections 1-7. Labels: @K@ @A@ @P@ @V@ @R@."""
from common import S, T, ul, L, ART, DEMO, CLOUD

# ---------------- metro map ----------------
def metro():
    EXP, SAL, SER = 'var(--vio)', 'var(--ind)', 'var(--red)'
    EXT, SAT, SET = 'var(--vioT)', 'var(--ind)', 'var(--redT)'
    o = []
    o.append(f'<path d="M20,80 H130 C178,80 172,241 214,241 H950" stroke="{EXP}" stroke-width="8" fill="none" stroke-linecap="round"/>')
    o.append(f'<path d="M20,250 H960" stroke="{SAL}" stroke-width="8" fill="none" stroke-linecap="round"/>')
    o.append(f'<path d="M20,420 H130 C178,420 172,259 214,259 H950" stroke="{SER}" stroke-width="8" fill="none" stroke-linecap="round"/>')
    o.append(f'<path d="M130,80 H880" stroke="{EXP}" stroke-width="6" stroke-dasharray="1 0" fill="none" stroke-linecap="round" opacity=".55"/>')
    o.append(f'<path d="M130,420 H880" stroke="{SER}" stroke-width="6" fill="none" stroke-linecap="round" opacity=".55"/>')
    o.append(f'<text x="20" y="64" font-size="13.5" font-weight="800" fill="{EXT}">Partner Gateway line · Experience Cloud</text>')
    o.append(f'<text x="20" y="236" font-size="13.5" font-weight="800" fill="{SAT}">Sales line · Sales Cloud</text>')
    o.append(f'<text x="20" y="448" font-size="13.5" font-weight="800" fill="{SET}">Service line · Service Cloud</text>')
    o.append('<text x="585" y="150" text-anchor="middle" font-size="14.5" font-weight="800" fill="var(--ink)">Shared line: one advisor, one application (DAP-2026-04471), one set of records</text>')
    st = [(285, 'up', EXT, '1 · UC-X1', 'Sarah starts DAP-2026-04471', 'and stops at the IPS step'),
          (375, 'dn', SAT, '2 · UC-S2, UC-S1', 'Daily check flags it;', 'Tom sees it next to $1.2M'),
          (465, 'up', EXT, '3 · UC-X2', 'Sarah searches help and', 'opens Case 00031207'),
          (555, 'dn', SET, '4 · UC-V1', 'Omni-Channel routes it', 'to Lena, with entitlement'),
          (645, 'up', SET, '5 · UC-V3', 'Lena resolves it with', 'KA-01 and a guided flow'),
          (735, 'dn', EXT, '6 · UC-X1', 'Sarah uploads the IPS', 'on Partner Gateway'),
          (825, 'up', SAT, '7 · UC-S2', 'Application advances;', 'the opportunity moves'),
          (905, 'dn', SAT, '8 · UC-S3', 'Ravi sees it in Pipeline', 'Inspection and forecast')]
    for x, pos, col, a, b, c in st:
        o.append(f'<rect x="{x-10}" y="230" width="20" height="40" rx="10" fill="var(--bg)" stroke="var(--blk)" stroke-width="3.5"/>')
        ys = (186, 202, 218) if pos == 'up' else (292, 308, 324)
        o.append(f'<text x="{x}" y="{ys[0]}" text-anchor="middle" font-size="12.5" font-weight="800" fill="{col}">{a}</text>')
        o.append(f'<text x="{x}" y="{ys[1]}" text-anchor="middle" font-size="12" fill="var(--ink)">{b}</text>')
        o.append(f'<text x="{x}" y="{ys[2]}" text-anchor="middle" font-size="12" fill="var(--ink)">{c}</text>')
    o.append('<circle cx="960" cy="250" r="13" fill="var(--blk)"/><circle cx="960" cy="250" r="5" fill="var(--bg)"/>')
    br = [(560, 80, 'up', EXT, 'UC-X3 · Mark Hollis opens', 'the Lakeside firm workspace'),
          (780, 80, 'up', EXT, 'approves Aisha Khan\'s', 'Partner Gateway access'),
          (330, 420, 'dn', SET, 'UC-V2 · 23 stuck,', '9 at Harbor Trust'),
          (530, 420, 'dn', SET, 'Parent case 00031215,', 'milestone warning'),
          (730, 420, 'dn', SET, 'Swarm in #aef-app-ops;', 'Ana calls the trust desk')]
    for x, y, pos, col, a, b in br:
        o.append(f'<circle cx="{x}" cy="{y}" r="9" fill="var(--bg)" stroke="var(--blk)" stroke-width="3.5"/>')
        ys = (y - 34, y - 18) if pos == 'up' else (y + 30, y + 46)
        o.append(f'<text x="{x}" y="{ys[0]}" text-anchor="middle" font-size="12" font-weight="800" fill="{col}">{a}</text>')
        o.append(f'<text x="{x}" y="{ys[1]}" text-anchor="middle" font-size="12" fill="var(--ink)">{b}</text>')
    o.append('<circle cx="880" cy="80" r="11" fill="var(--blk)"/><circle cx="880" cy="420" r="11" fill="var(--blk)"/>')
    o.append('<text x="880" y="112" text-anchor="middle" font-size="12" fill="var(--mut)">firms run their own access</text>')
    o.append('<text x="880" y="452" text-anchor="middle" font-size="12" fill="var(--mut)">firm blocker fixed once</text>')
    return ('<div class="mapw metro"><svg viewBox="0 0 1000 480" role="img" aria-labelledby="mt md">'
            '<title id="mt">The AEF Core CRM transit map</title><desc id="md">Three lines, Partner Gateway (Experience Cloud), Sales and Service, converge on one shared line that carries Sarah Chen\'s application DAP-2026-04471 through eight stations: she stops at the IPS step, Tom sees it, she opens a case, Omni-Channel routes it to Lena, Lena resolves it, Sarah uploads the IPS, the application and opportunity advance, and Ravi sees it in the forecast. A Service branch carries the 23 stuck applications and the Harbor Trust parent case; an Experience branch carries Mark Hollis managing Lakeside\'s advisors.</desc>'
            + ''.join(o) + '</svg></div>')

HERO = f'''<header class="hero">
<p class="kick">American Endowment Foundation (AEF) · Core CRM requirements · Sales, Service and Experience Cloud · builds on the Data 360 and Agentforce sets</p>
<h1>One advisor, one application, three clouds</h1>
<p class="lede">AEF grows through financial advisors, and every advisor touches AEF in three ways: the RM relationship, the service desk and Partner Gateway. We recommend AEF run all three on one set of Salesforce records, so that a stuck application, a service question and a document upload are the same story to everyone who handles them. Start with stuck applications and document upload (Slice C1). @R@</p>
<div class="ask">
<div><b>Decision needed</b>Approve the nine use cases (UC-S1 to UC-X3), their business rules and Slice C1 (UC-S2 + UC-X1) as the first build.</div>
<div><b>Before build</b>Confirm where Partner Gateway runs (AD-21), the external licence (AD-22), Service Cloud licences and AEF business hours.</div>
<div><b>Readiness</b>Ready for discovery validation, not yet for build. See the Summary for review at the end of this tab.</div>
</div>
</header>'''

RELATED = ('<p><b>AEF Core CRM set</b> · '
  f'<a href="{ART["brd"]}">A. Business Requirements Document</a> · '
  f'<a href="{ART["arch"]}">B. Solution Architecture</a> · '
  f'<a href="{ART["demo"]}">C. Salesforce Demo</a> · '
  f'<a href="{ART["guide"]}">C. Demo learning and presentation guide</a> · '
  f'<a href="{ART["issues"]}">D. Potential Implementation Issues & Challenges</a> · '
  f'<a href="{ART["devops"]}">E. DevOps & Copado Implementation</a></p>'
  '<p><b>Foundation: Data 360 Advisor 360 set</b> · '
  f'<a href="{ART["d_brd"]}">Requirements</a> · <a href="{ART["d_arch"]}">Architecture</a> · <a href="{ART["d_demo"]}">Demo</a></p>'
  '<p><b>Foundation: Agentforce set</b> · '
  f'<a href="{ART["a_brd"]}">Requirements</a> · <a href="{ART["a_arch"]}">Architecture</a> · <a href="{ART["a_demo"]}">Demo</a> · '
  f'<a href="{ART["a_issues"]}">Potential issues</a> · <a href="{ART["a_devops"]}">DevOps</a></p>')

# ---------------- s1 ----------------
s1 = S('s1', '1', 'Document information',
 'Version 1.0 of the core CRM requirements for AEF: nine use cases across Sales, Service and Experience Cloud, written for AEF business leaders and the delivery team. Reference design, not a production implementation.',
 f'''<div class="refbox"><b>Reference design, not a production implementation.</b> This document describes what AEF should require. Names, thresholds and screens are proposals to validate, not a description of AEF's live Salesforce.</div>
<dl class="kv">
<dt>Purpose</dt><dd>Define what AEF needs from Sales Cloud, Service Cloud and Experience Cloud for its advisor relationships, advisor service and Partner Gateway: which use cases, for whom, under which business rules, measured how. This document says <i>what</i>; the <a href="{ART['arch']}">Core CRM Solution Architecture</a> says <i>how</i>.</dd>
<dt>Relationship to earlier sets</dt><dd>This set extends the <a href="{ART['d_brd']}">Data 360 Advisor 360 requirements</a> and the <a href="{ART['a_brd']}">Agentforce requirements</a>. Those documents are not changed and their IDs keep their meaning (CH-01 to CH-08, P-01 to P-06, UC-01 to UC-05, UC-A1 to UC-A5, AD-01 to AD-20, SEC-01 to SEC-13, R-01 to R-18). This document adds new IDs only. Data 360, Agentforce and Slack appear only where they support a core CRM use case, and every use case works without them. @K@</dd>
<dt>Client</dt><dd>American Endowment Foundation (AEF), <a href="https://www.aefonline.org/">aefonline.org</a>. A donor-advised fund sponsor that works through financial advisors. In Salesforce today, Accounts are advisor firms and Contacts are advisors, who open and manage donor-advised fund applications for their clients (Client brief, 18 Dec 2026). @K@</dd>
<dt>Audience</dt><dd>Mixed: AEF Head of Sales, RM lead, Advisor Service lead, Salesforce admin and IT, Compliance, and the Twopir delivery team. Each section opens with a one-line conclusion; detail follows for implementers.</dd>
<dt>Structure</dt><dd>Four tabs. <b>Overview</b> tells the end-to-end story and holds the cross-cutting sections 1–6 and 8–19. <b>Sales</b>, <b>Service</b> and <b>Experience</b> each hold section 7 (three detailed use cases) and 7A (clickable illustrative screens).</dd>
<dt>Version</dt><dd>1.0 · 18 Dec 2026 · Twopir Consulting · Draft for client review.</dd>
<dt>Reviewers</dt><dd>By role (no names supplied): AEF Head of Sales (business owner, approver) · AEF RM lead · AEF Advisor Service lead · AEF Salesforce admin / IT · AEF Compliance · Twopir solution architect. @V@</dd>
<dt>Modes</dt><dd><b>Client-specific</b> (client briefs of 16 and 18 Dec 2026, aefonline.org) + <b>Feature-specific</b> (Sales Cloud, Service Cloud, Experience Cloud) + <b>Industry playbook (Financial Services)</b> for gaps, labelled Assumption. Builds on the Data 360 and Agentforce foundations.</dd>
<dt>Demo cast</dt><dd>All people and records are fictional and match the demo: Tom Reyes and Ana Patel (Relationship Managers), Ravi Menon (Head of Sales), Lena Park (Advisor Service), Sarah Chen (advisor at Lakeside Wealth Partners, Partner Gateway user), Mark Hollis (Lakeside firm admin), Aisha Khan (Lakeside advisor). The intake lists Ana Patel as an advisor; the existing demo canon has her as the RM who owns Harbor Trust, and this set keeps that. @V@</dd>
<dt>Feature verification</dt><dd>Every Salesforce feature named here was checked on 18 Dec 2026 against official Salesforce, Slack or Copado pages and is linked where it is used. Anything we could not verify is labelled To Be Validated. Release-specific dates should be rechecked against the current release notes before go-live.</dd>
<dt>Sources</dt><dd><ul>
<li>Client brief supplied to Twopir, 16 Dec 2026 (Data 360 set) and 18 Dec 2026 (this set)</li>
<li><a href="https://www.aefonline.org/about-aef/">About AEF</a>, <a href="https://www.aefonline.org/advisors/">Advisors</a>, <a href="https://www.aefonline.org/donors/">Donors</a>, <a href="https://www.aefonline.org/partner-gateway-welcome/">Partner Gateway</a>, <a href="https://www.aefonline.org/granting-guidelines/">Granting guidelines</a> (read 16 Dec 2026)</li>
<li>Salesforce Help and developer documentation (linked in section 10 and throughout)</li>
<li>The Data 360 and Agentforce sets (linked in the footer)</li></ul></dd>
</dl>
<h3>Evidence labels</h3>
<p>Every substantive statement carries exactly one label.</p>
<div class="legend">
<span><span class="lb k">Known Context</span> Stated by AEF, aefonline.org or official Salesforce pages</span>
<span><span class="lb a">Assumption</span> Unconfirmed, including industry-typical patterns</span>
<span><span class="lb p">Proposed Requirement</span> What Twopir recommends AEF require</span>
<span><span class="lb v">To Be Validated</span> Must be confirmed before it is relied on</span>
<span><span class="lb r">Recommendation</span> Twopir's professional judgement</span>
</div>
<p class="small">Label counts in this document: {{{{COUNTS}}}}.</p>''')

# ---------------- s2 ----------------
s2 = S('s2', '2', 'Executive summary',
 'AEF should run the advisor relationship, advisor service and Partner Gateway on one set of Salesforce records, so stuck applications, service questions and uploads reach the right person the same day.',
 '''<div class="g2">
<div class="card line" style="--c:var(--ind)"><h4>Business model</h4><p>AEF is an independent donor-advised fund sponsor, founded in 1993 in Hudson, Ohio. It grows through financial firms and their advisors: advisors register in Partner Gateway, submit the fund application and transfer assets, and AEF hires the advisor to manage the fund's investment account. @K@</p></div>
<div class="card line" style="--c:var(--red)"><h4>Problem</h4><p>Advisor relationships, applications and service requests are handled in separate places. RMs do not see which deals are blocked by an incomplete application, service requests arrive without routing or SLA, repeat answers live in people's heads and advisors phone AEF for status they could see themselves. @A@</p></div>
<div class="card line" style="--c:var(--vio)"><h4>Proposed direction</h4><p>Nine use cases on three clouds: Sales Cloud for relationships, the application pipeline and forecasting; Service Cloud for routed, SLA-tracked cases, application exceptions and knowledge; Experience Cloud for Partner Gateway application tracking, help and firm self-administration. Mostly configuration; one custom component and three custom classes. @R@</p></div>
<div class="card line" style="--c:var(--blk)"><h4>Decisions needed</h4><p>(1) Approve UC-S1 to UC-X3 and their rules. (2) Approve Slice C1 (UC-S2 + UC-X1) as the first build. (3) Decide where Partner Gateway runs (AD-21) and the external licence (AD-22). (4) Confirm Service Cloud licences, business hours and SLA targets. @P@</p></div>
</div>
<h3>The nine use cases</h3>
''' + T(['Cloud', 'Use case', 'Primary users', 'Business outcome sought'], [
 ['Sales', 'UC-S1 Advisor & firm relationship management', 'RMs', 'The whole advisor relationship on one page; history survives firm moves. @P@'],
 ['Sales', 'UC-S2 Opportunity-to-application pipeline and stuck-application recovery', 'RMs', 'Stuck applications seen next to the deal they block, within one business day. @P@'],
 ['Sales', 'UC-S3 Pipeline inspection, forecasting and sales leadership', 'Head of Sales', 'A weekly governed pipeline review and one trusted forecast. @P@'],
 ['Service', 'UC-V1 Advisor service request intake and Omni-Channel routing', 'Advisor Service', 'Every request owned and on an SLA within 30 minutes. @P@'],
 ['Service', 'UC-V2 Application exception management with entitlements and milestones', 'Advisor Service, RMs', 'Stalled applications owned with deadlines; firm-wide blockers fixed once. @P@'],
 ['Service', 'UC-V3 Knowledge-guided resolution and service insights', 'Advisor Service, knowledge authors', 'Consistent, approved answers shared with the gateway; measured service. @P@'],
 ['Experience', 'UC-X1 Advisor application tracking and document upload on Partner Gateway', 'Advisors', 'Advisors see status and upload documents themselves. @P@'],
 ['Experience', 'UC-X2 Advisor help center and case self-service', 'Advisors', 'Answers without a case; complete cases when needed. @P@'],
 ['Experience', 'UC-X3 Firm workspace and delegated advisor administration', 'Advisor-firm admins', 'Firms manage their own advisors\' access. @P@'],
], 'stack'))

# ---------------- s3 ----------------
s3 = S('s3', '3', 'Business background',
 'AEF\'s growth depends on advisors finding AEF fast and easy to work with: response time, application follow-through and self-service are the levers core CRM can move.',
 '''<div class="g3">
<div class="card"><h4>Who AEF is</h4><ul>
<li>Independent DAF sponsor founded in 1993 in Hudson, Ohio; focused only on DAF administration; cause-neutral (<a href="https://www.aefonline.org/about-aef/">About AEF</a>). @K@</li>
<li>Independent of brokerage benefits, commissions, proprietary products and financial, tax or legal advice. Articles and replies must keep that stance. @K@</li>
<li>$1.79 billion granted in 2025, $7+ million each business day, to 47,000+ charities. @K@</li></ul></div>
<div class="card"><h4>How advisors work with AEF</h4><ul>
<li>AEF hires the advisor, at the donor's recommendation, to manage the fund's investment account on the advisor's custodial platform (open architecture). @K@</li>
<li>Fund opening: register in Partner Gateway, submit the online fund application, transfer the assets. Partner Gateway gives application status, notifications and paperwork upload and download. @K@</li>
<li>Program rules advisors ask about: $25,000 to open, $1,000 later contributions, $10,000 maintenance balance, $250 minimum grant; grants typically take 5–10 business days. @K@</li></ul></div>
<div class="card"><h4>Salesforce today</h4><ul>
<li>Account = advisor firm; Contact = advisor; Opportunity = potential business; Won Opportunity → Donor Application → Donor Fund → Investment Account. @K@</li>
<li>Existing Prospecting and Opportunity pipelines, sales dashboards, advisor segmentation and scoring, Next Best Action, Flow and Apex automation, Agentforce and prompt templates. @K@</li>
<li>Object API names were not supplied; this document uses descriptive names. @V@</li>
<li>Whether Service Cloud is licensed and live, and what platform Partner Gateway runs on, are not known (AD-04, AD-11, R-03). @V@</li></ul></div>
</div>
<h3>Who uses which cloud</h3>
''' + T(['User group', 'Today', 'Core CRM use cases', 'Where they work', 'Label'], [
 ['Relationship managers', 'Primary Salesforce users managing firms, advisors and opportunities.', 'UC-S1, UC-S2; receive tasks from UC-V2', 'AEF Sales app, Slack, mobile', '@K@'],
 ['Head of Sales', 'Sales dashboards.', 'UC-S3', 'AEF Sales app (Pipeline Inspection, Forecasts), Slack', '@K@'],
 ['Advisor Service and operations', 'Service Cloud named as a data source; live use not confirmed.', 'UC-V1, UC-V2, UC-V3', 'AEF Service Console', '@V@'],
 ['Knowledge authors and Compliance', 'Policies published as PDFs on aefimpact.org.', 'UC-V3', 'Lightning Knowledge', '@A@'],
 ['Financial advisors', 'Use Partner Gateway (platform not confirmed).', 'UC-X1, UC-X2', 'Partner Gateway site', '@V@'],
 ['Advisor-firm administrators', 'Not described; AEF handles access changes.', 'UC-X3', 'Partner Gateway firm workspace', '@A@'],
 ['Donors', 'Use the AEF DAF Platform and DonorCentral, not Salesforce.', 'None', 'Out of scope', '@K@'],
]))

# ---------------- s4 ----------------
P = [('P-01', 'Relationship development', 'RMs research and work firms and advisors; advisor–firm history is one-to-one; activity logging is uneven.', 'RM', 'UC-S1, UC-S3', '@A@'),
     ('P-02', 'Advisor engagement and education', 'Pardot / Marketing Cloud campaigns, events and gateway activity; unchanged by this set (see the Data 360 set).', 'Marketing', '—', '@K@'),
     ('P-03', 'Fund application', 'Advisor registers on Partner Gateway, completes a 4-step application and uploads paperwork; AEF reviews; status flows back to the advisor. RMs see incomplete applications late.', 'Advisor, operations, RM', 'UC-S2, UC-V2, UC-X1', '@A@'),
     ('P-04', 'Fund establishment', 'Won opportunity → donor application → donor fund → investment account at the advisor\'s custodian; asset transfer.', 'Operations, RM', 'UC-S2', '@K@'),
     ('P-05', 'Ongoing servicing', 'Advisor requests about policy, paperwork, funds and grants arrive by email, phone and the gateway; answers come from people and PDFs.', 'Advisor Service', 'UC-V1, UC-V3, UC-X2', '@A@'),
     ('P-06', 'Performance monitoring', 'Pipeline and forecast prepared in spreadsheets and dashboards; fund performance lives outside Salesforce.', 'Head of Sales', 'UC-S3', '@A@'),
     ('P-07', 'Partner Gateway access and firm administration (new)', 'Advisors register; AEF staff approve and change every user\'s access; firms cannot manage their own people.', 'AEF staff, firm admins', 'UC-X3', '@A@')]
s4 = S('s4', '4', 'Current-state process',
 'Seven processes touch the advisor; in each there is a manual hand-over where someone looks something up, chases someone or re-keys something, and that is where core CRM helps.',
 '''<div class="life" aria-label="Advisor lifecycle">
<div class="st"><b>Relationship</b><small>P-01 · UC-S1</small></div>
<div class="st"><b>Application</b><small>P-03 · UC-S2, UC-X1, UC-V2</small></div>
<div class="st"><b>Fund created</b><small>P-04 · UC-S2</small></div>
<div class="st"><b>Servicing</b><small>P-05 · UC-V1, UC-V3, UC-X2</small></div>
<div class="st"><b>Performance</b><small>P-06 · UC-S3</small></div>
<div class="st"><b>Firm access</b><small>P-07 · UC-X3</small></div>
</div>''' + T(['Process', 'Name', 'How it works today', 'Who', 'Use cases', 'Label'], [list(p) for p in P])
 + '<p class="small">P-01 to P-06 are reused from the Data 360 set; P-07 is new. Volumes behind each manual step (requests per week, applications per month, hours spent) are not known and must be measured before targets are set. @V@</p>')

# ---------------- s5 ----------------
CH = [('CH-09', 'Advisor–firm relationships are one-to-one', 'Each advisor belongs to one firm in CRM today, so firm moves, multi-branch firms and advisors at more than one firm lose history.', 'Common with Account = firm, Contact = advisor (client brief).', 'A', 'UC-S1'),
      ('CH-10', 'Deals and applications are tracked separately', 'RMs cannot see in one list which deals are blocked by an incomplete application.', 'Won Opportunity → Donor Application progression (client brief).', 'A', 'UC-S2'),
      ('CH-11', 'Pipeline reviews are spreadsheet-driven', 'Leaders lack a weekly view of what changed in the pipeline and forecast.', 'Sales dashboards exist (client brief); review practice not described.', 'V', 'UC-S3'),
      ('CH-12', 'Service requests have no consistent routing or SLA', 'Requests arrive by email, phone and the gateway without consistent routing, ownership or service level.', 'Service Cloud named as a source; live use not confirmed.', 'A', 'UC-V1, UC-X2'),
      ('CH-13', 'Stuck applications are handled one by one', 'Patterns at one firm, such as a trust-officer signature step, are spotted late.', 'Illustrated by the demo canon: 9 of 23 stuck applications at Harbor Trust.', 'A', 'UC-V2'),
      ('CH-14', 'Repeat answers live in people\'s heads', 'Answers about the IPS, successors and securities transfers live in people and PDFs, not a governed knowledge base shared with the gateway.', 'AEF policies are published as documents (aefonline.org/advisors).', 'A', 'UC-V3, UC-X2'),
      ('CH-15', 'Advisors cannot see everything in one place', 'Advisors phone or email AEF for status on applications and requests.', 'Partner Gateway shows application status (aefonline.org); request status online not described.', 'A', 'UC-X1, UC-X2, UC-X3'),
      ('CH-16', 'Firms cannot manage their own advisors\' access', 'AEF staff handle every gateway access change.', 'Not described in the brief.', 'A', 'UC-X3')]
s5 = S('s5', '5', 'Current business challenges',
 'Eight new hypotheses (CH-09 to CH-16) explain where core CRM would save time or improve the advisor experience; each must be confirmed with volumes before targets are set.',
 '<div class="g2">' + ''.join(f'<div class="card"><h4>{i} · {t}</h4><p>{d} @{l}@</p><p class="meta"><b>Evidence:</b> {e}<br><b>Addressed by:</b> {u}</p></div>' for i, t, d, e, l, u in CH) + '</div>'
 + '<h3>Challenges carried over from the Data 360 set</h3>' + T(['ID', 'Challenge (unchanged)', 'Core CRM contribution'], [
  ['CH-01', 'No single advisor view across systems.', 'UC-S1 brings relationship, application, fund and case data onto the advisor page.'],
  ['CH-02', 'Prioritisation relies on CRM-only signals.', 'Not addressed here; the Data 360 priority score shows on the advisor page when live (UCS1-BR-04).'],
  ['CH-03', 'Advisor identity inconsistent across systems.', 'CRD number and Partner Gateway ID on the advisor support matching (UC-X3).'],
  ['CH-04', 'Application friction visible too late.', 'UC-S2 (stuck at 2 days), UC-V2 (stalled at 7 days), UC-X1 (self-service upload).'],
  ['CH-05', 'Marketing not driven by behaviour.', 'Not addressed here (Data 360 set, UC-05).'],
  ['CH-06', 'Business performance lives outside Salesforce.', 'Advisor-level fund totals on the advisor page (UC-S1); source To Be Validated.'],
  ['CH-07', 'Service context disconnected from relationship context.', 'Open cases on the advisor page (UC-S1); every case linked to advisor and firm (UC-V1).'],
  ['CH-08', 'Existing AI is not grounded or governed.', 'Not addressed here (Agentforce set).']], 'stack'))

# ---------------- s6 ----------------
s6 = S('s6', '6', 'Future-state vision',
 'Three lines, one shared track: Partner Gateway, Sales and Service all carry the same advisor and the same application, so nobody re-keys, chases or guesses.',
 metro() + '<p class="mapcap">The transit map. Each line is a cloud; the shared line is the single set of records (advisor, firm, application, case). Stations follow the Overview story. Illustrative; people and records are fictional and match the demo.</p>'
 + '''<div class="g2" style="margin-top:18px">
<div class="card"><h4>The Overview story, station by station</h4><ol>
<li><a href="#uc-x1">UC-X1</a> Sarah Chen starts DAP-2026-04471 for the Chen Family Foundation on Partner Gateway and stops at step 2, the Investment Policy Statement. @P@</li>
<li><a href="#uc-s2">UC-S2</a> and <a href="#uc-s1">UC-S1</a> Three days later the 06:00 daily check marks it Stuck; Tom Reyes sees it on his Home next to the $1.2M opportunity "Year-end DAF · new client" and on Sarah's advisor page. @P@</li>
<li><a href="#uc-x2">UC-X2</a> Sarah searches the help center for "investment policy", reads KA-01, still wants help and submits Contact AEF: Case 00031207. @P@</li>
<li><a href="#uc-v1">UC-V1</a> Omni-Channel routes the case by skill to Lena Park, with the "Advisor Service – Standard" entitlement; first response is met in 1 h 12 m. @P@</li>
<li><a href="#uc-v3">UC-V3</a> Lena attaches KA-01 and runs the "Resolve Document Issue" guided flow. @P@</li>
<li><a href="#uc-x1">UC-X1</a> Sarah uploads the signed IPS on Partner Gateway; Tom is notified. @P@</li>
<li><a href="#uc-s2">UC-S2</a> The application advances to step 3 and on to submission; the opportunity can now move toward Closed Won. @P@</li>
<li><a href="#uc-s3">UC-S3</a> Ravi Menon sees the deal in Pipeline Inspection and the Q4 forecast (Best Case). @P@</li></ol>
<p><b>In parallel:</b> 23 applications are stuck, 9 at Harbor Trust; they become exception cases under parent case 00031215 with milestones and a Slack swarm, and Ana Patel calls the Harbor trust desk (<a href="#uc-v2">UC-V2</a>). Mark Hollis manages Lakeside's own advisors in the firm workspace and approves Aisha Khan (<a href="#uc-x3">UC-X3</a>). @P@</p></div>
<div class="card"><h4>Design principles</h4><ul>
<li>One set of records: advisor, firm, application and case are the same records in the Sales app, the Service Console and Partner Gateway (AD-21). @R@</li>
<li>Configuration first: standard Salesforce features for everything except one gateway component and three small pieces of custom logic (AD-31). @R@</li>
<li>Same definitions everywhere: "stuck" and "stalled" mean the same thing on RM Home, in the Service Console and in Data 360 (AD-24). @P@</li>
<li>Advisors see only their own records; firms see only their own firm; internal notes never leave AEF (SEC-14 to SEC-21). @P@</li>
<li>Every promise has a clock: cases carry entitlements and milestones in AEF business hours (AD-27). @P@</li>
<li>One answer: the knowledge base AEF staff use is the one advisors read on the gateway (AD-29). @P@</li>
<li>Data 360, Agentforce and Slack add to use cases when live but are never required for them. @P@</li>
<li>Extend, never change: the Data 360 and Agentforce designs keep their IDs and behaviour. @K@</li></ul></div>
</div>''')

# ---------------- s7 glance ----------------
GL = [('Sales', 'sales', [('UC-S1', 'Advisor & firm relationship management', 'contact_sarah'), ('UC-S2', 'Opportunity-to-application pipeline and stuck-application recovery', 'home'), ('UC-S3', 'Pipeline inspection, forecasting and sales leadership', 'pipeline')]),
      ('Service', 'service', [('UC-V1', 'Advisor service request intake and Omni-Channel routing', 'console'), ('UC-V2', 'Application exception management with entitlements and milestones', 'case_c2'), ('UC-V3', 'Knowledge-guided resolution and service insights', 'article_k1')]),
      ('Experience', 'experience', [('UC-X1', 'Advisor application tracking and document upload on Partner Gateway', 'gw-app_a1'), ('UC-X2', 'Advisor help center and case self-service', 'gw-help'), ('UC-X3', 'Firm workspace and delegated advisor administration', 'gw-users')])]
gl = ''.join(f'<div class="card line" style="--c:{CLOUD[c]}"><h4><a href="#{h}">{c} Cloud tab</a></h4><ul>' + ''.join(f'<li><a href="#{i.lower()}"><b>{i}</b> {n}</a> · {DEMO(r, "demo")}</li>' for i, n, r in u) + '</ul></div>' for c, h, u in GL)
s7 = S('s7', '7', 'Use cases at a glance',
 'Section 7 sits in the cloud tabs: each holds three use cases in the full template and the clickable screens for that cloud.',
 f'<div class="g3">{gl}</div><p class="small">Links open the matching cloud tab or the matching screen in the <a href="{ART["demo"]}">Core CRM demo</a>.</p>')

OVERVIEW_A = [s1, s2, s3, s4, s5, s6, s7]
