# -*- coding: utf-8 -*-
"""Agentforce BRD content. Labels: @K@ Known Context, @A@ Assumption, @P@ Proposed Requirement, @V@ To Be Validated, @R@ Recommendation."""
from parts_uc import UCS
from parts_mock import MOCKS
from parts_rest import REST, SUMMARY

URL = {
 'brd': 'https://claude.ai/artifact/3Jww41CEBuN5SNf4DgnAFk',
 'arch': 'https://claude.ai/artifact/Xfcj1uWhwbFTfXPV2Ab25B',
 'demo': 'https://claude.ai/artifact/9iL2UYPFcJH4tJLbaRVDnn',
 'guide': 'https://claude.ai/artifact/S6eZ5zdr52M71nZNq7mcDr',
 'issues': 'https://claude.ai/artifact/Wh3vrraChTc9tQsxWoBLvV',
 'devops': 'https://claude.ai/artifact/XCN94vqpweyvw96s1a7hvW',
 'd_brd': 'https://claude.ai/artifact/GLAafQE5jh4kQxWJ3uQXGi',
 'd_arch': 'https://claude.ai/artifact/9eC81v6fAGgyxw1yJCMjdk',
 'd_demo': 'https://claude.ai/artifact/YMqQ7HoFNbgNxmhVhh5rKs',
 'd_guide': 'https://claude.ai/artifact/FP6DrWPrsYBpSThEu3wEkF',
 'd_issues': 'https://claude.ai/artifact/Pkk65Q8zUCE1doC9QUSnSV',
 'd_devops': 'https://claude.ai/artifact/PGYaTzisXyGaXKQjp9A2jL',
}

def S(sid, n, title, concl, inner):
    return (f'<section class="s" id="{sid}" data-n="{n}" data-t="{title}">'
            f'<h2><span class="n">{n}</span>{title}</h2><p class="concl">{concl}</p>{inner}</section>')

def T(head, rows, cls='stack'):
    h = ''.join(f'<th>{x}</th>' for x in head)
    b = ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in rows)
    return f'<div class="tbl {cls}"><table><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table></div>'

# ---------------- hero picture: the agent team org chart on the Advisor 360 platform ----------------
def org():
    people = [('AEF RMs and sales reps', 'Lightning · Slack · mobile'),
              ('Financial advisors', 'Partner Gateway web chat'),
              ('Operations team', 'Service Console · Slack'),
              ('Marketing and RMs', 'Approval queue · email'),
              ('Sales managers', 'Lightning · Slack · Tableau Next')]
    agents = [('AG-01', 'Advisor Relationship', 'Assistant', 'Employee agent'),
              ('AG-02', 'Partner Gateway', 'Advisor Service Agent', 'Service agent'),
              ('AG-03', 'Application', 'Operations Agent', 'Employee agent'),
              ('AG-04', 'Advisor Engagement', 'Agent (SDR-style)', 'Sales Development'),
              ('AG-05', 'Sales Manager', 'Coach', 'Sales Coach')]
    xs = [100, 300, 500, 700, 900]
    o = []
    # lead node
    o.append('<rect x="370" y="14" width="260" height="50" rx="12" fill="var(--indF)"/>')
    o.append('<text x="500" y="36" text-anchor="middle" font-size="15" font-weight="800" fill="#fff">AEF people stay in charge</text>')
    o.append('<text x="500" y="54" text-anchor="middle" font-size="12.5" fill="#dcdcff">approve · confirm · take over</text>')
    o.append('<path d="M500,64 V84 M100,84 H900" stroke="var(--blk)" stroke-width="3" fill="none"/>')
    for x, (p, ch) in zip(xs, people):
        o.append(f'<path d="M{x},84 V100" stroke="var(--blk)" stroke-width="3"/>')
        o.append(f'<rect x="{x-92}" y="100" width="184" height="54" rx="10" fill="var(--bg)" stroke="var(--blk)" stroke-width="2"/>')
        o.append(f'<text x="{x}" y="123" text-anchor="middle" font-size="14" font-weight="800" fill="var(--ink)">{p}</text>')
        o.append(f'<text x="{x}" y="142" text-anchor="middle" font-size="12" fill="var(--mut)">{ch}</text>')
    for i, (x, (aid, n1, n2, t)) in enumerate(zip(xs, agents)):
        o.append(f'<path d="M{x},154 V190" stroke="var(--vio)" stroke-width="4" stroke-dasharray="2 6" stroke-linecap="round"/>')
        o.append(f'<rect x="{x-8}" y="164" width="16" height="16" transform="rotate(45 {x} 172)" fill="var(--red)"/>')
        o.append(f'<rect x="{x-92}" y="190" width="184" height="104" rx="16" fill="var(--vio)"/>')
        o.append(f'<rect x="{x-30}" y="200" width="60" height="22" rx="11" fill="#fff"/>')
        o.append(f'<text x="{x}" y="216" text-anchor="middle" font-size="12.5" font-weight="800" fill="#4b2aa8">{aid}</text>')
        o.append(f'<text x="{x}" y="244" text-anchor="middle" font-size="15" font-weight="800" fill="#fff">{n1}</text>')
        o.append(f'<text x="{x}" y="263" text-anchor="middle" font-size="15" font-weight="800" fill="#fff">{n2}</text>')
        o.append(f'<text x="{x}" y="283" text-anchor="middle" font-size="12" fill="#ece4ff">{t} template</text>')
        o.append(f'<path d="M{x},294 V330" stroke="var(--indF)" stroke-width="7"/>')
    o.append('<rect x="8" y="330" width="984" height="118" rx="16" fill="var(--indF)"/>')
    o.append('<text x="30" y="358" font-size="17" font-weight="800" fill="#fff">Advisor 360 platform (Data 360 foundation, already designed)</text>')
    mods = ['Unified advisor and firm profiles', 'Scores and reasons CI-01 to CI-05', 'Segments SEG-01 to SEG-04', 'Stalled-application signal DA-01', 'AEF program knowledge KN-01 to KN-05']
    mx = [30, 222, 414, 606, 798]
    for x, m in zip(mx, mods):
        o.append(f'<rect x="{x}" y="374" width="178" height="56" rx="10" fill="#3f42b0"/>')
        words = m.split(' ')
        half = (len(words) + 1) // 2
        o.append(f'<text x="{x+89}" y="398" text-anchor="middle" font-size="12.5" font-weight="700" fill="#fff">{" ".join(words[:half])}</text>')
        o.append(f'<text x="{x+89}" y="416" text-anchor="middle" font-size="12.5" font-weight="700" fill="#fff">{" ".join(words[half:])}</text>')
    o.append('<text x="980" y="358" text-anchor="end" font-size="12.5" fill="#dcdcff">Sales · Service · Experience Cloud · Slack · Marketing Cloud Next · Tableau Next</text>')
    return ('<div class="mapw"><svg viewBox="0 0 1000 456" role="img" aria-labelledby="ot od">'
            '<title id="ot">The AEF agent team</title><desc id="od">Five Agentforce agents stand between the AEF people and advisors they serve and the Advisor 360 platform they draw on. A red diamond marks the human approval point on every agent.</desc>'
            + ''.join(o) + '</svg></div>')

HERO = f'''<header class="hero">
<p class="kick">American Endowment Foundation (AEF) · Agentforce requirements · builds on the Data 360 Advisor 360 foundation</p>
<h1>Five governed agents on one advisor truth</h1>
<p class="lede">The Data 360 work gives AEF one trusted picture of every advisor. We recommend AEF now put that picture to work through five purpose-built agents, each with a narrow job, clear guardrails and a person who approves what matters. Start with the RM assistant, then operations, then the advisor-facing agent once the Partner Gateway decision is made. @R@</p>
<div class="ask">
<div><b>Decision needed</b>Approve the five agents (UC-A1 to UC-A5), their guardrails and the build order AG-01 → AG-03 → AG-02 → AG-05 → AG-04.</div>
<div><b>Before build</b>Confirm Agentforce licensing (Flex Credits or per conversation), the Partner Gateway platform and the AEF program documents agents may quote.</div>
<div><b>Readiness</b>Ready for discovery validation. Agent build depends on Data 360 slice 1. See the Summary for review.</div>
</div>
{org()}
<p class="mapcap">How the agent team works: AEF people direct and approve (red diamonds), five agents do bounded work in the tools each audience already uses, and every agent reads the same Advisor 360 platform. Illustrative.</p>
</header>
<!--BODY-->'''

RELATED = ('<p><b>Agentforce set</b> · '
  f'<a href="{URL["arch"]}">B. Agentforce Solution Architecture</a> · '
  f'<a href="{URL["demo"]}">C. Agentforce Salesforce Demo</a> · '
  f'<a href="{URL["guide"]}">C. Demo learning and presentation guide</a> · '
  f'<a href="{URL["issues"]}">D. Potential Implementation Issues</a> · '
  f'<a href="{URL["devops"]}">E. DevOps & Copado Implementation</a></p>'
  '<p><b>Foundation: Data 360 Advisor 360 set</b> · '
  f'<a href="{URL["d_brd"]}">Requirements</a> · <a href="{URL["d_arch"]}">Architecture</a> · <a href="{URL["d_demo"]}">Demo</a> · '
  f'<a href="{URL["d_guide"]}">Demo guide</a> · <a href="{URL["d_issues"]}">Potential issues</a> · <a href="{URL["d_devops"]}">DevOps</a></p>')

AFB = 'https://www.salesforce.com/agentforce/agent-builder/'
AFS = 'https://www.salesforce.com/agentforce/script/'
AFH = 'https://www.salesforce.com/agentforce/'
AFP = 'https://www.salesforce.com/agentforce/pricing/'

# ---------------- s1 ----------------
s1 = S('s1', '1', 'Document information',
 'This is version 1.1 of the requirements for AEF\'s Agentforce programme: five agents that extend the Data 360 Advisor 360 foundation, written for AEF business leaders and the delivery team.',
 f'''<dl class="kv">
<dt>Purpose</dt><dd>Define what AEF needs from Agentforce: which agents, for whom, doing what, within which limits, measured how. This document says <i>what</i> is required. The Agentforce Solution Architecture says <i>how</i> each agent is built.</dd>
<dt>Relationship to the Data 360 set</dt><dd>This is an enhancement layer. It reuses the client facts, data, identifiers (UC-01 to UC-05, CI, SEG, DA, SEC, R) and demo records of the <a href="{URL['d_brd']}">Data 360 Advisor 360 requirements</a>. Those documents are not changed. New agent use cases are numbered UC-A1 to UC-A5. @K@</dd>
<dt>Client</dt><dd>American Endowment Foundation (AEF), www.aefonline.org. The identification comes from the supplied business context and must be checked against the project record. @V@</dd>
<dt>Audience</dt><dd>Mixed: AEF Head of Sales, RM lead, Operations lead, Service lead, Marketing lead, Salesforce admin and IT, Compliance, and the Twopir delivery team. Each section opens with a one-line conclusion; detail follows for implementers.</dd>
<dt>Version</dt><dd>1.1 · 16 Dec 2026 · Draft for client review. v1.1 aligns the fictional people and records with the Agentforce demo v2 (Sarah Chen, Tom Reyes, Lakeside Wealth Partners, Ravi Menon, Lena Park).</dd>
<dt>Reviewers</dt><dd>By role (no names supplied): AEF Head of Sales (business owner) · RM lead · Operations lead · Service lead · Marketing lead · Salesforce admin / IT · Compliance · Twopir solution architect. @V@</dd>
<dt>Modes</dt><dd><b>Client-specific</b> (client brief, aefonline.org) + <b>Feature-specific</b> (Agentforce, grounded on Data 360; supporting Sales Cloud, Service Cloud, Experience Cloud, Slack, Marketing Cloud Next, Tableau Next), reusing the Data 360 foundation. Industry patterns are labelled Assumption or Recommendation.</dd>
<dt>Product names</dt><dd>Agentforce agents are built in <b>Agentforce Builder</b> inside Agentforce Studio, from prebuilt templates including Service Agent, Employee Agent, Sales Development Rep, Sales Coach and Setup Agent (<a href="{AFB}">Agentforce Builder</a>). Newer Salesforce material calls topics <b>subagents</b>; we write "topic (subagent)" once, then "topic". Data 360 was formerly Data Cloud. @K@</dd>
<dt>Sources</dt><dd><ul>
<li>Client brief supplied to Twopir, 16 Dec 2026</li>
<li><a href="https://www.aefonline.org/">aefonline.org</a>, <a href="https://www.aefonline.org/about-aef/">About</a>, <a href="https://www.aefonline.org/advisors/">Advisors</a>, <a href="https://www.aefonline.org/donors/">Donors</a>, <a href="https://www.aefonline.org/partner-gateway-welcome/">Partner Gateway</a>, <a href="https://www.aefonline.org/granting-guidelines/">Granting guidelines</a>, <a href="https://www.aefonline.org/news/">News</a> (read 16 Dec 2026)</li>
<li>Salesforce: <a href="{AFH}">Agentforce</a>, <a href="{AFB}">Agentforce Builder</a>, <a href="{AFS}">Agent Script</a>, <a href="{AFP}">Agentforce pricing</a> (read 16 Dec 2026)</li>
<li>The Data 360 Advisor 360 set (linked in the footer)</li></ul></dd>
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
 'AEF should deploy five narrow, governed agents on top of the Advisor 360 data, one per audience, with people approving every outbound message and record change.',
 '''<div class="g2">
<div class="card line" style="--c:var(--indF)"><h4>Business model</h4><p>AEF is an independent donor-advised fund sponsor, founded in 1993, that grows through financial firms and their advisors. Advisors open funds through Partner Gateway and manage the investments; AEF earns an asset-based administrative fee. @K@</p></div>
<div class="card line" style="--c:var(--red)"><h4>Problem</h4><p>Even with one advisor profile, the work around it is manual: RMs prepare and log by hand, operations chases stalled paperwork by email, advisors wait for answers on status and program rules, marketing cannot personalise at scale and managers coach from spreadsheets. Existing prompt templates are not grounded or governed (CH-08). @A@</p></div>
<div class="card line" style="--c:var(--vio)"><h4>Proposed direction</h4><p>Five agents, each built from an Agentforce template, grounded on the Data 360 profile, AEF records and approved AEF program knowledge: AG-01 Advisor Relationship Assistant, AG-02 Partner Gateway Advisor Service Agent, AG-03 Application Operations Agent, AG-04 Advisor Engagement Agent, AG-05 Sales Manager Coach. @R@</p></div>
<div class="card line" style="--c:var(--blk)"><h4>Decision needed</h4><p>(1) Approve UC-A1 to UC-A5 and the guardrails in section 7. (2) Approve the build order and AG-01 as the first agent. (3) Confirm Agentforce licensing and consumption model. (4) Nominate a Compliance reviewer for every agent's instructions and knowledge. @P@</p></div>
</div>
<h3>The five agents</h3>
''' + T(['Use case', 'Agent', 'Who it serves', 'Business outcome sought'], [
 ['UC-A1', 'AG-01 Advisor Relationship Assistant', 'AEF RMs and sales reps', 'Meeting prep, follow-up and logging in minutes; answers that cite sources. @P@'],
 ['UC-A2', 'AG-02 Partner Gateway Advisor Service Agent', 'Financial advisors on Partner Gateway', 'Advisors get application status, document needs and program answers at any hour; AEF staff handle only what needs a person. @P@'],
 ['UC-A3', 'AG-03 Application Operations Agent', 'AEF operations team', 'Stalled applications triaged and followed up the same day; fewer applications lost in paperwork. @P@'],
 ['UC-A4', 'AG-04 Advisor Engagement Agent (SDR-style)', 'Marketing and RMs', 'New and dormant advisors get timely, personal outreach that RMs approve; more registrants open a first fund. @P@'],
 ['UC-A5', 'AG-05 Sales Manager Coach', 'Head of Sales and sales managers', 'Managers spot at-risk relationships early and coach from the same data the RMs see. @P@'],
], 'stack fit'))

# ---------------- s3 ----------------
s3 = S('s3', '3', 'Business background',
 'AEF\'s growth depends on advisors trusting AEF to be fast and easy to work with, which makes response time and follow-through the levers agents can move.',
 '''<div class="g3">
<div class="card"><h4>Who AEF is</h4><ul>
<li>Independent DAF sponsor founded in 1993 in Hudson, Ohio; focused only on DAF administration; cause-neutral. @K@</li>
<li>Independent of brokerage benefits, commissions, proprietary products and financial, tax or legal advice. Agents must keep that stance. @K@</li>
<li>$1.79 billion granted in 2025, $7+ million each business day, to 47,000+ charities. @K@</li></ul></div>
<div class="card"><h4>What advisors deal with</h4><ul>
<li>Register in Partner Gateway, complete the online fund application, transfer the assets; the gateway shows status, notifications and paperwork exchange. @K@</li>
<li>Program rules advisors ask about: $25,000 to open, $1,000 later contributions, $10,000 maintenance balance, $250 minimum grant, no IRA distributions during the donor's lifetime, fee typically below one percent. @K@</li>
<li>Policies exist as Program Description, Gift Acceptance, Granting and Investment Policy documents (aefimpact.org, linked from aefonline.org/advisors). @K@</li></ul></div>
<div class="card"><h4>What the Data 360 foundation gives agents</h4><ul>
<li>One unified advisor and firm profile linked to every source record (UC-01). @P@</li>
<li>Engagement, business value, funnel and priority scores with reasons (CI-01 to CI-05). @P@</li>
<li>Segments for new registrants, high value low engagement, dormant and stalled (SEG-01 to SEG-04) and a stalled-application signal (DA-01). @P@</li>
<li>One existing assistant design (Advisor Relationship Assistant, AF-01 to AF-08), now extended as AG-01. @P@</li></ul></div>
</div>
<h3>Who uses Salesforce, and which agent each group gets</h3>
''' + T(['User group', 'Today', 'Agent', 'Channel', 'Label'], [
 ['Sales reps and RMs', 'Primary Salesforce users managing firms, advisors and opportunities.', 'AG-01', 'Lightning panel, Slack, mobile', '@K@'],
 ['External financial advisors', 'Use Partner Gateway (platform not confirmed).', 'AG-02', 'Web chat inside Partner Gateway', '@V@'],
 ['Operations / application processing', 'Not described in the brief; inferred from the application review and paperwork steps.', 'AG-03', 'Service Console, Slack', '@A@'],
 ['Service team', 'Service Cloud named as a data source; live use not confirmed.', 'Receives AG-02 hand-offs', 'Service Console with Omni-Channel', '@V@'],
 ['Marketing', 'Pardot / Marketing Cloud (product not confirmed).', 'AG-04 (with RMs)', 'Approval queue, email', '@V@'],
 ['Sales leadership', 'Sales dashboards.', 'AG-05', 'Lightning, Slack, Tableau Next', '@K@'],
 ['Donors', 'Use the AEF DAF Platform and DonorCentral, not Salesforce.', 'None', 'Out of scope', '@K@'],
]))

# ---------------- s4 ----------------
s4 = S('s4', '4', 'Current-state process',
 'Every step of the advisor lifecycle has a manual moment where someone looks something up, chases someone or writes something; those moments are where agents fit.',
 '''<div class="life" aria-label="Advisor lifecycle">
<div class="st"><b>Prospect</b><small>P-01 · AG-04, AG-01</small></div>
<div class="st"><b>Engaged</b><small>P-02 · AG-04</small></div>
<div class="st"><b>Application</b><small>P-03 · AG-02, AG-03</small></div>
<div class="st"><b>Funded</b><small>P-04 · AG-03, AG-01</small></div>
<div class="st"><b>Growing</b><small>P-05, P-06 · AG-01, AG-05</small></div>
</div>
''' + T(['Process', 'Manual moment today', 'Who does it', 'Agent opportunity', 'Label'], [
 ['P-01 Prospecting', 'RM researches the advisor and firm across systems before a call; writes notes and follow-ups by hand.', 'RM', 'AG-01 meeting brief and follow-up drafts', '@A@'],
 ['P-02 Engagement', 'Marketing sends broad campaigns; RMs are not told which advisors went quiet or just registered.', 'Marketing, RM', 'AG-04 segment-led outreach with RM approval', '@A@'],
 ['P-03 Application', 'Advisors check the gateway or call AEF about status and missing documents; staff answer program questions repeatedly.', 'Advisor, service staff', 'AG-02 self-service status, documents and program answers', '@A@'],
 ['P-03 / P-04 Review and paperwork', 'Operations reviews applications, spots missing or rejected custodian paperwork, emails advisors and custodians, tracks age manually.', 'Operations', 'AG-03 triage, drafts, queue view, Slack swarm', '@A@'],
 ['P-05 Servicing', 'Service requests arrive by email or phone without the relationship context.', 'Service', 'AG-02 creates a complete case; AG-01 summarises cases for RMs', '@A@'],
 ['P-06 Performance', 'Managers pull dashboards and spreadsheets to prepare 1:1s.', 'Sales managers', 'AG-05 coaching briefs and at-risk lists', '@A@'],
]) + '<p class="small">The volumes behind each manual moment (calls per week, applications per month, hours spent) are not known and must be measured before targets are set. @V@</p>')

# ---------------- s5 ----------------
CH = [
 ('CH-A1', 'RM preparation and follow-up are manual', 'Even with the 360 profile, RMs write briefs, emails and call logs by hand, so activity logging is patchy (R-09) and follow-ups slip.', 'Extends CH-01 and CH-08; activity quality is a known risk in the Data 360 set.', 'A'),
 ('CH-A2', 'Advisors wait for answers AEF already has', 'Status, missing documents and program rules are known to AEF systems or published policies, yet advisors must ask a person.', 'Gateway status and published minimums are Known Context; question volumes are not known.', 'V'),
 ('CH-A3', 'Stalled applications are chased by hand', 'Operations finds stalled or rejected paperwork late and follows up one email at a time.', 'Extends CH-04; operations process not described in the brief.', 'A'),
 ('CH-A4', 'Outreach does not scale with personalisation', 'New registrants and dormant advisors need personal follow-up that marketing and RMs cannot write for every advisor.', 'Extends CH-05.', 'A'),
 ('CH-A5', 'Coaching is spreadsheet-driven', 'Managers cannot see at a glance which relationships are slipping or which RM needs help.', 'Sales dashboards exist (brief); coaching practice unknown.', 'A'),
 ('CH-A6', 'Existing AI is ungoverned', 'Prompt templates exist but without grounding on unified data, test suites, audit or a clear refusal policy for advice and charity recommendations.', 'Agentforce and prompt templates exist (brief); configuration unknown.', 'V'),
 ('CH-A7', 'External AI raises trust and privacy stakes', 'An advisor-facing agent must never show another advisor\'s or a donor\'s data, and must stay inside AEF\'s independence stance.', 'AEF\'s independence statement (website); donor anonymity option (website).', 'K'),
]
s5 = S('s5', '5', 'Current business challenges',
 'Seven hypotheses explain where agents would save time or improve advisor experience; each must be confirmed with volumes before targets are set.',
 '<div class="g2">' + ''.join(f'<div class="card"><h4>{i} · {t}</h4><p>{d} @{l}@</p><p class="meta"><b>Evidence:</b> {e}</p></div>' for i, t, d, e, l in CH) + '</div>')

# ---------------- s6 ----------------
s6 = S('s6', '6', 'Future-state vision',
 'One stalled application, five agents, every person in control: the same advisor story flows from advisor to operations to RM to manager without anyone re-keying it.',
 '''<div class="g2">
<div class="card"><h4>A day with the agent team (future state)</h4><ol>
<li><b>07:40</b> AG-03 shows Lena (operations) that 23 applications are stuck, 9 of them at Harbor Trust waiting on trust officer signature pages. Lena reviews a drafted follow-up to the firm and confirms a swarm request in Slack. @P@</li>
<li><b>08:15</b> Tom (RM) opens Home; AG-01 prepares a call brief for Sarah Chen that mentions her Chen Family Foundation application stopped at step 2, her Investment Policy Statement guide views and the Giving Season email she clicked, each with its source. @P@</li>
<li><b>12:30</b> Sarah asks AG-02 on Partner Gateway what is still missing. It identifies her from the verified session, shows only her application (DAP-2026-04471, step 2 of 4) and lists the IPS items left. When she asks for a person, it hands over to Lena in the Service Console with a summary. @P@</li>
<li><b>12:40</b> Lena replies from the console; Case 00031207 stays open for follow-up, and Tom sees it on Sarah's record. @P@</li>
<li><b>16:00</b> AG-04 has drafted outreach to advisors in Tom's book (Daniel Ortiz, Grace Liu, Elena Rossi) and skipped Kevin Doyle, who opted out. Tom approves Daniel's draft and edits another. @P@</li>
<li><b>Friday</b> Ravi (Head of Sales) asks AG-05 for Tom's coaching brief: call activity, stuck applications and deals stalled in Proposal, plus the team's at-risk relationships. @P@</li></ol>
<p class="small">People and records are fictional and match the demo.</p></div>
<div class="card"><h4>Design principles</h4><ul>
<li>Narrow agents with one audience each, not one agent for everything (AD-13). @R@</li>
<li>Grounded: answers come from AEF records, the Data 360 profile and approved AEF knowledge, with sources shown. @P@</li>
<li>Human in control: agents draft and propose; people confirm writes and send outbound messages in phase 1 (AD-17). @P@</li>
<li>Same rules as AEF: no investment, tax or legal advice, no charity recommendations, no donor data beyond need. @P@</li>
<li>Tested before trusted: every agent passes a batch test suite before activation and after every change (AD-19). @P@</li>
<li>Measured: containment, hand-off, time saved, adoption and cost per agent are reported monthly. @P@</li>
<li>Reusable: the agent designs form part of the Advisor 360 reference pattern for other financial-services clients. @K@</li></ul></div>
</div>''')

SECTIONS = [s1, s2, s3, s4, s5, s6, UCS, MOCKS] + REST
