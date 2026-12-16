#!/usr/bin/env python3
"""Build AEF – Solution Architecture: src/*.html fragments + data below -> index.html (self-contained)."""
import os, re, glob, html, json
H = os.path.dirname(os.path.abspath(__file__))
S = os.path.join(H, 'src')
rd = lambda f: open(os.path.join(S, f), encoding='utf-8').read()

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

# ---------------------------------------------------------------- a2 Architecture decisions
ADS = [
 ('AD-01', 'Data 360 (formerly Data Cloud) is the unification and insight layer; Sales Cloud stays the system of action for advisor relationships.', 'Advisor data sits in at least five systems (CH-01). Data 360 unifies profiles, computes insights and feeds CRM, Agentforce and Marketing Cloud Next from one model, without copying everything into CRM objects.', 'Custom objects in Sales Cloud fed by Snowflake marts, surfaced in reports.', 'Data 360 licence and credit sizing; Data 360 provisioned on the existing org [[TBV]]', '[[REC]]'),
 ('AD-02', 'Unify advisors on the Individual (Contact) ruleset <b>ADV1</b> and firms on the Account ruleset <b>FRM1</b>. Use Party Identification on the FINRA CRD number where it is captured.', 'Advisors change firms and register with different emails (CH-03). A regulator-issued identifier is the most reliable key; email and phone rules catch the rest.', 'Email-only exact matching (simpler, but misses personal-email gateway registrations).', 'Whether CRD numbers are held in Sales Cloud or Partner Gateway, and their fill rate [[TBV]]', '[[REC]]'),
 ('AD-03', 'Read Snowflake through Data 360 <b>zero-copy query federation</b>, with acceleration for frequently used tables.', 'The Snowflake connector is zero-copy only (query federation, file federation, data share): there is no batch ingestion connector. Federation avoids a second copy of fund data.', 'Snowflake exports files to Amazon S3; an S3 data stream ingests them (adds a copy and a schedule).', 'Snowflake tables, owner, region, auth (key-pair or Salesforce IDP) and federation availability for AEF’s edition [[TBV]]', '[[REC]]'),
 ('AD-04', 'Partner Gateway data enters Data 360 by the CRM connector if the gateway is Experience Cloud on the same org; otherwise by the Ingestion API (streaming for events, bulk for history).', 'The gateway’s platform is not stated in the brief (R-03). The two paths differ in build effort and freshness, so the choice waits for discovery.', 'Nightly file export from the gateway to S3.', 'Gateway platform, data store and event availability [[TBV]]', '[[TBV]]'),
 ('AD-05', 'Scores are batch calculated insights (daily). The only real-time signal is gateway activity, via streaming insight SI-01 and data action DA-01.', 'RM prioritisation is a daily rhythm; daily runs keep credit use predictable (R-04). Gateway bursts are the moment an RM call matters.', 'Hourly calculated insights for every score (higher credit use, little extra value).', 'Credit estimate per run; whether gateway events can be streamed [[TBV]]', '[[REC]]'),
 ('AD-06', 'Surface Data 360 in Sales Cloud with Related List and Copy Field enrichments first; build one LWC only for the Advisor 360 summary header (UI-01).', 'Enrichments are configuration and deploy predictably; one component keeps the custom surface small.', 'Apex calling the Data 360 Query API for every panel (more code, more tests, more limits to manage).', 'Enrichment field limits and refresh timing in AEF’s org [[TBV]]', '[[REC]]'),
 ('AD-07', 'One employee agent, <b>Advisor Relationship Assistant</b>, in Lightning and Slack. Actions reuse secured Flows; grounding uses a data graph and prompt templates; drafts only, no autonomous external sends.', 'AEF already uses Agentforce and prompt templates (Known Context). One governed agent is easier to test, audit and trust (R-05).', 'Several single-purpose agents, or prompt templates only with no actions.', 'Agentforce edition, consumption model and existing prompt template inventory [[TBV]]', '[[REC]]'),
 ('AD-08', 'Marketing Cloud Next activates Data 360 segments. Pardot / Account Engagement runs alongside until AEF decides on migration.', 'The brief names Marketing Cloud Next for activation; Pardot is in use today. A hard cut-over would stall UC-05.', 'Activate segments to Marketing Cloud Engagement (Shared Data Extensions) or keep Pardot only.', 'Which marketing products and editions AEF owns (R-06) [[TBV]]', '[[TBV]]'),
 ('AD-09', 'Slack through Salesforce for Slack and Flow Slack actions: alerts post to a private channel per sales team; the agent is available in Slack.', 'RMs act faster on alerts where they already talk; Flow actions are configuration.', 'Email alerts and Salesforce notifications only.', 'Slack plan, workspace ownership and admin approval [[TBV]]', '[[REC]]'),
 ('AD-10', 'Tableau Next for manager analytics on a Data 360 semantic model; standard reports and list views for operational work lists.', 'Managers need cross-source views (CRM + gateway + fund data) that standard reports cannot join.', 'CRM Analytics, or extend the existing Sales Dashboards with copy-field values only.', 'Tableau Next licence and scope [[TBV]]', '[[REC]]'),
 ('AD-11', 'Reuse Service Cloud cases for advisor service requests and show them in the Advisor 360 via a related list and Data 360 profile.', 'Service context stops RMs calling an advisor blind (CH-07). Reuse avoids a parallel request log.', 'Track service requests as activities on the Contact.', 'Whether Service Cloud is live, and its case model [[TBV]]', '[[REC]]'),
 ('AD-12', 'One default data space in phase 1, with names designed so the <b>Advisor 360 reference pattern</b> can move into its own data space per client later.', 'One business line and one sales team in scope; extra data spaces add permission and maintenance work.', 'Separate data spaces per business line from day one.', 'Any data segregation requirement from AEF Compliance [[TBV]]', '[[REC]]'),
]

# ---------------------------------------------------------------- a5 Integrations
INTS = [
 dict(id='INT-01', name='Sales Cloud → Data 360', src='Sales Cloud', dst='Data 360', dir='Inbound', pat='Data 360 CRM connector; Sales starter bundle plus streams for the application, fund and investment account objects', freq='Incremental about every 10 minutes; streaming mode optional', vol='[[TBV]] advisor, firm and activity counts', auth='Internal (same org); Data 360 integration user', err='Stream run history and error rows in Data 360; failed-run alert to the Data 360 admin', own='AEF Salesforce admin', uc='UC-01, UC-02, UC-03, UC-05', bt='[[CFG]]'),
 dict(id='INT-02', name='Service Cloud → Data 360', src='Service Cloud', dst='Data 360', dir='Inbound', pat='CRM connector; Service starter bundle (Case)', freq='Incremental about every 10 minutes', vol='[[TBV]]', auth='Internal (same org)', err='As INT-01', own='AEF Salesforce admin', uc='UC-01, UC-02, UC-04', bt='[[CFG]]'),
 dict(id='INT-03', name='Partner Gateway → Data 360', src='Partner Gateway', dst='Data 360', dir='Inbound', pat='Path A: CRM connector (gateway on Experience Cloud, same org). Path B: Ingestion API, streaming for events and bulk for history (separate app). See AD-04.', freq='A: about 10 minutes. B: streaming micro-batches processed about every 3 minutes', vol='[[TBV]] registrations, logins, application and document events per day', auth='A: internal. B: connected app (OAuth) for the gateway’s sender', err='B: sender retries with back-off; rejected payloads logged by the sender; schema versioned', own='AEF IT (gateway owner) + Data 360 developer', uc='UC-01, UC-03, UC-05', bt='[[CFG]] (A) · [[CUS]] (B sender)'),
 dict(id='INT-04', name='Marketing engagement → Data 360', src='Pardot / Account Engagement or Marketing Cloud Engagement', dst='Data 360', dir='Inbound', pat='The Data 360 connector that matches the product AEF owns (exact connector [[TBV]])', freq='Connector-dependent [[TBV]]', vol='[[TBV]] email events per month', auth='Connector setup by an admin of the marketing product', err='Connector run history; unmatched prospects stay unlinked until identity resolution matches them', own='AEF Marketing ops', uc='UC-01, UC-02, UC-05', bt='[[CFG]]'),
 dict(id='INT-05', name='Snowflake ↔ Data 360', src='Snowflake', dst='Data 360', dir='Federated read; optional share out', pat='Zero-copy query federation over fund-level views; acceleration caches hot tables in a DLO; optional Data 360 → Snowflake data share', freq='On query; acceleration refresh on schedule [[TBV]]', vol='[[TBV]] fund, contribution and grant rows', auth='Key-pair or Salesforce IDP (OIDC); USAGE on warehouse, database, schema; SELECT on views', err='Failed federated queries surface in insight run history; acceleration falls back to last good cache', own='AEF data team (Snowflake) + Data 360 developer', uc='UC-01, UC-02', bt='[[CFG]]'),
 dict(id='INT-06', name='Data 360 → Sales Cloud', src='Data 360', dst='Sales Cloud', dir='Outbound', pat='Copy Field and Related List enrichments; data action DA-01 publishes a platform event that a Flow consumes', freq='Copy field: batch after insight runs. DA-01: near real time', vol='[[TBV]]', auth='Internal', err='Flow fault paths write an error log record and notify the admin; duplicate guard per UC3-BR-02', own='Apex/Flow developer', uc='UC-01, UC-02, UC-03', bt='[[CFG]]'),
 dict(id='INT-07', name='Data 360 → Marketing Cloud Next', src='Data 360', dst='Marketing Cloud Next', dir='Outbound', pat='Segments SEG-01..SEG-04 used by Marketing Cloud Next journeys on the same platform', freq='Segment publish every 12 or 24 hours', vol='[[TBV]]', auth='Internal', err='Segment publish history; empty-segment alert', own='AEF Marketing ops', uc='UC-05', bt='[[CFG]]'),
 dict(id='INT-08', name='Salesforce ↔ Slack', src='Salesforce', dst='Slack', dir='Both', pat='Salesforce for Slack app; Flow Slack actions; Agentforce in Slack', freq='Event-driven', vol='Tens of alerts per team per day [[AS]]', auth='Slack workspace admin approval; user-level account linking', err='Flow fault path; Slack delivery failures logged', own='AEF IT (Slack admin)', uc='UC-02, UC-03, UC-04', bt='[[CFG]]'),
 dict(id='INT-09', name='DAF administration platform → Snowflake', src='DAF platform (Ren-based [[AS]])', dst='Snowflake', dir='Upstream', pat='Existing or AEF-built pipeline outside Salesforce scope', freq='[[TBV]]', vol='[[TBV]]', auth='Owned by AEF IT', err='Owned by AEF IT; Data 360 shows the as-of date (UC1-BR-04)', own='AEF IT', uc='UC-01, UC-02', bt='Out of scope'),
 dict(id='INT-10', name='Marketing Cloud Next engagement → Data 360 → CRM', src='Marketing Cloud Next', dst='Data 360, then Sales Cloud', dir='Inbound then outbound', pat='Engagement data lands natively in Data 360; journey status reaches the Contact by copy field enrichment', freq='Within 24 hours (UC5-BR-04)', vol='[[TBV]]', auth='Internal', err='Copy field run history', own='AEF Marketing ops', uc='UC-01, UC-05', bt='[[CFG]]'),
]

# ---------------------------------------------------------------- Data 360 streams and mapping
STREAMS = [
 ('Sales Cloud Contact (advisor)', 'INT-01', 'Profile', 'Record Id', '—', 'Incremental, about 10 min', '[[OOB]]'),
 ('Sales Cloud Account (firm)', 'INT-01', 'Profile', 'Record Id', '—', 'Incremental', '[[OOB]]'),
 ('Account–contact relationship (firm history)', 'INT-01', 'Other', 'Record Id', '—', 'Incremental', '[[CFG]]'),
 ('Opportunity', 'INT-01', 'Other', 'Record Id', '—', 'Incremental', '[[OOB]]'),
 ('Tasks and events (calls, meetings)', 'INT-01', 'Engagement', 'Record Id', 'Activity created date [[TBV]]', 'Incremental', '[[CFG]]'),
 ('Donor application (existing custom object; name [[TBV]])', 'INT-01', 'Other', 'Record Id', '—', 'Incremental', '[[CFG]]'),
 ('Donor fund (existing custom object; name [[TBV]])', 'INT-01', 'Other', 'Record Id', '—', 'Incremental', '[[CFG]]'),
 ('Investment account (existing custom object; name [[TBV]])', 'INT-01', 'Other', 'Record Id', '—', 'Incremental', '[[CFG]]'),
 ('Case', 'INT-02', 'Other', 'Record Id', '—', 'Incremental', '[[OOB]]'),
 ('Gateway registration', 'INT-03', 'Profile', 'Gateway user id', '—', 'A: incremental · B: streaming upsert', '[[CFG]] / [[CUS]]'),
 ('Gateway event (login, application started, submitted, status changed, document uploaded)', 'INT-03', 'Engagement', 'Event id', 'Event occurred at', 'A: incremental · B: streaming', '[[CFG]] / [[CUS]]'),
 ('Marketing prospects', 'INT-04', 'Profile', 'Prospect id', '—', 'Connector-dependent', '[[CFG]]'),
 ('Email and web engagement', 'INT-04', 'Engagement', 'Activity id', 'Activity timestamp', 'Connector-dependent', '[[CFG]]'),
 ('Fund summary, contributions, grants (Snowflake views)', 'INT-05', 'Federated (external DLO)', 'Fund id / row id', 'Contribution and grant dates', 'On query; acceleration optional', '[[CFG]]'),
 ('Marketing Cloud Next engagement', 'INT-10', 'Engagement', 'Native', 'Native', 'Native', '[[OOB]]'),
]
MAPS = [
 ('Contact', 'Individual; Contact Point Email; Contact Point Phone; Party Identification (CRD)', 'Standard DMOs', '[[CFG]]'),
 ('Account', 'Account; Party Identification (firm id / firm CRD)', 'Standard DMOs', '[[CFG]]'),
 ('Account–contact relationship', 'Account Contact (standard DMO, if present in the org’s data model [[TBV]])', 'Standard DMO', '[[CFG]]'),
 ('Opportunity', 'Opportunity', 'Standard DMO', '[[OOB]]'),
 ('Case', 'Case', 'Standard DMO (Service starter bundle)', '[[OOB]]'),
 ('Tasks and events', 'Engagement-category DMO for sales activity [[TBV]], or custom “Advisor Activity” DMO (Proposed)', 'Standard first, custom if needed', '[[CFG]]'),
 ('Gateway registration', 'Individual; Contact Point Email; Party Identification', 'Standard DMOs', '[[CFG]]'),
 ('Gateway event', '“Gateway Event” custom DMO (Proposed), engagement category, linked to Individual', 'Custom DMO', '[[CFG]]'),
 ('Donor application', '“Donor Application” custom DMO (Proposed)', 'Custom DMO', '[[CFG]]'),
 ('Donor fund + Snowflake fund summary', '“Donor Fund” custom DMO (Proposed). Evaluate any standard financial-account DMO in the org first [[TBV]]', 'Custom DMO', '[[CFG]]'),
 ('Investment account', '“Investment Account” custom DMO (Proposed); custodian held as a text attribute', 'Custom DMO', '[[CFG]]'),
 ('Contributions and grants (Snowflake)', '“Fund Transaction” custom DMO (Proposed): type, amount, date, fund id. No donor name (SEC-07)', 'Custom DMO', '[[CFG]]'),
 ('Marketing engagement', 'Email Engagement and web engagement standard DMOs', 'Standard DMOs', '[[CFG]]'),
 ('Consent', 'Contact Point Consent; Data Use Purpose; Engagement Channel Type Consent', 'Standard DMOs', '[[CFG]]'),
]
MRS = [
 ('MR-1', 'ADV1', 'Party Identification: CRD number (Exact). Identification number, name and type must all match; blanks never match.', 'Highest-confidence link across Sales Cloud and Partner Gateway [[TBV]] that CRD is captured'),
 ('MR-2', 'ADV1', 'Exact Normalized email + Fuzzy (medium precision) first name + Exact last name', 'Same work email with nickname variants (“Kate” / “Katherine”)'),
 ('MR-3', 'ADV1', 'Exact Normalized phone + Exact last name + Fuzzy first name', 'Gateway registrations with a personal email but the office phone'),
 ('MR-4', 'FRM1', 'Party Identification on firm id / firm CRD (Exact); or Exact name + Exact Normalized website domain', 'Fuzzy matching is not available on Account fields, so firm rules are exact [[TBV]] firm keys'),
]
CIS = [
 ('CI-01', 'Advisor Engagement Score', 'Unified advisor id', 'Weighted count of email clicks, web visits, gateway logins and events, meetings and calls in the last 90 days; engagement subscore 0–100', 'Email/web engagement, Gateway Event, sales activity', 'Daily'),
 ('CI-02', 'Advisor Business Value', 'Unified advisor id', 'Number of funds; total fund assets; 12-month contributions; 12-month grants; value subscore 0–100', 'Donor Fund, Fund Transaction (federated), Investment Account', 'Daily'),
 ('CI-03', 'Application Funnel Metrics', 'Unified advisor id', 'Applications started, submitted, approved, funded (12 months); average days per stage; open stalled count', 'Donor Application, Gateway Event', 'Daily'),
 ('CI-04', 'Firm Roll-up', 'Unified firm id', 'CI-02 and CI-03 measures summed to the unified firm; active advisors', 'CI-02, CI-03 inputs via account–contact relationship', 'Daily'),
 ('CI-05', 'Advisor Momentum and Priority Score', 'Unified advisor id', 'Momentum subscore (days since last touch, trend of applications); priority = 0.40 value + 0.35 engagement + 0.25 momentum (UC2-BR-01, weights [[PR]])', 'CI-01, CI-02, CI-03 measures', 'Daily, after CI-01..CI-03'),
]
SEGS = [
 ('SEG-01', 'New registrants, no fund within 60 days', 'Unified Individual (ADV1)', 'Gateway registration date within 60 days AND CI-03 funded count = 0 AND marketing consent valid', 'Every 24 hours', 'J-01 New advisor onboarding'),
 ('SEG-02', 'High value, low engagement', 'Unified Individual (ADV1)', 'CI-02 value subscore ≥ 70 AND CI-01 engagement subscore ≤ 30 AND consent valid', 'Every 24 hours', 'J-02 Value re-engagement'),
 ('SEG-03', 'Dormant advisors', 'Unified Individual (ADV1)', 'At least one fund ever AND no new fund in 12 months AND consent valid', 'Every 24 hours', 'J-03 Dormant re-engagement'),
 ('SEG-04', 'Advisors with a stalled application', 'Unified Individual (ADV1)', 'CI-03 open stalled count ≥ 1 AND consent valid AND not excluded by RM (UC5-BR-03)', 'Every 12 hours', 'J-04 Stalled application assist'),
]

# ---------------------------------------------------------------- Agentforce
TOPICS = [
 ('Advisor Insights', 'Summaries, priority explanations, engagement and performance questions about an advisor or firm', 'AF-01, AF-02, AF-07'),
 ('Applications & Funds', 'Status of donor applications, funds and investment accounts for the user’s advisors', 'AF-03'),
 ('Follow-up Actions', 'Draft emails, log calls, create tasks, always with confirmation', 'AF-04, AF-05, AF-06'),
 ('Service Context', 'Open and recent service cases for an advisor', 'AF-08'),
]
AFS = [
 ('AF-01', 'Summarise advisor relationship', 'Prompt template (Proposed “Advisor Relationship Brief”) grounded on the Advisor Profile data graph', 'Advisor (Contact) id', 'Brief with sources and as-of dates', 'No (read)', 'Flow gets the graph only after checking the user can read the Contact', '[[CFG]]'),
 ('AF-02', 'Explain priority and next best action', 'Flow + prompt template; reads CI-05 subscores and reasons from Contact fields', 'Contact id', 'Plain-language reasons and suggested action', 'No (read)', 'Runs in user context; copy fields protected by FLS (SEC-03)', '[[CFG]]'),
 ('AF-03', 'Get application and fund status', 'Autolaunched Flow (user context)', 'Contact or application id', 'Application stage, days in stage, pending items; fund count', 'No (read)', 'Get Records honours sharing; returns only records the user can see', '[[CFG]]'),
 ('AF-04', 'Draft follow-up email', 'Prompt template (Proposed “Advisor Follow-up Draft”)', 'Contact id, purpose', 'Draft text; RM sends from Salesforce', 'Draft only (UC4-BR-03)', 'No send capability granted to the agent', '[[CFG]]'),
 ('AF-05', 'Log call', 'Autolaunched Flow creating a Task', 'Contact id, notes', 'Completed call Task', 'Yes, user confirms', 'Create access checked in user context', '[[CFG]]'),
 ('AF-06', 'Create follow-up task', 'Autolaunched Flow', 'Contact id, subject, due date', 'Open Task owned by the user', 'Yes, user confirms', 'As AF-05', '[[CFG]]'),
 ('AF-07', 'Find my advisors by criteria', 'Flow with fixed filters (owner = running user) over Contact and copy fields; Apex with <code>WITH USER_MODE</code> only if filters outgrow Flow', 'Criteria (score band, segment, days since touch)', 'Up to 10 advisors with reasons', 'No (read)', 'Owner filter + user mode (SEC-04)', '[[CFG]] / [[CUS]]'),
 ('AF-08', 'Summarise open service cases', 'Flow + prompt template', 'Contact id', 'Open case count, oldest age, summary', 'No (read)', 'Case sharing honoured by the Flow query', '[[CFG]]'),
]

# ---------------------------------------------------------------- UI
SCRS = [
 ('SCR-01', 'Advisor (Contact) record page: Advisor 360', 'Lightning record page with Dynamic Forms; UI-01 header, UI-02 badge, UI-03 timeline, UI-04 funnel strip; related lists for applications, funds, cases', 'UC-01, UC-02, UC-03', '[[CFG]] + [[CUS]] (UI-01)'),
 ('SCR-02', 'Firm (Account) record page', 'UI-06 roll-up panel; advisors related list sorted by priority', 'UC-01, UC-02', '[[CFG]]'),
 ('SCR-03', 'RM Home: priority work list', 'Home page with UI-05 work list, tasks, stalled applications list view', 'UC-02, UC-03', '[[CFG]]'),
 ('SCR-04', 'Donor application list and record', 'Path for stages; stalled flag; pending items', 'UC-03', '[[CFG]]'),
 ('SCR-05', 'Manager dashboard', 'Tableau Next dashboards: Priority and Pipeline, Application Funnel, Journey KPIs', 'UC-02, UC-03, UC-05', '[[CFG]]'),
 ('SCR-06', 'Agentforce assistant panel', 'Advisor Relationship Assistant in the Lightning panel', 'UC-04', '[[CFG]]'),
 ('SCR-07', 'Slack channel #aef-advisor-signals', 'Alerts with record links; agent in Slack', 'UC-02, UC-03, UC-04', '[[CFG]]'),
 ('SCR-08', 'Partner Gateway application status page', 'Experience Cloud page (Path A) or gateway app page (Path B)', 'UC-03', '[[CFG]] / [[TBV]]'),
 ('SCR-09', 'Service console: advisor case', 'Console app with advisor 360 sidebar', 'UC-01, UC-03', '[[CFG]]'),
 ('SCR-10', 'Marketing Cloud Next segments and journey', 'Segment and journey canvas', 'UC-05', '[[CFG]]'),
 ('SCR-11', 'Data 360 app', 'Streams, mapping, identity resolution, insights, segments, activations (admin)', 'All', '[[OOB]]'),
]
UIS = [
 ('UI-01', 'Advisor 360 summary header', 'LWC reading the Advisor Profile data graph through an Apex controller (user mode) and copy fields', 'Loading skeleton; “No unified profile yet” with last run time; error banner with retry', 'Under 2 seconds at the 95th percentile [[PR]]; cache per session', '[[CUS]]'),
 ('UI-02', 'Priority score + reasons badge', 'Copy field enrichment (CI-05) + formula/text fields on Contact, shown with Dynamic Forms', '“Not scored yet” when the score is blank; as-of date always shown', 'No query cost (fields on record)', '[[CFG]]'),
 ('UI-03', 'Engagement timeline', 'Related list enrichment on Contact (Gateway Event, email engagement)', 'Empty list text “No engagement in 90 days”', 'Related list paging', '[[CFG]]'),
 ('UI-04', 'Application-to-fund funnel strip', 'Path on Donor Application; on Contact a compact strip from CI-03 copy fields. LWC only if the strip needs live stage data [[TBV]]', 'Zeroes shown, never blanks', 'Fields on record', '[[CFG]] (LWC if needed)'),
 ('UI-05', 'NBA work list', 'List view / report of owned Contacts sorted by priority; reuse the existing Contact Next Best Action component if its strategy can read the new fields [[TBV]]', '“You’re clear for today” empty state', 'Indexed sort field [[TBV]]', '[[CFG]]'),
 ('UI-06', 'Firm roll-up panel', 'Copy field enrichment (CI-04) on Account', '“Roll-up pending” until first run', 'Fields on record', '[[CFG]]'),
]

# ---------------------------------------------------------------- Security
SECS = [
 ('SEC-01', 'Role-based permission sets: RM, Sales Manager, Marketing, Data 360 Admin, Service Agent, Integration user. Permission set groups per role.', '[[CFG]]'),
 ('SEC-02', 'Data 360 access through Data 360 permission sets and the data space. <b>Record sharing does not protect Data 360 data, enrichment related lists or agent answers</b>, so exposure is controlled by what is mapped, which permission set a user holds, and filters inside actions.', '[[CFG]]'),
 ('SEC-03', 'Field-level security on every copy-field enrichment field (scores, fund aggregates); hidden from external users.', '[[CFG]]'),
 ('SEC-04', 'Agent actions enforce user access explicitly: Flows run in user context; any Apex uses <code>WITH USER_MODE</code> and owner filters; the agent user holds no extra access.', '[[CFG]] / [[CUS]]'),
 ('SEC-05', 'Einstein Trust Layer (zero data retention with LLM providers, toxicity detection, audit), prompt template review by AEF Compliance, Testing Center suite before each activation.', '[[OOB]] + [[CFG]]'),
 ('SEC-06', 'Consent per contact point (Contact Point Consent, Data Use Purpose); segments require valid consent; suppression honoured at send.', '[[CFG]]'),
 ('SEC-07', 'Donor data minimisation: Snowflake views expose fund-level aggregates only; no donor names in federated tables, data graph or prompts (UC1-BR-03 pending Compliance).', '[[CFG]]'),
 ('SEC-08', 'Shield Platform Encryption and Event Monitoring for sensitive fields and audit, if licensed [[TBV]].', '[[CFG]]'),
 ('SEC-09', 'Experience Cloud: sharing sets so advisors see only their own applications (UC3-BR-04); guest user has no object access; Path B gateway keeps its own access model.', '[[CFG]]'),
 ('SEC-10', 'Slack governance: alerts carry advisor name, application reference and a record link only; no donor PII; private channels; retention set by AEF IT [[TBV]].', '[[CFG]]'),
]
PERMS = [
 ('RM', 'Own advisors', 'Read', 'Use', 'Read cases', 'Receive alerts', '—'),
 ('Sales Manager', 'Team advisors', 'Read', 'Use', 'Read cases', 'Receive + escalations', 'Dashboards'),
 ('Marketing', 'Read consent and segments', 'Segments', '—', '—', 'Optional', 'Journey KPIs'),
 ('Data 360 Admin', 'Admin', 'Full', 'Configure', '—', '—', 'Semantic model'),
 ('Service Agent', 'Read advisor', 'Read', '—', 'Full', '—', '—'),
 ('Integration user', 'API only', 'Ingest', '—', '—', 'Post', '—'),
]

# ---------------------------------------------------------------- Licences
LICS = [
 ('Sales Cloud', 'Existing user licences', 'Number of RMs and managers [[TBV]]', '[[KC]] in use'),
 ('Service Cloud', 'Service users for advisor service team', 'Service team size', '[[TBV]]'),
 ('Experience Cloud', 'Partner or customer community licences for advisors (Path A only)', 'Registered advisors, logins per month', '[[TBV]]'),
 ('Data 360', 'Data 360 provisioning, credits, storage; data spaces (one included)', 'Rows ingested, federated query volume, CI runs, segment publishes, IR runs', '[[TBV]] with Salesforce'),
 ('Agentforce', 'Agentforce for the employee agent; consumption-based pricing (verify)', 'Conversations and actions per RM per day', '[[TBV]] with Salesforce'),
 ('Marketing Cloud Next', 'Marketing Cloud Next edition with Data 360', 'Contacts, sends per month', '[[TBV]] with Salesforce'),
 ('Tableau Next', 'Tableau Next for managers', 'Number of viewers and creators', '[[TBV]] with Salesforce'),
 ('Slack', 'Slack plan + Salesforce for Slack', 'Workspace users', '[[TBV]]'),
 ('Shield', 'Platform Encryption / Event Monitoring', 'Only if Compliance requires', '[[TBV]]'),
]

# ---------------------------------------------------------------- Risks
RISKS = [
 ('R-01', 'Snowflake / DAF platform data availability, structure and ownership unknown', 'High', 'High', 'Discovery workshop with AEF IT in Phase 0; agree fund-level views; ship Slice 1 on CRM + gateway data if Snowflake slips'),
 ('R-02', 'No reliable advisor key (CRD) leads to over- or under-matching', 'Medium', 'High', 'Profile data first; start with MR-1..MR-3 in a sandbox; review a 200-profile sample with RMs before go-live'),
 ('R-03', 'Partner Gateway platform unknown; integration pattern undecided', 'High', 'Medium', 'AD-04 two-path design; decision gate at end of Phase 0'),
 ('R-04', 'Data 360 credit consumption (federation, CI frequency, segments)', 'Medium', 'Medium', 'Daily CIs, acceleration for hot Snowflake tables, monthly consumption review'),
 ('R-05', 'Agent inaccurate or over-reaching answers; data exposure', 'Medium', 'High', 'Grounded templates, owner-filtered actions, Testing Center suite, Compliance review, pilot group'),
 ('R-06', 'Pardot vs Marketing Cloud Next ownership and migration', 'High', 'Medium', 'AD-08 coexistence; UC-05 last slice'),
 ('R-07', 'RM adoption and trust in scores', 'Medium', 'High', 'Reasons on every score (UC2-BR-02), pilot team, dismiss-with-reason feedback (UC2-BR-04)'),
 ('R-08', 'Licences/editions not confirmed', 'High', 'High', 'Licence check in Phase 0 with the Salesforce account team'),
 ('R-09', 'CRM activity data quality (calls and meetings not logged)', 'Medium', 'Medium', 'Engagement score weights gateway and email too; AF-05 makes logging easy'),
 ('R-10', 'Data kits, agent activation, Slack and Marketing setup are not ordinary metadata', 'High', 'Medium', 'Deployment runbook (a12); post-deploy checklist per release'),
 ('R-11', 'Compliance applicability (IRS sponsor rules, firms’ FINRA obligations, donor anonymity)', 'Medium', 'High', 'Compliance sign-off on UC1-BR-03 and agent scope before Slice 3'),
 ('R-12', 'Existing NBA/scoring logic conflicts with new scores', 'Medium', 'Medium', 'Inventory existing scoring in Phase 0; retire or map old fields, one score shown to RMs'),
]
LIMITS = [
 ('Identity resolution', 'Scheduled at most once a day; up to 4 runs in 24 hours including manual; up to 2 fuzzy fields besides first name per rule; fuzzy not on Account fields'),
 ('Calculated insights', 'Schedules 1/6/12/24 hours; runs over about 2 hours may stop; up to 10 dimensions and 50 measures; every measure an aggregate; window-function support not confirmed'),
 ('Streaming insights', 'Engagement data only; window 1 minute to 24 hours; up to 5 COUNT/SUM measures; not usable in segments, used to trigger data actions'),
 ('Segments', 'Standard publish every 12 or 24 hours (up to 2 scheduled per day)'),
 ('Data actions', 'Do not write CRM records themselves; a Flow or Apex consumes the platform event'),
 ('Ingestion API (Path B)', 'Streaming up to 200 KB per request, processed about every 3 minutes; bulk CSV up to 150 MB per file'),
 ('Snowflake', 'Zero-copy only; federated queries consume credits and push compute to Snowflake'),
]

# ---------------------------------------------------------------- NFRs
NFRS = [
 ('Performance', 'Advisor 360 page usable within 3 seconds; UI-01 under 2 seconds at the 95th percentile', '[[PR]]'),
 ('Freshness', 'CRM data in Data 360 within about 10 minutes; scores daily by 07:00 local time; gateway spike alert within 15 minutes (Path B)', '[[PR]]'),
 ('Scale', 'Advisor, firm, event and fund volumes not yet known; size after profiling', '[[TBV]]'),
 ('Availability', 'Salesforce platform availability; Snowflake outage degrades to last accelerated cache with as-of date shown', '[[REC]]'),
 ('Monitoring', 'Data 360 stream and insight run history checked daily; Flow fault emails; agent usage and feedback reviewed weekly in pilot', '[[PR]]'),
 ('Auditability', 'Trust Layer audit for agent conversations; field history on score fields [[TBV]] retention', '[[PR]]'),
 ('Accessibility', 'Lightning and LWC components meet WCAG 2.1 AA', '[[PR]]'),
 ('Reusability', 'AEF-specific values (weights, thresholds, names) held in custom metadata so the reference pattern can be reused', '[[REC]]'),
]

# ---------------------------------------------------------------- Traceability
TRACE = [
 ('UC1-BR-01 one unified profile', 'AD-01, AD-02', 'INT-01, 03, 04', 'MR-1..4', 'SCR-01, UI-01', '—', 'SEC-02', 'ok'),
 ('UC1-BR-02 current firm', 'AD-02', 'INT-01', '—', 'SCR-01, SCR-02', '—', '—', 'ok'),
 ('UC1-BR-03 advisor-level fund figures', 'AD-03', 'INT-05, 09', 'CI-02', 'UI-01', 'AF-01', 'SEC-07', 'gap: Compliance decision on donor names'),
 ('UC1-BR-04 source and as-of on metrics', 'AD-06', 'INT-06', 'CI-01..05', 'UI-01, UI-02', 'AF-01', '—', 'ok'),
 ('UC2-BR-01 priority score 0–100', 'AD-05', 'INT-05, 06', 'CI-05', 'UI-02', 'AF-02', 'SEC-03', 'gap: weights need Head of Sales approval'),
 ('UC2-BR-02 top three reasons', 'AD-05, AD-06', 'INT-06', 'CI-05', 'UI-02', 'AF-02', '—', 'ok'),
 ('UC2-BR-03/04 owned list, cap 10, 30-day suppression', 'AD-06', '—', '—', 'UI-05, SCR-03', 'AF-07', 'SEC-04', 'ok'),
 ('UC3-BR-01 stalled after 7 days', 'AD-05', 'INT-01, 03', 'CI-03, SI-01', 'SCR-04', 'AF-03', '—', 'gap: threshold to be validated'),
 ('UC3-BR-02 one task + one alert', 'AD-09', 'INT-06, 08', '—', 'SCR-07', '—', 'SEC-10', 'ok'),
 ('UC3-BR-03 manager escalation at 14 days', 'AD-09', 'INT-08', '—', 'SCR-03, SCR-07', '—', '—', 'ok'),
 ('UC3-BR-04 advisors see own applications', 'AD-04', 'INT-03', '—', 'SCR-08', '—', 'SEC-09', 'gap: depends on gateway platform'),
 ('UC4-BR-01 answers within user access, cited', 'AD-07', '—', '—', 'SCR-06', 'AF-01..08', 'SEC-02, 04', 'ok'),
 ('UC4-BR-02 no advice, no charity recommendations', 'AD-07', '—', '—', 'SCR-06', '—', 'SEC-05', 'ok'),
 ('UC4-BR-03 confirm writes; drafts only', 'AD-07', '—', '—', 'SCR-06', 'AF-04..06', 'SEC-04', 'ok'),
 ('UC4-BR-04 audit', 'AD-07', '—', '—', '—', '—', 'SEC-05, 08', 'gap: retention period'),
 ('UC5-BR-01 consent', 'AD-08', 'INT-07', 'SEG-01..04', 'SCR-10', '—', 'SEC-06', 'ok'),
 ('UC5-BR-02 one journey at a time', 'AD-08', 'INT-07', 'SEG-01..04', 'SCR-10', '—', '—', 'ok'),
 ('UC5-BR-03 RM notified, can exclude', 'AD-08, AD-09', 'INT-06, 08', 'SEG-04', 'SCR-01', '—', '—', 'ok'),
 ('UC5-BR-04 engagement back in 24 h', 'AD-08', 'INT-10', '—', 'UI-03', '—', '—', 'ok'),
]

# ---------------------------------------------------------------- Open questions
QS = [
 ('AEF Salesforce admin / IT', ['Is Partner Gateway built on Experience Cloud in the same org? (AD-04, R-03)', 'API names and fields of the donor application, donor fund and investment account objects; is there a “last status change” date?', 'Is Service Cloud live, and how are advisor service requests logged today?', 'How are the existing Advisor Segmentation and Scoring and Contact/Opportunity Next Best Action built (fields, Flows, strategies)? (R-12)', 'Is CRD number captured for advisors and firms, and how complete is it? (AD-02)', 'Which sandboxes exist and is Data 360 enabled in any of them?']),
 ('AEF data team (Snowflake)', ['Which fund, contribution, grant and asset tables exist, at what grain, refreshed how often? (R-01)', 'Does DAF platform data flow into Snowflake today, and who owns that pipeline? (INT-09)', 'Can AEF expose fund-level views without donor names? Which region and edition is the Snowflake account?']),
 ('AEF Marketing lead', ['Which marketing products and editions are licensed today (Account Engagement, Marketing Cloud Engagement, Marketing Cloud Next)? (AD-08, R-06)', 'How is consent captured and stored for advisors?']),
 ('AEF Head of Sales / RM lead', ['Approve initial priority weights 40/35/25 and the 10-item daily cap (UC2-BR-01, UC2-BR-03)', 'Confirm the 7-day stalled and 14-day escalation thresholds (UC3-BR-01, UC3-BR-03)', 'Which RM team pilots Slice 1?']),
 ('AEF Compliance', ['May RMs see donor names on fund aggregates? (UC1-BR-03)', 'Required retention for agent conversation audit (UC4-BR-04)', 'Approve agent scope and refusal list (UC4-BR-02); Shield requirement (SEC-08)']),
 ('Salesforce account team', ['Licences, editions and consumption sizing for Data 360, Agentforce, Marketing Cloud Next, Tableau Next (R-08)', 'Snowflake query federation availability for AEF’s org and region']),
]

def ad_table():
    return table(['ID', 'Decision', 'Why', 'Alternative', 'Validation', 'Label'], ADS)

def int_table():
    rows = [(i['id'], '<b>%s</b><br><span class="small">%s</span>' % (i['name'], i['uc']), i['dir'], i['pat'], i['freq'], i['vol'], i['auth'], i['err'], i['own'], i['bt']) for i in INTS]
    return table(['ID', 'Integration', 'Direction', 'Pattern', 'Frequency', 'Volume', 'Auth', 'Error handling', 'Owner', 'Build type'], rows, rowid=lambda r: 'row-' + r[0])

def ul(items):
    return '<ul>' + ''.join('<li>%s</li>' % x for x in items) + '</ul>'

def questions():
    return '<div class="grid2">' + ''.join('<div class="card"><h4>%s</h4>%s</div>' % (o, '<ol>' + ''.join('<li>%s [[TBV]]</li>' % q for q in qs) + '</ol>') for o, qs in QS) + '</div>'

def trace():
    rows = []
    for r in TRACE:
        st = '<span class="ok">Covered</span>' if r[7] == 'ok' else '<span class="gap">%s</span>' % r[7].replace('gap: ', 'Gap: ')
        rows.append(r[:7] + (st,))
    return table(['Requirement', 'AD', 'INT', 'CI / SEG / MR', 'SCR / UI', 'AF', 'SEC', 'Status'], rows, idcol=False)

# ---------------------------------------------------------------- Workflow SVGs (a7)
def wrap(t, n):
    w, lines, cur = t.split(), [], ''
    for x in w:
        if len(cur) + len(x) + 1 > n and cur:
            lines.append(cur); cur = x
        else:
            cur = (cur + ' ' + x).strip()
    if cur: lines.append(cur)
    return lines

def flow_svg(title, lanes, steps):
    """steps: list of (lane_index, text). Horizontal swimlanes, steps in order."""
    LW, CW, BW, RH = 128, 150, 132, 92
    W = LW + CW * len(steps) + 16
    Hh = RH * len(lanes) + 8
    o = ['<svg viewBox="0 0 %d %d" width="%d" height="%d" role="img" aria-label="%s">' % (W, Hh, W, Hh, html.escape(title))]
    o.append('<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="var(--co)"/></marker></defs>')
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
            o.append('<path d="M%d %d H%d" stroke="var(--co)" stroke-width="1.5" fill="none" marker-end="url(#ah)"/>' % (a, b, c - 2))
        else:
            m = (a + c) / 2
            o.append('<path d="M%d %d H%d V%d H%d" stroke="var(--co)" stroke-width="1.5" fill="none" marker-end="url(#ah)"/>' % (a, b, m, d, c - 2))
    o.append('</svg>')
    return '<div class="dgm"><p class="cap">%s · scroll sideways on small screens</p><div class="scroll">%s</div></div>' % (html.escape(title), ''.join(o))

FLOWS = {
 'FLOW_UC01': flow_svg('UC-01 workflow: from source records to the Advisor 360 page', ['Sources', 'Data 360', 'Sales Cloud', 'RM'], [
   (0, 'Sales Cloud, gateway and marketing records change'), (1, 'Streams ingest (INT-01, 03, 04)'), (1, 'Map DLOs to DMOs'), (1, 'Identity resolution ADV1 / FRM1'),
   (0, 'Snowflake fund views (INT-05)'), (1, 'CI-02, CI-03, CI-04 run daily'), (2, 'Copy field and related list enrichments'), (3, 'RM opens Advisor 360 (SCR-01)')]),
 'FLOW_UC02': flow_svg('UC-02 workflow: daily scoring to next best action', ['Data 360', 'Sales Cloud', 'Slack', 'RM / manager'], [
   (0, 'CI-01, CI-02, CI-03 complete'), (0, 'CI-05 priority and subscores'), (1, 'Copy fields update Contact'), (1, 'Formula builds top 3 reasons'),
   (1, 'Scheduled Flow picks top 10 per RM'), (2, 'Daily digest to RM'), (3, 'RM works list (SCR-03)'), (3, 'Dismiss with reason or act')]),
 'FLOW_UC03': flow_svg('UC-03 workflow: stalled application to follow-up', ['Partner Gateway', 'Data 360', 'Sales Cloud', 'Slack', 'RM / manager'], [
   (0, 'Advisor starts or updates application'), (1, 'Gateway Event stream; SI-01 window'), (1, 'DA-01 publishes platform event'), (2, 'Daily Flow flags stalled ≥7 days'),
   (2, 'Flow creates one task (dedupe)'), (3, 'Alert in #aef-advisor-signals'), (4, 'RM calls advisor; case if paperwork blocked'), (4, 'Day 14: escalate to manager')]),
 'FLOW_UC04': flow_svg('UC-04 workflow: assistant request to confirmed action', ['RM', 'Agentforce', 'Flows / Data 360', 'Sales Cloud'], [
   (0, 'Asks: brief me on Maya Brennan'), (1, 'Topic Advisor Insights; picks AF-01'), (2, 'Access check, then data graph read'), (1, 'Trust Layer, grounded answer with sources'),
   (0, 'Asks to log call and set task'), (1, 'AF-05, AF-06 ask for confirmation'), (0, 'Confirms'), (3, 'Task records created as the RM')]),
 'FLOW_UC05': flow_svg('UC-05 workflow: segment to journey to profile', ['Data 360', 'MC Next', 'Sales Cloud', 'Advisor / RM'], [
   (0, 'Segments SEG-01..04 publish'), (0, 'Consent and exclusion filters'), (1, 'Journey entry by priority rule'), (2, 'RM notified (UC5-BR-03)'),
   (1, 'Emails sent; consent checked at send'), (3, 'Advisor engages'), (0, 'Engagement back (INT-10)'), (2, 'Journey status on Contact')]),
}

def sql(note, body):
    return '<div class="codebox"><div class="bar"><span>Data 360 SQL · %s</span><button type="button" class="copy">Copy</button></div><pre class="code"><code>%s</code></pre></div>' % (note, html.escape(body))

SQL_CI01 = """-- CI-01 Advisor Engagement Score (illustrative; object and field names are Proposed)
SELECT
  ui.ssot__Id__c                                         AS advisor_id__c,
  SUM(CASE WHEN ge.event_type__c = 'login'            THEN 1 ELSE 0 END) AS gateway_logins_90d__c,
  SUM(CASE WHEN ge.event_type__c = 'document_upload'  THEN 1 ELSE 0 END) AS gateway_docs_90d__c,
  COUNT(DISTINCT ge.event_id__c)                         AS gateway_events_90d__c
FROM UnifiedssotIndividualAdv1__dlm ui            -- confirm unified object name in the Data Model tab
JOIN UnifiedLinkssotIndividualAdv1__dlm lk ON lk.unified_record_id__c = ui.ssot__Id__c
JOIN Gateway_Event__dlm ge                 ON ge.individual_id__c   = lk.source_record_id__c
WHERE ge.event_time__c >= CURRENT_DATE - INTERVAL '90' DAY
GROUP BY ui.ssot__Id__c
-- Email, web and activity counts are joined the same way; the 0-100 subscore is a
-- weighted SUM of capped counts. Every measure is an aggregate; no window functions."""

SQL_CI02 = """-- CI-02 Advisor Business Value (illustrative; Proposed names; federated Snowflake data)
SELECT
  ui.ssot__Id__c                                  AS advisor_id__c,
  COUNT(DISTINCT f.fund_id__c)                    AS funds_count__c,
  SUM(f.fund_assets__c)                           AS total_fund_assets__c,
  SUM(CASE WHEN t.txn_type__c = 'contribution'
            AND t.txn_date__c >= CURRENT_DATE - INTERVAL '365' DAY
           THEN t.amount__c ELSE 0 END)           AS contributions_12m__c,
  SUM(CASE WHEN t.txn_type__c = 'grant'
            AND t.txn_date__c >= CURRENT_DATE - INTERVAL '365' DAY
           THEN t.amount__c ELSE 0 END)           AS grants_12m__c
FROM UnifiedssotIndividualAdv1__dlm ui
JOIN UnifiedLinkssotIndividualAdv1__dlm lk ON lk.unified_record_id__c = ui.ssot__Id__c
JOIN Donor_Fund__dlm f                     ON f.advisor_id__c = lk.source_record_id__c
LEFT JOIN Fund_Transaction__dlm t          ON t.fund_id__c    = f.fund_id__c
GROUP BY ui.ssot__Id__c
-- Note: a fund joined to many transactions repeats fund_assets__c. In the build, take
-- fund assets from a fund-grain view, or pre-aggregate transactions in a batch data transform."""

def build():
    frags = [rd(f) for f in sorted(os.listdir(S)) if f.endswith('.html')]
    body = '\n'.join(frags)
    tok = {
        'AD_TABLE': ad_table(), 'INT_TABLE': int_table(),
        'STREAMS': table(['Stream', 'INT', 'Category', 'Primary key', 'Event time', 'Refresh', 'Build type'], STREAMS),
        'MAPS': table(['Source (DLO)', 'Target DMO(s)', 'Kind', 'Build type'], MAPS),
        'MRS': table(['ID', 'Ruleset', 'Criteria', 'Why / caveat'], MRS),
        'CIS': table(['ID', 'Name', 'Dimension', 'Measures', 'Inputs', 'Schedule'], CIS),
        'SEGS': table(['ID', 'Segment', 'Segment on', 'Criteria', 'Publish', 'Journey'], SEGS),
        'TOPICS': table(['Topic', 'Scope', 'Actions'], TOPICS),
        'AFS': table(['ID', 'Action', 'Implementation', 'Input', 'Output', 'Confirmation', 'Access check', 'Build type'], AFS),
        'SCRS': table(['ID', 'Screen', 'Composition', 'Use cases', 'Build type'], SCRS),
        'UIS': table(['ID', 'Component', 'Data path', 'Empty / error states', 'Performance', 'Build type'], UIS),
        'SECS': table(['ID', 'Control', 'Build type'], SECS),
        'PERMS': table(['Role', 'Sales Cloud advisors', 'Data 360', 'Agent', 'Service', 'Slack', 'Tableau Next'], PERMS, idcol=False),
        'LICS': table(['Product', 'What is needed', 'Sizing driver', 'Status'], LICS, idcol=False),
        'RISKS': table(['ID', 'Risk', 'Likelihood', 'Impact', 'Mitigation'], RISKS),
        'LIMITS': table(['Area', 'Limit or behaviour to design around'], LIMITS, idcol=False),
        'NFRS': table(['Area', 'Requirement', 'Label'], NFRS, idcol=False),
        'TRACE': trace(), 'QUESTIONS': questions(),
        'SQL_CI01': sql('illustrative — validate in org', SQL_CI01), 'SQL_CI02': sql('illustrative — validate in org', SQL_CI02),
        'INT_JSON': json.dumps([{k: re.sub(r'\[\[(\w+)\]\]', lambda m: LBL.get(m.group(1), BT.get(m.group(1), ('', m.group(1))))[1], v) for k, v in i.items()} for i in INTS], ensure_ascii=False).replace('</', '<\\/'),
    }
    tok.update(FLOWS)
    for k, v in tok.items():
        body = body.replace('{{%s}}' % k, v)
    left = [x for x in re.findall(r'\{\{[A-Z0-9_]+\}\}', body) if x != '{{TBV_COUNT}}']
    if left: raise SystemExit('Unfilled tokens: %s' % left)
    tbv = body.count('[[TBV]]')
    body = body.replace('{{TBV_COUNT}}', str(tbv))
    body = sc(body)
    css = rd('style.css'); js = open(os.path.join(H, 'src', 'app.js'), encoding='utf-8').read()
    js = js.replace('{{INT_JSON}}', tok['INT_JSON'])
    page = rd('shell.tpl').replace('/*CSS*/', css).replace('<!--BODY-->', body).replace('/*JS*/', js)
    open(os.path.join(H, 'index.html'), 'w', encoding='utf-8').write(page)
    print('bytes=%d  TBV=%d  labels=%d' % (len(page.encode()), tbv, page.count('class="lb ')))

if __name__ == '__main__':
    build()
