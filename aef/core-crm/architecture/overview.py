from helpers import table, ul, ol, kv, code, sec, L, dl, subnav, seq_svg, ART, PRIOR, U, DEMO

TITLE = 'AEF Core CRM – Solution Architecture'

HERO = '''<header>
<div class="strip"><div class="wrap"><b>''' + TITLE + '''</b><span class="ref">Reference design, not a production implementation</span><span>Version 1.0 · 18 Dec 2026</span><span>Prepared by Twopir Consulting</span><span class="tt"><button type="button" id="themeBtn" aria-pressed="false">Dark theme</button></span></div></div>
<div class="wrap hero">
<h1>One org for advisors, firms, cases and the Partner Gateway</h1>
<p class="lead">Sales Cloud, Service Cloud and Experience Cloud share one data model: advisors’ applications start on Partner Gateway, surface on the RM’s Home when they stall, become routed cases with SLAs when advisors need help, and close the loop in Pipeline Inspection and the forecast. The build is configuration first; custom work is one LWC and three Apex classes, each justified. Data 360, Agentforce and Slack appear only where they support a use case. [[REC]]</p>
<div class="verdict">
<div><b>Readiness</b>Ready for discovery validation and estimation, not for build. Phase 0 is gated by the gateway platform (AD-21), licences (AD-22) and whether Service Cloud is live (AD-11).</div>
<div><b>Decisions needed</b>AD-21 Partner Gateway as an Experience Cloud site · AD-22 Partner Community (Login) · AD-30 Customer Service (Aura) vs LWR template.</div>
<div><b>First slice</b>C1: UC-S2 + UC-X1 for Lakeside and Harbor Trust — stuck applications visible to RMs; advisors upload documents.</div>
</div>
</div>
</header>
<div id="tabsanchor"></div><nav class="toptabs" id="tabsnav" aria-label="Document tabs"><div class="scroll" role="tablist" aria-label="Clouds">%s</div></nav>
<main>'''

TABS = [('overview', 'Overview', 'end-to-end story'), ('sales', 'Sales', 'UC-S1 to S3'), ('service', 'Service', 'UC-V1 to V3'), ('experience', 'Experience', 'UC-X1 to X3'), ('shared', 'Shared', 'data, security, integration')]


def header():
    btns = ''.join('<button type="button" role="tab" id="t-%s" aria-controls="%s" aria-selected="%s" tabindex="%d">%s<small>%s</small></button>' % (i, i, 'true' if k == 0 else 'false', 0 if k == 0 else -1, n, s) for k, (i, n, s) in enumerate(TABS))
    return HERO % btns


A1 = '''<div class="grid2">
<div class="card"><h4>About this document</h4>
<dl class="kv">
<dt>Status</dt><dd><b>Reference design, not a production implementation.</b> A build-level design for estimation and discovery; every API name is Proposed and every code sample is illustrative.</dd>
<dt>Purpose</dt><dd>Turn the Core CRM requirements (9 use cases: UC-S1 to S3, UC-V1 to V3, UC-X1 to X3) into a design the delivery team can configure and build, and AEF can approve.</dd>
<dt>Audience</dt><dd>Mixed: AEF business leaders (Overview tab) and the technical team (cloud tabs, Shared tab, build cards).</dd>
<dt>Version</dt><dd>1.0 · 18 Dec 2026 · Twopir Consulting.</dd>
<dt>Client</dt><dd>American Endowment Foundation (AEF), aefonline.org — independent DAF sponsor since 1993, advisor-led model. [[KC]]</dd>
<dt>Modes</dt><dd><b>Client-specific</b> (client brief and aefonline.org) + <b>Feature-specific</b> (Sales, Service, Experience Cloud) + <b>Industry playbook (Financial Services)</b> for gaps, labelled Assumption. Builds on the Data 360 and Agentforce foundations.</dd>
<dt>Builds on</dt><dd>Reused unchanged: AD-01 to AD-20, INT-01 to INT-10, SEC-01 to SEC-13, R-01 to R-18, CI-05, DA-01, AG-01 to AG-05, KN-01 to KN-04. New here: AD-21 to AD-32, INT-11 to INT-14, SEC-14 to SEC-23, R-19 to R-30.</dd>
<dt>Reviewers (roles)</dt><dd>AEF Head of Sales · AEF RM lead · AEF Advisor Service lead · AEF Salesforce admin/IT · AEF Compliance · Twopir solution architect, Salesforce Apex/Flow developer, Experience Cloud / LWC developer, developer/reviewer/release owner. Names to be added by AEF.</dd>
</dl></div>
<div class="card"><h4>Inputs and sources</h4>
<ul>
<li>Client brief, 16 Dec 2026 (Data 360 set) and 18 Dec 2026 (this set): Accounts = advisor firms, Contacts = advisors; advisors open and manage DAF applications for their clients; systems Partner Gateway, Pardot / Marketing Cloud, Snowflake [[KC]]</li>
<li>aefonline.org pages (About, Advisors, Partner Gateway welcome, Granting guidelines) as read for the Data 360 set [[KC]]</li>
<li>Official Salesforce pages checked 18 Dec 2026 (FOUNDATION-CORE §11), linked where each feature is used; help.salesforce.com renders client-side, so “verified” means the official page content was returned by search restricted to official domains [[KC]]</li>
<li>Prior Twopir sets for AEF: Data 360 Advisor 360 Intelligence and Agentforce (decisions, IDs and fictional demo cast reused)</li>
</ul>
<p class="small">Names in this document: Data 360 (formerly Data Cloud); Pipeline Forecasting (Help’s current title for Collaborative Forecasts); Command Center for Service (formerly Omni Supervisor). People and records are the fictional demo cast (Tom Reyes, Ana Patel, Ravi Menon, Lena Park, Sarah Chen, Mark Hollis, Aisha Khan); Ana Patel is kept as an RM to match the existing demo canon [[TBV]].</p>
</div>
</div>
<div class="zone">
<p><b>Evidence labels.</b> One per substantive statement: [[KC]] stated by AEF, its website or an official Salesforce page · [[AS]] unconfirmed belief · [[PR]] what Twopir recommends AEF require · [[TBV]] confirm before relying on it · [[REC]] Twopir’s judgement.</p>
<p><b>Build types.</b> [[OOB]] standard feature, switched on · [[CFG]] declarative setup (Flow, pages, Omni-Channel, entitlements, site) · [[CUS]] code (Apex, LWC).</p>
<p class="small">Code uses placeholder API names (e.g. <code>Donor_Application__c</code> stands for AEF’s existing Donor Application object, name To Be Validated). Every sample is “illustrative — validate in org”. This page counts {{TBV_COUNT}} To Be Validated tags.</p>
</div>
<h4>Related documents</h4>
<div class="rel">''' + ''.join('<a href="%s"><b>%s</b>%s</a>' % (u, t, s) for t, s, u in ART.values()) + '''</div>
<p class="small">Foundation: ''' + ' · '.join('<a href="%s">%s</a>' % (u, t) for t, u in PRIOR) + '''</p>'''

ADS = [
 ('AD-21', 'Partner Gateway runs as an Experience Cloud site on the AEF org (Path A of AD-04).', 'Applications, cases and knowledge are already CRM records; a site on the same org needs no middleware (INT-12) and reuses sharing.', 'Keep a separate portal and integrate via REST/Composite API and the Ingestion API (Path B).', 'Current gateway platform and contract (R-03, R-19) [[TBV]]', '[[REC]]'),
 ('AD-22', 'External licence Partner Community (Login) for advisors and firm admins.', 'Advisors are AEF’s distribution partners; the licence supports roles, sharing sets and delegated admin and can later share opportunities [[KC]].', 'Customer Community Plus (same sharing model, no leads/opportunities).', 'Count, login pattern and cost with the Salesforce account team (R-20) [[TBV]]', '[[REC]]'),
 ('AD-23', 'Advisor–firm moves use Account Contact Relationships; primary firm on Contact.Account.', 'Standard, reportable, keeps history (UCS1-BR-01) [[KC]].', 'Custom junction object.', 'Enablement is manual in Account Settings; existing data load plan', '[[REC]]'),
 ('AD-24', 'Stuck (2 days) and stalled (7 days) computed in core CRM by FL-S02; Data 360 DA-01 writes the same fields when live.', 'Use cases work without Data 360 (extends AD-05); one field avoids duplicate tasks (R-12, R-22).', 'Data 360 only.', 'Thresholds with AEF operations [[TBV]]', '[[REC]]'),
 ('AD-25', 'Collaborative Forecasts on Opportunity Amount by close month, role-hierarchy rollup; Pipeline Inspection for weekly reviews.', 'Included in Enterprise Edition+; replaces spreadsheets (CH-11) [[KC]].', 'Custom report pack.', 'Forecast definition (R-26) and edition [[TBV]]', '[[REC]]'),
 ('AD-26', 'Omni-Channel skills-based routing via an Omni-Channel Flow (Route Work) on Enhanced Omni-Channel.', 'Request types need different expertise; standard Omni-Channel retires Summer ’26 [[KC]]. Also receives AG-02 hand-offs (AD-14).', 'Case assignment rules + queues.', 'Volumes and team skills (R-27) [[TBV]]', '[[REC]]'),
 ('AD-27', 'Entitlement Management with EP-01 and EP-02 and milestones.', 'SLAs visible on the case and measurable (DB-V01).', 'Case-age reports and escalation rules.', 'Business hours and targets (R-23); Simplified SLA Setup naming [[TBV]]', '[[REC]]'),
 ('AD-28', 'Application exceptions are Cases (Application Exception) linked to the Donor Application, with a firm parent case for 5+.', 'Gives exceptions an owner, SLA and routing; extends AD-11.', 'Tasks only.', 'Operations team agreement', '[[REC]]'),
 ('AD-29', 'One Lightning Knowledge base with data categories and Internal/Partner channels; the gateway help center reads the same articles.', 'One governed source (CH-14); Compliance approves once [[KC]] channels and categories verified.', 'CMS content for FAQs.', 'Compliance capacity (R-24) [[TBV]]', '[[REC]]'),
 ('AD-30', 'Site template Customer Service (Aura).', 'Out-of-the-box knowledge topics, Contact Support Form, flow components and audiences [[KC]].', 'Build Your Own (LWR) for performance if needed components exist on LWR.', 'Component availability on LWR; AEF branding needs [[TBV]]', '[[REC]]'),
 ('AD-31', 'One custom LWC (LWC-01) backed by AP-01 (with sharing, WITH USER_MODE); everything else Configuration.', 'Only the step tracker cannot be met by standard components (§8.5).', 'Standard list + record detail (no tracker).', 'Gateway UX review with advisors', '[[REC]]'),
 ('AD-32', 'Slack only for the weekly digest and swarm requests via Send Slack Message (INT-08, extends AD-09).', 'Light, no add-on licence; Slack Sales Elevate retires 1 Mar 2027 [[KC]].', 'Swarming (Service Cloud for Slack) later.', 'Slack workspace and channels [[TBV]]', '[[REC]]'),
]

STORY = [
 ('Sarah Chen starts DAP-2026-04471 for the Chen Family Foundation on Partner Gateway and stops at the Investment Policy Statement step (2 of 4).', 'UC-X1', 'gw-app_a1'),
 ('At 06:00 ET FL-S02 marks it Stuck (idle 3 days) and Tom Reyes sees it on his Home next to the $1.2M opportunity “Year-end DAF · new client”.', 'UC-S2 · UC-S1', 'home'),
 ('Sarah searches the help center, reads KA-01 and still opens Contact AEF → Case 00031207.', 'UC-X2', 'gw-contact'),
 ('FL-V02 gives it the Advisor Service – Standard entitlement; FL-V01 routes it by the Investment Policy skill to Lena Park.', 'UC-V1', 'case_c1'),
 ('Lena attaches KA-01 and runs Resolve Document Issue; first response met in 1 h 12 m.', 'UC-V3', 'article_k1'),
 ('Sarah uploads the IPS (FL-X01); the application moves to On track and Tom is notified. Stuck count: org 23 → 22; Tom’s firms 12 (Lakeside 2, Keystone 6, Northbridge 4) → 11.', 'UC-X1', 'gw-app_a1'),
 ('Tom moves o1 from Proposal to Negotiation; Ravi Menon sees the change in Pipeline Inspection and the Q4 forecast: Commit $6.0M → $7.2M, Best Case $2.1M → $0.9M ($14.4M team pipeline; quotas Tom $4.0M, Ana $5.0M).', 'UC-S2 · UC-S3', 'pipeline'),
 ('In parallel: 23 stuck applications; Harbor Trust (9) and Keystone (6) are flagged firms (5+); the 9 at Harbor Trust roll up to parent case 00031215 with milestones; Lena posts a swarm in #aef-app-ops and Ana Patel calls the Harbor trust desk.', 'UC-V2', 'case_c2'),
 ('Mark Hollis, Lakeside’s firm admin, sees his firm’s applications and approves Aisha Khan’s gateway access.', 'UC-X3', 'gw-users'),
]

SEQ_ACTORS = ['Sarah Chen (Partner Gateway)', 'Records (Donor App, Case)', 'Automation (Flows, AP-02)', 'Tom Reyes (AEF Sales)', 'Lena Park (Service Console)', 'Ravi Menon (Leadership)']
SEQ = [
 (0, 1, 'Starts DAP-2026-04471, stops at IPS', 'UC-X1'),
 (2, 1, 'FL-S02 06:00: idle 3 days = Stuck', 'UC-S2'),
 (2, 3, 'Task + RM Home list, o1 $1.2M', 'UC-S2'),
 (0, 1, 'Contact AEF → Case 00031207', 'UC-X2'),
 (2, 1, 'FL-V02 entitlement EP-01', 'UC-V1'),
 (2, 4, 'FL-V01 Route Work: Investment Policy', 'UC-V1'),
 (4, 1, 'KA-01 attached, FL-V03', 'UC-V3'),
 (4, 0, 'Public reply in My Cases', 'UC-X2'),
 (0, 1, 'Uploads IPS (FL-X01)', 'UC-X1'),
 (2, 3, 'On track; RM notified', 'UC-X1'),
 (3, 1, 'o1 → Negotiation', 'UC-S2'),
 (1, 5, 'Q4 Commit $6.0M → $7.2M', 'UC-S3'),
]

LICS = [
 ('Sales Cloud (Enterprise Edition or above)', 'UC-S1 to S3; Pipeline Inspection included in EE+', 'RMs, Head of Sales', 'AEF uses Sales Cloud [[KC]]; edition [[TBV]]'),
 ('Service Cloud user licences', 'Console, Omni-Channel, entitlements, macros (macros need a Service Cloud licence)', 'Advisor Service team', 'Whether Service Cloud is live (AD-11) [[TBV]]'),
 ('Knowledge User feature licence', 'Article authors (PS-04)', 'Knowledge authors', '[[TBV]]'),
 ('Partner Community (Login)', 'Advisors and firm admins (AD-22)', 'Active gateway users (demo canon: Lakeside 9)', 'Count and cost [[TBV]] (R-20)'),
 ('Slack (existing workspace)', 'FL-S05 digest, FL-V04 swarm', 'Sales leadership, operations', '[[TBV]]'),
 ('Einstein Activity Capture (optional)', 'INT-14', 'RMs', '[[TBV]]'),
 ('Data 360, Agentforce (existing sets)', 'Enhancements only (CI-05, DA-01, AG-01/02/03/05)', 'As in those sets', 'Unchanged'),
 ('Not needed', 'Revenue Intelligence (Pipeline flow chart), Sales Engagement add-on, Industry Service Excellence (Action Launcher), Service Cloud for Slack (later)', '—', '[[REC]]'),
]

RISKS = [
 ('R-19', 'Partner Gateway platform decision (AD-21) changes scope by an order of magnitude', 'High', 'Very high', 'Decide in discovery; Path B design kept as an option; Slice C1 starts after the decision.'),
 ('R-20', 'External licence type and count not known; cost model', 'High', 'High', 'Login-pattern analysis of current gateway users; quote both licence types.'),
 ('R-21', 'Sharing set or role misconfiguration exposes another advisor’s or firm’s applications', 'Medium', 'Very high', 'Two profiles, SS-01/SS-02, user-mode Apex, negative tests as Sarah/Kevin/Mark in every release.'),
 ('R-22', 'Duplicate stuck/stalled signals from Data 360 and Flow', 'Medium', 'Medium', 'One Stuck Status field; open-task and open-case checks (FL-S02, AP-02).'),
 ('R-23', 'Business hours and SLA targets not agreed; milestones fire wrongly', 'Medium', 'High', 'Agree EP-01/EP-02 with the Advisor Service lead before activation; versioning plan.'),
 ('R-24', 'Knowledge content not ready or not approved by Compliance at launch', 'Medium', 'High', 'Start KA-01 to KA-04 in Phase 0; launch the help center with approved articles only.'),
 ('R-25', 'Migration of existing gateway users and applications; advisor login change', 'High', 'High', 'Migration and communication plan; pilot firms (Lakeside, Harbor Trust).'),
 ('R-26', 'Forecast definition (Amount = initial contribution vs expected assets) disputed', 'Medium', 'Medium', 'Sign-off with the Head of Sales before enabling forecasts.'),
 ('R-27', 'Omni-Channel capacity and skills model wrong for real volumes', 'Medium', 'Medium', 'Use Command Center data after 2 weeks to tune capacity (6) and skills.'),
 ('R-28', 'Email-to-Case loops, spam and auto-replies', 'Medium', 'Medium', 'Auto-response rules, sender filters, monitoring of email service errors.'),
 ('R-29', 'Experience site deployment is partly manual and drifts between orgs', 'High', 'Medium', 'Post-deployment checklist (a12); site bundle in source control; drift review each release.'),
 ('R-30', 'Scheduled Flow volume and limits as applications grow', 'Low', 'Medium', 'Only open applications in scope; AP-02 constant queries; monitor; move to Batch Apex if needed.'),
]

LIMITS = [
 ('Entitlement processes', 'Up to 1,000 processes, 10 milestones each; milestones can’t be added or removed after activation (new version) [[KC]]'),
 ('Omni-Channel skills', 'Up to 10 skills per Add Skill Requirements action, 20 per work item; skills routing not for voice [[KC]]'),
 ('Path', 'Up to 5 key fields and 1,000 characters of guidance per step; ≤ 20 stages recommended [[KC]]'),
 ('Forecasts', 'Up to 4 active forecast types [[KC]]'),
 ('Console utility bar', '≤ 10 utilities recommended; no Visualforce [[KC]]'),
 ('Send Slack Message', '4,000 characters recommended; running-as-user fails if that user isn’t connected [[KC]]'),
 ('Schedule-triggered flows', 'Run once, daily or weekly; no screens; daily interview limits [[TBV]] [[KC]]'),
 ('Portal roles', 'Default 50,000; Account Role Optimization available [[KC]]'),
 ('Sharing sets', 'One per profile; no role-hierarchy rollup; licence upgrade removes assignments [[KC]]'),
 ('Self-registration', 'Not available with an Experience Builder login page [[KC]]'),
 ('Irreversible enablement', 'Email-to-Case, Lightning Knowledge, role-based external licence upgrade [[KC]]'),
 ('Apex deploys', '≥ 75% coverage and all tests passing for production [[KC]]'),
 ('Copado', '8,000 files per promotion; no mixing releases in one promotion [[KC]]'),
]

META = [
 ('Fields, record types, support processes, validation rules, formula fields', '<code>CustomField</code>, <code>RecordType</code>, <code>BusinessProcess</code>, <code>ValidationRule</code>', 'None'),
 ('Flows FL-S01 to FL-X03', '<code>Flow</code>', 'Activate versions; confirm running user and schedule time zone'),
 ('Apex AP-01 to AP-03 + tests; LWC-01', '<code>ApexClass</code>, <code>LightningComponentBundle</code>', 'Run tests in validation'),
 ('Apps, Lightning pages, Path', '<code>CustomApplication</code>, <code>FlexiPage</code>, <code>PathAssistant</code>', 'Check activation/assignments'),
 ('Permission sets and groups, profiles', '<code>PermissionSet</code>, <code>PermissionSetGroup</code>, <code>Profile</code>', 'Assign users (data)'),
 ('Queues, skills, service channel, routing config, presence', '<code>Queue</code>, <code>Skill</code>, <code>ServiceChannel</code>, <code>QueueRoutingConfig</code>, <code>ServicePresenceStatus</code>, <code>PresenceUserConfig</code>', 'Enable Enhanced Omni-Channel and skills routing first; queue members; Service Resources and skills (data)'),
 ('Entitlement processes and milestones', '<code>EntitlementProcess</code>, <code>MilestoneType</code>', 'Enable Entitlement Management; activate versions; load entitlements (data); business hours [[TBV]]'),
 ('Email-to-Case', 'Settings [[TBV]]', '<b>Manual and irreversible:</b> enable, add and verify routing address, mailbox forwarding'),
 ('Lightning Knowledge', '<code>KnowledgeSettings</code>, <code>DataCategoryGroup</code>', '<b>Manual and irreversible:</b> enable Knowledge; category visibility; articles are data'),
 ('Macros, quick text, Service Resources, entitlements, quotas', 'Data, not metadata [[TBV]] for macros/quick text', 'Data load per org'),
 ('Contacts to Multiple Accounts', 'Not Metadata API [[KC]]', '<b>Manual:</b> Account Settings before LP-01/LP-02'),
 ('Forecasts, Pipeline Inspection', '<code>ForecastingSettings</code> [[TBV]]', '<b>Manual:</b> enable forecasts, forecast users, historical trending, Pipeline Inspection'),
 ('Experience site', '<code>ExperienceBundle</code>, <code>Network</code>, <code>CustomSite</code>, <code>SharingSet</code>, <code>Audience</code> [[TBV]]', '<b>Manual:</b> publish site, guest user settings, self-registration handler, custom domain, partner account enablement (roles)'),
 ('Command Center for Service', 'Supervisor configuration [[TBV]]', '<b>Manual:</b> configure and assign supervisors'),
 ('Slack connection', 'Not metadata', '<b>Manual:</b> connect app and workspace; invite app to channels'),
 ('Reports and dashboards', '<code>Report</code>, <code>Dashboard</code>, folders', 'Folder sharing; dashboard running user'),
]

NFRS = [
 ('Performance', 'LWC-01 list renders in under 2 s at the 75th percentile for an advisor with up to 200 applications; FL-S02 completes before 07:00 ET', '[[PR]]'),
 ('Availability', 'Salesforce platform availability; no custom middleware on the critical path (AD-21)', '[[REC]]'),
 ('Security', 'SEC-14 to SEC-23; negative access tests in every release; Apex user mode', '[[PR]]'),
 ('Privacy', 'No donor PII in Slack (SEC-10); gateway shows only the advisor’s own records', '[[PR]]'),
 ('Accessibility', 'Partner Gateway pages and LWC-01 meet WCAG 2.1 AA', '[[PR]]'),
 ('Audit', 'Field history on Donor Application Status and Stuck Status, Case Status and Owner; Setup Audit Trail reviewed per release', '[[PR]]'),
 ('Scalability', 'Automation bulk-safe for 200 records per transaction; AP-02 constant query count', '[[PR]]'),
 ('Supportability', 'Every Flow has a fault path to the admin group; failed interviews reviewed weekly', '[[PR]]'),
 ('Data retention', 'Case, file and Knowledge version retention per AEF policy', '[[TBV]]'),
 ('Localisation', 'US English; US$; business hours in ET', '[[AS]]'),
 ('Browser and device', 'Lightning Experience desktop for staff; gateway responsive for desktop and mobile browsers', '[[PR]]'),
]

TRACE = [
 ('UCS1-BR-01', 'AD-23', 'INT-14', '—', 'SCR-C02, C03', 'cfg-acr, LP-01, LP-02, FL-S03', ''),
 ('UCS1-BR-02', 'AD-23', '—', '—', 'SCR-C02', 'FL-S03', 'G-01 notification type'),
 ('UCS1-BR-03', '—', 'INT-01', 'SEC-02', 'SCR-C02', 'LP-01', ''),
 ('UCS1-BR-04', 'AD-24', 'INT-06', 'SEC-02', 'SCR-C02', 'LP-01 visibility rule', ''),
 ('UCS2-BR-01', 'AD-24', 'INT-12, INT-06', '—', 'SCR-C01, C05', 'FL-S02, LP-04', 'Thresholds [[TBV]]'),
 ('UCS2-BR-02', 'AD-24', '—', '—', 'SCR-C01', 'FL-S02', ''),
 ('UCS2-BR-03', 'AD-24, AD-28', '—', '—', 'SCR-C03', 'AP-02, LP-02', ''),
 ('UCS2-BR-04', '—', 'INT-12', '—', 'SCR-C04', 'FL-S01', 'Advisor–opportunity link pattern [[TBV]]'),
 ('UCS2-BR-05', '—', '—', '—', 'SCR-C04', 'FL-S04, cfg-path', 'Custom Error element [[TBV]]'),
 ('UCS3-BR-01', 'AD-25', '—', '—', 'SCR-C07', 'cfg-forecast', ''),
 ('UCS3-BR-02', 'AD-25', '—', '—', 'SCR-C07', 'cfg-forecast', ''),
 ('UCS3-BR-03', 'AD-25', '—', 'SEC-23', 'SCR-C06, C08', 'PS-02, DB-S01', ''),
 ('UCS3-BR-04', 'AD-25, AD-32', 'INT-08', 'SEC-10', 'SCR-C06, C23', 'cfg-pi, FL-S05', ''),
 ('UCV1-BR-01', 'AD-26', 'INT-11, INT-12', '—', 'SCR-C10', 'cfg-case, cfg-e2c, FL-X02', ''),
 ('UCV1-BR-02', 'AD-26', '—', '—', 'SCR-C09, C12', 'FL-V01, Omni cards', 'G-07 30-minute alert'),
 ('UCV1-BR-03', 'AD-27', '—', '—', 'SCR-C10', 'FL-V02, EP-01', 'G-05 milestone completion; G-06 new firms'),
 ('UCV1-BR-04', '—', '—', 'SEC-21', 'SCR-C19', 'LP-07, SP-07', ''),
 ('UCV2-BR-01', 'AD-28', '—', '—', 'SCR-C11', 'AP-02, FL-S02', ''),
 ('UCV2-BR-02', 'AD-28', '—', '—', 'SCR-C11', 'AP-02', 'G-04 Case Issue Category'),
 ('UCV2-BR-03', 'AD-27', '—', '—', 'SCR-C11', 'EP-02, FL-V05', 'Flow milestone action; 14-day business hours [[TBV]]'),
 ('UCV2-BR-04', 'AD-32', 'INT-08', 'SEC-10', 'SCR-C23', 'FL-V04', ''),
 ('UCV3-BR-01', 'AD-29', '—', 'SEC-19', 'SCR-C13, C17', 'cfg-knowledge, PS-04', ''),
 ('UCV3-BR-02', 'AD-29', '—', 'SEC-19', 'SCR-C13', 'cfg-articles', 'Compliance review [[TBV]]'),
 ('UCV3-BR-03', '—', '—', '—', 'SCR-C13', 'FL-V03, cfg-case', ''),
 ('UCX1-BR-01', 'AD-21, AD-31', 'INT-12', 'SEC-14, SEC-20', 'SCR-C16', 'SS-01, AP-01, LWC-01', ''),
 ('UCX1-BR-02', 'AD-21', 'INT-12', 'SEC-18', 'SCR-C16', 'FL-X01', 'G-10 size cap and scanning'),
 ('UCX1-BR-03', 'AD-31', '—', '—', 'SCR-C16', 'LWC-01, cfg-path', ''),
 ('UCX2-BR-01', 'AD-29', '—', 'SEC-19', 'SCR-C18', 'FL-X02', 'Article-view tracking is self-reported [[TBV]]'),
 ('UCX2-BR-02', '—', '—', 'SEC-14', 'SCR-C19', 'SS-01, SP-07', 'G-11 reopen validation rule'),
 ('UCX3-BR-01', 'AD-22', '—', 'SEC-14, SEC-15', 'SCR-C20', 'SS-02, cfg-roles, RPT-X01', ''),
 ('UCX3-BR-02', 'AD-22', '—', 'SEC-17', 'SCR-C21', 'cfg-deua, cfg-profiles', 'G-02 status sync'),
 ('UCX3-BR-03', 'AD-22', '—', 'SEC-16', 'SCR-C22', 'AP-03, FL-X03, cfg-selfreg', 'G-08 CRD on User; G-09; AdvisorMatcher security review'),
]

GAPS = [
 ('G-01', 'Custom notification type “AEF RM Alert” used by FL-S03 and FL-X01', 'Add to §8 catalogue (Configuration)'),
 ('G-02', 'User-triggered flow that sets Contact Gateway Access Status to Active/Deactivated when a firm admin activates/deactivates a user', 'Add a small record-triggered flow on User'),
 ('G-03', 'Custom permission Gateway_Firm_Admin in PS-06 for AP-01 firm scope', 'Add to PS-06'),
 ('G-04', 'Issue Category on Case so AP-02 can key one parent per firm and issue', 'Add field to §8.2'),
 ('G-05', 'Milestone completion (first public reply, close) unless an auto-complete setting exists', 'Small flow, or setting [[TBV]]'),
 ('G-06', 'Entitlements for newly enabled firms; admin list of cases without entitlement', 'Flow on Partner Gateway Enabled or admin procedure'),
 ('G-07', 'Automated alert for cases unassigned more than 30 minutes in business hours', 'Command Center monitoring first; alert later'),
 ('G-08', 'CRD Number on User for the self-registration form', 'Add User field'),
 ('G-09', 'Publish Immediately platform event if AP-03 must throw after raising a review case', 'Only if returning null is not supported'),
 ('G-10', '25 MB cap and malware scanning for gateway uploads', 'Decision: ContentVersion check and/or AppExchange scanner [[TBV]]'),
 ('G-11', 'Validation rule blocking reopen of a case closed more than 14 days ago', 'Add validation rule'),
]

QS = [
 ('AEF Salesforce admin/IT', ['Is Partner Gateway already a Salesforce Experience Cloud site, or another platform? (AD-21, R-19)', 'Is Service Cloud licensed and live, with any Omni-Channel or entitlements today? (AD-11)', 'API names and status values of Donor Application, Donor Fund and their advisor/firm lookups', 'How is an advisor linked to an opportunity today (Opportunity Contact Role or lookup)?', 'Sales Cloud edition; sandboxes available; identity provider for SSO (SEC-22)', 'Real advisor service mailbox for Email-to-Case']),
 ('AEF Head of Sales / RM lead', ['Forecast definition: Amount = expected initial contribution? (UCS3-BR-01, R-26)', 'Role hierarchy and quotas per RM', 'Stuck/stalled thresholds (2 and 7 days) and the 5-per-firm flag', 'Confirm Ana Patel’s role (RM in the demo canon)']),
 ('AEF Advisor Service lead', ['Business hours, holidays and SLA targets (EP-01/EP-02)', 'Request types, skills and team capacity (R-27)', 'Who works application exceptions (Application Operations queue)?']),
 ('AEF Compliance', ['Approval of KA-01 to KA-04 and the Partner channel process (R-24)', 'File retention and malware scanning expectations (SEC-18)', 'What firm admins may see about their advisors’ applications (UCX3-BR-01)', 'MFA and session policy for external users (SEC-22)']),
 ('Salesforce account team', ['Partner Community (Login) vs Customer Community Plus pricing and login counting (AD-22)', 'Knowledge User and Service Cloud licences', 'Simplified SLA Setup and flow milestone actions in AEF’s release']),
]


def a3():
    story = '<ol class="story">' + ''.join('<li>%s <span class="chip">%s</span> <a href="%s#%s">see in demo</a></li>' % (t, u, DEMO, r) for t, u, r in STORY) + '</ol>'
    return ('<div class="dgm" id="hero-dgm"><p class="cap">Layered architecture: sources → integration → Salesforce system of action → experiences → users. Select any box to jump to its design.</p>'
            '<svg id="arch" role="group" aria-label="Layered architecture: sources, integration, Salesforce system of action, experiences, users"></svg></div>'
            '<h4>End-to-end hero story</h4>' + story + seq_svg('Hero story sequence (main thread)', SEQ_ACTORS, SEQ) +
            '<div class="grid3" style="margin-top:12px">'
            '<div class="card"><h4>Sales Cloud</h4><p>APP-01, LP-01 to LP-06, FL-S01 to FL-S05, forecasts, Pipeline Inspection, RPT-S01 to S03, DB-S01. <a href="#sales">Open Sales tab</a></p></div>'
            '<div class="card"><h4>Service Cloud</h4><p>APP-02, LP-07, Enhanced Omni-Channel, EP-01/EP-02, Knowledge, FL-V01 to FL-V05, AP-02, DB-V01. <a href="#service">Open Service tab</a></p></div>'
            '<div class="card"><h4>Experience Cloud</h4><p>APP-03, SP-01 to SP-10, SS-01/SS-02, LWC-01, AP-01, AP-03, FL-X01 to FL-X03, RPT-X01. <a href="#experience">Open Experience tab</a></p></div>'
            '</div><p class="small">Totals: 13 Flows · 3 Apex classes · 1 LWC · 3 apps · 7 Lightning pages · 10 site pages · 2 sharing sets · 2 entitlement processes · 6 permission sets + 2 groups. Custom development is 4 of these components. [[PR]]</p>')


def a10():
    return (table(['Product', 'Needed for', 'Users', 'Status'], LICS, idcol=False) +
            '<h4>Consumption estimation (no volumes are invented)</h4>'
            '<div class="formula">Partner Community (Login) usage = active gateway users × login days per month (how logins are counted [[TBV]])</div>'
            '<div class="formula">File storage per year = applications per year × documents per application × average file size</div>'
            '<div class="formula">Data storage per year = (applications + cases + tasks + case milestones) per year × storage per record [[TBV]]</div>'
            '<div class="formula">FL-S02 daily interviews = open applications (Started + In Progress) — check against the daily limit (R-30)</div>' +
            table(['Input', 'Source', 'Status'], [
                ('Active gateway users and login frequency', 'Current gateway analytics', '[[TBV]]'),
                ('Applications per year; documents per application', 'AEF operations / Snowflake', '[[TBV]]'),
                ('Advisor service requests per month by channel', 'Mailbox and phone logs', '[[TBV]]'),
                ('Service team size and hours', 'Advisor Service lead', '[[TBV]]')], idcol=False))


def a12():
    phases = ''.join('<div class="phase"><b>%s</b><div class="bar">%s</div></div>' % p for p in [
        ('Phase 0 · Foundation', 'Licences (R-20), gateway decision (AD-21), fields, permission sets, Omni-Channel / Entitlement / Knowledge enablement, site creation, DevOps pipeline (E)'),
        ('Slice C1 · first', 'UC-S2 + UC-X1 for Lakeside and Harbor Trust: stuck applications visible to RMs; advisors upload documents'),
        ('Slice C2', 'UC-V1 + UC-V3 + UC-X2: cases, routing, knowledge, help center'),
        ('Slice C3', 'UC-V2: exceptions, entitlements, swarm'),
        ('Slice C4', 'UC-S1 + UC-S3: relationships, forecasting'),
        ('Slice C5', 'UC-X3: firm workspace, delegated admin')])
    env = table(['Environment', 'Purpose', 'Type'], [
        ('DEV', 'One per developer; Flows, Apex, LWC, site changes', 'Developer sandbox [[TBV]]'),
        ('INT', 'Merge and integration of user stories', 'Developer Pro [[TBV]]'),
        ('QA', 'Functional and negative access tests (as Sarah, Kevin, Mark)', 'Partial Copy [[TBV]]'),
        ('UAT', 'AEF business testing with masked data', 'Full or Partial Copy [[TBV]]'),
        ('PROD', 'Release by validated quick deploy', 'Production')], idcol=False)
    cli = code('bash', 'Salesforce CLI · illustrative — confirm flags in the CLI help', '''# retrieve the site bundle and Core CRM metadata from DEV
sf project retrieve start --manifest manifest/core-crm.xml --target-org aef-dev
# validate against production with the Core CRM tests
sf project deploy validate --manifest manifest/core-crm.xml --test-level RunSpecifiedTests \\
  --tests ApplicationExceptionServiceTest --tests GatewayApplicationControllerTest \\
  --tests AdvisorSelfRegistrationHandlerTest --target-org aef-prod
# quick deploy the validated job in the release window
sf project deploy quick --job-id <validated-job-id> --target-org aef-prod''')
    return ('<p>Each slice ships through DEV → INT → QA → UAT → PROD in the Copado pipeline described in E · DevOps &amp; Copado. Durations are not given until AEF confirms team, licences and AD-21. [[REC]]</p>' + phases +
            '<h4>Environments</h4>' + env +
            '<h4>What deploys as metadata and what does not</h4>' + table(['Component', 'Deploys as', 'Manual post-deployment'], META, idcol=False) + cli +
            '<h4>Post-deployment checklist (each org)</h4><ol class="steps"><li>Confirm irreversible enablements were done deliberately (Email-to-Case, Knowledge) and Contacts to Multiple Accounts is on.</li><li>Enable Enhanced Omni-Channel and skills routing; check queues, members, Service Resources and skills.</li><li>Activate entitlement process versions; load entitlements; check business hours.</li><li>Activate flows; confirm schedule-triggered running user and ET schedule.</li><li>Publish Partner Gateway; check guest settings, self-registration handler, audiences, custom domain.</li><li>Assign permission sets/groups; check sharing sets and partner roles.</li><li>Connect Slack; post to a test channel.</li><li>Run the negative access tests (Sarah cannot see Kevin’s application; Mark cannot see Harbor Trust).</li></ol>')


def html():
    trace = table(['Rule', 'AD', 'INT', 'SEC', 'SCR', 'Components', 'Gap / open'], [(r[0], r[1], r[2], r[3], r[4], r[5], ('<span class="gap">%s</span>' % r[6]) if r[6] else '<span class="ok">covered</span>') for r in TRACE])
    gaps = table(['Gap', 'What is missing', 'Proposed fix'], GAPS, cls='stack gapt')
    qs = '<div class="grid2">' + ''.join('<div class="card"><h4>%s</h4><ol>%s</ol></div>' % (o, ''.join('<li>%s [[TBV]]</li>' % q for q in qq)) for o, qq in QS) + '</div>'
    verdict = '<div class="zone"><b>Readiness verdict.</b> Complete enough to estimate and to start Phase 0. Build of Slice C1 can start once AD-21 (Path A), AD-22 (licences) and the Donor Application API names are confirmed. Slice C2 also needs Service Cloud licences (AD-11) and agreed SLAs (R-23); C5 needs the self-registration decisions (G-08, G-09). [[REC]]</div>'
    o = ['<div class="tpanel" id="overview" role="tabpanel" aria-labelledby="t-overview"><div class="wrap">']
    o.append(subnav([('a1', 'a1 Document info'), ('a2', 'a2 Decisions'), ('a3', 'a3 Overall + story'), ('a10', 'a10 Licences'), ('a11', 'a11 Risks'), ('a12', 'a12 Build &amp; deploy'), ('a13', 'a13 NFRs'), ('a14', 'a14 Traceability'), ('a15', 'a15 Readiness')]))
    o.append(sec('a1', 'a1', 'Document information', 'A reference design for AEF’s core CRM on Sales, Service and Experience Cloud, extending the Data 360 and Agentforce sets without changing them.', A1))
    o.append(sec('a2', 'a2', 'Architecture decisions', 'Twelve new decisions (AD-21 to AD-32); four hinge on discovery answers, the biggest being where Partner Gateway runs.', table(['ID', 'Decision', 'Why', 'Alternative', 'Validation', 'Label'], ADS) +
                 '<p class="small">Reused decisions this set depends on: AD-04 (gateway path, resolved by AD-21), AD-05 (daily insights, extended by AD-24), AD-09 (Slack, narrowed by AD-32), AD-11 (cases for advisor requests, extended by AD-26 to AD-28), AD-14 (AG-02 hand-off lands in FL-V01). [[KC]]</p>'))
    o.append(sec('a3', 'a3', 'Overall architecture and end-to-end story', 'Five layers, one org: every use case writes to the same records, so the gateway, the console and the RM’s Home show one truth.', a3()))
    o.append(sec('a10', 'a10', 'Licences and consumption', 'Licence types are known from Salesforce documentation; counts and costs are not, so every figure is To Be Validated and estimated with AEF’s own volumes.', a10()))
    o.append(sec('a11', 'a11', 'Feasibility, limits, risks and alternatives', 'The design is feasible on standard features; the highest risks are the gateway decision (R-19), external data exposure (R-21) and migration of gateway users (R-25).',
                 table(['ID', 'Risk', 'Likelihood', 'Impact', 'Mitigation'], RISKS) + '<p class="small">Likelihood and impact are Twopir’s judgement [[REC]]. R-03 (gateway platform), R-06 (Pardot vs MC Next) and R-12 (duplicate scoring) carry over from the Data 360 set.</p><h4>Limits and behaviours to design around</h4>' + table(['Area', 'Limit or behaviour'], LIMITS, idcol=False)))
    o.append(sec('a12', 'a12', 'Build phases, environments and deployment', 'Phase 0 then five slices, C1 first; most components deploy as metadata, but enablements, site publish, entitlement versions and the Slack connection are per-org manual steps.', a12()))
    o.append(sec('a13', 'a13', 'Non-functional requirements', 'Correct access for external users matters more than speed; targets are Proposed until measured in UAT.', table(['Area', 'Requirement', 'Label'], NFRS, idcol=False)))
    o.append(sec('a14', 'a14', 'Traceability', 'All 32 business rules map to a decision and a component; 11 small gaps (G-01 to G-11) need catalogue additions or decisions.', trace + '<h4>Gaps flagged</h4>' + gaps))
    o.append(sec('a15', 'a15', 'Open questions and readiness', 'Twenty questions, grouped by who answers them, stand between this design and build.', qs + verdict))
    o.append('</div></div>')
    return ''.join(o)


FOOT = '</main><footer><div class="wrap"><p>' + TITLE + ' · Reference design, not a production implementation · Version 1.0 · 18 Dec 2026 · Prepared by Twopir Consulting. Not a commitment of Salesforce product features, which change by release; verify against official documentation before build.</p></div></footer>'
