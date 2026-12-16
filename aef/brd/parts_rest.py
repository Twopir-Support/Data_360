# -*- coding: utf-8 -*-
def S(sid, n, title, concl, inner):
    return (f'<section class="s" id="{sid}" data-n="{n}" data-t="{title}">'
            f'<h2><span class="n">{n}</span>{title}</h2><p class="concl">{concl}</p>{inner}</section>')

def T(head, rows, cls='stack'):
    h = ''.join(f'<th>{x}</th>' for x in head)
    b = ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in rows)
    return f'<div class="tbl {cls}"><table><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table></div>'

HELP = 'https://help.salesforce.com/s/'

# s8 data
s8 = S('s8', '8', 'Data requirements',
 'Fourteen data domains feed the Advisor 360. Six depend on sources whose access or structure is not yet confirmed.',
 T(['Domain', 'Source', 'Owner', 'Refresh needed', 'Sensitivity', 'Label'], [
  ['Financial firms', 'Sales Cloud', 'Sales ops', 'Within the hour', 'Internal', '@K@'],
  ['Financial advisors (identity, contact points, CRD)', 'Sales Cloud, Partner Gateway, marketing', 'Sales ops / data steward', 'Within the hour', 'Personal data', '@K@'],
  ['Advisor–firm affiliation history', 'Sales Cloud', 'Sales ops', 'Daily', 'Internal', '@P@'],
  ['Opportunities', 'Sales Cloud', 'Sales ops', 'Within the hour', 'Internal', '@K@'],
  ['Activities (calls, meetings, emails)', 'Sales Cloud', 'RMs', 'Within the hour', 'Internal', '@K@'],
  ['Donor applications and status', 'Partner Gateway / Sales Cloud', 'Operations', 'Near real time for stalls (15 min)', 'Confidential (donor)', '@V@'],
  ['Gateway activity (registration, logins, documents)', 'Partner Gateway', 'IT', 'Near real time', 'Personal data', '@V@'],
  ['Donor funds and investment accounts', 'Sales Cloud / DAF platform', 'Operations', 'Daily', 'Confidential (donor)', '@V@'],
  ['Fund assets and investment portfolios (totals)', 'DAF platform via Snowflake', 'Finance / IT', 'Daily', 'Confidential', '@V@'],
  ['Contributions and grants (totals)', 'DAF platform via Snowflake', 'Finance / IT', 'Daily', 'Confidential', '@V@'],
  ['Custodians', 'Sales Cloud or reference data', 'Operations', 'Monthly', 'Internal', '@V@'],
  ['Marketing engagement', 'Pardot / Marketing Cloud, later Marketing Cloud Next', 'Marketing', 'Daily', 'Personal data', '@V@'],
  ['Consent and preferences per email address', 'Marketing / Sales Cloud', 'Marketing + Compliance', 'Before every send', 'Personal data, regulated', '@P@'],
  ['Service cases', 'Service Cloud', 'Service lead', 'Within the hour', 'Internal / confidential', '@V@'],
 ]) + '<p>Donor-level detail is needed only as totals per advisor in phase 1 (UC1-BR-03). Data 360 never overwrites source records (UC1-BR-01). @P@</p>')

# s9 sources
SRC = [
 ('Sales Cloud', 'System of action for firms, advisors, opportunities, activities and the application-to-fund records.', 'Accounts (firms), Contacts (advisors), Opportunities, activities, custom application, fund and investment account records.', 'Native Data 360 connector, near-real-time options.', 'High', 'K', ['Custom object names and fields for applications, funds and accounts?', 'How are NBA and scoring built today?']),
 ('Service Cloud', 'Advisor and donor service requests.', 'Cases, possibly knowledge.', 'Native Data 360 connector.', 'Medium', 'V', ['Is Service Cloud live for advisor requests, and with what case types?']),
 ('Partner Gateway', 'Advisor registration, fund applications, status, notifications, paperwork (gateway.aefonline.org).', 'Registrations, logins, applications, status changes, documents.', 'Unknown: same-org Experience Cloud would use the native connector, a separate app would need the Ingestion API.', 'Low', 'V', ['What platform and vendor run it?', 'Can it emit events, and who owns changes?']),
 ('Pardot / Marketing Cloud', 'Advisor marketing and digital engagement tracking.', 'Prospects, email and web engagement, forms, events.', 'Data 360 connector for the product owned.', 'Medium', 'V', ['Which product and edition, and is a move to Marketing Cloud Next planned?']),
 ('DAF administration platform (Ren-based)', 'Fund, contribution, grant and balance administration. AEF moved onto Ren\'s platform in 2025–2026 (news).', 'Funds, contributions, grants, balances, donor portal activity.', 'Not directly. Assumed to reach Snowflake through an AEF pipeline.', 'Low', 'A', ['Is the DAF platform the system of record for funds and grants?', 'Does its data reach Snowflake, how often, and at what grain?']),
 ('Snowflake', 'Analytical store named by AEF.', 'Fund and performance aggregates (assumed).', 'Data 360 Snowflake connector: zero-copy query federation, file federation or data share. No batch ingestion connector.', 'Low', 'V', ['Which account, region, tables and roles?', 'Who owns the data model?']),
 ('Donor portals (AEF DAF Platform, DonorCentral)', 'Donor granting and fund access.', 'Grant recommendations, donor logins.', 'Out of scope in phase 1.', 'Medium', 'K', ['Is any donor-portal activity wanted in the advisor view?']),
 ('Custodial platforms', 'Where advisor-managed investment accounts are opened.', 'Account numbers, paperwork, balances.', 'Indirect, through operations and the DAF platform. No direct integration.', 'Low', 'K', ['Which custodians hold most accounts, and is paperwork status tracked anywhere?']),
]
def card(n, p, d, a, c, l, q):
    qs = ''.join(f'<li>{x}</li>' for x in q)
    return (f'<div class="card"><h4>{n}</h4><dl class="kv"><dt>Purpose</dt><dd>{p} @{l}@</dd><dt>Data</dt><dd>{d}</dd>'
            f'<dt>Access</dt><dd>{a}</dd><dt>Confidence</dt><dd><b>{c}</b></dd></dl><p class="meta"><b>Questions</b></p><ul>{qs}</ul></div>')
s9 = S('s9', '9', 'Source system assessment',
 'Sales Cloud is well understood. The Partner Gateway, the DAF platform and Snowflake are the three unknowns that decide the integration design.',
 '<div class="g2">' + ''.join(card(*x) for x in SRC) + '</div>')

# s10 capabilities
CAP = [
 ('Data 360 (formerly Data Cloud)', 'Ingest Salesforce, gateway and marketing data; read Snowflake in place; resolve advisor and firm identities; calculate engagement, value, funnel and priority insights; build segments; trigger data actions; enrich CRM pages.',
  'Data 360 admin, data developer; RMs indirectly.', 'One trusted advisor and firm profile, and the scores behind UC-01 to UC-05.',
  'Credit-based consumption. Federation pushes compute to Snowflake. Data 360 data is not protected by record sharing, so access is designed separately (SEC-02). Deploys partly by data kits plus activation, not only metadata.',
  [('What is Data 360', 'https://www.salesforce.com/data/guide/'), ('Identity resolution match methods', 'https://help.salesforce.com/s/articleView?language=en_US&id=data.c360_a_match_rules_criteria_fuzzy_normalized.htm&type=5'), ('Snowflake connector (zero copy)', 'https://developer.salesforce.com/docs/data/data-cloud-int/guide/c360-a-snowflake-connector.html'), ('Enrichments', 'https://help.salesforce.com/s/articleView?language=en_US&id=data.c360_a_enrich_your_org_with_data_and_insights.htm&type=5'), ('Limits and guidelines', 'https://help.salesforce.com/s/articleView?language=en_US&id=sf.c360_a_limits_and_guidelines.htm')]),
 ('Agentforce', 'One employee agent (Advisor Relationship Assistant) with four topics and eight governed actions: summarise, explain priority, status, draft email, log call, create task, find advisors, summarise cases.',
  'RMs; Compliance reviewers.', 'Faster preparation and follow-up, with grounded and auditable AI.',
  'Usage-based pricing (verify). Agents need activation and testing in each org. Actions must enforce user access explicitly. Reuse and review existing prompt templates first.',
  [('Agentforce with Data 360 (Trailhead)', 'https://trailhead.salesforce.com/content/learn/modules/data-cloud-powered-agentforce/enable-trusted-agents-with-data-cloud')]),
 ('Sales Cloud', 'Advisor and firm pages with the 360 summary, priority fields, work list, tasks, recommendation outcomes and the exclusion flag; reuse of pipelines, NBA and dashboards.',
  'RMs, sales managers.', 'Users stay in the tool they know.', 'Existing customisations must be inventoried before change (section 11).', []),
 ('Service Cloud', 'Advisor service cases visible in the 360 profile and to the assistant; cases for paperwork blocked on AEF\'s side.',
  'Service agents, RMs.', 'Service and sales share context.', 'Whether Service Cloud is live is To Be Validated.', []),
 ('Experience Cloud', 'Partner Gateway application status and notifications for advisors; landing pages for journeys.',
  'External advisors.', 'Advisors see accurate status without calling AEF.', 'Applies only if Partner Gateway runs on Experience Cloud (To Be Validated). Guest-user and external sharing must be locked down (SEC-09).', []),
 ('Marketing Cloud Next', 'Journeys driven by Data 360 segments, with consent checked per email address at send, and engagement back to the profile.',
  'Marketing.', 'Behaviour-driven advisor journeys coordinated with RMs.', 'A different product from Account Engagement (Pardot) and Marketing Cloud Engagement. Ownership and migration are To Be Validated. Much configuration is not standard metadata.',
  [('Marketing Cloud Next with Engagement (Trailhead)', 'https://trailhead.salesforce.com/content/learn/modules/marketing-cloud-next-for-marketing-cloud-engagement-foundations/get-to-know-marketing-cloud-next-with-marketing-cloud-engagement')]),
 ('Slack', 'Team alert channel, morning digest, record previews and the assistant in Slack.',
  'RMs, managers, operations.', 'Fast swarming on stalled applications.', 'Workspace configuration sits outside Salesforce metadata and needs AEF admin approval and governance (SEC-10).', []),
 ('Tableau Next', 'Manager dashboards on Data 360: funnel, coverage, recommendation outcomes, journey KPIs.',
  'Head of Sales, managers, marketing.', 'One view of growth drivers.', 'Licence and scope To Be Validated. Standard reports remain for operational lists. The existing Sales Dashboards are reused where sufficient.', []),
]
def capsec(n, c, u, v, cav, links):
    lk = (' Docs: ' + ', '.join(f'<a href="{h}">{t}</a>' for t, h in links) + '.') if links else f' Docs: <a href="{HELP}">Salesforce Help</a> (search the product name).'
    return (f'<h3>{n}</h3><dl class="kv"><dt>Capabilities</dt><dd>{c} @P@</dd><dt>Users</dt><dd>{u}</dd>'
            f'<dt>Value</dt><dd>{v} @R@</dd><dt>Caveats</dt><dd>{cav} @V@{lk}</dd></dl>')
s10 = S('s10', '10', 'Salesforce capability requirements',
 'Eight Salesforce products each have a defined job. Data 360 and Agentforce carry the transformation, and the rest deliver it where people work.',
 ''.join(capsec(*x) for x in CAP) + '<p>MuleSoft is not in scope. The native connectors and the Ingestion API are expected to be enough. It is an alternative only if the gateway or DAF platform needs complex API orchestration. @R@</p>')

# s11 reuse
s11 = S('s11', '11', 'Existing Salesforce capability reuse',
 'AEF already has scoring, NBA, dashboards and prompt templates. We enhance them with unified data before replacing anything.',
 T(['Existing capability', 'Proposed treatment', 'Use case', 'Label'], [
  ['Prospecting Pipeline / Opportunity Pipeline', 'Keep. Add unified engagement and business value to the views.', 'UC-02', '@R@'],
  ['Advisor Segmentation and Scoring', 'Compare with CI-05 for one quarter, then retire or merge to avoid two conflicting scores (R-12).', 'UC-02', '@R@'],
  ['Digital Engagement Tracking', 'Keep as a source. It feeds the engagement insight CI-01.', 'UC-01, UC-02', '@R@'],
  ['Contact and Opportunity Next Best Action', 'Reuse the delivery mechanism if suitable, fed by Data 360 reasons (To Be Validated how it is built).', 'UC-02', '@V@'],
  ['Advisor Relationship Management', 'Keep. The Advisor 360 page is built on the existing advisor and firm pages.', 'UC-01', '@R@'],
  ['Sales Dashboards', 'Keep for operational views. Tableau Next adds cross-source manager analytics.', 'UC-02, UC-03', '@R@'],
  ['Agentforce and Prompt Templates', 'Inventory and review. Reuse approved templates inside the new assistant, grounded on Data 360.', 'UC-04', '@R@'],
  ['Flow and Apex automation', 'Reuse for agent actions and alerts where secure. Review each for user-access enforcement.', 'UC-03, UC-04', '@R@'],
 ]))

# s12 matrix
MX = [
 ['UC-01', 'Pages', 'Open cases', 'Gateway data', 'Unify, insights', 'Summary', 'Journey status', '—', 'Performance tab', 'Fund totals'],
 ['UC-02', 'Work list', 'Case dampener', '—', 'Scores, reasons', 'Explain', '—', 'Digest', 'Priority board', 'Value inputs'],
 ['UC-03', 'Tasks', 'Paperwork case', 'Status', 'Signal, action', 'Ask status', 'Nudge', 'Alert', 'Funnel', '—'],
 ['UC-04', 'Actions', 'Case summary', '—', 'Grounding', 'Agent', '—', 'Agent in Slack', '—', 'Via Data 360'],
 ['UC-05', 'RM notice', '—', 'Landing pages', 'Segments', 'Drafting (R)', 'Journeys', 'Optional', 'Journey KPIs', '—'],
]
s12 = S('s12', '12', 'Use case × feature matrix',
 'Every selected product contributes to at least two use cases. Data 360 is the only one used in all five, and Snowflake contributes only through Data 360.',
 T(['Use case', 'Sales Cloud', 'Service Cloud', 'Experience Cloud', 'Data 360', 'Agentforce', 'MC Next', 'Slack', 'Tableau Next', 'Snowflake'], MX, 'mx')
 + '<p class="small">"—" means no contribution; we have not forced one. "(R)" marks a later Recommendation. Full contributions are in each use case in section 7. @P@</p>')

# s13 KPIs
s13 = S('s13', '13', 'Business metrics and KPIs',
 'Twelve measures track whether the programme works. No baseline exists yet, so each is measured for a period before any target is set.',
 T(['KPI', 'Definition', 'Source', 'Baseline status', 'Owner'], [
  ['New funds per month', 'Funds reaching Funded status, by advisor, firm and RM', 'Sales Cloud / DAF platform', 'To measure @V@', 'Head of Sales'],
  ['New fund assets', 'Opening assets of new funds', 'Snowflake via Data 360', 'To measure @V@', 'Head of Sales'],
  ['12-month contributions per active advisor', 'Contributions to funds introduced by the advisor', 'Snowflake via Data 360', 'To measure @V@', 'Finance'],
  ['Application cycle time', 'Median days from started to funded', 'Partner Gateway / Sales Cloud', 'To measure @V@', 'Operations'],
  ['Stalled applications actioned within 1 day', 'Share of stall alerts with RM action within 1 business day', 'Sales Cloud tasks', 'New measure @P@', 'RM lead'],
  ['Application abandonment', 'Started applications not submitted within 60 days', 'Partner Gateway', 'To measure @V@', 'Operations'],
  ['Recommendation action rate', 'Share of NBA items acted on within 5 business days', 'Sales Cloud', 'New measure @P@', 'RM lead'],
  ['Top-100 advisor coverage', 'Share of the top-100 priority advisors contacted in 30 days', 'Sales Cloud', 'To measure @V@', 'Head of Sales'],
  ['Unified profile coverage', 'Share of active advisors with a unified profile', 'Data 360', 'New measure @P@', 'Data steward'],
  ['Duplicate advisor rate', 'Source records per unified advisor above 1, and confirmed false matches', 'Data 360', 'To measure @V@', 'Data steward'],
  ['Assistant adoption and helpfulness', 'Weekly active RMs; share of answers rated helpful', 'Agentforce analytics', 'New measure @P@', 'RM lead'],
  ['Journey conversion', 'Registration to first fund within 90 days; dormant reactivation', 'Marketing Cloud Next / Data 360', 'To measure @V@', 'Marketing lead'],
 ]))

# s14 security
s14 = S('s14', '14', 'Security, privacy and governance',
 'Unified advisor data and AI answers need their own access design. Record sharing alone does not protect Data 360 data or agent answers.',
 '''<div class="g2">
<div class="card"><h4>Access</h4><ul><li>Role-based permission sets for RM, Sales Manager, Marketing, Data 360 Admin, Service Agent and Integration user (SEC-01). @P@</li>
<li>Data 360 access is granted through Data 360 permissions and data spaces. Record sharing does not protect Data 360 data, related-list enrichments or agent answers, so these are designed explicitly (SEC-02). @P@</li>
<li>Copied score fields get field-level security (SEC-03). Agent actions enforce the user's own access (SEC-04). @P@</li></ul></div>
<div class="card"><h4>Privacy and consent</h4><ul><li>Marketing consent is held per email address and checked at every send (SEC-06, UC5-BR-01). @P@</li>
<li>Donor data is minimised: totals per advisor, no donor names unless existing access allows (SEC-07, UC1-BR-03). AEF lets donors stay anonymous to grant recipients, and this must be respected. @K@</li>
<li>No donor financial detail in Slack (SEC-10). @P@</li></ul></div>
<div class="card"><h4>Retention and audit</h4><ul><li>Retention for unified data, agent conversations and Slack messages is To Be Validated with Compliance. @V@</li>
<li>Field history, setup audit trail and, if licensed, Shield Event Monitoring and Platform Encryption (SEC-08, licence To Be Validated). @V@</li></ul></div>
<div class="card"><h4>AI review</h4><ul><li>Einstein Trust Layer, approved prompt templates, Testing Center test sets before activation, and monthly sample review in phase 1 (SEC-05). @P@</li>
<li>Scope limits: no investment, tax or legal advice and no charity recommendations, matching AEF's independence statement (UC4-BR-02). @K@</li></ul></div>
<div class="card"><h4>Industry regulation</h4><ul><li>AEF is a public charity sponsoring DAFs, subject to IRS rules for sponsoring organisations. Advisors' firms carry FINRA/SEC books-and-records duties. How each applies to AEF's Salesforce data is To Be Validated with AEF Compliance (R-11). @A@</li>
<li>Email marketing follows CAN-SPAM. @A@</li></ul></div>
<div class="card"><h4>External users</h4><ul><li>If Partner Gateway runs on Experience Cloud: external sharing so advisors see only their own applications, and a locked-down guest user (SEC-09, UC3-BR-04). @P@</li></ul></div>
</div>''')

# s15 ADRC
s15 = S('s15', '15', 'Assumptions, dependencies, risks and constraints',
 'The programme depends on three discovery answers (gateway platform, Snowflake data, licences). Until then, most risk sits in data access, not in Salesforce configuration.',
 '<h3>Assumptions</h3>' + T(['ID', 'Assumption', 'Label'], [
  ['A-01', 'Advisor-level fund, contribution and grant totals can be produced in Snowflake from the DAF platform.', '@A@'],
  ['A-02', 'Partner Gateway status changes can be read by, or pushed to, Data 360 at least every 15 minutes.', '@A@'],
  ['A-03', 'RM ownership of advisors in Sales Cloud is accurate enough to drive work lists.', '@A@'],
  ['A-04', 'Existing prompt templates and NBA logic can be reused or retired without breaking other processes.', '@A@'],
  ['A-05', 'Advisors can be matched reliably with email, phone, name and, where held, CRD number.', '@A@'],
 ]) + '<h3>Dependencies</h3>' + T(['ID', 'Dependency', 'Owner', 'Label'], [
  ['D-01', 'Data 360, Agentforce, Marketing Cloud Next, Tableau Next and Slack licences confirmed', 'AEF IT + Salesforce account team', '@V@'],
  ['D-02', 'Snowflake access (account, roles, network) for federation', 'AEF IT / data', '@V@'],
  ['D-03', 'Partner Gateway owner and integration route', 'AEF IT', '@V@'],
  ['D-04', 'Compliance approval of data use, AI scope and retention', 'AEF Compliance', '@V@'],
  ['D-05', 'Slack workspace admin approval and channel governance', 'AEF IT', '@V@'],
 ]) + '<h3>Risks</h3>' + T(['ID', 'Risk', 'Likelihood', 'Impact', 'Mitigation', 'Label'], [
  ['R-01', 'Snowflake / DAF platform data availability, structure and ownership unknown', 'High', 'High', 'Discovery workshop with data owner; fall back to Sales Cloud fund records for slice 1', '@V@'],
  ['R-02', 'No reliable advisor key, so over- or under-matching', 'Medium', 'High', 'Profile identifiers; conservative rules; steward review', '@A@'],
  ['R-03', 'Partner Gateway platform unknown', 'High', 'Medium', 'Decide in Phase 0; both patterns designed', '@V@'],
  ['R-04', 'Data 360 credit consumption higher than planned', 'Medium', 'Medium', 'Daily insights, acceleration on hot tables, consumption monitoring', '@A@'],
  ['R-05', 'Agent inaccurate or over-reaching answers', 'Medium', 'High', 'Grounding, scope limits, Testing Center, human confirmation', '@A@'],
  ['R-06', 'Pardot vs Marketing Cloud Next ownership and migration', 'High', 'Medium', 'Confirm products; sequence UC-05 last', '@V@'],
  ['R-07', 'RM adoption and trust in scores', 'Medium', 'High', 'Explainable reasons, pilot team, feedback loop', '@A@'],
  ['R-08', 'Licences and editions not confirmed', 'High', 'High', 'Licence check in Phase 0', '@V@'],
  ['R-09', 'Activity data quality (calls and meetings not logged)', 'Medium', 'Medium', 'Assistant logging, data quality report', '@A@'],
  ['R-10', 'Data kits, agent activation and Slack/marketing setup are not ordinary metadata', 'High', 'Medium', 'DevOps runbook with post-deployment steps', '@K@'],
  ['R-11', 'Compliance applicability (IRS sponsor rules, FINRA for firms, donor anonymity)', 'Medium', 'High', 'Compliance review before build', '@V@'],
  ['R-12', 'New scores conflict with existing scoring and NBA', 'Medium', 'Medium', 'Parallel run, then retire one', '@A@'],
 ]) + '<p class="small">R-10 is labelled Known Context because Salesforce documents that Data 360 configuration moves through data kits and activation. See the <a href="https://claude.ai/artifact/PGYaTzisXyGaXKQjp9A2jL">DevOps guide</a>.</p>'
 + '<h3>Constraints</h3>' + T(['ID', 'Constraint', 'Label'], [
  ['C-01', 'Timeline not supplied.', '@V@'],
  ['C-02', 'Licences and budget not supplied.', '@V@'],
  ['C-03', 'AEF does not give investment, tax or legal advice or recommend charities. The solution must not either.', '@K@'],
  ['C-04', 'The solution must be reusable as a reference pattern for other financial-services clients.', '@K@'],
 ]))

# s16 questions (30)
Q = {
 'AEF Head of Sales': ['Do you approve UC-01 to UC-05 and UC-01 for one RM team as the first slice?', 'Who approves priority score weights, and how often are they reviewed?', 'Which RM team should pilot, and how many RMs?', 'What growth targets matter most this year: new funds, assets or advisor count?', 'What may RMs see about donors behind an advisor\'s funds?'],
 'AEF RM lead': ['What do RMs check today before an advisor meeting, and how long does it take?', 'What makes a recommendation useful versus noise?', 'Are calls and meetings logged consistently in Salesforce?', 'Which advisors should never receive automated outreach?'],
 'AEF Salesforce admin / IT': ['What platform runs Partner Gateway, and who owns it?', 'What are the names and fields of the application, fund and investment account records?', 'How are Advisor Segmentation and Scoring and both NBA capabilities built?', 'Which Agentforce prompt templates exist, and who uses them?', 'Is the FINRA CRD number held for advisors and firms?', 'Which Salesforce licences and editions are in place today, including Data 360 and Agentforce?', 'Is Service Cloud live, and for which request types?', 'What sandboxes and DevOps tools are in use?'],
 'AEF data / Snowflake owner': ['Which Snowflake tables hold fund, contribution, grant and asset data, and at what grain?', 'How does DAF platform data reach Snowflake, and how often?', 'Which Snowflake account, region and roles can Data 360 use?', 'Who owns the Snowflake data model and its quality?'],
 'AEF Marketing lead': ['Which marketing products and editions does AEF own (Pardot, Marketing Cloud Engagement, Next)?', 'Where is advisor email consent captured?', 'Who writes and approves journey content?'],
 'AEF Operations': ['What are the application stages and target durations?', 'Which custodians and paperwork steps cause most delays?', 'Is custodian paperwork status recorded anywhere today?', 'Who handles paperwork blocked on AEF\'s side today?'],
 'AEF Compliance': ['What retention and review rules apply to AI conversations and unified data?', 'Which IRS, FINRA/SEC or privacy obligations apply to advisor data in Salesforce and Slack?'],
}
qs = ''.join(f'<div class="card qgrp"><h4>{k} <span class="pill">{len(v)}</span></h4><ol>' + ''.join(f'<li class="q">{x}</li>' for x in v) + '</ol></div>' for k, v in Q.items())
NQ = sum(len(v) for v in Q.values())
assert NQ == 30, NQ
s16 = S('s16', '16', 'Stakeholder questions',
 f'{NQ} questions, grouped by who answers them. The first six answers (gateway platform, Snowflake tables, licences, CRD, marketing products, donor visibility) unblock the design.',
 '<div class="g2">' + qs + '</div>')

# s17 prioritisation
P = [('UC-01 Advisor 360 profile', 5, 4, 3, 5), ('UC-02 Prioritisation and NBA', 5, 4, 2, 3), ('UC-03 Stalled-application alerts', 4, 3, 2, 3),
     ('UC-04 Relationship assistant', 4, 4, 3, 3), ('UC-05 Advisor journeys', 3, 3, 2, 2)]
rows = ''
for n, v, f, d, dep in P:
    tot = v + f + d + dep
    rows += f'<div class="barrow"><span>{n}</span><i style="width:{tot*5}%"></i><b>{tot}/20</b></div>'
s17 = S('s17', '17', 'Prioritisation',
 'UC-01 scores highest and unblocks the rest. We recommend a thin first slice: UC-01 for one RM team, on Salesforce and gateway data, with Snowflake added in slice 2.',
 '<div class="prio">' + rows + '</div>' + T(['Use case', 'Value', 'Feasibility', 'Data readiness', 'Independence', 'Total'],
  [[n, v, f, d, dep, f'<b>{v+f+d+dep}</b>'] for n, v, f, d, dep in P])
 + '<p>Scores run 1–5 (5 = best). "Independence" scores high when a use case needs few others first. These are Twopir\'s initial judgement, to be re-scored with AEF in the validation workshop. @R@</p>'
 + '<h3>Recommended sequence</h3><ol class="steps" style="flex-direction:column;align-items:flex-start">'
 + '<li>Phase 0 · Foundation: licences, Data 360 set-up, permissions, connectors, DevOps, discovery answers</li><li class="d">Slice 1 · UC-01 Advisor 360 for one RM team</li><li>Slice 2 · UC-02 scoring + Snowflake</li><li>Slice 3 · UC-04 assistant</li><li>Slice 4 · UC-03 alerts + Slack</li><li>Slice 5 · UC-05 Marketing Cloud Next</li></ol><p>@R@</p>')

# s18 scope
s18 = S('s18', '18', 'Scope and out of scope',
 'In scope: the advisor- and firm-facing intelligence for AEF\'s internal users. Out of scope: donor-facing portals, custodian integrations and investment advice.',
 '''<div class="g2"><div class="card line" style="--c:var(--grn)"><h4>In scope</h4><ul>
<li>UC-01 to UC-05 as defined in section 7. @P@</li><li>Data 360 ingestion from Sales Cloud, Service Cloud, Partner Gateway and marketing; Snowflake federation. @P@</li>
<li>Advisor and firm pages, work list, Slack alerts and digest, assistant, manager dashboard, journeys. @P@</li>
<li>Security, testing and DevOps for the above. @P@</li><li>A reusable Advisor 360 reference pattern with AEF settings kept separate. @K@</li></ul></div>
<div class="card line" style="--c:var(--red)"><h4>Out of scope</h4><ul>
<li>Changes to the DAF administration platform, AEF DAF Platform or DonorCentral. @P@</li><li>Direct integrations with custodians. @P@</li>
<li>Donor-level marketing or donor-facing AI. @P@</li><li>Investment, tax or legal advice and charity recommendations, by any component. @K@</li>
<li>Data migration from Pardot to Marketing Cloud Next (a separate decision, R-06). @P@</li><li>MuleSoft. @P@</li></ul></div></div>''')

# s19 next steps
s19 = S('s19', '19', 'Recommended next steps',
 'Validate in the next two to three weeks, then architect, then build the first slice. Each step has an owner.',
 T(['Step', 'What', 'Owner', 'Output'], [
  ['1 · Validate', 'Review this document; answer the section 16 questions; run a data-profiling sprint on advisor identifiers and Snowflake tables.', 'AEF Head of Sales + Twopir', 'Confirmed challenges, use cases and data access'],
  ['2 · Licence check', 'Confirm products, editions and consumption with the Salesforce account team.', 'AEF IT', 'Licence statement'],
  ['3 · Architect', 'Finalise the Solution Architecture decisions (gateway route, identity rules, score design).', 'Twopir solution architect + AEF IT', 'Approved architecture'],
  ['4 · Demo and plan', 'Walk stakeholders through the demo; agree the first-slice backlog and DevOps pipeline.', 'Twopir + AEF RM lead', 'Slice 1 backlog'],
  ['5 · Build slice 1', 'Phase 0 foundation, then UC-01 for one RM team; measure baselines.', 'Twopir delivery team', 'Live pilot and baseline metrics'],
 ]) + '<p>@R@</p>')

REST = [s8, s9, s10, s11, s12, s13, s14, s15, s16, s17, s18, s19]

SUMMARY = '''<div class="verdict" id="summary"><h2>Summary for review</h2>
<p><b>Readiness verdict:</b> Ready for discovery validation, not yet ready for build. The business case and use cases are coherent. Build readiness depends on the Partner Gateway platform, Snowflake data and licences. @R@</p>
<dl class="kv"><dt>Use cases</dt><dd>5 (UC-01 to UC-05), 23 business rules</dd><dt>Open items</dt><dd>{{TBV}} statements labelled To Be Validated; 30 stakeholder questions</dd>
<dt>Recommended first slice</dt><dd>UC-01 Advisor 360 for one RM team</dd>
<dt>Reviewers (by role)</dt><dd>AEF Head of Sales (approver) · RM lead · Marketing lead · Salesforce admin / IT · Compliance · Twopir solution architect</dd></dl>
</div>'''
