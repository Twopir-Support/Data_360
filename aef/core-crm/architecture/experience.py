from helpers import table, ul, ol, kv, code, sec, spec, flow, L, dl, subnav, specbar, ISSUES
from parts import feat_table, uc
from exp_code import AP01, AP01T, AP03, LWCJS, LWCHTML, LWCMETA

OWN_EXP = 'Twopir Experience Cloud / LWC developer; AEF Salesforce admin/IT for per-org steps'
OWN_DEV = 'Twopir Salesforce Apex/Flow developer; reviewed by the Twopir developer/reviewer'
DEP_FLOW = '<code>Flow</code> (flow definition + active version)'
DEP_SITE = '<code>ExperienceBundle</code> (pages, routes, components), <code>Network</code>, <code>CustomSite</code>'

FEATS = [
 ('Experience Cloud site on the AEF org (' + L('tmpl', 'Customer Service template, Aura') + ')', 'Partner Gateway as APP-03, same org as CRM (AD-21, AD-30); Build Your Own (LWR) alternative', 'UC-X1, UC-X2, UC-X3', '[[CFG]]', '[[KC]] templates verified; platform decision [[TBV]] (R-19)'),
 (L('lic', 'Partner Community (Login)') + ' licence', 'Advisors and firm admins; roles, sharing sets, delegated admin (AD-22)', 'All Experience', '[[CFG]]', '[[KC]] ' + L('lic_lim', 'limitations') + ' verified; count and cost [[TBV]] (R-20)'),
 (L('ss', 'Sharing sets'), 'SS-01 advisor’s own records; SS-02 firm admin’s firm records (SEC-14)', 'UC-X1, UC-X2, UC-X3', '[[CFG]]', '[[KC]] verified; one per profile; no role-hierarchy rollup'),
 ('External roles and account role settings', 'One role per firm (Executive = firm admin, User = advisor) (SEC-15)', 'UC-X3', '[[CFG]]', '[[KC]] default 50,000 portal roles; Account Role Optimization available'),
 (L('deua', 'Delegated External User Administration') + ' / ' + L('acctmgmt', 'account management'), 'Mark Hollis approves and manages Lakeside advisors (SEC-17)', 'UC-X3', '[[CFG]]', '[[KC]] verified'),
 (L('selfreg', 'Configurable self-registration') + ' + ' + L('selfreg_apex', 'Auth.ConfigurableSelfRegHandler'), 'Request Access (SP-10) with AP-03 matching CRD + email (UCX3-BR-03)', 'UC-X3', '[[CUS]]', '[[KC]] verified; not available with an Experience Builder login page'),
 (L('fu', 'File Upload screen component') + ' in a ' + L('flow_site', 'flow on the site'), 'FL-X01 document upload on SP-03', 'UC-X1', '[[CFG]]', '[[KC]] verified; File Upload Enhanced is beta, not used'),
 (L('kn_site', 'Knowledge in sites') + ' (topics from data categories), ' + L('csf', 'Contact Support Form / Case Deflection'), 'SP-04 Help Center, SP-05 Article; FL-X02 used instead of the standard form for article suggestions and record type', 'UC-X2', '[[CFG]]', '[[KC]] verified'),
 (L('aud', 'Audience targeting') + ' (' + L('aud_cmp', 'components') + ')', 'Firm Admins audience shows SP-08/SP-09 navigation — not a security control', 'UC-X3', '[[CFG]]', '[[KC]] verified'),
 (L('guest', 'Secure guest user record access'), 'Guest OWD Private; no object read (SEC-16)', 'All', '[[OOB]]', '[[KC]] always on; ' + L('guest_bp', 'best practices')),
 (L('login', 'Login Discovery') + ' and ' + L('login_cfg', 'login page SSO options'), 'Advisor login with MFA; SSO only if AEF has an identity provider (SEC-22)', 'All', '[[CFG]]', '[[KC]] page types; SSO button on Login Discovery [[TBV]]'),
 ('Custom LWC on the site (LWC-01) with Apex AP-01', 'Application step tracker with missing items (AD-31)', 'UC-X1, UC-X3', '[[CUS]]', '[[REC]]'),
 ('Not used: ' + L('sg', 'Share groups') + '; ' + L('cms', 'enhanced LWR / CMS') + ' only if AD-30 switches to LWR', 'Share groups apply only to high-volume Customer Community users', '—', '—', '[[KC]] verified'),
]

UCS = [
{'id': 'UC-X1', 'name': 'Advisor application tracking and document upload on Partner Gateway',
 'head': [('Users', 'Advisors: Sarah Chen (Lakeside)'), ('Challenges', 'CH-15, CH-04'), ('Rules', 'UCX1-BR-01 to UCX1-BR-03'), ('Process', 'P-03 fund application')],
 'objective': 'Let advisors see only their own applications (UCX1-BR-01) with plain-language status (UCX1-BR-03), see what is missing at which of the 4 steps, and upload documents that update Last Gateway Activity and notify the RM (UCX1-BR-02). Hero moment: Sarah signs in, opens DAP-2026-04471 (step 2 of 4, IPS missing), uploads the IPS; status and Tom’s work list update. [[PR]]',
 'products': [('Experience Cloud site APP-03, SP-02, SP-03', 'Advisor pages', '[[CFG]]'),
              ('LWC-01 gatewayApplicationTracker + AP-01', 'Step tracker, missing items, upload button (AD-31)', '[[CUS]]'),
              ('FL-X01 with File Upload', 'Upload and status update', '[[CFG]]'),
              ('SS-01 sharing set, PS-05', 'Own-records access (SEC-14)', '[[CFG]]'),
              ('Sales Cloud: Donor Application, Opportunity', 'Status feeds UC-S2', '[[CFG]]')],
 'data': ['Donor Application (read via SS-01): Application Number, Status, Gateway Step, Missing Item, Last Gateway Activity [[PR]]',
          'Files: ContentVersion / ContentDocumentLink to the application; PDF, JPG, PNG up to 25 MB (UCX1-BR-02) [[PR]]',
          'External OWD Private for Donor Application, Donor Fund, Case [[PR]]'],
 'processing': ['AP-01 returns the advisor’s applications (WITH USER_MODE + explicit advisor filter).',
                'FL-X01 checks ownership, accepts the file, writes Last Gateway Activity, clears Missing Item, sets Stuck Status On track and notifies the RM.',
                'File type is enforced by the component’s accepted formats; the 25 MB cap and malware scanning are not enforced by the component (gap G-10, SEC-18) [[TBV]].'],
 'ints': 'INT-12 native (same org). If Path B: INT-12 REST/Composite API for status and documents [[TBV]]. INT-03 (gateway events to Data 360) is fed by the same records.',
 'ui': 'SCR-C15 Gateway Home; SCR-C16 My Applications + Application Detail with upload.',
 'deps': ['AD-21 decision (Path A) [[TBV]]; Partner Community licences [[TBV]]',
          'Gateway users exist as Contacts with users (migration R-25) [[TBV]]',
          'PS-05 Partner Gateway – Advisor; Gateway Advisor profile; SS-01'],
 'std': [('Site, pages, navigation, File Upload in Flow', 'Experience Builder', '[[CFG]]'),
         ('LWC-01 + AP-01', 'SP-02, SP-03', '[[CUS]]'),
         ('Why custom: standard list and record components can’t show the 4-step tracker with missing items for external users in one view (§8.5)', 'AD-31', '[[REC]]')],
 'steps': ['Decide AD-21/AD-22; enable Experience Cloud (Digital Experiences) and create the site from the Customer Service template.',
           'Create Gateway Advisor profile, PS-05, SS-01; set external OWD Private.',
           'Build AP-01 + test class; build LWC-01; place on SP-02 and SP-03.',
           'Build FL-X01; enable it for the site; add the Flow to SP-03.',
           'Test as Sarah Chen and as Kevin Doyle: each sees only their own applications.'],
 'flow': ('UC-X1 · advisor uploads the IPS', ['Sarah Chen (site)', 'Salesforce', 'Tom Reyes'],
          [(0, 'Signs in, opens My Applications'), (1, 'AP-01 returns own apps'), (0, 'DAP-2026-04471 step 2 of 4'), (0, 'Upload document (FL-X01)'), (1, 'Activity + On track'), (2, 'Notified; list updates')]),
 'demo': dl('gw', 'Gateway Home') + ', ' + dl('gw-apps', 'My Applications') + ', ' + dl('gw-app_a1', 'Application Detail'),
 'issues': '<a href="%s">Potential Problems register (filter: Experience)</a>' % ISSUES},
{'id': 'UC-X2', 'name': 'Advisor help center and case self-service',
 'head': [('Users', 'Advisors: Sarah Chen'), ('Challenges', 'CH-14, CH-15, CH-12'), ('Rules', 'UCX2-BR-01, UCX2-BR-02 (+ UCV1-BR-04)'), ('Process', 'P-05 ongoing servicing')],
 'objective': 'Let advisors find answers in the same knowledge base the service team uses, suggest articles before a case is raised (UCX2-BR-01), and follow, comment on and close their own cases (UCX2-BR-02) without seeing internal comments (UCV1-BR-04). Hero moment: Sarah searches “investment policy”, reads the article, still needs help and submits Contact AEF → Case 00031207; she follows it under My Cases. [[PR]]',
 'products': [('SP-04 Help Center, SP-05 Article', 'Knowledge search by topic/data category', '[[CFG]]'),
              ('FL-X02 Gateway – Contact AEF on SP-06', 'Suggest articles, create case', '[[CFG]]'),
              ('SP-07 My Cases (Case list + Case Detail)', 'Follow, comment, close', '[[CFG]]'),
              ('Service Cloud routing FL-V01/FL-V02', 'Same path as every case', '[[CFG]]'),
              ('Agentforce AG-02 chat (existing set)', 'Link only', '[[CFG]]')],
 'data': ['Knowledge: Partner channel articles only (SEC-19) [[PR]]',
          'Case via SS-01 (Case.Contact = User.Contact, Read/Write) [[PR]]',
          'Case Article Viewed Before Submit [[PR]]'],
 'processing': ['FL-X02 maps Request Type to keywords and lists up to 3 published Partner-channel articles; records whether the advisor read one.',
                'The case is created as the advisor; FL-V02 and FL-V01 take over.',
                'Reopen rule: closed more than 14 days → new case (UCX2-BR-02); enforced by a validation rule not in the catalogue (gap G-11).'],
 'ints': 'INT-12 native. No external system.',
 'ui': 'SCR-C17 Help Center + article; SCR-C18 Contact AEF form; SCR-C19 My Cases.',
 'deps': ['Knowledge enabled with Partner channel articles approved (R-24) [[TBV]]',
          'Data category visibility for Gateway profiles; topics mapped from data categories (Aura) [[KC]]',
          'Case feed visibility default Internal users only (SEC-21)'],
 'std': [('Knowledge components, Case list/detail, Flow component', 'Customer Service template', '[[OOB]]'),
         ('FL-X02', 'Screen flow', '[[CFG]]'),
         ('Custom code', 'None', '—')],
 'steps': ['Map topics to data categories; build SP-04 and SP-05.',
           'Build FL-X02 and place on SP-06 (also reachable from the Help Center).',
           'Configure SP-07 list views (My open cases, My closed cases) and Case Detail with public comments and attachments.',
           'Hide internal fields on the Gateway layouts; test as Sarah that internal comments never show.'],
 'flow': ('UC-X2 · help first, then a case', ['Sarah Chen (site)', 'Salesforce', 'Lena Park'],
          [(0, 'Searches investment policy'), (0, 'Reads KA-01'), (0, 'Contact AEF (FL-X02)'), (1, 'Case 00031207 + entitlement'), (2, 'Routed; replies'), (0, 'Follows in My Cases')]),
 'demo': dl('gw-help', 'Help Center') + ', ' + dl('gw-article_k1', 'article KA-01') + ', ' + dl('gw-contact', 'Contact AEF') + ', ' + dl('gw-cases', 'My Cases') + ', ' + dl('gw-case_c1', 'Case 00031207 on the site'),
 'issues': '<a href="%s">Potential Problems register (filter: Experience)</a>' % ISSUES},
{'id': 'UC-X3', 'name': 'Firm workspace and delegated advisor administration',
 'head': [('Users', 'Firm admins: Mark Hollis (Lakeside)'), ('Challenges', 'CH-16, CH-15'), ('Rules', 'UCX3-BR-01 to UCX3-BR-03'), ('Process', 'P-07 gateway access and firm administration')],
 'objective': 'Give each firm admin a read-only view of all their firm’s applications and cases (UCX3-BR-01), let them approve, deactivate and reset access for their own advisors but not grant firm-admin rights (UCX3-BR-02), and only let advisors self-register when CRD and work email match an existing Contact (UCX3-BR-03). Hero moment: Mark Hollis sees Lakeside’s applications and approves Aisha Khan’s Partner Gateway access request. [[PR]]',
 'products': [('SP-08 Firm Workspace (list views, RPT-X01 chart)', 'Firm view', '[[CFG]]'),
              ('SP-09 Manage Advisors (account management)', 'Delegated admin (SEC-17)', '[[CFG]]'),
              ('SP-10 Request Access + AP-03', 'Self-registration with match', '[[CUS]]'),
              ('FL-X03 Gateway – Access Request Review', 'Routes requests to the firm admin or AEF', '[[CFG]]'),
              ('SS-02, external roles, audience Firm Admins, PS-06', 'Firm-scoped access (SEC-14, SEC-15)', '[[CFG]]')],
 'data': ['Contact: CRD Number, Gateway Access Status (Not registered, Pending approval, Active, Deactivated) [[PR]]',
          'Account Contact Relationship Roles include Firm Admin [[PR]]',
          'Canon: Lakeside gateway users 9; Aisha Khan Pending approval → Active [[AS]]'],
 'processing': ['AP-03 (with sharing, via its without-sharing AdvisorMatcher helper) matches exactly one Contact (CRD + email) at a Partner Gateway Enabled firm, creates the user inactive and sets Pending approval; otherwise opens an Access case for AEF.',
                'FL-X03 emails the firm admin(s) with a link to SP-09, or opens an Access case when the firm has no admin.',
                'Mark activates Aisha in SP-09; Contact status sync to Active needs a User-triggered flow (gap G-02).',
                'Firm admin rights (Gateway Firm Admin profile) are granted by AEF only, because Delegated External User Profiles lists only Gateway Advisor (UCX3-BR-02).'],
 'ints': 'INT-12 native. SSO depends on AEF’s identity provider [[TBV]].',
 'ui': 'SCR-C20 Firm Workspace; SCR-C21 Manage Advisors; SCR-C22 Request Access.',
 'deps': ['Partner Community licence supports delegated admin and roles [[KC]]',
          'Self-registration is not available when the login page is an Experience Builder page [[KC]]',
          'CRD captured on User for registration (gap G-08) [[TBV]]',
          'PS-06; Gateway Firm Admin profile with Delegated External User Administrator'],
 'std': [('Account management, delegated admin, audiences', 'Experience Cloud', '[[OOB]]'),
         ('FL-X03', 'Flow', '[[CFG]]'),
         ('AP-03 (self-registration handler)', 'Apex', '[[CUS]]'),
         ('Why custom: the standard self-registration creates users without matching an existing advisor Contact; AEF must not create unmatched users (UCX3-BR-03)', 'AP-03', '[[REC]]')],
 'steps': ['Create Gateway Firm Admin profile with delegated admin; set Delegated External User Profiles = Gateway Advisor.',
           'Create SS-02 and audience Firm Admins; build SP-08 and SP-09.',
           'Build AP-03 + test; turn on self-registration with the handler; build SP-10.',
           'Build FL-X03; add the gap G-02 status-sync flow.',
           'Test: Mark sees Lakeside only; cannot see Harbor Trust; cannot grant firm admin.'],
 'flow': ('UC-X3 · firm admin approves an advisor', ['Aisha Khan', 'Salesforce', 'Mark Hollis'],
          [(0, 'Request Access (CRD + email)'), (1, 'AP-03 match; Pending'), (1, 'FL-X03 emails Mark'), (2, 'Opens Manage Advisors'), (2, 'Approves Aisha'), (0, 'Aisha signs in')]),
 'demo': dl('gw-firm', 'Firm Workspace') + ', ' + dl('gw-users', 'Manage Advisors') + ', ' + dl('gw-register', 'Request Access'),
 'issues': '<a href="%s">Potential Problems register (filter: Experience)</a>' % ISSUES},
]

SP = [
 ('SP-01', 'Home', 'Welcome and quick links (My Applications, Help Center, Contact AEF); “Your applications” summary via LWC-01 (list mode, 3 rows); announcements', 'Authenticated advisors', 'UC-X1', 'SCR-C15'),
 ('SP-02', 'My Applications', 'LWC-01 list mode: application number, name, step x of 4, status, missing item', 'Advisors; firm admins see firm rows', 'UC-X1, UC-X3', 'SCR-C16'),
 ('SP-03', 'Application Detail', 'LWC-01 detail mode (tracker, missing items, files) + FL-X01 (Flow component or opened from LWC-01)', 'Advisor of record; firm admin read-only', 'UC-X1', 'SCR-C16'),
 ('SP-04', 'Help Center', 'Knowledge search, topic tiles from data categories (Applications, Investment Policy, Successors, Securities Transfers, Grants), “Contact AEF” button', 'Authenticated advisors (public help is a later option) [[REC]]', 'UC-X2', 'SCR-C17'),
 ('SP-05', 'Article', 'Article Detail component; related articles; “Still need help?” to SP-06', 'Authenticated advisors', 'UC-X2', 'SCR-C17'),
 ('SP-06', 'Contact AEF', 'Flow component FL-X02', 'Authenticated advisors', 'UC-X2', 'SCR-C18'),
 ('SP-07', 'My Cases', 'Case list (list views My open cases / My closed cases) and Case Detail (status, public comments, attachments, Close case)', 'Own cases (SS-01); firm admin read-only firm cases (SS-02)', 'UC-X2', 'SCR-C19'),
 ('SP-08', 'Firm Workspace', 'Donor Application list view “All firm applications”, Case list view “Firm cases”, report chart RPT-X01', 'Audience Firm Admins; data access from SS-02', 'UC-X3', 'SCR-C20'),
 ('SP-09', 'Manage Advisors', 'Account management / external user management for the firm: approve (activate), deactivate, reset password', 'Audience Firm Admins + delegated admin permission', 'UC-X3', 'SCR-C21'),
 ('SP-10', 'Request Access', 'Configurable self-registration page (email, name, CRD Number) with AP-03', 'Guest (public page)', 'UC-X3', 'SCR-C22'),
]

CARDS = []
CARDS.append('<h3 class="grp">Site, licence and profiles</h3>')
CARDS.append(spec('APP-03', 'Partner Gateway (Experience Cloud site)', '[[CFG]] [[CUS]]', [
  ('Platform', 'Experience Cloud site on the AEF org (Path A of AD-04 → AD-21) [[TBV]]'),
  ('Template', L('tmpl', 'Customer Service (Aura)') + ' (AD-30): out-of-the-box knowledge via topics, Contact Support Form, flow components, audiences. Alternative Build Your Own (' + L('lwr', 'LWR') + ', enhanced): faster, LWC-only; Aura components not supported [[KC]]'),
  ('Licence', 'Partner Community (Login) for advisors and firm admins (AD-22) [[TBV]]'),
  ('Login', 'Login page + Login Discovery if passwordless is wanted; MFA for external users (SEC-22); SSO buttons only with AEF’s IdP [[TBV]]'),
  ('Branding', 'AEF colours and logo supplied by AEF; no Salesforce branding'),
  ('Settings', 'Clickjack protection on; “Let guest users see other members” off; public access only for Login and SP-10 (SEC-16); URL gateway.aefonline.org via custom domain [[TBV]]')],
  deploy=DEP_SITE, manual='Publish the site in every org; confirm custom domain and certificate; guest user settings; members (profiles / permission sets) per org; R-29 drift check', owner=OWN_EXP, serves='UC-X1, UC-X2, UC-X3 · AD-21, AD-22, AD-30'))
CARDS.append(spec('cfg-profiles', 'External profiles Gateway Advisor and Gateway Firm Admin', '[[CFG]]', [
  ('Base', 'Cloned from Partner Community Login User profile [[KC]]'),
  ('Gateway Advisor', 'Minimal object rights; app permissions via PS-05; default self-registration profile'),
  ('Gateway Firm Admin', 'As Gateway Advisor + Delegated External User Administrator; Delegated External User Profiles = Gateway Advisor only (UCX3-BR-02); extra rights via PS-06'),
  ('Note', 'One sharing set per profile, so two profiles are needed for SS-01/SS-02 [[KC]]')],
  deploy='<code>Profile</code> (incl. delegated admin settings [[TBV]])', manual='Add both profiles as site members', owner='AEF Salesforce admin/IT', serves='UC-X1, UC-X2, UC-X3 · SEC-14, SEC-17'))
CARDS.append(spec('cfg-roles', 'External roles and external OWD', '[[CFG]]', [
  ('Roles', 'Partner account roles created when a firm Account is enabled as a partner account: Executive (firm admin) and User (advisor) — set the number of partner roles to 2 [[PR]]'),
  ('External OWD', 'Private for Donor Application, Donor Fund, Case (SEC-14) [[PR]]; Account/Contact external OWD Private'),
  ('Rollup', 'Sharing set access does not roll up the role hierarchy, so firm admin access comes from SS-02, not from the Executive role [[KC]]'),
  ('Limits', 'Default 50,000 portal roles; Account Role Optimization available [[KC]]'),
  ('Irreversible', 'Upgrading users to a role-based licence can’t be reversed (AD-22) [[KC]]')],
  deploy='OWD in <code>CustomObject</code> sharing model / sharing settings; roles are data (created on partner enablement)', manual='Enable each firm Account as a partner account (or by Flow/data load); set roles per partner account', owner='AEF Salesforce admin/IT', serves='UC-X3 · SEC-15, UCX3-BR-01'))
CARDS.append('<h3 class="grp">Sharing sets</h3>')
CARDS.append(spec('SS-01', 'Gateway Advisors – Own Records', '[[CFG]]', [
  ('Profile', 'Gateway Advisor'),
  ('Access mappings', 'Donor Application: Advisor = User.Contact → Read · Donor Fund: Advisor = User.Contact → Read · Case: Contact = User.Contact → Read/Write'),
  ('Feature', L('ss', 'Sharing sets') + ' (' + L('ss_cheat', 'cheat sheet') + '): available for Customer Community, Customer Community Plus and Partner Community; indirect lookups supported; a licence upgrade removes existing assignments [[KC]]')],
  deploy='<code>SharingSet</code>', manual='Re-check after any licence change', owner='AEF Salesforce admin/IT', serves='UC-X1, UC-X2 · UCX1-BR-01, UCX2-BR-02, SEC-14'))
CARDS.append(spec('SS-02', 'Gateway Firm Admins – Firm Records', '[[CFG]]', [
  ('Profile', 'Gateway Firm Admin'),
  ('Access mappings', 'Donor Application: Firm = User.Account → Read · Case: Account = User.Account → Read'),
  ('Own records', 'A firm admin who is also an advisor of record reads own records through the Firm mapping; their own case write access needs a Case Contact mapping too, but only one sharing set per profile is allowed, so add Case Contact = User.Contact as a second access mapping in SS-02 [[TBV]]'),
  ('Not shared', 'Parent Account is not shared automatically [[KC]]')],
  deploy='<code>SharingSet</code>', manual='As SS-01', owner='AEF Salesforce admin/IT', serves='UC-X3 · UCX3-BR-01, SEC-14, SEC-15'))
CARDS.append('<h3 class="grp">Administration, guest and audiences</h3>')
CARDS.append(spec('cfg-deua', 'Delegated External User Administration', '[[CFG]]', [
  ('Feature', L('deua', 'Delegated External User Administration') + ': partner/customer admins create and edit users on their own account, reset passwords, activate or deactivate, through ' + L('acctmgmt', 'account management') + ' [[KC]]'),
  ('Setup', 'Gateway Firm Admin profile: Delegated External User Administrator; Delegated External User Profiles: Gateway Advisor; Manage External Users only if firm admins may create users [[PR]]'),
  ('Boundary', 'Own firm only (SEC-17); firm-admin rights granted by AEF only (UCX3-BR-02)')],
  deploy='<code>Profile</code> settings [[TBV]]', manual='Confirm the delegated profile list per org', owner='AEF Salesforce admin/IT', serves='UC-X3 · UCX3-BR-02, SEC-17'))
CARDS.append(spec('cfg-guest', 'Guest user settings', '[[CFG]]', [
  ('Feature', L('guest', 'Secure guest user record access') + ' — always on; guest OWD Private; read only through guest sharing rules [[KC]]'),
  ('AEF setting', 'No object read; no guest sharing rules; public pages: Login, SP-10 Request Access, error pages; Apex class access only AP-03 via self-registration (SEC-16) [[PR]]'),
  ('Never', 'View All, Modify All, update or delete for guests (' + L('guest_bp', 'guest best practices') + ') [[KC]]'),
  ('Files', 'Guest uploads off (default) [[KC]]')],
  deploy='Guest user <code>Profile</code>; site settings in <code>CustomSite</code>/<code>Network</code>', manual='Review the guest profile after every deployment (settings drift, R-29)', owner='AEF Salesforce admin/IT', serves='All Experience · SEC-16'))
CARDS.append(spec('cfg-audience', 'Audience Firm Admins', '[[CFG]]', [
  ('Criteria', 'Profile = Gateway Firm Admin'),
  ('Targets', 'Navigation items and page visibility for SP-08 Firm Workspace and SP-09 Manage Advisors'),
  ('Caution', 'Audiences are not a security control; data access comes from SS-02 and the delegated admin permission [[KC]] (' + L('aud', 'source') + ')')],
  deploy='<code>Audience</code> (inside the site bundle) [[TBV]]', manual='Publish the site after audience changes', owner=OWN_EXP, serves='UC-X3'))
CARDS.append(spec('cfg-selfreg', 'Self-registration configuration (SP-10)', '[[CFG]] [[CUS]]', [
  ('Feature', L('selfreg', 'Configurable Self-Reg Page') + '; handler interface ' + L('selfreg_apex', 'Auth.ConfigurableSelfRegHandler') + ' [[KC]]'),
  ('Fields', 'First name, last name, work email, CRD Number (User field, gap G-08)'),
  ('Default profile', 'Gateway Advisor (restrictive clone) [[KC]]'),
  ('Handler', 'AP-03 AdvisorSelfRegistrationHandler'),
  ('Constraint', 'Not available when the login page is an Experience Builder page [[KC]] — choose the login page type accordingly')],
  deploy='<code>Network</code> self-registration settings + <code>ApexClass</code>', manual='Turn on self-registration and select the handler per org', owner=OWN_EXP, serves='UC-X3 · UCX3-BR-03'))
CARDS.append('<h3 class="grp">Site pages</h3>')
for sid, name, comps, vis, ucs, scr in SP:
    CARDS.append(spec(sid, name, '[[CFG]]' if sid not in ('SP-02', 'SP-03') else '[[CFG]] [[CUS]]', [('Components', comps), ('Visibility', vis), ('Screen', scr)],
        deploy=DEP_SITE, manual='Publish the site', owner=OWN_EXP, serves=ucs))
CARDS.append('<h3 class="grp">Lightning Web Component</h3>')
CARDS.append(spec('LWC-01', 'gatewayApplicationTracker', '[[CUS]]', [
  ('Where used', 'SP-02 My Applications (list mode), SP-03 Application Detail (detail mode), SP-01 Home (list, 3 rows)'),
  ('Data source', '<code>@wire</code> AP-01 <code>getMyApplications</code> and <code>getApplicationDetail(applicationId)</code> (cacheable); <code>refreshApex</code> after upload'),
  ('States', 'Loading: spinner with alt text · Empty: “You have no applications yet” + start link · Error: role="alert" plain message + Contact AEF · Success: list or tracker'),
  ('Accessibility', 'Steps as an ordered list with aria-current="step"; button labels; colour not the only signal'),
  ('Upload', 'Opens FL-X01 with <code>lightning-flow</code> (availability in Aura sites [[TBV]]); fallback: Flow component on SP-03'),
  ('Why not standard', 'Standard list/record components can’t render the 4-step tracker with missing items for external users in one view (§8.5, AD-31) [[REC]]')],
  code('JavaScript', 'illustrative — validate in org', LWCJS) + code('HTML', 'illustrative — validate in org', LWCHTML) + code('XML', 'js-meta.xml · illustrative', LWCMETA) +
  '<p>Jest tests: renders list, empty and error states; tracker marks step 2 current for DAP-2026-04471; upload button hidden when Missing Item is blank. [[PR]]</p>',
  deploy='<code>LightningComponentBundle</code>', manual='Add to pages in Experience Builder (inside the site bundle) and publish', owner='Twopir Experience Cloud / LWC developer', serves='UC-X1, UC-X3 · UCX1-BR-01, UCX1-BR-03, AD-31'))
CARDS.append('<h3 class="grp">Apex</h3>')
CARDS.append(spec('AP-01', 'GatewayApplicationController', '[[CUS]]', [
  ('Purpose', 'Read-only data for LWC-01: the running advisor’s applications (or the firm’s, for firm admins) and one application’s detail with files'),
  ('Sharing', '<code>with sharing</code>; all SOQL <code>WITH USER_MODE</code>; explicit advisor/firm filter as defence in depth; same error for “not found” and “not shared” (SEC-20)'),
  ('Methods', '<code>@AuraEnabled(cacheable=true) public static List&lt;ApplicationDTO&gt; getMyApplications()</code> · <code>@AuraEnabled(cacheable=true) public static ApplicationDTO getApplicationDetail(Id applicationId)</code>'),
  ('SOQL', 'User (ContactId, AccountId); Donor Application filtered by Advisor = User.ContactId or Firm in firm scope; ContentDocumentLink for files'),
  ('Errors', '<code>AuraHandledException</code> with a plain message; no stack traces to the site'),
  ('Firm admin check', 'Custom permission Gateway_Firm_Admin in PS-06 (gap G-03) [[REC]]')],
  code('Apex', 'illustrative — validate in org', AP01) + '<h5>Test class GatewayApplicationControllerTest</h5>' +
  table(['Scenario', 'Data setup', 'Assertion'], [
    ('Own applications only', 'Sarah (Lakeside) and Kevin (Harbor) as portal users', 'Sarah gets 1 row'),
    ('Cross-advisor access', 'Sarah requests Kevin’s Id', 'AuraHandledException “Application not found.”'),
    ('Firm admin', 'Mark (Lakeside, PS-06)', 'Lakeside rows with advisor names; no Harbor rows'),
    ('Wrong object Id', 'Account Id', 'Exception'),
    ('Files', 'ContentVersion linked to DAP-2026-04471', 'files.size() = 1')], idcol=False) +
  code('Apex', 'test class outline · illustrative', AP01T),
  deploy='<code>ApexClass</code> ×2', manual='Grant Apex class access to Gateway profiles (via PS-05/PS-06)', owner='Twopir Experience Cloud / LWC developer', serves='UC-X1, UC-X3 · UCX1-BR-01, UCX3-BR-01, SEC-20'))
CARDS.append(spec('AP-03', 'AdvisorSelfRegistrationHandler', '[[CUS]]', [
  ('Purpose', 'Match CRD + work email to exactly one advisor Contact at a Partner Gateway Enabled firm; create the user as Pending approval; route non-matches to AEF Advisor Service (UCX3-BR-03)'),
  ('Interface', '<code>Auth.ConfigurableSelfRegHandler</code> · <code>global Id createUser(Id accountId, Id profileId, Map&lt;SObjectField, String&gt; registrationAttributes, String password)</code> [[KC]]; fit with the chosen template [[TBV]]'),
  ('Sharing', 'Handler is <code>with sharing</code>; it calls a small <code>without sharing</code> inner helper <code>AdvisorMatcher</code> that matches CRD + email exactly (guest users have no record access, SEC-16): one exact-match query, minimal fields, no data returned to the page. Flagged for security review [[REC]] [[TBV]]'),
  ('Helper', '<code>AdvisorMatcher.match(email, crd)</code> returns at most 2 Contacts; <code>openReviewCase(email, crd)</code> raises the Access case for non-matches'),
  ('Mixed DML', 'User insert and Contact update can’t share a transaction, so the Contact status is set in a <code>@future</code> method'),
  ('Pending users', 'User created inactive; behaviour of the self-registration page with an inactive user [[TBV]]'),
  ('Errors', 'Missing fields → message; non-match → review Case, no user')],
  code('Apex', 'illustrative — validate in org', AP03) + '<h5>Test class AdvisorSelfRegistrationHandlerTest</h5>' +
  table(['Scenario', 'Data setup', 'Assertion'], [
    ('Exact match', 'Aisha Khan Contact at Lakeside with CRD + email', 'Inactive user created; Contact Pending approval after Test.stopTest()'),
    ('No match', 'Unknown CRD', 'No user; one Access case'),
    ('Two matches', 'Duplicate Contacts', 'No user; Access case'),
    ('Firm not enabled', 'Partner Gateway Enabled = false', 'No user; Access case'),
    ('Missing CRD', 'Blank attribute', 'SelfRegException with message')], idcol=False),
  deploy='<code>ApexClass</code> ×2', manual='Select the handler in the site’s self-registration settings', owner='Twopir Experience Cloud / LWC developer', serves='UC-X3 · UCX3-BR-03, SEC-16'))
CARDS.append('<h3 class="grp">Flows</h3>')
CARDS.append(flow('FL-X01', 'Gateway – Upload Application Document', 'Gateway_Upload_Application_Document', 'Screen flow on Partner Gateway (File Upload component)',
  'Started from SP-03 (LWC-01 “Upload document” or Flow component) with <code>recordId</code>; flow made available to the site’s profiles',
  'System context without sharing, with an ownership check as the first element. Why: advisors have Read-only access through SS-01 and must not edit application fields directly; the flow writes three fields only after proving the running user is the advisor of record (SEC-20 principle) [[REC]].',
  [('recordId', 'Text', 'In', 'Donor Application Id'), ('recApp', 'Donor Application', '—', 'Application'), ('colFileIds', 'Text collection', 'Out (component)', 'ContentDocumentIds uploaded'), ('chDocType', 'Picklist choice', '—', 'IPS, Signature page, Securities transfer form, Other')],
  ['<b>Get Records</b> Donor Application Id = recordId AND Advisor = {!$User.ContactId} → recApp',
   '<b>Decision</b> not found → <b>Screen</b> “This application isn’t available to you” → end',
   '<b>Screen</b> “Upload document”: shows Missing Item; radio chDocType; <b>File Upload</b> (related record = recordId, accepted formats .pdf,.jpg,.png, multiple off) (' + L('fu', 'File Upload') + ')',
   '<b>Decision</b> nothing uploaded → back to screen',
   '<b>Assignment</b> recApp.Last Gateway Activity = {!$Flow.CurrentDateTime}; if chDocType matches Missing Item → Missing Item = blank and Stuck Status = On track',
   '<b>Update Records</b> recApp',
   '<b>Get Records</b> firm Account owner → <b>Send Custom Notification</b> (AEF RM Alert) to the RM: “Sarah Chen uploaded Investment Policy Statement for DAP-2026-04471”',
   '<b>Screen</b> “Thanks — AEF has your document.”'],
  'Fault → friendly screen “Upload didn’t finish — try again or Contact AEF” + Send Email to the admin group with the application number.',
  [('IPS upload', 'Sarah, DAP-2026-04471', 'File linked; Last Gateway Activity now; Missing Item cleared; Tom notified'),
   ('Another advisor’s Id', 'Sarah with Kevin’s application Id', '“Not available” screen; no write'),
   ('Wrong type', '.docx', 'Rejected by accepted formats'),
   ('30 MB PDF', 'Over 25 MB', 'Not blocked by the component — gap G-10 [[TBV]]')],
  DEP_FLOW, 'Make the flow available to Gateway profiles; add to SP-03; publish site', OWN_DEV, 'UC-X1 · UCX1-BR-01, UCX1-BR-02, SEC-18'))
CARDS.append(flow('FL-X02', 'Gateway – Contact AEF', 'Gateway_Contact_AEF', 'Screen flow on Partner Gateway',
  'Flow component on SP-06',
  'User context. Why: the advisor creates their own case with PS-05 Case create; sharing and FLS apply.',
  [('chRequestType', 'Picklist choice', '—', 'Request Type'), ('txtSubject / txtDescription', 'Text', '—', 'Request'), ('chApp', 'Record choice set (Donor Application)', '—', 'Advisor’s own applications'), ('colArticles', 'Record collection (Knowledge)', '—', 'Suggestions'), ('bViewed', 'Boolean', '—', 'Article viewed')],
  ['<b>Screen</b> 1: Request Type, Subject, optional application (record choice set: Advisor = {!$User.ContactId})',
   '<b>Assignment</b> keyword by Request Type (Investment Policy → “Investment Policy”, Application Paperwork → “signature”, Grants → “grant”, Fund Servicing → “securities”) [[PR]]',
   '<b>Get Records</b> Knowledge: PublishStatus = Online, Language = en_US, Partner channel visible, Title contains keyword, first 3 → colArticles (channel field name [[TBV]])',
   '<b>Screen</b> 2: suggested articles as links + “Did one of these answer your question?” and “I read an article”',
   '<b>Decision</b> answered → end with “Glad that helped” (no case)',
   '<b>Create Records</b> Case: Record Type Advisor Service, Origin Partner Gateway, ContactId = {!$User.ContactId}, AccountId = {!$User.AccountId}, Request Type, Subject, Description, Donor Application, Article Viewed Before Submit = bViewed (UCX2-BR-01)',
   '<b>Get Records</b> Case → CaseNumber; <b>Screen</b> 3: “Case 00031207 created — follow it in My Cases”'],
  'Fault → screen “We couldn’t send your request — email advisorservice (placeholder) or try again” + Send Email to the admin group.',
  [('Article answers', 'Sarah, Investment Policy', 'No case; flow ends'),
   ('Needs help', 'Sarah, IPS question', 'Case 00031207 created; Article Viewed Before Submit = true; routed by FL-V01'),
   ('Application list', 'Sarah', 'Only her applications offered'),
   ('No articles', 'Access request', 'Screen 2 skipped')],
  DEP_FLOW, 'Make available to Gateway profiles; add to SP-06; publish', OWN_DEV, 'UC-X2, UC-V1 · UCX2-BR-01, UCV1-BR-01'))
CARDS.append(flow('FL-X03', 'Gateway – Access Request Review', 'Gateway_Access_Request_Review', 'Record-triggered flow, after save',
  'Contact · created or updated · entry: Gateway Access Status = Pending approval AND (ISNEW or it changed)',
  'System context without sharing. Why: it reads the firm’s admin users and emails external users, which the triggering context may not see.',
  [('$Record', 'Contact', 'In', 'Requesting advisor'), ('colAdmins', 'Record collection (AccountContactRelation)', '—', 'Firm Admin roles'), ('colUsers', 'Record collection (User)', '—', 'Active firm admin users')],
  ['<b>Get Records</b> AccountContactRelation: AccountId = $Record.AccountId AND Roles contains “Firm Admin” AND IsActive = true → colAdmins',
   '<b>Loop</b> → collect ContactIds; <b>Get Records</b> User: ContactId In list AND IsActive = true → colUsers',
   '<b>Decision</b> any admin? <i>Yes</i> → <b>Send Email</b> to each admin: “{Advisor} asked for Partner Gateway access — review in Manage Advisors” with the SP-09 link (custom notifications to external users [[TBV]])',
   '<i>No</i> → <b>Create Records</b> Case: Advisor Service, Request Type Access, Contact = $Record, Subject “Gateway access request – no firm admin”'],
  'Fault → Access case for AEF Advisor Service so no request is lost; email to the admin group.',
  [('Lakeside request', 'Aisha Khan Pending; Mark Hollis is Firm Admin', 'Email to Mark'),
   ('Firm without admin', 'Northbridge advisor', 'Access case for AEF'),
   ('Status set back to Pending', 'Deactivated → Pending', 'Runs again (changed)')],
  DEP_FLOW, 'Activate', OWN_DEV, 'UC-X3 · UCX3-BR-02, UCX3-BR-03'))
CARDS.append('<h3 class="grp">Report</h3>')
CARDS.append(spec('RPT-X01', 'My Firm’s Applications', '[[CFG]]', [
  ('Definition', 'Donor Applications by Status and Stuck Status for the running user’s firm (sharing does the filtering); chart on SP-08'),
  ('Access', 'Report folder shared with Gateway Firm Admin users; PS-06 grants Run Reports for the site [[TBV]] for Partner Community report access')],
  deploy='<code>Report</code>, <code>ReportFolder</code>', manual='Share folder with the external role/group per org', owner='AEF Salesforce admin/IT', serves='UC-X3 · UCX3-BR-01'))


def html():
    o = ['<div class="tpanel" id="experience" role="tabpanel" aria-labelledby="t-experience" hidden><div class="wrap">']
    o.append('<p class="intro">Partner Gateway becomes an Experience Cloud site on the same org (AD-21, To Be Validated): advisors track and complete their own applications, help themselves from the shared knowledge base and follow their cases; firm admins see their firm and manage their own advisors. One LWC and two Apex classes are the only code. [[REC]]</p>')
    o.append(subnav([('a4-experience', 'a4 Experience features'), ('a7-experience', 'a7 By use case'), ('uc-x1', 'UC-X1'), ('uc-x2', 'UC-X2'), ('uc-x3', 'UC-X3'), ('a16-experience', 'a16 Build cards')]))
    o.append(sec('a4-experience', 'a4', 'Experience Cloud feature architecture', 'The Customer Service template, Partner Community licence, sharing sets and delegated admin cover all three Experience use cases with configuration; custom work is limited to the tracker and the registration match.', feat_table(FEATS)))
    o.append(sec('a7-experience', 'a7', 'Technical architecture by use case · Experience', 'Each use case below is a build sheet: rules, products, data, processing, integrations, screens, dependencies and steps.', ''.join(uc(d) for d in UCS)))
    o.append(sec('a16-experience', 'a16', 'Build specification · Experience', 'Cards for APP-03, profiles, roles, SS-01/SS-02, delegated admin, guest, audiences, self-registration, SP-01 to SP-10, LWC-01, AP-01, AP-03, FL-X01 to FL-X03 and RPT-X01.', specbar() + ''.join(CARDS)))
    o.append('</div></div>')
    return ''.join(o)
