# -*- coding: utf-8 -*-
"""Overview tab: sections 8-19 and the summary for review."""
from common import S, T, ul, L, U, ART

# ---------------- s8 data ----------------
s8 = S('s8', '8', 'Data requirements',
 'Sixteen data domains: most already exist in AEF\'s Salesforce; the new ones are relationship roles, application tracking fields, case service levels, knowledge and gateway access.',
 T(['Domain', 'Used by', 'Source', 'Owner', 'Refresh', 'Sensitivity', 'Label'], [
  ['Firms (Account): type, firm ID, gateway enabled, stuck count, firm flag', 'UC-S1, UC-S2, UC-X3', 'Sales Cloud (existing + new fields)', 'Sales ops', 'Live', 'Internal', '@P@'],
  ['Advisors (Contact): CRD number, Partner Gateway ID, gateway access status', 'All', 'Sales Cloud (existing + new fields)', 'Sales ops', 'Live', 'Personal data', '@P@'],
  ['Advisor–firm relationships with roles and dates', 'UC-S1, UC-X3', 'Sales Cloud standard relationship object', 'RM lead', 'Live', 'Internal', '@P@'],
  ['Opportunities, stages, amounts, forecast categories, history', 'UC-S2, UC-S3', 'Sales Cloud (existing)', 'Head of Sales', 'Live; trending daily', 'Internal', '@K@'],
  ['Quotas by RM and quarter', 'UC-S3', 'Sales Cloud forecasting', 'Head of Sales', 'Quarterly', 'Internal', '@V@'],
  ['Donor applications: status, gateway step, Last Gateway Activity, stuck status, missing item, issue category', 'UC-S2, UC-V2, UC-X1, UC-X3', 'Existing custom object (name To Be Validated) + new fields', 'Advisor Service / operations', 'Live; stuck check daily', 'Confidential (donor-linked)', '@V@'],
  ['Application documents (files)', 'UC-X1, UC-V2', 'Salesforce Files', 'Operations', 'Live', 'Confidential', '@P@'],
  ['Donor funds and investment accounts (advisor-level totals)', 'UC-S1', 'Existing objects; fund data possibly from the DAF platform via Snowflake', 'Operations / finance', 'Daily', 'Confidential', '@V@'],
  ['Cases: record type, request type, origin, links, resolution reason, article viewed', 'UC-V1, UC-V2, UC-V3, UC-X2', 'Service Cloud', 'Advisor Service lead', 'Live', 'Confidential', '@P@'],
  ['Entitlements, milestones, business hours', 'UC-V1, UC-V2', 'Service Cloud', 'Advisor Service lead', 'On change', 'Internal', '@P@'],
  ['Routing: queues, skills, presence, capacity', 'UC-V1, UC-V2', 'Service Cloud Omni-Channel', 'Advisor Service lead', 'On change', 'Internal', '@P@'],
  ['Knowledge articles, data categories, channels, owners, review dates', 'UC-V3, UC-X2', 'Lightning Knowledge', 'Advisor Service lead + Compliance', 'On change; 12-month review', 'Public (Partner) / internal', '@P@'],
  ['Gateway users, external roles, access requests', 'UC-X1, UC-X2, UC-X3', 'Experience Cloud', 'AEF Salesforce admin', 'Live', 'Security-critical', '@P@'],
  ['Activities: calls, emails, meetings, tasks', 'UC-S1, UC-S2, UC-S3', 'Sales Cloud; email capture optional (INT-14)', 'RM lead', 'Live', 'Internal', '@V@'],
  ['Marketing engagement', 'UC-S1', 'Pardot / Account Engagement connector (INT-13)', 'Marketing', 'Per connector sync', 'Personal data', '@V@'],
  ['Priority score and reasons (CI-05), abandonment signal (DA-01)', 'UC-S1, UC-S2, UC-V2', 'Data 360 (enhancement when live)', 'Data steward', 'Daily / event', 'Internal', '@P@'],
 ]) + '<p class="small">No donor details are posted to Slack, and donor names appear in Salesforce only where existing access already shows them (UC1-BR-03, SEC-10). @P@</p>')

# ---------------- s9 sources ----------------
def card(n, p, d, a, c, q):
    return f'<div class="card"><h4>{n}</h4><dl class="kv"><dt>Purpose</dt><dd>{p}</dd><dt>Data for core CRM</dt><dd>{d}</dd><dt>Access</dt><dd>{a}</dd><dt>Confidence</dt><dd>{c}</dd><dt>Questions</dt><dd>{q}</dd></dl></div>'
s9 = S('s9', '9', 'Source system assessment',
 'Sales Cloud is ready to extend; the Partner Gateway platform and Service Cloud\'s live status are the two facts that most change scope.',
 '<div class="g2">' +
 card('Sales Cloud', 'System of action for firms, advisors, opportunities and activities. @K@', 'Relationships, opportunities, applications, tasks, forecasts.', 'Native. @K@', 'High', 'Donor application object name; edition (Pipeline Inspection needs Enterprise or above). @V@') +
 card('Service Cloud', 'Advisor service requests (named as a data source). @K@', 'Cases, routing, entitlements, knowledge.', 'Native, if licensed and live (AD-11). @V@', 'Medium', 'Is it live, for which requests, with how many licences? @V@') +
 card('Partner Gateway', 'Advisor registration, applications, status, notifications, paperwork (gateway.aefonline.org). @K@', 'Applications, gateway activity, uploads, cases, help, firm access.', 'Experience Cloud on the AEF org (Path A, recommended) or a separate portal integrated by API (Path B) (AD-21, INT-12). @V@', 'Low until confirmed', 'Platform, owner, user count, identity provider. @V@') +
 card('Pardot / Marketing Cloud', 'Advisor marketing. @K@', 'Engagement on the advisor page.', 'Existing connector (INT-13); product and edition not confirmed (R-06). @V@', 'Medium', 'Which product, and is the connector live? @V@') +
 card('Snowflake', 'Data warehouse. @K@', 'Fund totals for the advisor page, if not already in Salesforce.', 'Through Data 360 federation (AD-03), not by direct core CRM integration. @P@', 'Low until tables confirmed', 'Tables, grain, owner. @V@') +
 card('Email (advisor service mailbox)', 'Where advisors email AEF today. @A@', 'Cases through Email-to-Case (INT-11).', 'Forwarding to a Salesforce routing address. @P@', 'Medium', 'Mailbox address, volumes, auto-replies. @V@') +
 card('Slack', 'Collaboration. @K@', 'Weekly pipeline digest; exception swarm posts.', 'Salesforce for Slack and the Send Slack Message flow action (INT-08). @P@', 'Medium', 'Workspace, channels, members. @V@') +
 card('Data 360 (foundation set)', 'Unified profile, insights, segments and signals (designed). @P@', 'Priority score copy field (CI-05); abandonment signal (DA-01).', 'Copy-field enrichment and data action; enhancement only. @P@', 'Medium: depends on Data 360 slice 1', 'Slice 1 timeline. @V@') +
 card('Agentforce (foundation set)', 'Five agents (designed). @P@', 'None required; AG-01, AG-02, AG-03, AG-05 reuse the same records and queues.', 'Links only; no change. @K@', 'n/a', 'Build order of agents vs core CRM slices. @V@') +
 '</div>')

# ---------------- s10 capabilities ----------------
def cap(name, rows):
    r = ''.join(f'<tr><td><b>{f}</b></td><td>{w}</td><td>{uc}</td><td>{note}</td></tr>' for f, w, uc, note in rows)
    return f'<h3>{name}</h3><div class="tbl stack"><table><thead><tr><th>Feature (verified link)</th><th>What AEF needs from it</th><th>Use cases</th><th>Caveats</th></tr></thead><tbody>{r}</tbody></table></div>'

s10 = S('s10', '10', 'Salesforce capability requirements',
 'Every feature below was checked on official Salesforce, Slack or Copado pages on 18 Dec 2026 and is linked; the design avoids retiring features and paid add-ons it does not need.',
 '<div class="refbox"><b>Design consequences of the checks.</b> Design on Enhanced Omni-Channel with the Route Work action (standard Omni-Channel retires Summer \'26); Omni Supervisor is now Command Center for Service; Slack Sales Elevate retires on 1 Mar 2027 and is not used; Pipeline Inspection is included from Enterprise Edition but must be enabled and needs historical trending; Sales Engagement is an add-on and is not used; Email-to-Case and Lightning Knowledge cannot be disabled once enabled; Contacts to Multiple Accounts is enabled in Account Settings, not by deployment; the standard File Upload component is used (File Upload Enhanced is beta). @K@</div>' +
 cap('10.1 Sales Cloud', [
  (L('acr', 'Contacts to Multiple Accounts'), 'Primary firm plus other firm relationships with roles and dates. @P@', 'UC-S1, UC-X3', 'Enabled in Account Settings; turning it off deletes indirect relationships. @K@'),
  (L('df', 'Dynamic Forms') + ' and ' + L('da', 'Dynamic Actions'), 'Advisor and firm pages that show fields and actions by rule. @P@', 'UC-S1', 'Not supported on Experience Cloud pages. @K@'),
  (L('tl', 'Activity timeline'), 'Calls, emails, meetings and tasks on advisor, firm and opportunity. @P@', 'UC-S1, UC-S2', 'Tasks cannot be assigned to a queue from the timeline. @K@'),
  (L('path', 'Path'), 'Opportunity stages and donor application gateway steps with key fields and guidance. @P@', 'UC-S2', 'Up to 5 key fields and 1,000 characters of guidance per step. @K@'),
  (L('flow', 'Record-triggered and schedule-triggered flows'), 'Link applications, run the daily stuck check, handle firm changes, gate Closed Won, post the digest. @P@', 'UC-S1, UC-S2, UC-S3', 'Schedule-triggered flows run once, daily or weekly. @K@'),
  (L('pi', 'Pipeline Inspection'), 'Weekly pipeline review with changes, push counts and flags. @P@', 'UC-S3', 'Enterprise Edition and above; must be enabled; needs historical trending. The flow chart needs the Revenue Intelligence add-on (not proposed). @K@'),
  (L('fc', 'Collaborative Forecasts') + ' (' + L('fc_def', 'Pipeline Forecasting') + ')', 'Forecast on Opportunity Amount by close month with manager roll-up. @P@', 'UC-S3', 'Up to 4 active forecast types. Forecasting on a custom currency field needs Opportunity Splits. @K@'),
  (L('dash', 'Lightning dashboards') + ', ' + L('dyn', 'dynamic dashboards'), 'AEF Sales Leadership dashboard; each viewer sees their own data. @P@', 'UC-S3', 'Dynamic dashboards cannot be subscribed to. @K@'),
  (L('ap', 'Account Plans') + ' (optional)', 'Objectives for key firms such as Harbor Trust. @R@', 'UC-S1', 'Enterprise and above with Sales Cloud. @K@'),
  (L('eac', 'Einstein Activity Capture') + ' (optional)', 'Capture RM email and meetings to the timeline. @R@', 'UC-S1', 'Mail platform not known; without email-to-activity sync, captured emails are not reportable. @V@'),
  (L('se', 'Sales Engagement') + ' (not used)', 'Not needed; single-step quick cadences are available without the add-on if wanted. @R@', '—', 'Add-on licence. @K@')]) +
 cap('10.2 Service Cloud', [
  (L('omni', 'Omni-Channel skills-based routing') + ' with ' + L('route', 'Route Work') + ' (' + L('omnienh', 'Enhanced Omni-Channel') + ')', 'Route cases by request type to skills, with capacity and presence. @P@', 'UC-V1, UC-V2', 'Standard Omni-Channel retires Summer \'26; up to 10 skills per Add Skill Requirements action. @K@'),
  (L('console', 'Lightning Service Console') + ' and ' + L('util', 'utility bar'), 'AEF Service Console with Omni-Channel, History and Macros. @P@', 'UC-V1, UC-V2, UC-V3', 'Ten utilities or fewer recommended. @K@'),
  (L('e2c', 'Email-to-Case (On-Demand)'), 'Turn the advisor service mailbox into cases. @P@', 'UC-V1', 'Cannot be turned off once enabled; set Default Case Owner and Automated Case User first. @K@'),
  (L('ent', 'Entitlement Management') + ' (' + L('entbp', 'best practices') + ')', 'Two entitlement processes with first-response and resolution milestones and warning actions. @P@', 'UC-V1, UC-V2', 'Milestones cannot change after activation; new version needed. "Simplified SLA Setup" (' + L('sla', 'Help') + ') may rename these as SLA policies. @V@'),
  (L('cc', 'Command Center for Service') + ' (formerly Omni Supervisor)', 'Lead sees presence, capacity and backlog and reassigns work. @P@', 'UC-V1, UC-V2', 'Renamed in Help. @K@'),
  (L('kn', 'Lightning Knowledge'), 'One knowledge base with data categories and Internal and Partner channels. @P@', 'UC-V3, UC-X2', 'Cannot be turned off once enabled. @K@'),
  (L('macro', 'Macros') + ' and ' + L('qt', 'Quick Text'), 'Send IPS help article; request signature page; IPS next steps. @P@', 'UC-V2, UC-V3', 'Macros need a Service Cloud licence and must be shared. @K@'),
  (L('ar', 'Actions & Recommendations'), 'Guided "Resolve Document Issue" flow and macros on the case page. @P@', 'UC-V3', 'Action Launcher needs the Industry Service Excellence licence and is not used. @K@'),
  (L('swarm', 'Swarming (Service Cloud for Slack)') + ' (later)', 'Possible later replacement for the simple swarm post. @R@', 'UC-V2', 'Needs the Service Cloud for Slack app and permission sets. @K@'),
  (L('ecc', 'Einstein Case Classification') + ' (optional)', 'Suggest request type once history exists. @R@', 'UC-V1', 'Needs 400+ closed cases with values. @K@')]) +
 cap('10.3 Experience Cloud', [
  (L('tmpl', 'Customer Service template') + ' (or ' + L('lwr', 'Build Your Own (LWR)') + ')', 'Partner Gateway site with knowledge, case and flow components. @P@', 'UC-X1, UC-X2, UC-X3', 'Aura components are not supported in LWR; template choice To Be Validated (AD-30). @V@'),
  (L('lic', 'Partner Community (Login) licence') + ' (' + L('liclim', 'limits') + ')', 'Role-based external access for advisors and firm admins. @P@', 'UC-X1, UC-X2, UC-X3', 'Upgrading to a role-based licence cannot be reversed; licence type and count To Be Validated (AD-22). @V@'),
  (L('ss', 'Sharing sets') + ' (' + L('sscheat', 'sharing overview') + ')', 'Advisors see their own records; firm admins see their firm\'s. @P@', 'UC-X1, UC-X2, UC-X3', 'One sharing set per profile; access does not roll up the role hierarchy. ' + L('sg', 'Share groups') + ' do not apply to Partner Community. @K@'),
  (L('deua', 'Delegated External User Administration') + ' (' + L('acctm', 'account management') + ')', 'Firm admins approve, deactivate and reset their advisors. @P@', 'UC-X3', 'Requires the delegated admin profile permission and profile list. @K@'),
  (L('selfreg', 'Configurable self-registration'), 'Request Access with CRD number and work email matched to an existing advisor. @P@', 'UC-X3', 'Not available when the login page is an Experience Builder page; handler interface for the chosen template To Be Validated. @V@'),
  (L('csf', 'Contact Support Form') + ' and ' + L('knsite', 'Knowledge in sites'), 'Help Center, article pages and Contact AEF. @P@', 'UC-X2', 'Guests cannot attach files. @K@'),
  (L('fu', 'File Upload in screen flows') + ' (' + L('flowsite', 'flows on sites') + ')', 'Advisor uploads to an application. @P@', 'UC-X1', 'File Upload Enhanced is beta and not used. @K@'),
  (L('aud', 'Audience targeting'), 'Show Firm Workspace and Manage Advisors to firm admins only. @P@', 'UC-X3', 'Not a security control. @K@'),
  (L('guest', 'Secure guest user record access') + ' (' + L('guestbp', 'guest best practices') + ')', 'Guests see only login, Request Access and public pages. @P@', 'All Experience', 'Never grant View All, Modify All, update or delete to guests. @K@'),
  (L('login', 'Login Discovery and SSO options'), 'Advisor sign-in and possible SSO. @P@', 'UC-X1', 'SSO depends on AEF\'s identity provider, which is unknown. @V@'),
  (L('cms', 'Enhanced CMS workspaces with LWR') + ' (if LWR)', 'Branded content if the LWR alternative is chosen. @R@', 'UC-X2', 'Upgrading older LWR sites changes metadata. @K@')]) +
 cap('10.4 Supporting: Data 360, Agentforce and Slack (existing, only where they support a use case)', [
  ('Data 360 copy field (CI-05)', 'Priority score and reasons on the advisor page when live. @P@', 'UC-S1', 'Hidden when not live (UCS1-BR-04). @P@'),
  ('Data 360 data action (DA-01)', 'Real-time abandonment signal writing the same stuck fields. @P@', 'UC-S2, UC-V2', 'No duplicate tasks or cases (AD-24, R-22). @P@'),
  ('Agentforce agents AG-01, AG-02, AG-03, AG-05', 'Use the same pages, queues and fields; linked, not changed. @K@', 'UC-S1, UC-S2, UC-S3, UC-V1, UC-V2, UC-X2', 'Build order agreed with the Agentforce set. @V@'),
  (L('slack', 'Send Slack Message (Flow)'), 'Weekly pipeline digest and exception swarm posts. @P@', 'UC-S3, UC-V2', 'Running user must be connected to Slack; async path in record-triggered flows To Be Validated. @V@'),
  (L('sse', 'Slack Sales Elevate'), 'Not used: retirement announced, retires 1 Mar 2027. @K@', '—', 'Use Flow Slack actions instead. @R@')]))

# ---------------- s11 reuse ----------------
s11 = S('s11', '11', 'Existing Salesforce capability reuse',
 'Enhance before replacing: AEF already has pipelines, dashboards, automation, the gateway and two Twopir designs, and core CRM should build on all of them.',
 T(['Existing capability (Known Context)', 'Reuse in core CRM', 'Label'], [
  ['Prospecting and Opportunity pipelines', 'Keep stages; add Path guidance, the application link and the Closed Won gate (UC-S2); map stages to forecast categories (UC-S3).', '@R@'],
  ['Sales dashboards', 'Inventory them; fold the useful ones into AEF Sales Leadership; retire duplicates.', '@R@'],
  ['Advisor Relationship Management', 'Extend the advisor and firm pages rather than build new ones (UC-S1).', '@R@'],
  ['Flow and Apex automation', 'Review existing flows on Opportunity, Contact and the application object before adding new ones, to avoid two flows on one event.', '@R@'],
  ['Contact and Opportunity Next Best Action', 'Leave in place; stuck-application tasks must not duplicate a recommendation for the same application (R-12).', '@R@'],
  ['Advisor Segmentation and Scoring', 'Unchanged; the Data 360 score shows only when live.', '@R@'],
  ['Partner Gateway (application, status, notifications, paperwork)', 'Keep every function advisors use today; move them onto the AEF org if AD-21 Path A is approved.', '@V@'],
  ['Pardot / Marketing Cloud connector', 'Show engagement on the advisor page; no change to campaigns.', '@R@'],
  ['Data 360 Advisor 360 design', 'Consume CI-05 and DA-01 as enhancements; same field names for stuck status.', '@R@'],
  ['Agentforce agent designs', 'Agents read the same pages, cases and queues; AG-02 hand-offs use the same routing flow as Contact AEF.', '@R@'],
 ]))

# ---------------- s12 matrix ----------------
MX = [
 ['UC-S1', 'Advisor/firm pages, Dynamic Forms, Account Contact Relationships, activity timeline', 'Open cases related list', '—', 'CI-05 priority + reasons copy field (enhancement)', 'AG-01 panel on the page (link)', '—'],
 ['UC-S2', 'Opportunity Path, Donor Application linkage, stuck work list, Flows', '—', 'Gateway activity feeds Last Gateway Activity', 'Application Abandonment Flag / DA-01 real-time (enhancement)', 'AFA-05 "what\'s stuck" (link)', '—'],
 ['UC-S3', 'Pipeline Inspection, Collaborative Forecasts, dashboards', '—', '—', '—', 'AG-05 coaching (link)', 'Weekly pipeline digest (Flow Slack action)'],
 ['UC-V1', '—', 'Case record types, Email-to-Case, Omni-Channel skills routing, Service Console', 'Contact AEF form creates cases', '—', 'AG-02 chat handoff lands in the same queue (link)', '—'],
 ['UC-V2', 'RM tasks', 'Application Exception cases, entitlements, milestones, Omni Supervisor (Command Center)', '—', 'DA-01 can raise the same exception (enhancement)', 'AG-03 triage (link)', 'Swarm post in #aef-app-ops'],
 ['UC-V3', '—', 'Lightning Knowledge, macros, quick text, guided screen flow, service dashboard', 'Articles shown in help center', '—', '—', '—'],
 ['UC-X1', 'Opportunity progresses', '—', 'Site, My Applications (custom component), File Upload screen flow, notifications', '—', '—', '—'],
 ['UC-X2', '—', 'Cases, knowledge', 'Help center, knowledge search, Contact AEF form, My Cases', '—', 'AG-02 chat (link)', '—'],
 ['UC-X3', 'Firm (Account)', '—', 'Firm workspace, external roles, sharing sets, delegated external user administration, self-registration', '—', '—', '—'],
]
s12 = S('s12', '12', 'Use case × feature matrix',
 'Each core cloud carries its own three use cases and supports at least two others; Data 360, Agentforce and Slack add to five use cases but are required by none.',
 T(['Use case', 'Sales Cloud', 'Service Cloud', 'Experience Cloud', 'Data 360 (existing)', 'Agentforce (existing)', 'Slack (existing)'], MX, 'stack mx') + '<p class="small">"—" means no contribution; we do not force one. @R@</p>')

# ---------------- s13 KPIs ----------------
s13 = S('s13', '13', 'Business metrics and KPIs',
 'Twelve measures track the advisor experience, RM follow-through, service levels and adoption; every baseline is measured before targets are set.',
 T(['KPI', 'Definition', 'Use case', 'Source', 'Baseline', 'Owner'], [
  ['Stuck-application recovery', 'Applications flagged Stuck that are submitted within 5 business days', 'UC-S2', 'Donor application history', 'To be measured @V@', 'AEF Head of Sales'],
  ['Time to submit', 'Median days from application start to submission', 'UC-S2, UC-X1', 'Donor application', 'To be measured @V@', 'AEF Head of Sales'],
  ['Linked deals', 'Open New Donor Fund opportunities with a linked application', 'UC-S2', 'Opportunity', 'None (new) @V@', 'AEF RM lead'],
  ['Advisor page adoption', 'Weekly active RMs using the advisor page', 'UC-S1', 'Usage reports', 'To be measured @V@', 'AEF RM lead'],
  ['Forecast accuracy', 'Commit at week 4 against Closed at quarter end', 'UC-S3', 'Forecasts', 'To be measured @V@', 'AEF Head of Sales'],
  ['Pipeline hygiene', 'Open opportunities with next step and future close date', 'UC-S3', 'Pipeline Inspection', 'To be measured @V@', 'AEF Head of Sales'],
  ['Time to assign', 'Cases assigned within 30 minutes in business hours', 'UC-V1', 'Omni-Channel', 'None (new) @V@', 'AEF Advisor Service lead'],
  ['SLA compliance', 'Milestones met: first response and resolution', 'UC-V1, UC-V2', 'Entitlements', 'None (new) @V@', 'AEF Advisor Service lead'],
  ['Exception resolution', 'Application Exception cases resolved within 3 business days', 'UC-V2', 'Cases', 'None (new) @V@', 'AEF Advisor Service lead'],
  ['Knowledge use', 'Closed cases with an article attached; articles past review date', 'UC-V3', 'Knowledge, cases', 'None (new) @V@', 'AEF Advisor Service lead'],
  ['Self-service', 'Contact AEF visits ending without a case after an article view; documents uploaded through the gateway', 'UC-X1, UC-X2', 'Site analytics, cases, files', 'To be measured @V@', 'AEF Advisor Service lead'],
  ['Firm self-administration', 'Access changes made by firm admins; cross-firm findings (target 0)', 'UC-X3', 'Experience Cloud users, audit', 'None (new) @V@', 'AEF Salesforce admin/IT'],
 ]))

# ---------------- s14 security ----------------
s14 = S('s14', '14', 'Security, privacy and governance',
 'External advisors on the same org raise the stakes: each advisor sees only their own records, each firm only its own, guests see nothing, and internal notes never leave AEF.',
 '<div class="g2">' +
 '<div class="card"><h4>External access</h4><ul><li>SEC-14 Sharing sets per external profile (advisors: own records; firm admins: firm records); external sharing Private for applications, funds and cases. @P@</li><li>SEC-15 One external role per firm; firm admins see their firm only (UCX3-BR-01). @P@</li><li>SEC-16 Guest user locked down: no object access; only login, Request Access and public pages (' + L('guest', 'secure guest access') + '). @P@</li><li>SEC-17 Delegated administration limited to the admin\'s own firm; firm-admin rights granted by AEF only. @P@</li><li>SEC-22 MFA or SSO for external users; session timeout per AEF policy. @V@</li></ul></div>' +
 '<div class="card"><h4>Data protection</h4><ul><li>SEC-18 Uploads limited to PDF, JPG and PNG up to 25 MB; files shared only with the application\'s advisor and AEF; malware scanning approach To Be Validated. @V@</li><li>SEC-19 Knowledge visible by channel and data category; Partner channel only for approved articles. @P@</li><li>SEC-20 Custom gateway logic runs with the user\'s sharing and field access; no record is returned by ID without an access check. @P@</li><li>SEC-21 Internal case comments and internal fields hidden from external users. @P@</li><li>SEC-10 (reused) No donor details in Slack posts. @P@</li></ul></div>' +
 '<div class="card"><h4>Internal access</h4><ul><li>Permission sets by role: AEF Sales – Relationship Manager; AEF Sales – Sales Leadership; AEF Service – Advisor Service Agent; AEF Service – Knowledge Author; grouped for RMs and Advisor Service. @P@</li><li>SEC-23 Forecast and Pipeline Inspection visible through the role hierarchy and the Sales Leadership permission set only. @P@</li><li>Donor names appear only where existing access already shows them (UC1-BR-03). @V@</li></ul></div>' +
 '<div class="card"><h4>Governance and regulation</h4><ul><li>Articles reviewed by Compliance before publication; no investment, tax or legal advice and no charity recommendations (UCV3-BR-02). @P@</li><li>Quarterly review of firm admins and external users. @R@</li><li>Records retention for cases and emails per AEF policy. @V@</li><li>IRS sponsoring-organisation rules and any FINRA or SEC books-and-records duties of advisors\' firms: applicability To Be Validated with AEF Compliance (R-11). @V@</li></ul></div>' +
 '</div>')

# ---------------- s15 ADRC ----------------
s15 = S('s15', '15', 'Assumptions, dependencies, risks and constraints',
 'Two decisions carry most of the risk: where Partner Gateway runs and which external licence advisors get. Twelve new risks (R-19 to R-30) are tracked with mitigations.',
 '<p class="small">A-, D- and C- items are numbered within this document; R- items continue the shared risk register.</p><h3>Assumptions</h3>' + T(['ID', 'Assumption', 'Label'], [
  ['A-01', 'Partner Gateway can run as an Experience Cloud site on the AEF org (AD-21 Path A).', '@A@'],
  ['A-02', 'Service Cloud is, or will be, licensed for the Advisor Service team.', '@A@'],
  ['A-03', 'Every gateway action can update Last Gateway Activity on the application.', '@A@'],
  ['A-04', 'Advisors have a CRD number and a work email on their Contact.', '@A@'],
  ['A-05', 'AEF policy content can be turned into short, approved articles.', '@A@'],
  ['A-06', 'RMs own firms, and firm ownership defines who is notified.', '@A@']]) +
 '<h3>Dependencies</h3>' + T(['ID', 'Dependency', 'Label'], [
  ['D-01', 'Partner Gateway platform decision (AD-21) before any Experience build.', '@V@'],
  ['D-02', 'External licence type and count (AD-22) and Service Cloud licences.', '@V@'],
  ['D-03', 'AEF business hours, holidays and SLA targets for entitlements.', '@V@'],
  ['D-04', 'Compliance approval of starter articles KA-01 to KA-04.', '@P@'],
  ['D-05', 'Advisor service mailbox and forwarding for Email-to-Case.', '@V@'],
  ['D-06', 'Data 360 slice 1 only for the optional priority score and real-time signal.', '@P@']]) +
 '<h3>Risks</h3>' + T(['ID', 'Risk', 'Mitigation', 'Label'], [
  ['R-19', 'The Partner Gateway platform decision changes scope by an order of magnitude.', 'Decide in discovery; keep Path B (API integration) costed as the alternative.', '@V@'],
  ['R-20', 'External licence type and count unknown; cost unknown.', 'Model Partner Community Login against Customer Community Plus with the account team.', '@V@'],
  ['R-21', 'Sharing set or role mistakes expose another advisor\'s or firm\'s applications.', 'Negative tests per profile; quarterly access review; one sharing set per profile.', '@A@'],
  ['R-22', 'Duplicate stuck or stalled signals from Data 360 and the daily flow.', 'One set of fields; de-duplication before creating tasks or cases (AD-24).', '@A@'],
  ['R-23', 'Business hours and SLA targets not agreed; milestones fire wrongly.', 'Agree hours and targets before activation; test with business-hours calendars.', '@V@'],
  ['R-24', 'Knowledge content not ready or not approved at launch.', 'Start with four articles; Compliance review slot in the plan.', '@A@'],
  ['R-25', 'Migrating existing gateway users and applications changes how advisors log in.', 'Migration rehearsal; advisor communications; support window.', '@A@'],
  ['R-26', 'Forecast definition (initial contribution or expected assets) disputed.', 'Decide with the Head of Sales before forecasts go live.', '@V@'],
  ['R-27', 'Omni-Channel capacity and skills do not fit real volumes.', 'Measure volumes first; review capacity after 4 weeks.', '@V@'],
  ['R-28', 'Email-to-Case loops, spam and auto-replies.', 'Loop protection, filters and a test mailbox before go-live.', '@A@'],
  ['R-29', 'Experience site setup is partly manual and drifts between orgs.', 'Checklist for publish, guest and audience settings in the release process (DevOps guide).', '@A@'],
  ['R-30', 'The daily stuck check slows as open applications grow.', 'Bulk-safe logic; volume test with realistic data.', '@A@'],
  ['R-03 (inherited)', 'Partner Gateway platform unknown.', 'Same as R-19.', '@V@'],
  ['R-09 (inherited)', 'CRM activity data quality.', 'Activity timeline and optional email capture; RM lead review.', '@A@'],
  ['R-12 (inherited)', 'New logic duplicates existing NBA or scoring.', 'Inventory existing automation before build.', '@A@']]) +
 '<h3>Constraints</h3>' + T(['ID', 'Constraint', 'Label'], [
  ['C-01', 'No investment, tax or legal advice and no charity recommendations in any article or reply.', '@K@'],
  ['C-02', 'Existing Data 360 and Agentforce designs are extended, never changed.', '@K@'],
  ['C-03', 'Every use case must work on core CRM alone.', '@P@'],
  ['C-04', 'Timeline, editions and budget not given.', '@V@']]))

# ---------------- s16 questions ----------------
Q = {
 'AEF Head of Sales': ['Do you approve the nine use cases and Slice C1 as the first build?', 'Are 2 days ("stuck") and 7 days ("stalled") the right thresholds?', 'Is Opportunity Amount the expected initial contribution or the expected assets?', 'Should Closed Won wait for Submitted or for Donor Fund Created?', 'Are there quarterly quotas per RM, and who owns them?'],
 'AEF RM lead': ['Which advisor–firm roles do RMs need, and who maintains them?', 'When an advisor moves firm, does ownership move at once or after a handover?', 'What do RMs check before calling an advisor today, and where?', 'Which firms should pilot delegated administration?'],
 'AEF Advisor Service lead': ['Which request types arrive most often, in what weekly volume, through which channels?', 'What are AEF\'s service hours and holidays?', 'Are 4 business hours and 2 business days realistic targets?', 'Which issue categories does operations use for stuck applications?', 'What does the current gateway show advisors that must be kept?'],
 'AEF Salesforce admin / IT': ['Is Partner Gateway an Experience Cloud site on the AEF org today?', 'Is Service Cloud licensed, and how many users?', 'What is the donor application object called, and which automation already runs on it?', 'Which mailbox do advisors email, and which mail platform does AEF use?', 'Which identity provider would advisors use for SSO?', 'Which Slack workspace and channels may Salesforce post to?'],
 'AEF Compliance': ['Who approves knowledge articles, and how quickly?', 'May AEF staff contact an advisor firm\'s trust desk or a custodian directly?', 'How long must cases, emails and uploaded documents be kept?', 'Should the help center be visible before sign-in?', 'Who at AEF may grant firm-admin rights?'],
}
qs = ''.join(f'<div class="card qgrp"><h4>{k} <span class="pill">{len(v)}</span></h4><ol>' + ''.join(f'<li class="q">{x}</li>' for x in v) + '</ol></div>' for k, v in Q.items())
NQ = sum(len(v) for v in Q.values())
s16 = S('s16', '16', 'Stakeholder questions',
 f'{NQ} questions, grouped by who answers them. Four unblock the design: where Partner Gateway runs, the licences, the stuck thresholds and the service hours.',
 '<div class="g2">' + qs + '</div>')

# ---------------- s17 prioritisation ----------------
P = [('UC-S2 Stuck-application recovery', 5, 5, 4, 4, 'C1'), ('UC-X1 Application tracking and upload', 5, 3, 4, 2, 'C1'),
     ('UC-V1 Intake and routing', 4, 4, 3, 3, 'C2'), ('UC-V3 Knowledge-guided resolution', 4, 4, 3, 4, 'C2'), ('UC-X2 Help center and cases', 4, 3, 3, 2, 'C2'),
     ('UC-V2 Application exceptions', 4, 3, 3, 3, 'C3'), ('UC-S1 Advisor relationships', 4, 4, 4, 4, 'C4'), ('UC-S3 Pipeline and forecasting', 3, 4, 3, 4, 'C4'),
     ('UC-X3 Firm workspace and delegated admin', 3, 3, 3, 2, 'C5')]
rows = ''.join(f'<div class="barrow"><span>{n}</span><i style="width:{(v+f+d+dep)*5}%"></i><b>{v+f+d+dep}/20</b></div>' for n, v, f, d, dep, sl in P)
s17 = S('s17', '17', 'Prioritisation',
 'Start with Slice C1, stuck applications for RMs plus advisor upload, because it closes the loop on the most valuable moment, an application about to be lost, for Lakeside and Harbor Trust.',
 '<div class="prio">' + rows + '</div>' + T(['Use case', 'Value', 'Feasibility', 'Data readiness', 'Independence', 'Slice'],
  [[n, v, f, d, dep, f'<b>{sl}</b>'] for n, v, f, d, dep, sl in P])
 + '<p>Scores 1–5 (5 = best). Independence is low for Experience use cases because they wait on AD-21 and AD-22. Twopir\'s initial judgement, to be re-scored with AEF. @R@</p>'
 + '<p>Slice C1 is the thin first slice even though UC-S1 scores well: UC-S2 alone tells RMs what is stuck, but only UC-X1 lets the advisor fix it, so the two together prove the "one set of records" idea end to end. @R@</p>'
 + '<h3>Recommended sequence</h3><ol class="steps vert">'
 + '<li>Phase 0 · Foundation: licences (R-20), gateway decision (AD-21), data model fields, permission sets, Omni-Channel, entitlement and Knowledge enablement, site creation, DevOps pipeline</li><li class="d">Slice C1 · UC-S2 + UC-X1 for Lakeside and Harbor Trust</li><li>Slice C2 · UC-V1 + UC-V3 + UC-X2: cases, routing, knowledge, help center</li><li>Slice C3 · UC-V2: exceptions, entitlements, swarm</li><li>Slice C4 · UC-S1 + UC-S3: relationships, forecasting</li><li>Slice C5 · UC-X3: firm workspace, delegated admin</li></ol><p>@R@</p>')

# ---------------- s18 scope ----------------
s18 = S('s18', '18', 'Scope and out of scope',
 'In scope: nine core CRM use cases for AEF staff, advisors and firm admins. Out of scope: donor-facing tools, the DAF administration platform and any change to the Data 360 or Agentforce designs.',
 '''<div class="g2"><div class="card line" style="--c:var(--vio)"><h4>In scope</h4><ul>
<li>UC-S1 to UC-S3 in the AEF Sales app, including Pipeline Inspection and Forecasts. @P@</li>
<li>UC-V1 to UC-V3 in the AEF Service Console, including Email-to-Case, Omni-Channel, entitlements and Knowledge. @P@</li>
<li>UC-X1 to UC-X3 on Partner Gateway as an Experience Cloud site (subject to AD-21). @V@</li>
<li>Slack posts for the weekly digest and exception swarms. @P@</li>
<li>Migration of gateway users and open applications if Path A is chosen. @V@</li>
<li>Data 360 and Agentforce touchpoints as links and enhancements only. @P@</li></ul></div>
<div class="card line" style="--c:var(--red)"><h4>Out of scope</h4><ul>
<li>Donor-facing portals (AEF DAF Platform, DonorCentral). @K@</li>
<li>The DAF administration platform and the Snowflake pipeline. @P@</li>
<li>Changes to Data 360 or Agentforce designs, IDs or behaviour. @K@</li>
<li>Marketing campaigns and journeys (Data 360 set, UC-05). @P@</li>
<li>Voice channels, Sales Engagement cadences, Revenue Intelligence and Slack Sales Elevate. @R@</li>
<li>Application approval decisions; these stay with AEF operations. @P@</li>
<li>MuleSoft. @P@</li></ul></div></div>''')

# ---------------- s19 next steps ----------------
s19 = S('s19', '19', 'Recommended next steps',
 'Validate the use cases and the two big decisions with AEF, measure baselines, then architect and build Slice C1.',
 T(['Step', 'What', 'Owner', 'Output'], [
  ['1 · Validate', 'Review this document; answer section 16; measure request volumes, stuck durations and pipeline review effort.', 'AEF Head of Sales + Twopir', 'Confirmed use cases, rules and baselines'],
  ['2 · Decide', 'Decide where Partner Gateway runs (AD-21) and the external licence (AD-22); confirm Service Cloud licences.', 'AEF Salesforce admin/IT + Salesforce account team', 'Decision record and licence statement'],
  ['3 · Agree service levels', 'Agree business hours, SLA targets and issue categories; name knowledge authors and approvers.', 'AEF Advisor Service lead + Compliance', 'Approved SLAs and knowledge plan'],
  ['4 · Architect', 'Finalise the Core CRM Solution Architecture for Phase 0 and Slice C1.', 'Twopir solution architect + AEF IT', 'Approved architecture'],
  ['5 · Demo and build', 'Walk stakeholders through the demo; build Slice C1 for Lakeside and Harbor Trust; measure stuck-application recovery.', 'Twopir delivery team + AEF RM lead', 'Live Slice C1 and first metrics'],
 ]) + f'<p>See the <a href="{ART["issues"]}">Potential Implementation Issues</a> and the <a href="{ART["devops"]}">DevOps & Copado guide</a> for delivery risks and the release path. @R@</p>')

REST = [s8, s9, s10, s11, s12, s13, s14, s15, s16, s17, s18, s19]

SUMMARY = '''<section class="s verdict" id="summary" data-n="✓" data-t="Summary for review"><h2><span class="n">✓</span>Summary for review</h2>
<p><b>Readiness verdict:</b> Ready for discovery validation, not yet ready for build. The nine use cases are coherent, mostly configuration and consistent with the Data 360 and Agentforce designs. Sales use cases can start once the application object and thresholds are confirmed; Service use cases need licences and business hours; Experience use cases wait on the Partner Gateway platform and licence decisions. @R@</p>
<dl class="kv"><dt>Use cases</dt><dd>9 (3 Sales, 3 Service, 3 Experience); ''' + '{{NBR}}' + ''' business rules; user screens SCR-C01 to SCR-C23 referenced (SCR-C24 Setup is in the architecture), 15 of them clickable here</dd>
<dt>Open items</dt><dd>{{TBV}} statements labelled To Be Validated; ''' + str(NQ) + ''' stakeholder questions</dd>
<dt>Recommended first slice</dt><dd>Slice C1: UC-S2 + UC-X1 for Lakeside Wealth Partners and Harbor Trust Private Client</dd>
<dt>Biggest decisions</dt><dd>AD-21 Partner Gateway platform · AD-22 external licence · Service Cloud licences and business hours</dd>
<dt>Reviewers (by role)</dt><dd>AEF Head of Sales (approver) · RM lead · Advisor Service lead · Salesforce admin / IT · Compliance · Twopir solution architect</dd></dl>
<p class="small">Reference design, not a production implementation.</p>
</section>'''
