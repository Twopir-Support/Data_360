# -*- coding: utf-8 -*-
def S(sid, n, title, concl, inner):
    return (f'<section class="s" id="{sid}" data-n="{n}" data-t="{title}">'
            f'<h2><span class="n">{n}</span>{title}</h2><p class="concl">{concl}</p>{inner}</section>')

def T(head, rows, cls='stack'):
    h = ''.join(f'<th>{x}</th>' for x in head)
    b = ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in rows)
    return f'<div class="tbl {cls}"><table><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table></div>'

AFB = 'https://www.salesforce.com/agentforce/agent-builder/'
AFS = 'https://www.salesforce.com/agentforce/script/'
AFH = 'https://www.salesforce.com/agentforce/'
AFP = 'https://www.salesforce.com/agentforce/pricing/'
DEV = 'https://developer.salesforce.com/docs/einstein/genai/guide/'
HELP = 'https://help.salesforce.com/'

# ---------------- s8 data ----------------
s8 = S('s8', '8', 'Data requirements',
 'Agents need fourteen data domains: most already exist in the Data 360 design; the new ones are AEF program knowledge, conversation records and agent feedback.',
 T(['Domain', 'Used by', 'Source', 'Owner', 'Refresh', 'Sensitivity', 'Label'], [
  ['Advisor and firm records, ownership', 'All agents', 'Sales Cloud', 'Sales ops', 'Live', 'Internal', '@K@'],
  ['Unified advisor and firm profile', 'AG-01, AG-04, AG-05', 'Data 360 (UC-01)', 'Data steward', 'Identity resolution daily', 'Internal, personal data', '@P@'],
  ['Scores and reasons CI-01 to CI-05', 'AG-01, AG-04, AG-05', 'Data 360', 'Head of Sales (weights)', 'Daily', 'Internal', '@P@'],
  ['Segments SEG-01 to SEG-04, journey membership', 'AG-04', 'Data 360, Marketing Cloud Next', 'Marketing', 'Per segment schedule', 'Internal', '@P@'],
  ['Applications, stages, document checklist', 'AG-01, AG-02, AG-03', 'Partner Gateway / Salesforce records', 'Operations', 'Near real time', 'Confidential (donor-linked)', '@V@'],
  ['Donor funds, investment accounts, custodians', 'AG-01, AG-03', 'Salesforce records; DAF platform via Snowflake', 'Operations / finance', 'Daily', 'Confidential', '@V@'],
  ['Fund assets, contributions, grants (aggregates)', 'AG-01, AG-05', 'Snowflake via Data 360 federation', 'Data owner', 'Daily', 'Confidential', '@V@'],
  ['Service cases and hand-offs', 'AG-01, AG-02', 'Service Cloud', 'Service lead', 'Live', 'Confidential', '@V@'],
  ['Stalled-application signal DA-01', 'AG-03, AG-01', 'Data 360 data action', 'Operations', 'Event / daily', 'Internal', '@P@'],
  ['AEF program knowledge KN-01 to KN-05', 'AG-02, AG-04', 'Program Description, Gift Acceptance, Granting, Investment policies; gateway FAQ', 'Operations lead + Compliance', 'On policy change; reviewed quarterly', 'Public / internal', '@V@'],
  ['Consent per contact point', 'AG-04', 'Data 360 consent objects; marketing platform', 'Marketing', 'Daily', 'Personal data', '@P@'],
  ['Gateway user to advisor link', 'AG-02', 'Partner Gateway identity', 'IT', 'Live', 'Security-critical', '@V@'],
  ['Conversation transcripts and agent actions', 'All agents (audit)', 'Agentforce / Trust Layer audit data', 'Compliance', 'Live; retention To Be Validated', 'Confidential', '@V@'],
  ['Feedback ratings and test results', 'All agents (quality)', 'Agent feedback, Testing Center', 'Twopir / AEF admin', 'Per release', 'Internal', '@P@'],
 ]))

# ---------------- s9 sources ----------------
def card(n, p, d, a, c, q):
    return f'<div class="card"><h4>{n}</h4><dl class="kv"><dt>Purpose</dt><dd>{p}</dd><dt>Data for agents</dt><dd>{d}</dd><dt>Access</dt><dd>{a}</dd><dt>Confidence</dt><dd>{c}</dd><dt>Questions</dt><dd>{q}</dd></dl></div>'
s9 = S('s9', '9', 'Source system assessment',
 'Salesforce and Data 360 carry most agent needs; the gateway platform and the program knowledge are the two sources that decide AG-02\'s timing.',
 '<div class="g2">' +
 card('Sales Cloud', 'System of action for firms, advisors, opportunities, activities. @K@', 'Records, ownership, tasks, call logs.', 'Native. @K@', 'High', 'Object names for applications and funds. @V@') +
 card('Data 360 (foundation set)', 'Unified profile, insights, segments, signals. @P@', 'Grounding for AG-01, AG-04, AG-05; DA-01 for AG-03.', 'Native; Data 360 permissions, not record sharing (SEC-02). @P@', 'Medium: depends on slice 1', 'Slice 1 timeline. @V@') +
 card('Partner Gateway', 'Advisor registration, applications, status, documents. @K@', 'Chat host for AG-02; application and document status.', 'Experience Cloud on the same org, or a separate application. @V@', 'Low until confirmed', 'Platform, owner, identity model. @V@') +
 card('Service Cloud', 'Advisor service requests. @K@', 'Cases, hand-off queues, Service Console.', 'Native, if live. @V@', 'Medium', 'Is it live, for which requests? @V@') +
 card('AEF program documents', 'Published policies and program rules. @K@', 'Knowledge for AG-02 and AG-04.', 'Public PDFs or pages on aefimpact.org; to be loaded as approved knowledge. @V@', 'Medium', 'Which versions are current and who approves them? @V@') +
 card('Snowflake / DAF platform (Ren-based)', 'Fund, contribution and grant data. @A@', 'Aggregates for AG-01 and AG-05 via Data 360.', 'Zero-copy federation through Data 360 (AD-03). @P@', 'Low until tables confirmed', 'Tables, grain, refresh, owner. @V@') +
 card('Slack', 'Collaboration. @K@', 'Agent in Slack; swarm and alerts.', 'Salesforce for Slack; workspace approval. @V@', 'Medium', 'Which workspace and channels? @V@') +
 card('Marketing (Pardot / Marketing Cloud / Next)', 'Advisor campaigns. @K@', 'Journey membership, consent, sending channel for AG-04.', 'Product owned not confirmed (R-06). @V@', 'Low', 'Which product sends AG-04 emails? @V@') +
 '</div>')

# ---------------- s10 capabilities ----------------
def cap(n, c, u, v, cav, links):
    l = ' · '.join(f'<a href="{h}">{t}</a>' for t, h in links)
    return f'<div class="card"><h4>{n}</h4><dl class="kv"><dt>Capabilities</dt><dd>{c}</dd><dt>Users</dt><dd>{u}</dd><dt>Value</dt><dd>{v}</dd><dt>Caveats</dt><dd>{cav}</dd><dt>Docs</dt><dd>{l}</dd></dl></div>'
s10 = S('s10', '10', 'Salesforce capability requirements',
 'Agentforce is the centre; every other product supplies the data, channel or human hand-off the agents need.',
 '<div class="g2">' +
 cap('Agentforce', 'Five agents built in Agentforce Builder from the Employee Agent, Service Agent, Sales Development Rep and Sales Coach templates; topics (subagents), actions (Flows, Apex, prompt templates, knowledge), instructions; Atlas Reasoning Engine; batch testing and trace in the builder; Agent Script for deterministic steps. @K@',
     'RMs, advisors, operations, marketing, managers.', 'Bounded, grounded automation of preparation, answers, triage, outreach and coaching. @P@',
     'Consumption pricing (Flex Credits: an action is 20 credits; or US$2 per conversation for customer-facing agents; not both in one org) and licences To Be Validated. Metadata and deployment details per Agentforce developer docs, To Be Validated for the org\'s release. @V@',
     [('Agentforce Builder', AFB), ('Agent Script', AFS), ('Pricing', AFP), ('Developer guide', DEV)]) +
 cap('Data 360', 'Unified profiles, calculated insights, segments, data actions and grounding for agents (designed in the foundation set). @P@', 'All agents (indirectly).', 'Agents answer from one trusted view, not scattered records. @P@',
     'Data 360 access is governed by its own permissions; record sharing does not protect agent grounding by itself (SEC-02). @P@', [('Agentforce and Data 360', AFH)]) +
 cap('Sales Cloud', 'Records, tasks, activity, role hierarchy, Lightning pages hosting the agent panel. @K@', 'RMs, managers.', 'Where agents read and, with confirmation, write. @P@', 'Existing objects reused; names To Be Validated. @V@', [('Salesforce Help', HELP)]) +
 cap('Service Cloud', 'Cases, Omni-Channel routing, Service Console, business hours for hand-offs. @P@', 'Service and operations.', 'Clean hand-off from AG-02; queues for AG-03. @P@', 'Live use To Be Validated. @V@', [('Salesforce Help', HELP)]) +
 cap('Experience Cloud', 'Partner Gateway site hosting AG-02 for authenticated advisors. @P@', 'External advisors.', 'Self-service where advisors already work. @P@', 'Only if the gateway runs on Experience Cloud (AD-04); external user sharing and guest access locked down (SEC-09). @V@', [('Salesforce Help', HELP)]) +
 cap('Slack', 'Agents in Slack for employees; swarm posts; approval nudges. @P@', 'RMs, operations, managers.', 'Agents meet people where they collaborate. @P@', 'Workspace approval; no donor data in channels (SEC-10). @V@', [('Agentforce Builder', AFB)]) +
 cap('Marketing Cloud Next', 'Journeys and sends coordinated with AG-04; consent at send. @P@', 'Marketing.', 'No double-contact between agent outreach and journeys. @P@', 'Which marketing product AEF owns (R-06). @V@', [('Salesforce Help', HELP)]) +
 cap('Tableau Next', 'Team metrics and definitions that AG-05 explains. @P@', 'Managers.', 'Coaching from governed metrics. @P@', 'Licence To Be Validated; standard reports are the fallback. @V@', [('Salesforce Help', HELP)]) +
 '</div>')

# ---------------- s11 reuse ----------------
s11 = S('s11', '11', 'Existing Salesforce capability reuse',
 'Enhance before replacing: AEF already has Agentforce, prompt templates, Next Best Action and Flows, and the agents should build on them.',
 T(['Existing capability (Known Context)', 'Reuse in the agent programme', 'Label'], [
  ['Agentforce and prompt templates', 'Inventory them; reuse good templates as PT-01 to PT-08 starting points; retire overlapping ones so RMs see one assistant (AG-01).', '@R@'],
  ['Contact and Opportunity Next Best Action', 'AG-01 explains recommendations; avoid two competing recommendation lists (R-12).', '@R@'],
  ['Advisor Segmentation and Scoring', 'Reconcile with CI-05 before AG-01 and AG-05 quote scores.', '@R@'],
  ['Flow and Apex automation', 'Agent actions reuse secured existing Flows where they already do the job.', '@R@'],
  ['Sales Dashboards', 'AG-05 points to existing dashboards until Tableau Next metrics are live.', '@R@'],
  ['Digital Engagement Tracking', 'Feeds CI-01, which AG-04 and AG-01 use.', '@R@'],
 ]))

# ---------------- s12 matrix ----------------
F = ['Agentforce', 'Data 360', 'Sales Cloud', 'Service Cloud', 'Experience Cloud', 'Slack', 'MC Next', 'Tableau Next']
MX = [
 ['UC-A1 AG-01', 'Employee agent, TP-01 to TP-04', 'Profile, scores, segments', 'Records, tasks, panel', 'Case summaries', '—', 'Agent in Slack', 'Journey status', '—'],
 ['UC-A2 AG-02', 'Service agent, TP-05 to TP-07', 'Gateway events, knowledge', 'Ownership', 'Cases, hand-off', 'Chat host', 'Escalation alert', '—', 'Containment reporting'],
 ['UC-A3 AG-03', 'Employee agent, TP-08 and TP-09', 'DA-01, CI-03', 'RM tasks', 'Queues, console', 'Document uploads', 'Swarm posts', 'SEG-04 journey', 'Stall age'],
 ['UC-A4 AG-04', 'SDR template, TP-10 and TP-11', 'SEG-01, SEG-03, consent', 'Approval queue, meetings', '—', 'Landing pages', 'Approval nudges', 'Journey coordination', 'Conversion'],
 ['UC-A5 AG-05', 'Sales Coach, TP-12 and TP-13', 'CI-02, CI-04, CI-05', 'Pipeline, hierarchy', 'Complaints as risk', '—', 'Digest', '—', 'Metrics'],
]
s12 = S('s12', '12', 'Use case × feature matrix',
 'Every selected product contributes to at least two agents; Experience Cloud matters only for AG-02 and depends on the gateway decision.',
 T(['Use case'] + F, MX, 'stack') + '<p class="small">"—" means no contribution; we do not force one. @R@</p>')

# ---------------- s13 KPIs ----------------
s13 = S('s13', '13', 'Business metrics and KPIs',
 'Twelve measures track adoption, quality, time saved, business effect and cost per agent; every baseline is measured before targets are set.',
 T(['KPI', 'Definition', 'Source', 'Baseline', 'Owner'], [
  ['Agent adoption', 'Weekly active users per employee agent ÷ eligible users', 'Agent analytics', 'None (new) @V@', 'Head of Sales'],
  ['Helpful rating', 'Share of rated answers marked helpful', 'Agent feedback', 'None (new) @V@', 'Twopir / admin'],
  ['Containment (AG-02)', 'Gateway conversations resolved without a person', 'Agent analytics', 'None (new) @V@', 'Service lead'],
  ['Hand-off quality (AG-02)', 'Hand-offs with full context and correct queue', 'Cases', 'None (new) @P@', 'Service lead'],
  ['Brief preparation time (AG-01)', 'Minutes to prepare for an advisor meeting', 'Time study', 'To be measured @V@', 'RM lead'],
  ['Call logging rate', 'Meetings with a logged call within 24 hours', 'Sales Cloud', 'To be measured @V@', 'RM lead'],
  ['Median days stalled (AG-03)', 'Median days applications sit stalled', 'CI-03', 'To be measured @V@', 'Operations lead'],
  ['Classification accuracy (AG-03)', 'Issue classifications confirmed correct in review', 'Review log', 'None (new) @P@', 'Operations lead'],
  ['Registrant conversion (AG-04)', 'SEG-01 advisors opening a first fund within 90 days', 'Data 360', 'To be measured @V@', 'Marketing lead'],
  ['Draft approval rate (AG-04)', 'Drafts approved without major edits', 'Approval queue', 'None (new) @P@', 'Marketing lead'],
  ['At-risk follow-through (AG-05)', 'At-risk relationships with an action within 7 days', 'Sales Cloud', 'To be measured @V@', 'Head of Sales'],
  ['Cost per agent', 'Flex Credits or conversations consumed per agent per month vs budget', 'Consumption reports', 'None (new) @V@', 'IT'],
 ]))

# ---------------- s14 security ----------------
s14 = S('s14', '14', 'Security, privacy and governance',
 'Agents must never see more than their user, must enforce ownership for external advisors themselves, and must be reviewed, tested and audited like any other control.',
 '<div class="g2">' +
 '<div class="card"><h4>Access</h4><ul><li>Employee agents act as the signed-in user; their actions respect that user\'s permissions and sharing (SEC-04). @P@</li><li>AG-02 runs as a dedicated least-privilege agent user, and every action re-checks that the record belongs to the signed-in advisor (SEC-11, AD-14). @P@</li><li>Data 360 grounding is controlled by Data 360 permissions and data spaces, not by record sharing alone (SEC-02). @P@</li></ul></div>' +
 '<div class="card"><h4>Privacy and AEF\'s stance</h4><ul><li>No investment, tax or legal advice; no charity recommendations; agents say so and offer what they can do. @K@</li><li>Donor data minimised in grounding and never posted to Slack (SEC-07, SEC-10). @P@</li><li>Donor anonymity choices respected in any agent output. @K@</li></ul></div>' +
 '<div class="card"><h4>AI governance</h4><ul><li>Einstein Trust Layer in force for all agents; audit of prompts and responses (SEC-05). @P@</li><li>Instructions, knowledge and test suites approved by Compliance before activation; re-approved on change. @P@</li><li>Prompt-injection defence: curated knowledge, instructions that ignore commands in user content or documents (SEC-12). @P@</li><li>Agents identify themselves as AI and offer a person (UCA2-BR-05). @P@</li></ul></div>' +
 '<div class="card"><h4>Retention and regulation</h4><ul><li>Conversation and audit retention period (SEC-13). @V@</li><li>Outreach rules for advisors and their firms; CAN-SPAM for AG-04 (R-16). @V@</li><li>IRS sponsoring-organisation rules and any FINRA/SEC books-and-records implications for advisor communications. @V@</li></ul></div>' +
 '</div>')

# ---------------- s15 ADRC ----------------
s15 = S('s15', '15', 'Assumptions, dependencies, risks and constraints',
 'The agent programme inherits the Data 360 risks and adds six of its own: wrong answers, cross-advisor exposure, cost, outreach compliance, version drift and test coverage.',
 '<h3>Assumptions</h3>' + T(['ID', 'Assumption', 'Label'], [
  ['A-01', 'Data 360 slice 1 (Advisor 360) is live before AG-01 goes to pilot.', '@A@'],
  ['A-02', 'Operations handles application review and paperwork in or alongside Salesforce.', '@A@'],
  ['A-03', 'AEF program documents can be loaded as approved knowledge.', '@A@'],
  ['A-04', 'Advisors accept an AI assistant on Partner Gateway if a person is always available.', '@A@']]) +
 '<h3>Dependencies</h3>' + T(['ID', 'Dependency', 'Label'], [
  ['D-01', 'Agentforce licences and consumption model (Flex Credits or per conversation).', '@V@'],
  ['D-02', 'Partner Gateway platform decision (AD-04) for AG-02.', '@V@'],
  ['D-03', 'Marketing product decision (AD-08) for AG-04 sending.', '@V@'],
  ['D-04', 'Compliance approval of instructions, knowledge and test suites.', '@P@']]) +
 '<h3>Risks</h3>' + T(['ID', 'Risk', 'Mitigation', 'Label'], [
  ['R-13', 'Agent gives a wrong program or status answer.', 'Grounding on records and approved knowledge only; batch tests; citations; feedback review.', '@A@'],
  ['R-14', 'External agent exposes another advisor\'s or a donor\'s data.', 'Agent user least privilege; ownership checks in every action; negative tests.', '@A@'],
  ['R-15', 'Consumption cost above budget.', 'Action budgets per agent; monthly consumption review.', '@A@'],
  ['R-16', 'Agent-drafted outreach breaches advisor or firm communication rules.', 'RM approval; Compliance sample review; opt-out handling.', '@V@'],
  ['R-17', 'Agent versions drift between sandboxes and production.', 'Version-controlled agent metadata and a release pipeline (DevOps guide).', '@A@'],
  ['R-18', 'Tests miss non-deterministic failures.', 'Larger batch suites from real conversations; human review of samples.', '@A@'],
  ['R-07 (inherited)', 'Low adoption or trust.', 'Pilot with one team; explain sources; measure helpfulness.', '@A@']]) +
 '<h3>Constraints</h3>' + T(['ID', 'Constraint', 'Label'], [
  ['C-01', 'No investment, tax or legal advice and no charity recommendations by any agent.', '@K@'],
  ['C-02', 'Human approval for outbound messages in phase 1.', '@P@'],
  ['C-03', 'The design must be reusable for other financial-services clients.', '@K@']]))

# ---------------- s16 questions ----------------
Q = {
 'AEF Head of Sales': ['Do you approve the five agents, their guardrails and the build order?', 'Which RM team pilots AG-01, and when?', 'Which managers take part in AG-05, and what may coaching briefs include?', 'Is RM calendar booking by AG-04 in scope for phase 1?'],
 'AEF RM lead': ['What do RMs prepare before a meeting today, and how long does it take?', 'Should the existing assistant or prompt templates be reused or retired?', 'Which advisors must never receive agent-drafted outreach?'],
 'AEF Operations lead': ['Who processes applications, in which system, and where is document status kept?', 'What are the most common document issues and custodian delays?', 'Which follow-ups may AEF send directly to custodians?', 'Which program documents and FAQs may agents quote, and who owns them?'],
 'AEF Service lead': ['What are service hours and response times for hand-offs?', 'Which advisor questions arrive most often today, and in what volume?', 'Do advisors\' associates also use Partner Gateway?'],
 'AEF Salesforce admin / IT': ['Is Partner Gateway an Experience Cloud site on the AEF org?', 'Which Agentforce licences and consumption model (Flex Credits or per conversation) are in place?', 'Which agents, prompt templates and Flows exist today?', 'Which Slack workspace and channels may agents use?', 'What sandboxes and release tools are used for agent changes?'],
 'AEF Marketing lead': ['Which product sends agent-drafted emails: Salesforce email, Pardot or Marketing Cloud Next?', 'What touch limits and tone rules apply to advisor outreach?'],
 'AEF Compliance': ['How long must agent conversations and audit records be kept?', 'Do advisor firms restrict who may email their advisors?', 'Who signs off agent instructions, knowledge and tests before each release?', 'May AG-01 summarise call notes that mention donors?'],
}
qs = ''.join(f'<div class="card qgrp"><h4>{k} <span class="pill">{len(v)}</span></h4><ol>' + ''.join(f'<li class="q">{x}</li>' for x in v) + '</ol></div>' for k, v in Q.items())
NQ = sum(len(v) for v in Q.values())
s16 = S('s16', '16', 'Stakeholder questions',
 f'{NQ} questions, grouped by who answers them. Four unblock the design: the gateway platform, licences and consumption model, the knowledge AEF approves and the outreach sending channel.',
 '<div class="g2">' + qs + '</div>')

# ---------------- s17 prioritisation ----------------
P = [('UC-A1 AG-01 Relationship Assistant', 5, 5, 4, 4), ('UC-A3 AG-03 Operations Agent', 4, 4, 3, 4), ('UC-A2 AG-02 Gateway Service Agent', 5, 3, 3, 2),
     ('UC-A5 AG-05 Sales Manager Coach', 3, 4, 3, 3), ('UC-A4 AG-04 Engagement Agent', 4, 3, 3, 2)]
rows = ''.join(f'<div class="barrow"><span>{n}</span><i style="width:{(v+f+d+dep)*5}%"></i><b>{v+f+d+dep}/20</b></div>' for n, v, f, d, dep in P)
s17 = S('s17', '17', 'Prioritisation',
 'AG-01 scores highest and reuses the most foundation work; we recommend it as the first agent, then AG-03, then AG-02 once the gateway decision is made.',
 '<div class="prio">' + rows + '</div>' + T(['Agent', 'Value', 'Feasibility', 'Data readiness', 'Independence', 'Total'],
  [[n, v, f, d, dep, f'<b>{v+f+d+dep}</b>'] for n, v, f, d, dep in P])
 + '<p>Scores 1–5 (5 = best). Twopir\'s initial judgement, to be re-scored with AEF in the validation workshop. @R@</p>'
 + '<h3>Recommended sequence</h3><ol class="steps" style="flex-direction:column;align-items:flex-start">'
 + '<li>Phase 0 · Agentforce enablement, Trust Layer, agent users, test framework (with Data 360 slice 1)</li><li class="d">Slice A1 · AG-01 for the pilot RM team</li><li>Slice A2 · AG-03 for operations</li><li>Slice A3 · AG-02 on Partner Gateway</li><li>Slice A4 · AG-05 for managers</li><li>Slice A5 · AG-04 with RM approval</li></ol><p>@R@</p>')

# ---------------- s18 scope ----------------
s18 = S('s18', '18', 'Scope and out of scope',
 'In scope: five agents for AEF staff and advisors, with their knowledge, guardrails and tests. Out of scope: donor-facing AI and any agent that decides on applications, grants or investments.',
 '''<div class="g2"><div class="card line" style="--c:var(--vio)"><h4>In scope</h4><ul>
<li>AG-01 to AG-05 as defined in section 7, with topics, actions, prompt templates and knowledge. @P@</li>
<li>Channels: Lightning, Slack, mobile for employees; Partner Gateway web chat for advisors. @P@</li>
<li>Hand-off to AEF specialists through Service Console. @P@</li>
<li>Testing suites, monitoring, consumption budgets and release process for agents. @P@</li>
<li>Reusable agent designs within the Advisor 360 reference pattern. @K@</li></ul></div>
<div class="card line" style="--c:var(--red)"><h4>Out of scope</h4><ul>
<li>Donor-facing agents (AEF DAF Platform, DonorCentral). @P@</li>
<li>Agents that approve applications, accept documents, approve grants or change investments. @P@</li>
<li>Voice agents and phone channels in phase 1. @R@</li>
<li>Autonomous outbound sending (AG-04 level 4) in phase 1. @P@</li>
<li>Campaign Agent and Setup Agent as production use cases (Setup Agent may help admins during build). @R@</li>
<li>MuleSoft. @P@</li></ul></div></div>''')

# ---------------- s19 next steps ----------------
s19 = S('s19', '19', 'Recommended next steps',
 'Validate the agents and their guardrails with each owner, confirm licences, then architect and pilot AG-01 alongside Data 360 slice 1.',
 T(['Step', 'What', 'Owner', 'Output'], [
  ['1 · Validate', 'Review this document; answer section 16; measure baselines for preparation time, question volumes and stall durations.', 'AEF Head of Sales + Twopir', 'Confirmed agents, guardrails and baselines'],
  ['2 · Licence and consumption', 'Confirm Agentforce licences and choose Flex Credits or per-conversation pricing with the Salesforce account team.', 'AEF IT', 'Licence and budget statement'],
  ['3 · Knowledge and compliance', 'Select and approve KN-01 to KN-05; agree retention and outreach rules.', 'AEF Operations lead + Compliance', 'Approved knowledge set and rules'],
  ['4 · Architect', 'Finalise the Agentforce Solution Architecture: AG-02 route, agent user, actions, test suites.', 'Twopir solution architect + AEF IT', 'Approved architecture'],
  ['5 · Demo and pilot', 'Walk stakeholders through the demo; build and test AG-01 for one RM team; measure adoption and helpfulness.', 'Twopir delivery team + AEF RM lead', 'Live AG-01 pilot and first metrics'],
 ]) + '<p>@R@</p>')

REST = [s8, s9, s10, s11, s12, s13, s14, s15, s16, s17, s18, s19]

SUMMARY = '''<div class="verdict" id="summary"><h2>Summary for review</h2>
<p><b>Readiness verdict:</b> Ready for discovery validation, not yet ready for build. The five agents are coherent and grounded on the Data 360 design. AG-01 and AG-03 can be piloted once Data 360 slice 1 and licences are confirmed; AG-02 waits on the Partner Gateway platform and approved knowledge; AG-04 waits on the sending channel and Compliance. @R@</p>
<dl class="kv"><dt>Use cases</dt><dd>5 agents (UC-A1 to UC-A5), 23 business rules, 13 topics, 34 actions</dd><dt>Open items</dt><dd>{{TBV}} statements labelled To Be Validated; ''' + str(NQ) + ''' stakeholder questions</dd>
<dt>Recommended first agent</dt><dd>AG-01 Advisor Relationship Assistant for one RM team</dd>
<dt>Reviewers (by role)</dt><dd>AEF Head of Sales (approver) · RM lead · Operations lead · Service lead · Marketing lead · Salesforce admin / IT · Compliance · Twopir solution architect</dd></dl>
</div>'''
