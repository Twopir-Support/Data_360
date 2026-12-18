import html as H
from helpers import table, ul, ol, kv, code, sec, spec, L, dl, subnav, specbar, wrap

INTS = [
 {'id': 'INT-11', 'name': 'Email-to-Case', 'short': 'advisor mailbox → Case', 'dir': 'Inbound', 'pat': 'Email-to-Case On-Demand routing address; mailbox forwarding at AEF', 'uc': 'UC-V1', 'auth': 'Verified routing address; AEF mail server forwarding', 'err': 'Bounce/loop controls; unrouted cases land in the Advisor Service queue; monitor email services errors (R-28)', 'st': '[[CFG]] New · mailbox [[TBV]]', 'owner': 'AEF IT'},
 {'id': 'INT-12', 'name': 'Partner Gateway (Experience Cloud) ↔ core CRM', 'short': 'same org, no middleware', 'dir': 'Native read/write', 'pat': 'Path A (AD-21): site users read and write CRM records through sharing sets, Flows and AP-01. Path B: separate portal → Salesforce REST/Composite API for status and documents', 'uc': 'UC-X1, UC-X2, UC-X3, UC-S2, UC-V1', 'auth': 'Partner Community login (+ MFA, SEC-22); Path B would need an integration user and OAuth [[TBV]]', 'err': 'Flow fault screens; AP-01 AuraHandledException; Path B retries and idempotency [[TBV]]', 'st': '[[CFG]] New · platform [[TBV]]', 'owner': 'AEF IT + Twopir'},
 {'id': 'INT-13', 'name': 'Pardot / Account Engagement ↔ Sales Cloud', 'short': 'existing connector', 'dir': 'Bi-directional', 'pat': 'Existing connector: prospect sync, engagement history on LP-01', 'uc': 'UC-S1', 'auth': 'Connector user (existing)', 'err': 'Sync error queue in Account Engagement', 'st': '[[KC]] existing · product/edition [[TBV]] (R-06)', 'owner': 'AEF Marketing / IT'},
 {'id': 'INT-14', 'name': 'Email and calendar ↔ Sales Cloud activity', 'short': 'Einstein Activity Capture or Outlook/Gmail', 'dir': 'Inbound (activity)', 'pat': 'Einstein Activity Capture or the Outlook/Gmail integration; emails/events on the activity timeline; “Sync Email as Salesforce Activity” for reporting', 'uc': 'UC-S1 (optional)', 'auth': 'Microsoft (Graph) or Google OAuth per user', 'err': 'Capture can take up to 24 h initially; without activity sync emails can’t be reported on', 'st': '[[CFG]] New · mail platform [[TBV]]', 'owner': 'AEF IT'},
 {'id': 'INT-01', 'name': 'Sales Cloud → Data 360', 'short': 'CRM connector (existing set)', 'dir': 'Outbound to Data 360', 'pat': 'Reused unchanged; new Proposed fields are added to the existing data streams when Data 360 is live', 'uc': 'UC-S1, UC-S2 (enhancement)', 'auth': 'Data 360 CRM connector', 'err': 'Per the Data 360 set', 'st': '[[KC]] reused', 'owner': 'Data 360 set'},
 {'id': 'INT-02', 'name': 'Service Cloud → Data 360', 'short': 'Case to Data 360 (existing set)', 'dir': 'Outbound to Data 360', 'pat': 'Reused unchanged; Case record types and Request Type become available to insights', 'uc': 'UC-V1 (enhancement)', 'auth': 'Data 360 CRM connector', 'err': 'Per the Data 360 set', 'st': '[[KC]] reused', 'owner': 'Data 360 set'},
 {'id': 'INT-03', 'name': 'Partner Gateway → Data 360', 'short': 'gateway events (existing set)', 'dir': 'Outbound to Data 360', 'pat': 'With Path A the gateway events are CRM records already in INT-01; with Path B, Ingestion API (AD-04)', 'uc': 'UC-S2 (enhancement)', 'auth': 'Per the Data 360 set', 'err': 'Per the Data 360 set', 'st': '[[KC]] reused · path [[TBV]]', 'owner': 'Data 360 set'},
 {'id': 'INT-06', 'name': 'Data 360 → Sales Cloud', 'short': 'copy fields, DA-01 (existing set)', 'dir': 'Inbound to CRM', 'pat': 'CI-05 copy field on Contact (LP-01 priority section); DA-01 writes Stuck Status on Donor Application (AD-24)', 'uc': 'UC-S1, UC-S2, UC-V2 (enhancement when live)', 'auth': 'Data 360 enrichment / data action', 'err': 'FL-S02 still runs daily, so nothing depends on Data 360 being live', 'st': '[[KC]] reused', 'owner': 'Data 360 set'},
 {'id': 'INT-08', 'name': 'Salesforce ↔ Slack', 'short': 'Send Slack Message from Flow', 'dir': 'Outbound to Slack', 'pat': 'Salesforce for Slack connection; Flow core action Send Slack Message as the Slack app (FL-S05, FL-V04) (AD-32)', 'uc': 'UC-S3, UC-V2', 'auth': 'Connected Slack app and workspace; posting as app avoids per-user connection', 'err': 'Flow fault path emails the admin group; no donor data in posts (SEC-10)', 'st': '[[KC]] reused · channels [[TBV]]', 'owner': 'AEF IT'},
]

FIELDS = [
 ('Account (Firm)', 'Firm Type', '<code>Firm_Type__c</code>', 'Picklist', 'RIA, Broker-Dealer, Bank Trust, Family Office', 'LP-02, routing context'),
 ('Account (Firm)', 'Firm ID', '<code>Firm_ID__c</code>', 'Text (External ID [[TBV]])', 'AEF firm key', 'Matching, Data 360'),
 ('Account (Firm)', 'Partner Gateway Enabled', '<code>Partner_Gateway_Enabled__c</code>', 'Checkbox', '—', 'AP-03, site enablement'),
 ('Account (Firm)', 'Stuck Applications', '<code>Stuck_Applications__c</code>', 'Number(5,0)', 'Maintained by AP-02', 'LP-02, UCS2-BR-03'),
 ('Account (Firm)', 'Firm Flag', '<code>Firm_Flag__c</code>', 'Text(255)', '“9 stuck applications”', 'LP-02'),
 ('Contact (Advisor)', 'CRD Number', '<code>CRD_Number__c</code>', 'Text(10), unique [[TBV]]', 'Reuse if the Data 360 set already captures CRD (AD-02)', 'AP-03'),
 ('Contact (Advisor)', 'Partner Gateway ID', '<code>Partner_Gateway_ID__c</code>', 'Text', 'e.g. PG-118204', 'LP-01'),
 ('Contact (Advisor)', 'Gateway Access Status', '<code>Gateway_Access_Status__c</code>', 'Picklist', 'Not registered, Pending approval, Active, Deactivated', 'FL-X03, SP-09'),
 ('Contact (Advisor)', 'Advisor Since', '<code>Advisor_Since__c</code>', 'Date', '—', 'LP-01'),
 ('AccountContactRelation', 'Roles · Start Date · End Date · Is Direct', 'standard', 'Multi-select + dates + checkbox', 'Roles add Advisor, Branch Lead, Firm Admin', 'FL-S03, FL-X03'),
 ('Opportunity', 'Type', 'standard <code>Type</code>', 'Picklist', 'New Donor Fund, Multiple Donor Funds, Foundation conversion', 'FL-S01'),
 ('Opportunity', 'Donor Application', '<code>Donor_Application__c</code>', 'Lookup', '—', 'FL-S01, FL-S04, LP-03'),
 ('Donor Application', 'Application Number', 'existing [[TBV]]', 'Text / Auto Number', 'DAP-YYYY-NNNNN', 'Everywhere'),
 ('Donor Application', 'Advisor · Firm · Opportunity', 'existing or <code>Advisor__c</code>, <code>Firm__c</code>, <code>Opportunity__c</code> [[TBV]]', 'Lookups', '—', 'SS-01, SS-02, FL-S01'),
 ('Donor Application', 'Status', 'existing [[TBV]]', 'Picklist', 'Started, In Progress, Submitted, Under Review, Approved, Donor Fund Created', 'FL-S02, FL-S04'),
 ('Donor Application', 'Gateway Step', '<code>Gateway_Step__c</code>', 'Picklist', '1 Donor and fund details · 2 Investment Policy Statement · 3 Successors and grant preferences · 4 Review and submit', 'Path, LWC-01'),
 ('Donor Application', 'Last Gateway Activity', '<code>Last_Gateway_Activity__c</code>', 'Date/Time', 'Set by every gateway write', 'FL-S02, FL-X01'),
 ('Donor Application', 'Days Since Gateway Activity', '<code>Days_Since_Gateway_Activity__c</code>', 'Formula (Number)', 'FLOOR(NOW() − Last Gateway Activity), blank if none', 'FL-S02'),
 ('Donor Application', 'Stuck Status', '<code>Stuck_Status__c</code>', 'Picklist', 'On track, Stuck, Stalled', 'FL-S02, AP-02, DA-01'),
 ('Donor Application', 'Missing Item', '<code>Missing_Item__c</code>', 'Text(255)', 'e.g. Investment Policy Statement', 'LWC-01, FL-X01'),
 ('Donor Application', 'Issue Category', '<code>Issue_Category__c</code>', 'Picklist', 'Missing document, Firm paperwork, Advisor question', 'AP-02, FL-V03'),
 ('Donor Application', 'Exception Case', '<code>Exception_Case__c</code>', 'Lookup(Case)', '—', 'AP-02'),
 ('Case', 'Record types', '<code>Advisor_Service</code>, <code>Application_Exception</code>', 'Record type', '—', 'FL-V01, FL-V02'),
 ('Case', 'Request Type', '<code>Request_Type__c</code>', 'Picklist', 'Investment Policy, Application Paperwork, Fund Servicing, Grants, Access', 'FL-V01'),
 ('Case', 'Donor Application', '<code>Donor_Application__c</code>', 'Lookup', '—', 'AP-02, LP-07'),
 ('Case', 'Article Viewed Before Submit', '<code>Article_Viewed_Before_Submit__c</code>', 'Checkbox', '—', 'FL-X02'),
 ('Case', 'Resolution Reason', '<code>Resolution_Reason__c</code>', 'Picklist', 'Answered with article, Document received, Firm paperwork received, Other [[PR]]', 'FL-V03'),
 ('Knowledge', 'Record type Advisor FAQ', '<code>Advisor_FAQ</code>', 'Record type', 'Data categories + channels', 'UC-V3, UC-X2'),
]

OBJECTS = [
 ('Account (firm)', 'Standard · existing', 'Advisor firm (Known Context); partner account for the site', 'All'),
 ('Contact (advisor)', 'Standard · existing', 'Advisor; external user’s Contact', 'All'),
 ('AccountContactRelation', 'Standard · enable', 'Advisor–firm relationships with history (AD-23)', 'UC-S1, UC-X3'),
 ('Opportunity', 'Standard · existing', 'Potential new fund business; Amount = expected initial contribution', 'UC-S2, UC-S3'),
 ('Donor Application', 'Custom · existing (API name [[TBV]])', 'Gateway application DAP-YYYY-NNNNN', 'UC-S2, UC-V2, UC-X1, UC-X3'),
 ('Donor Fund', 'Custom · existing (API name [[TBV]])', 'Fund created from an approved application; read-only here', 'UC-S1, UC-X1'),
 ('Case', 'Standard · new record types', 'Advisor requests and application exceptions', 'UC-V1–V3, UC-X2'),
 ('Entitlement, Case Milestone', 'Standard · enable', 'SLA per firm and case', 'UC-V1, UC-V2'),
 ('Knowledge (Lightning Knowledge)', 'Standard · enable', 'Advisor FAQ articles', 'UC-V3, UC-X2'),
 ('ContentVersion / ContentDocumentLink', 'Standard', 'Gateway uploads on Donor Application', 'UC-X1'),
 ('User (Partner Community)', 'Standard', 'Advisor and firm admin logins', 'UC-X1–X3'),
 ('Task', 'Standard', 'RM follow-ups (UCS2-BR-02)', 'UC-S2, UC-V2'),
]


def er_svg():
    boxes = {
     'acc': (20, 20, 'Account (Firm)', ['Firm Type · Firm ID', 'Partner Gateway Enabled', 'Stuck Applications · Firm Flag']),
     'acr': (430, 20, 'AccountContactRelation', ['Roles: Advisor, Branch Lead, Firm Admin', 'Start Date · End Date · Is Direct']),
     'con': (840, 20, 'Contact (Advisor)', ['CRD Number · Partner Gateway ID', 'Gateway Access Status', 'Advisor Since']),
     'opp': (20, 240, 'Opportunity', ['Type · Amount · Close Date', 'Forecast Category', 'Donor Application (lookup)']),
     'app': (430, 220, 'Donor Application (existing)', ['Application Number · Status', 'Gateway Step · Last Gateway Activity', 'Days Since (formula) · Stuck Status', 'Missing Item · Issue Category', 'Advisor · Firm · Opportunity · Exception Case']),
     'fund': (840, 240, 'Donor Fund (existing)', ['Advisor (lookup)', 'existing fields unchanged']),
     'ent': (20, 470, 'Entitlement · Case Milestone', ['EP-01 / EP-02 per firm', 'First Response · Resolution']),
     'case': (430, 450, 'Case', ['Advisor Service · Application Exception', 'Request Type · Donor Application', 'Article Viewed · Resolution Reason', 'Parent Case (firm parent)']),
     'kn': (840, 470, 'Knowledge (Advisor FAQ)', ['Data categories · channels', 'Internal · Partner']),
    }
    W, BW = 1160, 300
    hh = lambda k: 34 + 18 * len(boxes[k][3])
    o = ['<svg class="er" viewBox="0 0 %d 640" width="%d" height="640" role="img" aria-label="Entity relationship diagram of the core CRM data model">' % (W, W)]
    def mid(k, side):
        x, y, _, _ = boxes[k]; h = hh(k)
        return {'l': (x, y + h / 2), 'r': (x + BW, y + h / 2), 't': (x + BW / 2, y), 'b': (x + BW / 2, y + h),
                'br': (x + BW - 20, y + h), 'bl': (x + 20, y + h), 'tl': (x + 40, y), 'tr': (x + BW - 40, y)}[side]
    edges = [('acc', 'r', 'acr', 'l', '1 : n'), ('con', 'l', 'acr', 'r', '1 : n'), ('acc', 'b', 'opp', 't', '1 : n'),
             ('opp', 'r', 'app', 'l', 'lookup both ways'), ('con', 'b', 'fund', 't', 'Advisor 1 : n'), ('app', 'b', 'case', 't', 'Donor Application / Exception Case'),
             ('case', 'l', 'ent', 'r', 'Entitlement'), ('case', 'r', 'kn', 'l', 'attached articles'), ('acc', 'br', 'app', 'tl', 'Firm'), ('con', 'bl', 'app', 'tr', 'Advisor')]
    for a, sa, b, sb, lab in edges:
        (x1, y1), (x2, y2) = mid(a, sa), mid(b, sb)
        o.append('<path d="M%d %d L%d %d" stroke="var(--co)" stroke-width="1.6" fill="none"/>' % (x1, y1, x2, y2))
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        o.append('<rect x="%d" y="%d" width="%d" height="18" fill="var(--bg)" opacity=".92"/>' % (mx - len(lab) * 3.3, my - 13, len(lab) * 6.6))
        o.append('<text x="%d" y="%d" font-size="12" text-anchor="middle" fill="var(--mute)">%s</text>' % (mx, my, H.escape(lab)))
    for k, (x, y, t, lines) in boxes.items():
        h = hh(k)
        o.append('<rect x="%d" y="%d" width="%d" height="%d" rx="5" fill="var(--bg)" stroke="var(--co)" stroke-width="1.5"/>' % (x, y, BW, h))
        o.append('<rect x="%d" y="%d" width="%d" height="26" rx="5" fill="var(--zone)"/>' % (x + 1, y + 1, BW - 2))
        o.append('<text x="%d" y="%d" font-size="14" font-weight="700" fill="var(--ink)">%s</text>' % (x + 10, y + 19, H.escape(t)))
        for j, ln in enumerate(lines):
            o.append('<text x="%d" y="%d" font-size="12.5" fill="var(--ink)">%s</text>' % (x + 10, y + 46 + j * 18, H.escape(ln)))
    o.append('<path d="M640 556 c0 36 50 36 50 0" stroke="var(--co)" stroke-width="1.6" fill="none"/><text x="700" y="590" font-size="12" fill="var(--mute)">ParentId (firm parent case)</text>')
    o.append('</svg>')
    return '<div class="dgm"><p class="cap">a6 · entity relationships (existing objects keep their names; new fields Proposed) · scroll sideways on small screens</p><div class="scroll">%s</div></div>' % ''.join(o)


SCRS = [
 ('SCR-C01', 'RM Home', 'LP-05: stuck applications list, tasks, key deals, RPT-S02 chart', 'UC-S2, UC-S1', 'Sales', '[[CFG]]'),
 ('SCR-C02', 'Advisor record (Sarah Chen)', 'LP-01 Dynamic Forms, Related Accounts, cases, CI-05 section', 'UC-S1', 'Sales', '[[CFG]]'),
 ('SCR-C03', 'Firm record (Lakeside; Harbor Trust)', 'LP-02 with Firm Flag', 'UC-S1, UC-S2', 'Sales', '[[CFG]]'),
 ('SCR-C04', 'Opportunity with Path (o1)', 'LP-03 Path + Related Record (application)', 'UC-S2', 'Sales', '[[CFG]]'),
 ('SCR-C05', 'Donor Application DAP-2026-04471', 'LP-04 Path on Gateway Step', 'UC-S2', 'Sales', '[[CFG]]'),
 ('SCR-C06', 'Pipeline Inspection (Ravi)', 'Standard Pipeline Inspection, shared views', 'UC-S3', 'Sales', '[[OOB]]'),
 ('SCR-C07', 'Forecasts (Ravi)', 'Collaborative Forecasts, Q4 2026', 'UC-S3', 'Sales', '[[CFG]]'),
 ('SCR-C08', 'Sales Leadership dashboard DB-S01', 'LP-06 + DB-S01', 'UC-S3', 'Sales', '[[CFG]]'),
 ('SCR-C09', 'Service Console with Omni-Channel', 'APP-02 utility bar', 'UC-V1', 'Service', '[[CFG]]'),
 ('SCR-C10', 'Case 00031207 workspace', 'LP-07: milestones, Knowledge, Actions &amp; Recommendations', 'UC-V1, UC-V3', 'Service', '[[CFG]]'),
 ('SCR-C11', 'Application Exception parent 00031215', 'LP-07 + child cases + FL-V04', 'UC-V2', 'Service', '[[CFG]]'),
 ('SCR-C12', 'Command Center for Service', 'Standard supervisor tabs', 'UC-V1, UC-V2', 'Service', '[[OOB]]'),
 ('SCR-C13', 'Knowledge article + Resolve Document Issue', 'KA-01 + FL-V03', 'UC-V3', 'Service', '[[CFG]]'),
 ('SCR-C14', 'Service dashboard DB-V01', 'Reports + dashboard', 'UC-V3', 'Service', '[[CFG]]'),
 ('SCR-C15', 'Gateway Home (Sarah)', 'SP-01', 'UC-X1', 'Experience', '[[CFG]]'),
 ('SCR-C16', 'My Applications + Application Detail with upload', 'SP-02, SP-03, LWC-01, FL-X01', 'UC-X1', 'Experience', '[[CUS]]'),
 ('SCR-C17', 'Help Center + article', 'SP-04, SP-05', 'UC-X2', 'Experience', '[[OOB]]'),
 ('SCR-C18', 'Contact AEF form', 'SP-06, FL-X02', 'UC-X2', 'Experience', '[[CFG]]'),
 ('SCR-C19', 'My Cases', 'SP-07', 'UC-X2', 'Experience', '[[OOB]]'),
 ('SCR-C20', 'Firm Workspace (Mark Hollis)', 'SP-08, RPT-X01', 'UC-X3', 'Experience', '[[CFG]]'),
 ('SCR-C21', 'Manage Advisors (approve Aisha Khan)', 'SP-09 account management', 'UC-X3', 'Experience', '[[OOB]]'),
 ('SCR-C22', 'Request Access', 'SP-10, AP-03', 'UC-X3', 'Experience', '[[CUS]]'),
 ('SCR-C23', 'Slack #aef-app-ops / #aef-sales-leadership (illustrative)', 'FL-V04, FL-S05 posts', 'UC-V2, UC-S3', 'Shared', '[[CFG]]'),
 ('SCR-C24', 'Setup (Flows, Apex, LWC, Omni, entitlements, sharing sets, permission sets, site, solution map)', 'Admin views', 'All', 'Shared', '[[OOB]]'),
]

SECS = [
 ('SEC-02', 'Reused: Data 360 access via its own permission sets; record sharing does not protect Data 360 data, so the CI-05 copy field carries FLS (PS-01 only)', 'Data 360 set', '[[CFG]]'),
 ('SEC-04', 'Reused: automation enforces user access explicitly — screen flows in user context, Apex <code>with sharing</code> + <code>WITH USER_MODE</code> (AP-01, AP-02, AP-03); AP-03’s inner <code>AdvisorMatcher</code> helper is the one reviewed <code>without sharing</code> exception', 'All', '[[CFG]] [[CUS]]'),
 ('SEC-09', 'Reused: Experience Cloud external user sharing; guest user locked down — detailed by SEC-14 to SEC-17', 'Experience', '[[CFG]]'),
 ('SEC-10', 'Reused: Slack governance — no donor PII in channels; FL-S05/FL-V04 post numbers, amounts, advisor names and issue types only', 'Sales, Service', '[[CFG]]'),
 ('SEC-14', 'Sharing sets SS-01/SS-02 per external profile; external OWD Private for Donor Application, Donor Fund, Case', 'Experience', '[[CFG]]'),
 ('SEC-15', 'External role per firm (Executive = firm admin, User = advisor); firm admins see their firm only (UCX3-BR-01)', 'Experience', '[[CFG]]'),
 ('SEC-16', 'Guest user locked down: no object access; only Login, Request Access and public pages', 'Experience', '[[CFG]]'),
 ('SEC-17', 'Delegated external user administration limited to the admin’s own firm; firm-admin rights granted by AEF only', 'Experience', '[[CFG]]'),
 ('SEC-18', 'File uploads: PDF/JPG/PNG, 25 MB (UCX1-BR-02); files shared only with the application’s advisor and AEF; size cap and malware scanning approach [[TBV]] (gap G-10)', 'Experience', '[[CFG]] [[TBV]]'),
 ('SEC-19', 'Knowledge visibility by channel and data category; Partner channel only for Compliance-approved articles', 'Service, Experience', '[[CFG]]'),
 ('SEC-20', 'Site Apex AP-01 <code>with sharing</code> + <code>WITH USER_MODE</code>; explicit advisor/firm filter; identical “not found” for unshared Ids', 'Experience', '[[CUS]]'),
 ('SEC-21', 'Internal case comments and internal fields hidden from external users (FLS + layouts); feed default “Internal users only”', 'Service, Experience', '[[CFG]]'),
 ('SEC-22', 'MFA (or SSO with MFA) for external users; session timeout per AEF policy — login policy [[TBV]]', 'Experience', '[[CFG]] [[TBV]]'),
 ('SEC-23', 'Forecast and Pipeline Inspection visibility via role hierarchy and PS-02 only', 'Sales', '[[CFG]]'),
]

ACCESS = [
 ('Account (firm)', 'Existing [[TBV]]', 'Private', 'Own firm via partner account; read', 'Own firm (read)'),
 ('Contact (advisor)', 'Existing [[TBV]]', 'Private', 'Own Contact', 'Firm’s advisors via delegated admin / account management'),
 ('Donor Application', 'Existing [[TBV]]', 'Private', 'SS-01 Advisor = User.Contact (Read)', 'SS-02 Firm = User.Account (Read)'),
 ('Donor Fund', 'Existing [[TBV]]', 'Private', 'SS-01 Advisor = User.Contact (Read)', '— (not in phase 1)'),
 ('Case', 'Private [[PR]]', 'Private', 'SS-01 Contact = User.Contact (Read/Write)', 'SS-02 Account = User.Account (Read)'),
 ('Knowledge', 'Data categories', 'Partner channel + categories', 'Read approved articles', 'Read approved articles'),
 ('Opportunity', 'Existing', 'Private', 'None in phase 1 (Partner licence allows later sharing)', 'None'),
 ('Files', 'Via parent record', 'Via parent record', 'Own uploads on own applications', 'Read on firm applications'),
]

PERMS = [
 ('PS-01', 'AEF Sales – Relationship Manager', 'Tom Reyes, Ana Patel', 'APP-01; Account/Contact/Opportunity edit (existing sharing); Donor Application read/edit (Proposed fields); Task; Cases read; CI-05 field read; Run Reports', 'Internal (Sales Cloud)'),
 ('PS-02', 'AEF Sales – Sales Leadership', 'Ravi Menon', 'PS-01 rights + forecasts (Allow Forecasting), Pipeline Inspection, Manage Dynamic Dashboards, report folders; Forecast manager in hierarchy', 'Internal (Sales Cloud)'),
 ('PS-03', 'AEF Service – Advisor Service Agent', 'Lena Park', 'APP-02; Case create/edit; Donor Application read (edit Issue Category); Knowledge read; Omni-Channel presence statuses; macros; Flow FL-V03/FL-V04 access', 'Internal (Service Cloud) [[TBV]]'),
 ('PS-04', 'AEF Service – Knowledge Author', 'AEF knowledge authors', 'Knowledge create/edit/publish (Manage Articles, archive); data category access; Knowledge User feature licence [[TBV]]', 'Internal'),
 ('PS-05', 'Partner Gateway – Advisor', 'Sarah Chen and advisors', 'Donor Application read; Donor Fund read; Case create/read/edit; Knowledge read; Apex class AP-01; flows FL-X01, FL-X02; no Opportunity', 'Partner Community (Login) [[TBV]]'),
 ('PS-06', 'Partner Gateway – Firm Admin', 'Mark Hollis and firm admins', 'PS-05 + Run Reports (RPT-X01 folder) + custom permission Gateway_Firm_Admin (gap G-03); delegated admin itself is a profile setting', 'Partner Community (Login) [[TBV]]'),
 ('PSG-01', 'AEF Relationship Manager', 'RMs', 'PS-01 + existing Data 360 / Agentforce permission sets when live', 'Group'),
 ('PSG-02', 'AEF Advisor Service', 'Advisor Service team', 'PS-03 + PS-04 as needed', 'Group'),
]


def a5():
    rows = []
    for i in INTS:
        rows.append((i['id'], i['name'], i['dir'], i['pat'], i['uc'], i['auth'], i['err'], i['owner'], i['st']))
    return ('<div class="dgm"><p class="cap">Integration map · select a box for its detail</p><svg id="intmap" role="group" aria-label="Integration map"></svg><div class="detail" id="intdet" aria-live="polite"></div></div>' +
            table(['ID', 'Integration', 'Direction', 'Pattern', 'Use cases', 'Auth / identity', 'Errors and monitoring', 'Owner', 'Status'], rows, rowid=lambda r: 'row-' + r[0]) +
            '<p>Design choice: with Path A there is no middleware between the gateway and CRM; every new integration is native or an existing connector. MuleSoft or other middleware is not proposed. [[REC]] If AD-21 lands on Path B, INT-12 becomes an API integration with its own design (R-19) [[TBV]].</p>' +
            spec('cfg-slack', 'Slack connection (INT-08) for FL-S05 and FL-V04', '[[CFG]]', [
              ('Prerequisite', 'Salesforce for Slack integrations enabled; Slack app connected to the AEF workspace (' + L('slack', 'Send Slack Message') + ') [[KC]]'),
              ('Channels', '#aef-app-ops (existing in the Agentforce set) and #aef-sales-leadership (new) — invite the app; private-channel posting depends on the action used [[KC]]'),
              ('Post as', 'Slack app, so posts don’t fail when a user isn’t connected [[KC]]'),
              ('Not used', 'Slack Sales Elevate (retires 1 Mar 2027); Swarming is a later option (AD-32) [[KC]]')],
              deploy='Not ordinary metadata: connection is per org [[KC]]', manual='Connect Slack app and workspace in each org; invite the app to channels; test post from a sandbox to a test channel', owner='AEF IT (Slack admin) with AEF Salesforce admin/IT', serves='UC-S3, UC-V2 · AD-32, SEC-10'))


def a6():
    return ('<p>Reuse first: every use case runs on objects AEF already has (Account = firm, Contact = advisor, Opportunity, Donor Application, Donor Fund) plus standard Service and Experience objects. New work is fields, record types and enablement. Existing object API names are not known, so Donor Application and Donor Fund are named descriptively; Proposed API names below are our design, not claims about AEF’s org. [[KC]] [[PR]]</p>' +
            table(['Object', 'Status', 'Role', 'Use cases'], OBJECTS, idcol=False) + er_svg() +
            '<h4>Proposed fields (FOUNDATION-CORE §8.2)</h4>' + table(['Object', 'Field', 'API name (Proposed)', 'Type', 'Values / logic', 'Used by'], FIELDS, idcol=False) +
            '<p class="small">Field history tracking Proposed on Donor Application Status, Stuck Status and Case Status for audit (a13). Large-data note: Stuck Status and Status are filter fields for FL-S02 and reports; ask Salesforce support about custom indexes only if volumes require it [[TBV]].</p>')


def a8():
    return ('<p>Screens are built from standard Lightning and Experience components; only SCR-C16 (LWC-01) and SCR-C22 (AP-03) involve code. The demo uses the same IDs. [[REC]]</p>' +
            table(['ID', 'Screen', 'Composition', 'Use cases', 'Tab', 'Build type'], SCRS) +
            '<div class="zone"><b>UI rules.</b> Plain-language gateway statuses (UCX1-BR-03); every list has an empty state; errors say what to do next; components meet WCAG 2.1 AA (a13) [[PR]]. Dynamic Forms is not available on Experience Cloud pages, so site pages use record detail/field components and LWC-01 [[KC]].</div>')


def a9():
    return (table(['ID', 'Control', 'Cloud', 'Build type'], SECS) +
            '<h4>External sharing model</h4>' + table(['Object', 'Internal OWD', 'External OWD', 'Advisor access (SS-01)', 'Firm admin access (SS-02)'], ACCESS, idcol=False) +
            '<h4>Apex and Flow access patterns</h4><ol class="steps"><li>Site reads go through AP-01: <code>with sharing</code>, <code>WITH USER_MODE</code>, explicit filter on User.ContactId / firm scope, generic not-found message (SEC-20).</li><li>Site writes go through flows: FL-X02 in user context; FL-X01 in system context only after an ownership check on {!$User.ContactId}.</li><li>Background automation (FL-S02 + AP-02) runs as a named running user with least privilege [[TBV]].</li><li>AP-03 is <code>with sharing</code>; only its inner helper <code>AdvisorMatcher</code> is <code>without sharing</code>: guest context, one exact CRD + email match, no data returned (security review). [[REC]] [[TBV]]</li><li>Record-triggered flows run in system context and touch only the fields listed in their cards.</li></ol>'
            '<h4>File security</h4>' + ul(['Files link to the Donor Application; visibility follows the record (SS-01/SS-02) [[PR]]',
                                         'Allowed types via the File Upload component’s accepted formats; 25 MB and malware scanning need a decision (gap G-10) [[TBV]]',
                                         'Guest uploads stay off (default) [[KC]]',
                                         'No public content links for gateway uploads [[PR]]']) +
            '<h4>Permission sets and groups</h4>' + table(['ID', 'Name', 'Assigned to', 'Grants', 'Licence'], PERMS) +
            '<p class="small">Permission set groups combine sets per persona; profiles stay minimal (one per external persona for sharing sets). [[REC]]</p>')


def perm_cards():
    o = []
    for pid, name, who, grants, lic in PERMS:
        o.append(spec(pid, name, '[[CFG]]', [('Assigned to', who), ('Grants', grants), ('Licence', lic)],
            deploy='<code>PermissionSetGroup</code>' if pid.startswith('PSG') else '<code>PermissionSet</code>',
            manual='Assign to users per org (assignments are data); recalculate the group after changes' if pid.startswith('PSG') else 'Assign to users per org; for PS-05/PS-06 assign via self-registration/delegated admin or profile default [[TBV]]',
            owner='AEF Salesforce admin/IT', serves={'PS-01': 'UC-S1, UC-S2', 'PS-02': 'UC-S3 · SEC-23', 'PS-03': 'UC-V1, UC-V2, UC-V3', 'PS-04': 'UC-V3 · UCV3-BR-01', 'PS-05': 'UC-X1, UC-X2 · SEC-14', 'PS-06': 'UC-X3 · SEC-17', 'PSG-01': 'UC-S1–S3', 'PSG-02': 'UC-V1–V3'}[pid]))
    return o


def html():
    o = ['<div class="tpanel" id="shared" role="tabpanel" aria-labelledby="t-shared" hidden><div class="wrap">']
    o.append('<p class="intro">What every cloud shares: integrations, one data model, the screen catalogue, security and the permission sets that tie people to all of it. [[REC]]</p>')
    o.append(subnav([('a5', 'a5 Integration'), ('a6', 'a6 Data model'), ('a8', 'a8 UI'), ('a9', 'a9 Security'), ('a16-shared', 'a16 Permission cards')]))
    o.append(sec('a5', 'a5', 'Integration architecture', 'Four new integrations (INT-11 to INT-14), all native or existing connectors; five reused from the Data 360 set without change.', a5()))
    o.append(sec('a6', 'a6', 'Data model', 'No new objects: proposed fields and record types on existing and standard objects carry all nine use cases.', a6()))
    o.append(sec('a8', 'a8', 'UI architecture', 'Twenty-four screens (SCR-C01 to SCR-C24), all standard pages and components except the gateway tracker and the access request.', a8()))
    o.append(sec('a9', 'a9', 'Security', 'External access comes from sharing sets and roles, never from page visibility; site code runs in user mode; one guest-context helper (AdvisorMatcher in AP-03) is a reviewed exception.', a9()))
    o.append(sec('a16-shared', 'a16', 'Build specification · Shared', 'Cards for PS-01 to PS-06 and PSG-01 to PSG-02.', specbar() + ''.join(perm_cards())))
    o.append('</div></div>')
    return ''.join(o)
