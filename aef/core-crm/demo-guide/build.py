#!/usr/bin/env python3
"""Build the AEF Core CRM demo guide -> index.html (self-contained). Reference design, not a production implementation."""
import os, sys, html
H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, H)
from content import *  # noqa

css = open(os.path.join(H, 'style.css'), encoding='utf-8').read()
e = html.escape
TITLE = 'AEF Core CRM demo · learning and presentation guide'

def dl(r, t=None):
    return f'<a class="rt" href="{D}#{r}">{e(t or "#" + r)}</a>'
def L(k, t):
    return f'<a href="{U[k]}">{t}</a>'
KC = '<span class="tag kc">Known Context</span>'; AS = '<span class="tag as">Assumption</span>'
PR = '<span class="tag pr">Proposed Requirement</span>'; TBV = '<span class="tag tbv">To Be Validated</span>'
RC = '<span class="tag rec">Recommendation</span>'
OOB = '<span class="bt oob">Out of the box</span>'; CFG = '<span class="bt cfg">Configuration</span>'; CUS = '<span class="bt cus">Custom development</span>'

def table(headers, rows, cls='stack'):
    th = ''.join(f'<th scope="col">{h}</th>' for h in headers)
    body = ''.join('<tr>' + ''.join(f'<td data-l="{e(h)}">{c}</td>' for h, c in zip(headers, r)) + '</tr>' for r in rows)
    return f'<div class="tw"><table class="{cls}"><thead><tr>{th}</tr></thead><tbody>{body}</tbody></table></div>'

def section(sid, title, body):
    return f'<section class="band" id="{sid}"><div class="in"><h2>{title}</h2>{body}</div></section>'

# ---------------------------------------------------------------- OVERVIEW
ov = []
ov.append(section('ov-info', 'Document information', table(['Item', 'Value'], [
 ['Status', '<b>Reference design, not a production implementation.</b> Fictional sample data; every agent, Slack and analytics element is a labelled simulation.'],
 ['Purpose', 'Learn, rehearse and present the AEF Core CRM demo (Sales Cloud, Service Cloud, Experience Cloud) in one org.'],
 ['Audience', 'Twopir presenters; AEF business leaders and technical team (mixed) ' + KC],
 ['Client', 'American Endowment Foundation (AEF), aefonline.org. Accounts = advisor firms, Contacts = advisors; advisors open and manage donor-advised fund applications for their clients. Client brief (18 Dec 2026) ' + KC],
 ['Modes', 'Client-specific + Feature-specific (Sales, Service, Experience Cloud) + Industry playbook (Financial Services) for gaps, building on the Data 360 and Agentforce foundations ' + KC],
 ['Scope', '9 use cases: UC-S1..S3 (Sales), UC-V1..V3 (Service), UC-X1..X3 (Experience). Data 360, Agentforce and Slack appear only where they support a use case and are shown as "enhancement when live" ' + KC],
 ['Version', 'Version 1.0 · 18 Dec 2026 · Twopir Consulting'],
 ['Sources', 'FOUNDATION-CORE.md (use cases, rules, component catalogue, demo canon §10, verified feature facts §11, checked 18 Dec 2026); aef/FOUNDATION.md; aef/agentforce/FOUNDATION-AF.md ' + KC],
 ['Labels', f'{KC} {AS} {PR} {TBV} {RC} · build types {OOB} {CFG} {CUS}'],
 ['Related documents', ' · '.join(f'<a href="{u}">{e(t)}</a>' for t, u in REL)],
 ['Foundation', 'Data 360 Advisor 360 set: ' + ' · '.join(f'<a href="{u}">{e(t)}</a>' for t, u in PRIOR_D360) + '<br>Agentforce set: ' + ' · '.join(f'<a href="{u}">{e(t)}</a>' for t, u in PRIOR_AF)],
])))

ov.append(section('ov-what', 'One org, three clouds, one advisor journey: a replica, not AEF\'s Salesforce', f'''
<div class="g2"><div class="box"><h3>It is</h3><ul class="v">
<li>A clickable replica of one configured AEF org. Switch apps through the <b>App Launcher</b> (the waffle icon, top left): <b>AEF Sales</b>, <b>AEF Service Console</b>, <b>Partner Gateway</b> (Experience Cloud site), <b>Slack</b> (illustrative) and <b>Setup</b>. {KC}</li>
<li>Built on the same fictional cast and records as the Agentforce demo v2 (Sarah Chen, Lakeside Wealth Partners, DAP-2026-04471, Case 00031207). {KC}</li>
<li>Honest about mechanics: Setup screens show the Flows, Apex classes, LWC, Omni-Channel routing, entitlement processes, sharing sets and permission sets behind each screen, with build types. {KC}</li>
<li>Traceable: every screen maps to a use case, an SCR-C screen ID, architecture components and the BRD (see <a href="#ov-trace">Screen map</a>). {KC}</li></ul></div>
<div class="box"><h3>It is not</h3><ul class="x">
<li>AEF's live Salesforce, or connected to any AEF system (Partner Gateway, Pardot / Marketing Cloud, Snowflake). {KC}</li>
<li>A production implementation: object API names, thresholds, SLAs and licences are Proposed or {TBV}.</li>
<li>Proof of volumes or targets: pipeline, forecast, quota and dashboard figures are illustrative sample data. {AS}</li>
<li>A rebuild of the Data 360 or Agentforce demos: where they help (priority score, agent button) the demo shows the element with a link "Open in the Agentforce demo". {KC}</li></ul></div></div>
<p>Every screen carries the banner <b>"Demo org · sample data · not AEF's live Salesforce · reference design"</b>. Changes you make (uploads, approvals, case status) last until you reload or press <b>Reset</b>. {KC}</p>'''))

ov.append(section('ov-run', 'Before the call: reset, pick the section the audience cares about, let the presenter bar drive', f'''
<ol class="steps">
<li>Open the <a href="{D}">demo</a> in one window and this guide in another. Press <b>Reset</b> on the presenter bar so every record and count is back to its starting state.</li>
<li>Use the <b>step selector</b> ("Jump to step") to go straight to any of the <b>{len(STEPS)} steps</b>: Overview (1–2), Sales (3–15), Service (16–26), Experience (27–37), Behind the scenes (38–42), Summary (43). See <a href="#ov-steps">Walkthrough steps</a>.</li>
<li><b>‹ Back</b> and <b>Next ›</b> move one step. <b>▶ Play</b> auto-advances through the steps (press again to pause); use it for a hands-free run-through and click Next yourself in a live meeting.</li>
<li><b>Notes</b> shows the narration for the current step (problem, solution, value). Use it while rehearsing; turn it off in front of the client.</li>
<li>The <b>Voice</b> toggle (starts as "🔇 Voice off") reads the narration aloud. It appears only when the browser supports speech.</li>
<li>The header <b>Agentforce</b> button opens a note that links to the existing <a href="{AF_DEMO}">Agentforce demo</a>; the agents are not rebuilt here.</li>
<li>On Partner Gateway, the <b>"View the site as"</b> switcher changes the signed-in person: <b>Sarah Chen</b> (advisor, {dl('gw')}), <b>Kevin Doyle</b>, <b>Grace Liu</b> or <b>Omar Haddad</b> (advisors; each sees only their own applications and cases), <b>Mark Hollis</b> (firm admin, {dl('gw-firm')}) or <b>Guest</b> ({dl('gw-register')}). Every record in the demo (19 advisors, 6 firms, 7 opportunities, 23 applications, 13 cases, 5 funds, 4 articles) opens on its own page with its own details.</li>
<li><b>Escape</b> closes an open dialog, search result list, the Omni-Channel utility or a side panel. On a phone-width window panels fill the screen; close them with ✕ or Escape.</li>
<li>Switch apps with the <b>App Launcher</b>. The avatar shows whose view you are in: Tom Reyes or Ana Patel (RMs), Ravi Menon (Head of Sales), Lena Park (Service Console), or an admin in Setup.</li>
<li>Deep links in this guide open the demo on a screen, for example {dl('case_c1')} or {dl('gw-app_a1')}.</li>
</ol>
<p class="sm">Figures change as you click: after Sarah's upload Tom's firms go from 12 to 11 stuck applications and the org from 23 to 22; Mark's approval takes Lakeside's gateway users from 9 to 10; moving o1 to Negotiation raises the Q4 Commit from $6.0M to $7.2M. Reset puts them back. {KC}</p>'''))

UCOF = {}
for i, st in enumerate(STEPS, 1):
    UCOF.setdefault(st[2].split(' · ')[0], []).append(i)
steps_rows = [[f'<b>{i}</b>', e(sec), e(ref), e(t), dl(r)] for i, (r, sec, ref, t) in enumerate(STEPS, 1)]
ov.append(section('ov-steps', f'Walkthrough steps: {len(STEPS)} steps in six sections', f'''
<p>Step numbers and titles as they appear in the demo's step selector. Sections: Overview 2 · Sales 13 · Service 11 · Experience 11 · Behind the scenes 5 · Summary 1. {KC}</p>
{table(['Step', 'Section', 'Use case · screen', 'Title', 'Route'], steps_rows)}'''))

cast = [
 ('Tom Reyes', 'Relationship Manager', 'AEF Sales', 'Owns Lakeside, Keystone, Northbridge, Crescent Lake; pipeline $7.5M. Hero RM for UC-S1, UC-S2.'),
 ('Ana Patel', 'Relationship Manager', 'AEF Sales (her own Home), Slack', f'Owns Harbor Trust and Summit Ridge; pipeline $6.9M. Calls the Harbor trust desk in UC-V2. The user brief lists her as "advisor"; the demo canon keeps her as an RM {TBV}'),
 ('Ravi Menon', 'Head of Sales', 'AEF Sales (Sales Leadership Home)', 'Team pipeline $14.4M across 6 open opportunities; runs Pipeline Inspection and forecasts (UC-S3).'),
 ('Lena Park', 'Advisor Service & Operations', 'AEF Service Console', 'Works Omni-Channel cases, application exceptions and knowledge (UC-V1..V3).'),
 ('Sarah Chen', 'Senior Wealth Advisor, Lakeside Wealth Partners (Chicago RIA)', 'Partner Gateway (Experience Cloud user)', 'Gateway user PG-118204; CRD 5512047; 11 donor funds; $18.4M advised; priority 72 (Data 360 enhancement). Hero advisor for UC-X1, UC-X2.'),
 ('Mark Hollis', 'Managing Partner, Lakeside Wealth Partners', 'Partner Gateway (firm admin)', 'Sees Lakeside\'s applications and approves advisor access (UC-X3).'),
 ('Aisha Khan', 'Financial Advisor, Lakeside', 'Partner Gateway (registrant)', 'Requests gateway access (Pending approval) → Active after Mark approves.'),
 ('Laura Kim', 'Trust Officer, Harbor Trust', '—', 'Recipient of the signature-page follow-up in UC-V2.'),
]
recs = [
 ('DAP-2026-04471', 'Chen Family Foundation', 'Sarah, Lakeside; step 2 of 4; Investment Policy Statement missing; idle 3 days; Stuck; linked to o1', 'application_a1'),
 ('o1 "Year-end DAF · new client"', 'Opportunity', 'Sarah; $1.2M; Proposal; close Dec 31 2026', 'opportunity_o1'),
 ('Case 00031207', '"Help with Investment Policy Statement"', 'Sarah Chen / Lakeside; Advisor Service; Request Type Investment Policy; origin Partner Gateway; owner Lena Park; entitlement Advisor Service – Standard', 'case_c1'),
 ('Case 00031215', '"Harbor Trust · 9 applications awaiting trust officer signature pages"', 'Application Exception parent; 9 child exceptions; milestone First Response warning', 'case_c2'),
 ('Case 00031216', 'Exception · DAP-2026-04463 trust officer signature page', 'Child of 00031215; Kevin Doyle', 'case_c3'),
 ('Case 00031211', 'Successor designation question', 'Grace Liu, Keystone; origin Email; Application Paperwork skill; linked DAP-2026-04452', 'case_c4'),
 ('Case 00031198', 'Grant status question', 'Daniel Ortiz, Northbridge; Fund Servicing; Closed with KA-04', 'case_c5'),
 ('23 stuck applications', 'Idle ≥ 2 days', 'Harbor Trust 9, Keystone 6, Northbridge 4, Lakeside 2, Summit Ridge 2 (all 23 are records in the demo)', 'applications'),
 ('KA-01..KA-04', 'Knowledge articles (illustrative text)', 'KA-01 Completing the Investment Policy Statement step; KA-02 Trust officer signature page for bank trust advisors; KA-03 Transferring appreciated securities to a new donor-advised fund; KA-04 Checking the status of a grant recommendation', 'knowledge'),
]
ov.append(section('ov-cast', 'Cast and key records: the same fictional people and records as the Agentforce demo', f'''
<p>All people and records are fictional and reused from the demo canon. Never present them as AEF data. {KC}</p>
<div class="cast">{''.join(f'<div class="pc"><b>{e(n)}</b><span class="rl">{e(r)}</span><span class="ap">{e(a)}</span><p>{w if "tag" in w else e(w)}</p></div>' for n, r, a, w in cast)}</div>
<h3>Key records</h3>
{table(['Record', 'What it is', 'Key facts', 'Open'], [[f'<b>{e(a)}</b>', e(b), e(c), dl(r)] for a, b, c, r in recs])}
<p class="sm">Other advisors reused from the canon: Daniel Ortiz, Marcus Bell, Priya Raman, James Wu, Kevin Doyle, Grace Liu, Omar Haddad, Elena Rossi. Firms: Lakeside Wealth Partners, Keystone Financial Group, Harbor Trust Private Client, Northbridge Wealth, Summit Ridge Advisors, Crescent Lake Capital. {KC}</p>'''))

story5 = [
 ('0:00', 'gw-app_a1', 'Sarah Chen starts DAP-2026-04471 for the Chen Family Foundation on Partner Gateway and stops at step 2, the Investment Policy Statement.', 'UC-X1'),
 ('0:40', 'home', 'Next morning the daily stuck check flags it. Tom Reyes sees it on his Home next to the $1.2M "Year-end DAF · new client" opportunity.', 'UC-S2, UC-S1'),
 ('1:20', 'gw-contact', 'Sarah searches the help center, still needs help and submits Contact AEF → Case 00031207.', 'UC-X2'),
 ('2:00', 'case_c1', 'Omni-Channel routes the case by skill to Lena Park with the Advisor Service – Standard entitlement; she resolves it with KA-01 and the Resolve Document Issue flow.', 'UC-V1, UC-V3'),
 ('3:00', 'gw-app_a1', 'Sarah uploads the IPS; the application moves to step 3, Tom\'s firms go from 12 to 11 stuck and the org from 23 to 22.', 'UC-X1'),
 ('3:40', 'pipeline', 'Ravi Menon sees the deal in Pipeline Inspection and the Q4 forecast.', 'UC-S3'),
 ('4:20', 'case_c2', 'In parallel: 23 stuck applications, 9 at Harbor Trust, become exception cases under parent 00031215; a Slack swarm gets Ana Patel calling the trust desk. Mark Hollis manages Lakeside\'s advisors himself.', 'UC-V2, UC-X3'),
]
story20 = [
 ('Opening · 2 min', 'home', 'The challenge: advisor, firm, application and service data are spread out; stuck applications are found late; service requests lack routing and SLAs; firms cannot self-serve (CH-01, CH-04, CH-09..CH-16).'),
 ('Sales · 6 min', 'contact_sarah', 'UC-S1 Sarah\'s advisor page and Lakeside firm page → UC-S2 stuck list, DAP-2026-04471, o1 Path → UC-S3 Ravi\'s Pipeline Inspection, Forecasts, DB-S01, Slack digest.'),
 ('Service · 6 min', 'console', 'UC-V1 Omni-Channel routes 00031207 to Lena → UC-V3 KA-01, macro, Resolve Document Issue, DB-V01 → UC-V2 Harbor Trust parent case 00031215, milestone warning, Command Center, swarm in #aef-app-ops.'),
 ('Experience · 4 min', 'gw', 'UC-X1 Sarah\'s My Applications and upload → UC-X2 help center, Contact AEF, My Cases → UC-X3 Mark Hollis\'s Firm Workspace and approving Aisha Khan.'),
 ('Behind the scenes · 2 min', 'setup_map', 'Setup solution map: 3 Apex classes, 1 LWC, everything else Configuration; sharing sets and permission sets; what is real and what is illustrative. Close on the recommended first slice C1 (UC-S2 + UC-X1).'),
]
ov.append(section('ov-story', 'The hero story: one application, three clouds, back to the forecast', f'''
<p>Every artifact in the set tells this story (FOUNDATION-CORE §6). Tell it in the advisor's words first, then show the screens. {KC}</p>
<div class="route3"><div class="s"><b>Experience</b><span>Sarah gets stuck, asks for help, uploads</span></div><div class="v"><b>Service</b><span>Lena routes, resolves, manages exceptions</span></div><div class="x"><b>Sales</b><span>Tom sees it; Ravi forecasts it</span></div></div>
<h3>5-minute version (business leaders)</h3>
{table(['Time', 'Open', 'Say', 'Use case'], [[t, dl(r), e(s), u] for t, r, s, u in story5])}
<p class="say">"One advisor, one application, one org. The advisor sees her own work, AEF's service team works to an SLA with the right article in hand, and the RM and Head of Sales see the deal move without asking anyone."</p>
<h3>20-minute version (mixed audience)</h3>
{table(['Block', 'Start at', 'Cover'], [[f'<b>{e(b)}</b>', dl(r), e(c)] for b, r, c in story20])}
<p class="sm">For a technical audience, open the matching Setup screen after each block ({dl('setup_flows')}, {dl('setup_omni')}, {dl('setup_sharing')}). For business leaders, skip Setup and finish on the forecast. {RC}</p>'''))

tour = [
 ('AEF Sales', [
  ('home', 'RM Home (Tom Reyes)', 'SCR-C01', 'Stuck applications, follow-up tasks and key deals on LP-05 RM Home.'),
  ('contact_sarah', 'Advisor record: Sarah Chen', 'SCR-C02', 'LP-01 with Dynamic Forms, firm relationships, funds, opportunities, open case; priority 72 as a Data 360 enhancement.'),
  ('account_lakeside', 'Firm record: Lakeside Wealth Partners', 'SCR-C03', 'LP-02: Firm Type, Partner Gateway Enabled, Stuck Applications, advisors and relationships.'),
  ('account_harbor', 'Firm record: Harbor Trust Private Client', 'SCR-C03', 'Ana Patel\'s firm with 9 stuck applications and the firm flag.'),
  ('opportunity_o1', 'Opportunity o1 with Path', 'SCR-C04', '"Year-end DAF · new client", $1.2M, Proposal; Path key fields and guidance; linked application.'),
  ('application_a1', 'Donor Application DAP-2026-04471', 'SCR-C05', 'LP-04 Path on Gateway Step, Missing Item, Last Gateway Activity, Stuck Status.'),
  ('applications', 'Donor Applications list', 'SCR-C05', 'The 23 stuck applications by firm (all 23 open as records).'),
  ('leadership', 'Sales Leadership Home (Ravi Menon)', 'SCR-C08', 'LP-06 for the Head of Sales.'),
  ('pipeline', 'Pipeline Inspection', 'SCR-C06', '$14.4M team pipeline; flags on o5 (41 days) and o3 (close in 2 days).'),
  ('forecasts', 'Forecasts', 'SCR-C07', 'Q4 2026: Commit $6.0M, Best Case $2.1M, Closed $0; Q1 2027 Pipeline $6.3M.'),
  ('dashboard', 'Dashboard DB-S01 AEF Sales Leadership', 'SCR-C08', 'Pipeline by RM, stuck applications by firm, forecast.'),
  ('reports', 'Reports', 'SCR-C08', 'RPT-S01, RPT-S02, RPT-S03; open ' + dl('report_pipe') + ' and ' + dl('report_apps') + '.'),
 ]),
 ('AEF Service Console', [
  ('console', 'Console Home + Omni-Channel', 'SCR-C09', 'Lena Park goes Available – Cases; work arrives by skill.'),
  ('cases', 'Cases list', 'SCR-C09', 'Advisor Service and Application Exception record types.'),
  ('case_c1', 'Case 00031207 workspace', 'SCR-C10', 'Entitlement, milestones, Knowledge, Actions & Recommendations, linked application.'),
  ('case_c2', 'Parent case 00031215 (Harbor Trust)', 'SCR-C11', '9 child exceptions, First Response milestone warning, swarm action.'),
  ('case_c3', 'Child exception 00031216', 'SCR-C11', 'DAP-2026-04463 trust officer signature page, Kevin Doyle.'),
  ('case_c4', 'Case 00031211 (Email-to-Case)', 'SCR-C10', 'Grace Liu\'s successor question routed to Application Paperwork.'),
  ('case_c5', 'Case 00031198 (closed)', 'SCR-C10', 'Grant status question answered with KA-04.'),
  ('supervisor', 'Command Center for Service', 'SCR-C12', 'Formerly Omni Supervisor: agents, queues backlog, milestone risk.'),
  ('knowledge', 'Knowledge', 'SCR-C13', 'KA-01..KA-04 by data category and channel.'),
  ('article_k1', 'Article KA-01', 'SCR-C13', '"Completing the Investment Policy Statement step".'),
  ('service-dash', 'Dashboard DB-V01 Advisor Service Overview', 'SCR-C14', 'Cases by request type, SLA compliance %, first-response time, open exceptions by firm.'),
 ]),
 ('Partner Gateway (Experience Cloud)', [
  ('gw', 'Gateway Home (as Sarah Chen)', 'SCR-C15', 'SP-01 Home: applications needing action, cases, help.'),
  ('gw-apps', 'My Applications', 'SCR-C16', 'SP-02 with LWC-01 gatewayApplicationTracker.'),
  ('gw-app_a1', 'Application Detail DAP-2026-04471', 'SCR-C16', 'SP-03: 4-step tracker, missing IPS, Upload document (FL-X01).'),
  ('gw-help', 'Help Center', 'SCR-C17', 'SP-04 knowledge search by data category.'),
  ('gw-article_k1', 'Article KA-01 on the gateway', 'SCR-C17', 'SP-05; same article as the console, Partner channel.'),
  ('gw-contact', 'Contact AEF', 'SCR-C18', 'SP-06, FL-X02: suggests articles, then creates the case.'),
  ('gw-cases', 'My Cases', 'SCR-C19', 'SP-07 list of Sarah\'s own cases.'),
  ('gw-case_c1', 'Case 00031207 (advisor view)', 'SCR-C19', 'Status, public comments, owner first name only.'),
  ('gw-firm', 'Firm Workspace (as Mark Hollis)', 'SCR-C20', 'SP-08: Lakeside applications, RPT-X01; firm admins only.'),
  ('gw-users', 'Manage Advisors', 'SCR-C21', 'SP-09: approve Aisha Khan; delegated external user administration.'),
  ('gw-register', 'Request Access', 'SCR-C22', 'SP-10 self-registration matched by AP-03.'),
 ]),
 ('Slack (illustrative)', [
  ('slack_ops', '#aef-app-ops', 'SCR-C23', 'Swarm post for 00031215; Ana Patel: "On it, I\'ll call their trust desk this afternoon."'),
  ('slack_sales', '#aef-sales-leadership', 'SCR-C23', 'Weekly pipeline digest from FL-S05.'),
 ]),
 ('Setup', [
  ('setup_map', 'Solution map', 'SCR-C24', 'Every use case → components → build type.'),
  ('setup_flows', 'Flows', 'SCR-C24', 'FL-S01..S05, FL-V01..V05, FL-X01..X03.'),
  ('setup_apex', 'Apex classes', 'SCR-C24', 'AP-01..AP-03 and their tests.'),
  ('setup_lwc', 'Lightning Web Components', 'SCR-C24', 'LWC-01 gatewayApplicationTracker.'),
  ('setup_omni', 'Omni-Channel', 'SCR-C24', 'Queues, skills, routing configuration, presence.'),
  ('setup_entitlements', 'Entitlements', 'SCR-C24', 'EP-01, EP-02, business hours, milestones.'),
  ('setup_knowledge', 'Knowledge', 'SCR-C24', 'Record type, data categories, channels.'),
  ('setup_site', 'Experience site', 'SCR-C24', 'Template, pages SP-01..SP-10, audiences, guest settings.'),
  ('setup_sharing', 'Sharing sets', 'SCR-C24', 'SS-01, SS-02, external roles, external OWD.'),
  ('setup_perms', 'Permission sets', 'SCR-C24', 'PS-01..PS-06, PSG-01, PSG-02.'),
 ]),
]
tour_html = ''.join(f'<h3>{e(app)}</h3>' + table(['Screen', 'Deep link', 'ID', 'What to show'], [[f'<b>{e(n)}</b>', dl(r), s, w if '<a' in w else e(w)] for r, n, s, w in rows]) for app, rows in tour)
ov.append(section('ov-tour', 'Screen tour: five apps in one org, every screen one click away', f'<p>Open any screen directly from these links. Other v2 contacts and firms work the same way (for example {dl("account_keystone")}, {dl("opportunity_o5")}, {dl("application_a2")}, {dl("article_k2")}, {dl("gw-article_k4")}). {KC}</p>' + tour_html))

qa = [
 ('Is this a real Salesforce org?', f'No. It is a self-contained replica with fictional data. It shows how the configured solution would look and behave. Every screen maps to components in the <a href="{ARCH}">Solution Architecture</a> with a build type. {KC}'),
 ('Do we need Data 360 or Agentforce for any of this?', f'No. Every use case works on core CRM alone. The priority score (CI-05) appears only when Data 360 is live and is hidden otherwise (UCS1-BR-04); agent buttons link to the Agentforce demo. {PR}'),
 ('Is Partner Gateway really going to be an Experience Cloud site?', f'That is our recommendation (AD-21, Path A of AD-04): a site on the AEF org, so data is native with no middleware. The current gateway platform is not known; if it stays separate, the gateway integrates through APIs (Path B). This decision changes scope a lot (R-19). {TBV}'),
 ('Which licence do advisors need?', f'We recommend {L("lic", "Partner Community (Login)")} for advisors and firm admins (AD-22): role-based sharing, sharing sets, delegated admin, and opportunities can be shared later. Customer Community Plus is the alternative. Upgrading users to a role-based licence cannot be reversed. Licence type, count and cost {TBV}'),
 ('How do you stop an advisor seeing another advisor\'s applications?', f'External org-wide defaults are Private for Donor Application, Donor Fund and Case; {L("ss", "sharing sets")} give each advisor only records where they are the advisor of record (SS-01) and each firm admin only their firm (SS-02); the site Apex (AP-01) runs <code>with sharing</code> and <code>WITH USER_MODE</code> (SEC-14, SEC-15, SEC-20). Audiences control what is shown, not access. {PR}'),
 ('Can a firm admin give someone admin rights?', f'No. Mark Hollis can approve, deactivate and reset access for Lakeside advisors through {L("deua", "delegated external user administration")}, but firm-admin rights are granted by AEF only (UCX3-BR-02, SEC-17). {PR}'),
 ('What service levels are in the demo?', f'Advisor Service: first response 4 business hours, resolution 2 business days (EP-01). Application Exception: first response same business day, resolution 3 business days, 14-day escalation to the RM\'s manager (EP-02). Business hours Mon–Fri 08:30–17:30 ET. All are Proposed and {TBV} (R-23).'),
 ('What counts as a "stuck" application?', f'Stuck = Started or In Progress with no gateway activity for 2 or more days; Stalled = 7 or more days, which opens an Application Exception case (UCS2-BR-01, UCV2-BR-01). Thresholds {TBV} with AEF.'),
 ('How is the forecast calculated?', f'{L("fc", "Collaborative Forecasts")} (Help now titles it Pipeline Forecasting) on Opportunity Amount = expected initial contribution, by close month, rolled up the role hierarchy. Stage maps to category: Proposal = Best Case, Negotiation = Commit (UCS3-BR-01, UCS3-BR-02). Whether Amount should be initial contribution or expected assets {TBV} with the Head of Sales (R-26).'),
 ('Is Pipeline Inspection an extra cost?', f'{L("pi", "Pipeline Inspection")} is included in Sales Cloud Enterprise Edition and above but must be turned on and needs historical trending on Opportunity; the flow chart view needs the Revenue Intelligence add-on. AEF\'s edition {TBV}. {KC}'),
 ('Why not Slack Sales Elevate for the pipeline digest?', f'Slack Sales Elevate is retiring on 1 Mar 2027 ({L("elevate", "Slack retirements page")}), so the digest uses the Flow core action {L("slack", "Send Slack Message")} (FL-S05, AD-32). {RC}'),
 ('Will donor details be posted in Slack?', f'No. Swarm posts carry application numbers and issue types only, never donor details (UCV2-BR-04, SEC-10). {PR}'),
 ('Why Enhanced Omni-Channel?', f'Standard Omni-Channel retires Summer \'26, so routing is designed on {L("omni", "Enhanced Omni-Channel")} with an Omni-Channel Flow using the {L("route", "Route Work")} action and skills (FL-V01, AD-26). {KC}'),
 ('What about requests that arrive by email?', f'{L("e2c", "Email-to-Case")} (On-Demand) turns the advisor service mailbox into Advisor Service cases (INT-11); Case 00031211 shows one. The mailbox address in the demo is a placeholder. Email-to-Case cannot be turned off once enabled. Mailbox and forwarding {TBV}'),
 ('Who writes and approves the knowledge articles?', f'AEF knowledge authors (PS-04), with Compliance approval before an article goes to the Partner channel. Every article has an owner and a 12-month review date and contains no investment, tax or legal advice (UCV3-BR-01, UCV3-BR-02). The article text in the demo is illustrative; content readiness is a risk (R-24). {TBV}'),
 ('How much custom code is there?', f'Three Apex classes (AP-01 GatewayApplicationController, AP-02 ApplicationExceptionService, AP-03 AdvisorSelfRegistrationHandler) and one LWC (LWC-01 gatewayApplicationTracker); everything else is Configuration (AD-31). {PR}'),
 ('How do the Agentforce agents fit?', f'They are optional enhancements: an AG-02 chat handoff lands in the same Omni-Channel queue and creates the same Case 00031207; AG-03 can triage the same exceptions. See the <a href="{AF_DEMO}">Agentforce demo</a>. {KC}'),
 ('What happens to existing gateway users and applications?', f'They would be migrated and advisors would get a new login; the approach, SSO and MFA policy depend on AEF\'s identity provider (R-25, SEC-22). {TBV}'),
 ('What would we build first?', f'Slice C1: UC-S2 + UC-X1 for Lakeside and Harbor Trust, so RMs see stuck applications and advisors can upload documents; then C2 (cases, routing, knowledge, help center), C3 (exceptions, SLAs, swarm), C4 (relationships, forecasting), C5 (firm workspace). {RC}'),
 ('How is this deployed between sandboxes and production?', f'Through the Copado pipeline in the <a href="{DEV}">DevOps guide</a>. Experience site deployment is partly manual (publish, guest settings, audiences) and can drift between orgs (R-29). {RC}'),
]
ov.append(section('ov-qa', 'Likely client questions, with honest answers', f'<p>{len(qa)} questions. Each answer carries its evidence label; open the linked issue register for the delivery risks behind them (<a href="{ISS}">Potential Problems</a>).</p>' + ''.join(f'<details><summary>Q{i}. {e(q)}</summary><p>{a}</p></details>' for i, (q, a) in enumerate(qa, 1))))

gl = [
 ('Omni-Channel (Enhanced)', 'Salesforce routing that pushes work such as cases to the right available person by queue, skill and capacity. Standard Omni-Channel retires Summer \'26.', 'omni'),
 ('Route Work action', 'The Omni-Channel Flow action that routes a work item to a queue, skills or a specific rep.', 'route'),
 ('Skills-based routing', 'Routing that matches a case\'s required skills (here Investment Policy, Application Paperwork, Fund Servicing, Grants, Firm Escalation) to reps who have them.', 'skills'),
 ('Presence status', 'Whether a rep can receive work (Available – Cases, Busy, Away) and how much (capacity).', 'skills'),
 ('Command Center for Service', 'The supervisor view of reps, queues and backlog; formerly called Omni Supervisor.', 'cmd'),
 ('Entitlement', 'The support a customer (here an advisor firm) is entitled to; attached to a case to start its SLA clock.', 'ent'),
 ('Entitlement process', 'A timeline of milestones that defines an SLA (EP-01 Advisor Service Standard, EP-02 Application Exception).', 'ent'),
 ('Milestone', 'A required step in an entitlement process, such as First Response, with warning, violation and success actions.', 'ent'),
 ('Business hours', 'The working hours SLA timers count in (AEF Business Hours (ET), To Be Validated).', None),
 ('Lightning Service Console', 'A tabbed workspace for service reps with subtabs and a utility bar (Omni-Channel, History, Macros).', 'console'),
 ('Email-to-Case', 'Turns emails to a support address into cases automatically.', 'e2c'),
 ('Macro', 'A saved series of steps a rep runs on a case with one click (MAC-01, MAC-02).', 'macro'),
 ('Quick text', 'A reusable text snippet inserted into emails or comments (QT-01).', 'qt'),
 ('Lightning Knowledge', 'The Salesforce knowledge base; articles use record types (here Advisor FAQ) and can be attached to cases.', 'kn'),
 ('Knowledge data category', 'A label that groups and controls visibility of articles (Applications, Investment Policy, Successors, Securities Transfers, Grants).', 'kn'),
 ('Knowledge channel', 'Where an article is published: Internal app or Partner (Gateway).', 'knsite'),
 ('Actions & Recommendations', 'A console component that lists flows and quick actions as a guided to-do list on a case.', 'anr'),
 ('Swarming', 'Service Cloud for Slack feature that pulls experts into a Slack conversation about a case; a later option for AEF.', 'swarm'),
 ('Pipeline Inspection', 'A consolidated pipeline view with weekly changes, push counts and deal flags for sales leaders.', 'pi'),
 ('Collaborative Forecasts / Pipeline Forecasting', 'Salesforce forecasting that rolls up opportunity amounts by forecast category and period up the role hierarchy.', 'fc'),
 ('Forecast category', 'The bucket a deal counts in: Pipeline, Best Case, Commit, Closed.', 'fcdef'),
 ('Path', 'A stage bar on a record with up to 5 key fields and guidance for each step.', 'path'),
 ('Dynamic Forms', 'Lightning page fields and sections that show or hide by rule. Not supported on Experience Cloud pages.', 'dynf'),
 ('Dynamic Actions', 'Buttons in a record\'s highlights panel that show or hide by rule.', 'dyna'),
 ('Account Contact Relationship', 'Links one contact (advisor) to several accounts (firms) with role and dates; the primary firm is the direct relationship.', 'acr'),
 ('Activity timeline', 'The list of past and upcoming calls, emails, tasks and events on a record.', 'timeline'),
 ('Record-triggered / schedule-triggered flow', 'Flows that run when a record changes, or at a set time for a batch of records (FL-S02 runs daily).', 'flow'),
 ('Send Slack Message', 'A Flow core action that posts to a Slack channel or DM.', 'slack'),
 ('Dynamic dashboard', 'A dashboard that shows data as each viewer can see it.', 'dyndash'),
 ('Experience Cloud', 'Salesforce\'s product for external sites and portals; here Partner Gateway for advisors and firm admins.', 'tmpl'),
 ('Site template', 'The starting design for a site: Customer Service (Aura, recommended here) or Build Your Own (LWR).', 'tmpl'),
 ('Partner Community licence', 'A role-based external licence with roles, sharing sets and delegated admin; can see leads and opportunities.', 'lic'),
 ('Customer Community Plus', 'A role-based external licence with the same sharing model but no leads or opportunities.', 'lic'),
 ('Sharing set', 'Gives external users access to records whose account or contact matches their own (SS-01, SS-02). One per profile.', 'ss'),
 ('Share group', 'Shares records owned by high-volume customer users; not available to Partner Community users, so not used here.', 'sg'),
 ('External role', 'A role in a partner firm\'s role hierarchy (Executive = firm admin, User = advisor).', 'sscheat'),
 ('Delegated external user administration', 'Lets a firm admin create, activate, deactivate and reset users for their own firm in the site.', 'deua'),
 ('Self-registration', 'A sign-up page for new site users; here matched by AP-03 to an existing advisor before approval.', 'selfreg'),
 ('Guest user', 'An unauthenticated site visitor; locked down to login, Request Access and public pages.', 'guest'),
 ('Audience', 'A rule that decides which site users see a page or component (Firm Admins). Not a security control.', 'aud'),
 ('Contact Support Form', 'The standard site component that creates a case; Contact AEF uses a screen flow (FL-X02) instead.', 'csf'),
 ('File Upload component', 'The standard screen-flow component used on the gateway to upload application documents (FL-X01).', 'upload'),
 ('Lightning Web Component (LWC)', 'Salesforce\'s custom UI framework; one is built here, LWC-01 gatewayApplicationTracker.', None),
 ('Donor Application', 'AEF\'s existing custom object for a fund application (DAP-YYYY-NNNNN); exact object name To Be Validated.', None),
 ('Stuck / Stalled', 'An application idle 2+ days (Stuck) or 7+ days (Stalled), per UCS2-BR-01.', None),
 ('Application Exception case', 'A Case record type for a stalled application, grouped under a firm parent case when 5+ share an issue.', None),
]
ov.append(section('ov-gloss', 'Glossary in plain words', f'<p>{len(gl)} terms. Links go to the official Salesforce or Slack page verified in FOUNDATION-CORE §11; terms without a link are AEF design terms from this set.</p><dl class="gl">' + ''.join(f'<dt>{L(k, e(a)) if k else e(a)}</dt><dd>{e(b)}</dd>' for a, b, k in gl) + '</dl>'))

trace = [
 ('RM Home', 'home', 'UC-S2, UC-S1', 'SCR-C01', 'LP-05, FL-S02, AP-02, PS-01', 'sales'),
 ('Advisor record', 'contact_sarah', 'UC-S1', 'SCR-C02', 'LP-01, Account Contact Relationship, FL-S03, CI-05 (enhancement)', 'sales'),
 ('Firm record', 'account_lakeside', 'UC-S1, UC-S2', 'SCR-C03', 'LP-02, Firm fields, UCS2-BR-03 firm flag', 'sales'),
 ('Opportunity o1', 'opportunity_o1', 'UC-S2', 'SCR-C04', 'LP-03 Path, FL-S01, FL-S04', 'sales'),
 ('Donor Application', 'application_a1', 'UC-S2, UC-X1', 'SCR-C05', 'LP-04, FL-S01, FL-S02', 'sales'),
 ('Pipeline Inspection', 'pipeline', 'UC-S3', 'SCR-C06', 'LP-06, PS-02, AD-25, SEC-23', 'sales'),
 ('Forecasts', 'forecasts', 'UC-S3', 'SCR-C07', 'Collaborative Forecasts, RPT-S03, AD-25', 'sales'),
 ('DB-S01', 'dashboard', 'UC-S3', 'SCR-C08', 'DB-S01, RPT-S01, RPT-S02', 'sales'),
 ('Service Console + Omni', 'console', 'UC-V1', 'SCR-C09', 'APP-02, FL-V01, Enhanced Omni-Channel, AD-26', 'service'),
 ('Case 00031207', 'case_c1', 'UC-V1, UC-V3', 'SCR-C10', 'LP-07, FL-V02, EP-01, FL-V03, MAC-01, QT-01', 'service'),
 ('Parent case 00031215', 'case_c2', 'UC-V2', 'SCR-C11', 'AP-02, EP-02, FL-V05, FL-V04, AD-28', 'service'),
 ('Command Center', 'supervisor', 'UC-V2', 'SCR-C12', 'Command Center for Service, PS-03', 'service'),
 ('Knowledge + flow', 'article_k1', 'UC-V3', 'SCR-C13', 'KA-01, FL-V03, AD-29, PS-04', 'service'),
 ('DB-V01', 'service-dash', 'UC-V3', 'SCR-C14', 'DB-V01', 'service'),
 ('Gateway Home', 'gw', 'UC-X1, UC-X2', 'SCR-C15', 'APP-03, SP-01, AD-21, AD-30', 'experience'),
 ('My Applications + detail', 'gw-app_a1', 'UC-X1', 'SCR-C16', 'SP-02, SP-03, LWC-01, AP-01, FL-X01, SS-01', 'experience'),
 ('Help Center + article', 'gw-help', 'UC-X2', 'SCR-C17', 'SP-04, SP-05, SEC-19', 'experience'),
 ('Contact AEF', 'gw-contact', 'UC-X2, UC-V1', 'SCR-C18', 'SP-06, FL-X02', 'experience'),
 ('My Cases', 'gw-cases', 'UC-X2', 'SCR-C19', 'SP-07, SS-01, SEC-21', 'experience'),
 ('Firm Workspace', 'gw-firm', 'UC-X3', 'SCR-C20', 'SP-08, RPT-X01, SS-02, Firm Admins audience', 'experience'),
 ('Manage Advisors', 'gw-users', 'UC-X3', 'SCR-C21', 'SP-09, delegated external user administration, PS-06, SEC-17', 'experience'),
 ('Request Access', 'gw-register', 'UC-X3', 'SCR-C22', 'SP-10, AP-03, FL-X03, SEC-16', 'experience'),
 ('Slack channels', 'slack_ops', 'UC-V2, UC-S3', 'SCR-C23', 'FL-V04, FL-S05, INT-08, AD-32', 'service'),
 ('Setup', 'setup_map', 'All', 'SCR-C24', 'All §8 components', 'shared'),
]
ov.append(section('ov-trace', 'Screen map: screens → use cases → SCR-C IDs → architecture → BRD', f'''
{table(['Screen', 'Route', 'Use case', 'Screen ID', 'Architecture components', 'Architecture', 'BRD'], [[e(a), dl(r), u, s, e(c), f'<a href="{ARCH}#{t}">{t.capitalize()} tab</a>', f'<a href="{BRD}#{"overview" if t == "shared" else t}">{"Overview" if t == "shared" else t.capitalize()} tab · {u}</a>'] for a, r, u, s, c, t in trace])}
<p>IDs come from FOUNDATION-CORE §8 and §9. Object API names, metadata type names and the site template choice are {TBV}. {KC}</p>'''))

ov.append(section('ov-sum', 'Summary for review: ready for internal rehearsal, then a client showing', f'''
<ul><li><b>Verdict:</b> ready for Twopir rehearsal. Before a client showing, confirm the Partner Gateway platform (AD-21) and the external licence (AD-22). {TBV}</li>
<li><b>Open points:</b> stuck/stalled thresholds; SLA targets and business hours; forecast Amount definition; Ana Patel's role in the cast; knowledge content approval; advisor service mailbox. {TBV}</li>
<li><b>Recommended first slice:</b> C1 = UC-S2 + UC-X1 for Lakeside and Harbor Trust. {RC}</li>
<li><b>Reviewers:</b> AEF Head of Sales, AEF RM lead, AEF Advisor Service lead, AEF Salesforce admin/IT, AEF Compliance (roles only).</li></ul>
<footer><p>Prepared by Twopir Consulting · Reference design, not a production implementation · fictional demo data · no Salesforce, Slack or AEF logos used.</p></footer>'''))

# ---------------------------------------------------------------- USE CASES
UCS = {
'sales': [
 dict(id='UC-S1', name='Advisor & firm relationship management', users='RMs (Tom Reyes, Ana Patel)', ch='CH-01, CH-09',
  problem=f'Advisor–firm relationships are one-to-one in CRM today (Contact.Account), so firm moves, multi-branch firms and advisors at more than one firm lose history; relationship, application, fund and service data sit in different places. {AS}',
  clicks=[f'Open {dl("home")} as Tom Reyes, then click Sarah Chen ({dl("contact_sarah")}).',
          'Walk the header: Senior Wealth Advisor, Lakeside Wealth Partners, CRD 5512047, Partner Gateway ID PG-118204, 11 donor funds, $18.4M advised.',
          f'Show the firm relationships list ({L("acr", "Account Contact Relationships")}): Lakeside is the primary (direct) firm; roles and dates keep history if she moves (UCS1-BR-01).',
          'Point to open opportunity o1 "Year-end DAF · new client" ($1.2M, Proposal), the open Case 00031207 and the activity timeline on the same page (UCS1-BR-03).',
          'Show priority 72 with its reasons and the "Open in the Agentforce demo" link; say it only appears when Data 360 is live (UCS1-BR-04).',
          f'Click Lakeside ({dl("account_lakeside")}): Firm Type, Partner Gateway Enabled, Stuck Applications, and advisors such as Mark Hollis and Aisha Khan.',
          f'Technical audience: open {dl("setup_flows")} and show FL-S03 Advisor – Firm Change Handler.'],
  say='"Tom has Sarah\'s whole relationship in one place: her firm and history, the deal, the application and the open service case. If she moves firms, the history moves with her and both RMs are told."',
  value=f'RMs prepare in minutes and never call an advisor blind to an open service issue (CH-07). {AS}',
  routes=['home', 'contact_sarah', 'account_lakeside', 'account_harbor', 'setup_flows'],
  real=['Lightning record pages with ' + L('dynf', 'Dynamic Forms') + ' and ' + L('dyna', 'Dynamic Actions'), L('acr', 'Contacts to Multiple Accounts') + ' (Account Contact Relationship)', L('timeline', 'Activity timeline'), 'Record-triggered Flow FL-S03'],
  illus=['Fund and advised-asset figures (advisor-level aggregates)', 'Priority 72 and reasons (Data 360 CI-05, enhancement when live)', 'Activity history entries'],
  fu=['Do advisors work at more than one firm or branch today, and how often do they move? ' + TBV, 'Should ownership follow the new firm\'s RM automatically (UCS1-BR-02)? ' + TBV, 'Is email and calendar capture wanted (' + L('eac', 'Einstein Activity Capture') + ', INT-14)? ' + TBV, 'Which Pardot / Account Engagement data should show on the advisor page (INT-13)? ' + TBV],
  comps=[('Advisor record (SCR-C02)', 'LP-01 Advisor Record Page <code>AEF_Advisor_Record_Page</code> ' + CFG + '; Account Contact Relationship ' + OOB + '; FL-S03 Advisor – Firm Change Handler <code>Advisor_Firm_Change_Handler</code> ' + CFG + '; CI-05 copy field (enhancement); AG-01 panel (link)'),
         ('Firm record (SCR-C03)', 'LP-02 Firm Record Page <code>AEF_Firm_Record_Page</code> ' + CFG + '; Account fields Firm Type, Firm ID, Partner Gateway Enabled, Stuck Applications, Firm Flag ' + CFG),
         ('Access', 'PS-01 AEF Sales – Relationship Manager; PSG-01 AEF Relationship Manager ' + CFG)]),
 dict(id='UC-S2', name='Opportunity-to-application pipeline and stuck-application recovery', users='RMs', ch='CH-04, CH-10',
  problem=f'Opportunities and donor applications are tracked separately; RMs cannot see which deals are blocked by an incomplete application, and stalls are spotted late. {AS}',
  clicks=[f'On {dl("home")} show Tom\'s stuck applications: DAP-2026-04471 Chen Family Foundation, step 2 of 4, Investment Policy Statement missing, idle 3 days, next to o1 ($1.2M, Proposal).',
          'Show the single follow-up task the daily check created (UCS2-BR-02: one open task per stuck application).',
          f'Open {dl("application_a1")}: Path on Gateway Step, Missing Item, Last Gateway Activity, Days Since Gateway Activity, Stuck Status = Stuck, Opportunity lookup to o1.',
          f'Open {dl("opportunity_o1")}: {L("path", "Path")} key fields and guidance; explain that FL-S04 blocks Closed Won until the application is Submitted (UCS2-BR-05).',
          f'Switch the Home to Ana Patel (step 10): Harbor Trust is flagged with 9 stuck applications at one firm (UCS2-BR-03); Keystone (6) is flagged for Tom too. Open {dl("applications")} (23 stuck by firm) and {dl("account_harbor")}.',
          f'Open {dl("report_apps")} (RPT-S02 Applications Started, Not Submitted).'],
  say='"Every morning the stuck check tells Tom which applications need a nudge and which deal they block. When five or more stall at one firm, Ana sees the pattern before the clients do."',
  value=f'Deals stop waiting silently on paperwork; firm-level patterns surface in days, not weeks. {AS}',
  routes=['home', 'application_a1', 'opportunity_o1', 'applications', 'account_harbor', 'report_apps'],
  real=[L('path', 'Path') + ' on Opportunity and Donor Application', L('flow', 'Schedule- and record-triggered Flows') + ' FL-S01, FL-S02, FL-S04', 'Invocable Apex AP-02', 'Lightning reports'],
  illus=['Idle-day counts (computed from the demo load date)', 'Real-time abandonment signals (Data 360 DA-01, enhancement)'],
  fu=['Do 2 and 7 days match how AEF thinks about stuck and stalled (UCS2-BR-01)? ' + TBV, 'Is every gateway application tied to one opportunity, or do RMs link them by hand (UCS2-BR-04)? ' + TBV, 'Should Closed Won wait for Submitted or for Donor Fund Created (UCS2-BR-05)? ' + TBV, 'What is the Donor Application object\'s real API name and status list? ' + TBV],
  comps=[('RM Home (SCR-C01)', 'LP-05 RM Home <code>AEF_RM_Home</code> ' + CFG + '; FL-S02 Donor Application – Daily Stuck Check <code>Donor_Application_Daily_Stuck_Check</code> (daily 06:00 ET) ' + CFG + '; AP-02 ApplicationExceptionService ' + CUS),
         ('Donor Application (SCR-C05)', 'LP-04 Donor Application Record Page <code>AEF_Donor_Application_Record_Page</code> ' + CFG + '; FL-S01 Donor Application – Link to Opportunity <code>Donor_Application_Link_Opportunity</code> ' + CFG),
         ('Opportunity (SCR-C04)', 'LP-03 Opportunity Record Page <code>AEF_Opportunity_Record_Page</code> ' + CFG + '; FL-S04 Opportunity – Closed Won Gate <code>Opportunity_Closed_Won_Gate</code> ' + CFG),
         ('Reports', 'RPT-S02 Applications Started, Not Submitted ' + CFG + '; enhancement: Data 360 Application Abandonment Flag / DA-01 (AD-24); AFA-05 "what\'s stuck" (link)')]),
 dict(id='UC-S3', name='Pipeline inspection, forecasting and sales leadership', users='Head of Sales (Ravi Menon)', ch='CH-11',
  problem=f'Pipeline and forecast reviews are spreadsheet-driven; leaders lack a weekly view of what changed. {AS} {TBV}',
  clicks=[f'Switch to Ravi Menon on {dl("leadership")} (LP-06 Sales Leadership Home).',
          f'Open {dl("pipeline")} ({L("pi", "Pipeline Inspection")}): team pipeline $14.4M across 6 open opportunities, Tom $7.5M and Ana $6.9M.',
          'Point to the flags: o5 Client DAF bundle (James Wu, Summit Ridge) in Proposal with 41 days no activity (UCS3-BR-04), and o3 closing Dec 20, within 2 days.',
          f'Open {dl("forecasts")} ({L("fc", "Collaborative Forecasts")}): Q4 2026 Commit $6.0M (o3), Best Case $2.1M (o1 $1.2M, o5 $0.9M), Closed $0; Q1 2027 Pipeline $6.3M. Quotas Tom $4.0M and Ana $5.0M are illustrative. If you move o1 to Negotiation, Commit rises to $7.2M (UCS3-BR-02).',
          f'Open {dl("dashboard")} (DB-S01 AEF Sales Leadership) and {dl("report_pipe")} (RPT-S01).',
          f'Open {dl("slack_sales")}: the Monday weekly pipeline digest posted by FL-S05.'],
  say='"Ravi\'s Monday review starts from what changed, not from a spreadsheet: which deals moved, which stalled, and what that does to the quarter."',
  value=f'One trusted forecast by close month; stalled proposals get coached before quarter end. {AS}',
  routes=['leadership', 'pipeline', 'forecasts', 'dashboard', 'report_pipe', 'slack_sales'],
  real=[L('pi', 'Pipeline Inspection') + ' (included in Enterprise+, must be enabled, needs historical trending)', L('fc', 'Collaborative Forecasts') + ' with forecast categories', L('dash', 'Lightning dashboards'), L('slack', 'Send Slack Message') + ' Flow action'],
  illus=['Quota figures (placeholders)', 'Pipeline change history', 'Slack workspace and channel (illustrative)'],
  fu=['Is Amount the expected initial contribution, or expected assets (UCS3-BR-01, R-26)? ' + TBV, 'Do the stage-to-category mappings match AEF\'s sales process (UCS3-BR-02)? ' + TBV, 'Which edition is AEF on, and is historical trending on? ' + TBV, 'Who should receive the Slack digest, and in which workspace? ' + TBV],
  comps=[('Leadership Home (SCR-C06)', 'LP-06 Sales Leadership Home <code>AEF_Sales_Leadership_Home</code> ' + CFG + '; Pipeline Inspection ' + OOB + '; PS-02 AEF Sales – Sales Leadership ' + CFG),
         ('Forecasts (SCR-C07)', 'Collaborative Forecasts (AD-25) ' + CFG + '; RPT-S03 Forecast vs Quota by RM ' + CFG),
         ('Dashboard (SCR-C08)', 'DB-S01 AEF Sales Leadership; RPT-S01 Advisor Pipeline by Stage ' + CFG),
         ('Slack (SCR-C23)', 'FL-S05 Weekly Pipeline Digest to Slack <code>Weekly_Pipeline_Digest_Slack</code> (Mondays 07:30 ET) ' + CFG + '; INT-08; AG-05 coaching (link)')]),
],
'service': [
 dict(id='UC-V1', name='Advisor service request intake and Omni-Channel routing', users='Advisor Service (Lena Park)', ch='CH-12, CH-07',
  problem=f'Advisor service requests arrive by email, phone and the gateway without consistent routing, ownership or SLA. {AS}',
  clicks=[f'Open the App Launcher, choose AEF Service Console ({dl("console")}). Lena Park opens the Omni-Channel utility and goes Available – Cases.',
          'Case 00031207 "Help with Investment Policy Statement" arrives, routed by the Investment Policy skill. Accept it.',
          f'On {dl("case_c1")} show the links (Sarah Chen, Lakeside, DAP-2026-04471) and the entitlement Advisor Service – Standard: first response met in 1 h 12 m, resolution due in 2 business days.',
          f'Open {dl("case_c4")}: Grace Liu\'s email became a case via {L("e2c", "Email-to-Case")} and routed to the Application Paperwork skill.',
          f'Open {dl("cases")} to show both record types.',
          f'Technical audience: {dl("setup_omni")} (queues, skills, AEF Skills – Cases routing, capacity 6) and FL-V01 using {L("route", "Route Work")}.'],
  say='"Whether Sarah writes in from the gateway or by email, the case lands with the right specialist within minutes, already linked to her application and on an SLA clock."',
  value=f'No request waits unassigned more than 30 minutes in business hours (UCV1-BR-02); every case has an owner and SLA. {PR}',
  routes=['console', 'case_c1', 'case_c4', 'cases', 'setup_omni'],
  real=[L('omni', 'Enhanced Omni-Channel') + ', ' + L('skills', 'skills-based routing') + ', ' + L('route', 'Route Work'), L('console', 'Lightning Service Console'), L('e2c', 'Email-to-Case'), L('ent', 'Entitlements')],
  illus=['Arrival timing of the routed case', 'Response times on the entitlement', 'Mailbox advisorservice@aef.example (placeholder)'],
  fu=['What volumes and channels does Advisor Service handle today (R-27)? ' + TBV, 'Which request types and skills match the real team? ' + TBV, 'Is Service Cloud licensed and live today? ' + TBV, 'Should phone be added later (skills-based routing is not for voice)? ' + TBV],
  comps=[('Service Console (SCR-C09)', 'APP-02 AEF Service Console ' + CFG + '; Enhanced Omni-Channel: queues Advisor Service, Application Operations, Fund Servicing; skills Investment Policy, Application Paperwork, Fund Servicing, Grants, Firm Escalation; routing configuration AEF Skills – Cases; presence Available – Cases, Busy, Away ' + CFG),
         ('Routing', 'FL-V01 Case – Omni-Channel Routing <code>Case_Omni_Channel_Routing</code> (Omni-Channel Flow) ' + CFG),
         ('Case (SCR-C10)', 'LP-07 Case Record Page – Console <code>AEF_Case_Console_Page</code> ' + CFG + '; FL-V02 Case – Assign Entitlement <code>Case_Assign_Entitlement</code> ' + CFG + '; EP-01 Advisor Service Standard ' + CFG + '; INT-11 Email-to-Case ' + CFG),
         ('Access', 'PS-03 AEF Service – Advisor Service Agent; PSG-02 AEF Advisor Service ' + CFG + '; AG-02 chat handoff lands in the same queue (link)')]),
 dict(id='UC-V2', name='Application exception management with entitlements and milestones', users='Lena Park, RMs', ch='CH-04, CH-13',
  problem=f'Stuck applications are handled one by one; patterns at one firm, such as a trust-officer signature step, are spotted late. {AS}',
  clicks=[f'Open {dl("case_c2")}: parent case 00031215 "Harbor Trust · 9 applications awaiting trust officer signature pages", created because 5 or more share a firm and issue (UCV2-BR-02).',
          'Show the First Response milestone warning from EP-02 Application Exception.',
          f'Open child {dl("case_c3")}: 00031216, DAP-2026-04463 Whitfield Charitable Fund, Kevin Doyle.',
          'Run MAC-02 Request signature page for the follow-up to Laura Kim, Trust Officer, Harbor Trust.',
          f'Click the swarm quick action (FL-V04) and open {dl("slack_ops")}: application numbers and issue type only; Ana Patel replies "On it, I\'ll call their trust desk this afternoon."',
          f'Open {dl("supervisor")} ({L("cmd", "Command Center for Service")}) to show backlog and milestone risk.'],
  say='"Twenty-three stuck applications become a short list of exceptions. Nine at Harbor Trust are one problem, one parent case, one call from Ana, and the clock is visible to everyone."',
  value=f'Exceptions are worked as patterns with SLAs and escalation at 14 days (UCV2-BR-03). {PR}',
  routes=['case_c2', 'case_c3', 'slack_ops', 'supervisor', 'setup_entitlements'],
  real=[L('ent', 'Entitlement processes and milestones'), L('cmd', 'Command Center for Service'), L('macro', 'Macros'), L('slack', 'Send Slack Message') + ' Flow action', 'Invocable Apex AP-02'],
  illus=['Only 00031216 of the 9 child cases is a record', 'Slack conversation (illustrative)', 'Milestone timers'],
  fu=['Should exceptions open at 7 days, and who owns them (UCV2-BR-01)? ' + TBV, 'Is "same business day" first response achievable for exceptions? ' + TBV, 'Is Slack approved for operational swarms, and what retention applies (SEC-10)? ' + TBV, 'Would ' + L('swarm', 'Swarming (Service Cloud for Slack)') + ' be wanted later? ' + RC],
  comps=[('Parent case (SCR-C11)', 'AP-02 ApplicationExceptionService (called by FL-S02) ' + CUS + '; Case record type Application Exception ' + CFG + '; AD-28'),
         ('Entitlements', 'FL-V02 Case – Assign Entitlement ' + CFG + '; EP-02 Application Exception (First Response 8 h, Resolution 3 business days, 14-day escalation) ' + CFG + '; FL-V05 Milestone – Warning and Violation Actions <code>Milestone_Warning_Actions</code> ' + CFG + ' (flow-based alternative ' + TBV + ')'),
         ('Swarm (SCR-C23)', 'FL-V04 Case – Post Swarm Request to Slack <code>Case_Post_Swarm_Slack</code> ' + CFG + '; MAC-02 Request signature page ' + CFG),
         ('Supervisor (SCR-C12)', 'Command Center for Service ' + OOB + '; enhancements: DA-01 can raise the same exception; AG-03 triage (link)')]),
 dict(id='UC-V3', name='Knowledge-guided resolution and service insights', users='Lena Park, AEF knowledge authors', ch='CH-14',
  problem=f'Answers to repeat advisor questions (IPS, successors, securities transfers) live in people\'s heads and PDFs, not in a governed knowledge base shared with the gateway. {AS}',
  clicks=[f'Back on {dl("case_c1")}, search Knowledge and attach KA-01 "Completing the Investment Policy Statement step".',
          'Run MAC-01 Send IPS help article; insert QT-01 IPS next steps in the reply.',
          f'In {L("anr", "Actions & Recommendations")} run FL-V03 Resolve Document Issue; close with a resolution reason (UCV3-BR-03).',
          f'Open {dl("knowledge")} and {dl("article_k1")}: Advisor FAQ record type, data category Investment Policy, channels Internal and Partner.',
          f'Open {dl("case_c5")}: 00031198 closed, "Answered with article KA-04".',
          f'Open {dl("service-dash")} (DB-V01): cases by request type, SLA compliance %, first-response time, open exceptions by firm.'],
  say='"Lena answers with AEF\'s approved article, not from memory, and the same article is what Sarah finds on the gateway next time."',
  value=f'Consistent, compliant answers; repeat questions move to self-service. {AS}',
  routes=['case_c1', 'knowledge', 'article_k1', 'case_c5', 'service-dash', 'setup_knowledge'],
  real=[L('kn', 'Lightning Knowledge') + ' with data categories and channels', L('macro', 'Macros') + ' and ' + L('qt', 'Quick Text'), L('anr', 'Actions & Recommendations') + ' with a screen flow', L('dash', 'Lightning dashboards')],
  illus=['Article text (AEF policy specifics ' + TBV + ')', 'Dashboard figures'],
  fu=['Who owns each article and who approves Partner-channel publishing (UCV3-BR-01)? ' + TBV, 'Which AEF policy documents should articles link to (KN-01..KN-04)? ' + TBV, 'Is ' + L('ecc', 'Einstein Case Classification') + ' worth it later (needs 400+ closed cases)? ' + RC],
  comps=[('Case workspace (SCR-C10)', 'LP-07 with Knowledge and Actions & Recommendations ' + CFG + '; FL-V03 Resolve Document Issue <code>Resolve_Document_Issue</code> (screen flow) ' + CFG + '; MAC-01 Send IPS help article, QT-01 IPS next steps ' + CFG),
         ('Knowledge (SCR-C13)', 'Lightning Knowledge record type Advisor FAQ; data categories Applications, Investment Policy, Successors, Securities Transfers, Grants; channels Internal app and Partner (Gateway) ' + CFG + '; PS-04 AEF Service – Knowledge Author'),
         ('Dashboard (SCR-C14)', 'DB-V01 Advisor Service Overview ' + CFG)]),
],
'experience': [
 dict(id='UC-X1', name='Advisor application tracking and document upload on Partner Gateway', users='Advisors (Sarah Chen)', ch='CH-15, CH-04',
  problem=f'Advisors cannot see everything about their own applications and cases in one place, so they phone or email AEF for status. {AS}',
  clicks=[f'App Launcher → Partner Gateway. Sarah Chen signs in to {dl("gw")} (SP-01 Home).',
          f'Open {dl("gw-apps")} (SP-02 My Applications): only her own applications (UCX1-BR-01), with plain-language status (UCX1-BR-03).',
          f'Open {dl("gw-app_a1")}: DAP-2026-04471, step 2 of 4, Investment Policy Statement missing.',
          'Click Upload document: FL-X01 with the File Upload component (PDF, JPG, PNG up to 25 MB, UCX1-BR-02). Upload the IPS.',
          f'Switch back to AEF Sales {dl("home")} (step 30): DAP-2026-04471 is on track at step 3; Tom\'s firms drop from 12 to 11 stuck applications and the org from 23 to 22. Open {dl("application_a1")} to show Last Gateway Activity updated.',
          f'Technical audience: {dl("setup_lwc")}, {dl("setup_apex")} and {dl("setup_sharing")}.'],
  say='"Sarah sees exactly what is missing and fixes it herself at 9 pm. AEF sees it the next morning without a phone call."',
  value=f'Fewer status calls and emails; faster fund opening. {AS}',
  routes=['gw', 'gw-apps', 'gw-app_a1', 'home', 'application_a1', 'setup_lwc'],
  real=[L('tmpl', 'Experience Cloud site') + ' (Customer Service template recommended, AD-30)', L('upload', 'File Upload') + ' screen component in a site flow', L('ss', 'Sharing sets'), 'LWC-01 backed by Apex AP-01'],
  illus=['Sign-in (no real identity provider)', 'The upload (no file is stored)', 'Notification to the RM'],
  fu=['What does Partner Gateway run on today, and can it move to Experience Cloud (AD-21, R-19)? ' + TBV, 'Which file types and sizes are needed, and how are files scanned (SEC-18)? ' + TBV, 'How will existing gateway users and applications be migrated (R-25)? ' + TBV],
  comps=[('Gateway Home (SCR-C15)', 'APP-03 Partner Gateway ' + CFG + '; SP-01 Home'),
         ('My Applications + detail (SCR-C16)', 'SP-02 My Applications, SP-03 Application Detail; LWC-01 gatewayApplicationTracker ' + CUS + '; AP-01 GatewayApplicationController (<code>with sharing</code>, <code>WITH USER_MODE</code>) ' + CUS + '; FL-X01 Gateway – Upload Application Document <code>Gateway_Upload_Application_Document</code> ' + CFG),
         ('Access', 'SS-01 Gateway Advisors – Own Records; profile Gateway Advisor; PS-05 Partner Gateway – Advisor ' + CFG + '; SEC-14, SEC-18, SEC-20')]),
 dict(id='UC-X2', name='Advisor help center and case self-service', users='Advisors (Sarah Chen)', ch='CH-14, CH-15, CH-12',
  problem=f'Advisors cannot find answers to repeat questions themselves, and requests they send have no visible status. {AS}',
  clicks=[f'Open {dl("gw-help")} (SP-04) and search "investment policy".',
          f'Open {dl("gw-article_k1")} (SP-05): the same KA-01 Lena uses, published to the Partner channel.',
          f'Still need help: open {dl("gw-contact")} (SP-06, FL-X02). The form suggests articles first, then creates Case 00031207 and records that an article was viewed (UCX2-BR-01).',
          f'Open {dl("gw-cases")} (SP-07) and {dl("gw-case_c1")}: status, public comments and the owner\'s first name only (UCV1-BR-04).',
          f'Switch to {dl("case_c1")} to show the same case in the console, routed to Lena (UC-V1).'],
  say='"Most questions end at the article. When they don\'t, the case is created with context and Sarah can follow it without chasing anyone."',
  value=f'Deflected repeat questions; advisors see status; AEF sees which articles help. {AS}',
  routes=['gw-help', 'gw-article_k1', 'gw-contact', 'gw-cases', 'gw-case_c1', 'case_c1'],
  real=[L('knsite', 'Knowledge in sites') + ' via data categories', 'Screen flow on a site (alternative: ' + L('csf', 'Contact Support Form') + ')', 'Case list and detail components'],
  illus=['Search results', 'Article text', 'Case status timing'],
  fu=['Which articles are approved for advisors at launch (R-24)? ' + TBV, 'Should advisors be able to close their own cases (UCX2-BR-02)? ' + TBV, 'Should AG-02 chat be offered on the same page later? ' + RC],
  comps=[('Help Center + article (SCR-C17)', 'SP-04 Help Center, SP-05 Article; Knowledge channel Partner; SEC-19 ' + CFG),
         ('Contact AEF (SCR-C18)', 'SP-06 Contact AEF; FL-X02 Gateway – Contact AEF <code>Gateway_Contact_AEF</code> ' + CFG + '; Case field Article Viewed Before Submit'),
         ('My Cases (SCR-C19)', 'SP-07 My Cases (Case list + Case Detail) ' + OOB + '; SS-01; SEC-21 internal comments hidden ' + CFG + '; AG-02 chat (link)')]),
 dict(id='UC-X3', name='Firm workspace and delegated advisor administration', users='Advisor-firm admins (Mark Hollis, Lakeside)', ch='CH-16, CH-15',
  problem=f'Advisor firms cannot manage their own advisors\' gateway access; AEF staff handle every access change. {AS}',
  clicks=[f'Open {dl("gw-register")} (SP-10 Request Access): Aisha Khan enters her CRD number and work email; AP-03 matches them to her Contact at Lakeside and sets Pending approval (UCX3-BR-03).',
          f'Switch to Mark Hollis on {dl("gw-firm")} (SP-08 Firm Workspace): all Lakeside applications and cases, read-only, none from other firms (UCX3-BR-01); RPT-X01 My Firm\'s Applications.',
          f'Open {dl("gw-users")} (SP-09 Manage Advisors): approve Aisha Khan; status becomes Active and Lakeside\'s gateway users go from 9 to 10.',
          'Point out there is no option to grant firm-admin rights: AEF only (UCX3-BR-02).',
          f'Technical audience: {dl("setup_site")} (audience Firm Admins, guest settings) and {dl("setup_sharing")} (SS-02, external roles).'],
  say='"Mark runs Lakeside\'s own access: he sees his firm\'s work and approves his own people. AEF keeps control of who becomes an admin."',
  value=f'Fewer access tickets for AEF; firms see their whole book with AEF. {AS}',
  routes=['gw-register', 'gw-firm', 'gw-users', 'setup_site', 'setup_sharing'],
  real=[L('deua', 'Delegated external user administration'), L('selfreg', 'Configurable self-registration') + ' with <code>Auth.ConfigurableSelfRegHandler</code>', L('aud', 'Audiences'), 'External roles and ' + L('ss', 'sharing sets'), L('guest', 'Secure guest user record access')],
  illus=['Sign-in as Mark Hollis', 'Approval effect on the user record', 'Firm report figures'],
  fu=['Which person at each firm should be the firm admin, and how is that agreed? ' + TBV, 'Should non-matching registrations always go to Advisor Service (UCX3-BR-03)? ' + TBV, 'What MFA / SSO policy applies to external users (SEC-22)? ' + TBV, 'Does the self-registration handler fit the chosen template (AP-03)? ' + TBV],
  comps=[('Firm Workspace (SCR-C20)', 'SP-08 Firm Workspace; audience Firm Admins; RPT-X01 My Firm\'s Applications; SS-02 Gateway Firm Admins – Firm Records; profile Gateway Firm Admin ' + CFG),
         ('Manage Advisors (SCR-C21)', 'SP-09 Manage Advisors; Delegated External User Administration on the firm admin profile ' + CFG + '; PS-06 Partner Gateway – Firm Admin; SEC-15, SEC-17'),
         ('Request Access (SCR-C22)', 'SP-10 Request Access; AP-03 AdvisorSelfRegistrationHandler ' + CUS + '; FL-X03 Gateway – Access Request Review <code>Gateway_Access_Request_Review</code> ' + CFG + '; SEC-16 guest lockdown')]),
]}

INTRO = {
 'sales': ('Sales Cloud: from one advisor page to the forecast', 'Tom Reyes and Ana Patel work in <b>AEF Sales</b>; Ravi Menon uses the same app with his Sales Leadership Home. Start every Sales block on ' + dl('home') + '.'),
 'service': ('Service Cloud: route, resolve and manage exceptions to an SLA', 'Lena Park works in the <b>AEF Service Console</b>. Open the Omni-Channel utility first and set Available – Cases. Start on ' + dl('console') + '.'),
 'experience': ('Experience Cloud: Partner Gateway for advisors and firm admins', 'Sarah Chen and Mark Hollis use <b>Partner Gateway</b>, an Experience Cloud site in the same org (AD-21, ' + TBV + '). Start on ' + dl('gw') + '.'),
}

def uc_block(u):
    sid = u['id'].lower()
    return f'''<section class="band uc" id="{sid}"><div class="in">
<p class="eyebrow">{u['id']} · {e(u['users'])} · {u['ch']}</p><h2>{e(u['name'])}</h2>
<div class="tt"><div class="ttc"><h3>1 · Problem</h3><p>{u['problem']}</p></div>
<div class="ttc"><h3>2 · What to click</h3><ol class="steps">{''.join(f'<li>{c}</li>' for c in u['clicks'])}</ol></div>
<div class="ttc"><h3>3 · What to say</h3><p class="say">{e(u['say'])}</p></div>
<div class="ttc"><h3>4 · Value</h3><p>{u['value']}</p></div></div>
<p class="routes"><b>Walkthrough steps:</b> {', '.join(str(i) + ' ' + e(STEPS[i-1][3]) for i in UCOF.get(u['id'], []))}<br><b>Demo routes:</b> {' '.join(dl(r) for r in u['routes'])}</p>
<div class="g2"><div class="box"><h3>Real platform mechanics</h3><ul class="v">{''.join(f'<li>{x}</li>' for x in u['real'])}</ul></div>
<div class="box"><h3>Illustrative in the demo</h3><ul class="x">{''.join(f'<li>{x}</li>' for x in u['illus'])}</ul></div></div>
<h3>Follow-up questions to ask AEF</h3><ul>{''.join(f'<li>{x}</li>' for x in u['fu'])}</ul>
<h3>Components behind each screen</h3>{table(['Screen', 'Components (FOUNDATION-CORE §8)'], [[f'<b>{e(a)}</b>', b] for a, b in u['comps']])}
<p class="sm">Requirements: <a href="{BRD}#{CLOUD[u['id']]}">BRD · {CLOUD[u['id']].capitalize()} tab · {u['id']}</a> · Build cards: <a href="{ARCH}#{CLOUD[u['id']]}">Architecture · {CLOUD[u['id']].capitalize()} tab</a></p>
</div></section>'''

CLOUD = {u['id']: k for k, v in UCS.items() for u in v}

def cloud_panel(k):
    t, intro = INTRO[k]
    head = f'<section class="band"><div class="in"><h2>{t}</h2><p>{intro}</p>' + table(['Use case', 'Hero moment', 'Open'], [[f'<a href="#{u["id"].lower()}">{u["id"]} · {e(u["name"])}</a>', e(u['say'].strip('"')), dl(u['routes'][0])] for u in UCS[k]]) + '</div></section>'
    return head + ''.join(uc_block(u) for u in UCS[k])

# ---------------------------------------------------------------- PAGE
TABS = [('overview', 'Overview'), ('sales', 'Sales'), ('service', 'Service'), ('experience', 'Experience')]
rails = {
 'overview': [('ov-info', 'Document information'), ('ov-what', 'What it is'), ('ov-run', 'How to run'), ('ov-steps', 'Walkthrough steps'), ('ov-cast', 'Cast & records'), ('ov-story', 'Hero story'), ('ov-tour', 'Screen tour'), ('ov-qa', 'Client questions'), ('ov-gloss', 'Glossary'), ('ov-trace', 'Screen map'), ('ov-sum', 'Summary')],
 'sales': [(u['id'].lower(), u['id']) for u in UCS['sales']],
 'service': [(u['id'].lower(), u['id']) for u in UCS['service']],
 'experience': [(u['id'].lower(), u['id']) for u in UCS['experience']],
}
panels = {'overview': ''.join(ov), 'sales': cloud_panel('sales'), 'service': cloud_panel('service'), 'experience': cloud_panel('experience')}

extra_css = '''
.hero{background:light-dark(#014486,#0b1d33)}
.ref{display:inline-block;margin-left:6px;background:#fff;color:#014486;border-radius:6px;padding:3px 10px;font-size:14px;font-weight:700}
.tabs{display:flex;gap:4px;padding:0 max(5vw,16px);background:var(--bg);border-bottom:1px solid var(--line);overflow-x:auto;position:sticky;top:0;z-index:6}
.tabs button{flex:none;font:inherit;font-weight:600;background:none;border:0;border-bottom:3px solid transparent;color:var(--mute);padding:12px 14px;cursor:pointer;min-height:44px}
.tabs button[aria-selected=true]{color:var(--brand);border-bottom-color:var(--brand)}
.tabs button:focus-visible,.rt:focus-visible{outline:3px solid var(--brand);outline-offset:-3px}
.scroll{position:static!important}
@media(min-width:900px){.scroll{position:sticky!important;top:47px;z-index:5}}
html{scroll-padding-top:110px}
.route div{flex:1 1 170px}
.route3{display:flex;flex-wrap:wrap;margin:14px 0}.route3 div{flex:1 1 200px;padding:10px 14px;border-top:6px solid var(--brand);background:var(--alt)}
.route3 .v{border-color:#2e844a}.route3 .x{border-color:#a96404}.route3 b{display:block}
.cast{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:12px;margin:12px 0}
.pc{border:1px solid var(--line);border-radius:10px;padding:12px 14px;background:var(--bg)}
.pc b{display:block;font-size:17px}.pc .rl{display:block;color:var(--deep);font-size:14px}.pc .ap{display:block;color:var(--mute);font-size:13px}.pc p{margin:6px 0 0;font-size:14px}
.eyebrow{margin:0;color:var(--mute);font-size:14px;font-weight:600}
.tt{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px 20px}
@media(max-width:800px){.tt{grid-template-columns:minmax(0,1fr)}}
.ttc h3{margin-top:10px}
.routes{line-height:2}.routes .rt{display:inline-block;border:1px solid var(--line);border-radius:14px;padding:0 10px;margin:2px;font-size:14px;text-decoration:none}
.bt{display:inline-block;font-size:12px;font-weight:600;border-radius:4px;padding:0 6px;margin-left:4px;border:1px solid var(--line);white-space:nowrap}
.oob{color:var(--ok)}.cfg{color:var(--brand)}.cus{color:var(--ai)}
.sm{font-size:14px;color:var(--mute)}
section.band.uc:nth-of-type(odd){background:var(--alt)}
[role=tabpanel][hidden]{display:none}
td{overflow-wrap:anywhere}
'''

hero = f'''<header class="band hero"><div class="in"><span class="note">Demo guide · fictional sample data · Twopir Consulting · Version 1.0 · 18 Dec 2026</span><span class="ref">Reference design, not a production implementation</span>
<h1>One AEF org, three clouds, one advisor journey</h1>
<p class="lead">This guide helps the team learn and present the AEF Core CRM demo: Sales Cloud for relationship managers and sales leaders, Service Cloud for Advisor Service, and Experience Cloud for advisors and firm admins on Partner Gateway. Open the <a href="{D}">demo</a> beside this guide.</p>
<div class="route">{''.join(f'<div><b>{a}</b><span>{e(b)}</span></div>' for a, b in [('Sales · UC-S1..S3', 'AEF Sales · Tom, Ana, Ravi'), ('Service · UC-V1..V3', 'AEF Service Console · Lena'), ('Experience · UC-X1..X3', 'Partner Gateway · Sarah, Mark')])}</div></div></header>'''

tabbar = '<div class="tabs" role="tablist" aria-label="Guide sections">' + ''.join(f'<button type="button" role="tab" id="tab-{k}" aria-controls="{k}" aria-selected="{"true" if k == "overview" else "false"}" tabindex="{0 if k == "overview" else -1}">{t}</button>' for k, t in TABS) + '</div>'
body = ''.join(f'<div role="tabpanel" id="{k}" aria-labelledby="tab-{k}" tabindex="-1"{"" if k == "overview" else " hidden"}><nav class="scroll" aria-label="{t} sections">' + ''.join(f'<a href="#{i}">{e(n)}</a>' for i, n in rails[k]) + '</nav>' + panels[k] + '</div>' for k, t in TABS)

js = '''<script>{
const tabs=[...document.querySelectorAll('[role=tab]')],ids=tabs.map(t=>t.getAttribute('aria-controls'));
function show(id,focusTab){tabs.forEach(t=>{const on=t.getAttribute('aria-controls')===id;t.setAttribute('aria-selected',on);t.tabIndex=on?0:-1;document.getElementById(t.getAttribute('aria-controls')).hidden=!on;if(on&&focusTab)t.focus();});}
function route(){const h=decodeURIComponent(location.hash.slice(1));if(!h||ids.includes(h)){show(h||'overview');if(h)window.scrollTo(0,0);return;}
 const el=document.getElementById(h);if(!el)return show('overview');const p=el.closest('[role=tabpanel]');if(p)show(p.id);requestAnimationFrame(()=>el.scrollIntoView());}
tabs.forEach((t,i)=>{t.addEventListener('click',()=>{const id=t.getAttribute('aria-controls');if(location.hash!=='#'+id)location.hash=id;else show(id);});
 t.addEventListener('keydown',ev=>{let j=null;if(ev.key==='ArrowRight')j=(i+1)%tabs.length;else if(ev.key==='ArrowLeft')j=(i-1+tabs.length)%tabs.length;else if(ev.key==='Home')j=0;else if(ev.key==='End')j=tabs.length-1;if(j===null)return;ev.preventDefault();const id=tabs[j].getAttribute('aria-controls');history.replaceState(null,'','#'+id);show(id,true);});});
window.addEventListener('hashchange',route);route();
document.addEventListener('keydown',ev=>{if(ev.key!=='Escape')return;document.querySelectorAll('details[open]').forEach(d=>{if(d.contains(document.activeElement)){d.open=false;d.querySelector('summary').focus();}});});
}</script>'''

head = f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>{TITLE}</title>
<meta name="claude:search" content="A presenter guide for the AEF Core CRM demo covering Sales Cloud, Service Cloud and Experience Cloud in one org for a donor-advised fund sponsor that works through financial advisors. It explains what the demo is and is not, how to run it, the cast and records, the end-to-end story, talk tracks for nine use cases, client questions, a glossary and a screen-to-design map. Reference design, not a production implementation.">
<meta name="viewport" content="width=device-width,initial-scale=1">
<style>{css}{extra_css}</style></head><body>'''

out = head + hero + tabbar + '<main>' + body + '</main>' + js + '</body></html>'
open(os.path.join(H, 'index.html'), 'w', encoding='utf-8').write(out)
print('index.html', len(out.encode()), 'bytes; qa', len(qa), 'glossary', len(gl), 'ucs', sum(len(v) for v in UCS.values()))
