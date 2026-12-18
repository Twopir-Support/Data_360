# AEF Core CRM (Sales · Service · Experience Cloud): shared foundation

**Reference design, not a production implementation.** Every artifact in this set carries that label in its header and Document information.

Every AEF **Core CRM** artifact MUST read, in order: `aef/FOUNDATION.md` (client facts, labels, Data 360 registry), `aef/agentforce/FOUNDATION-AF.md` (Agentforce layer, demo v2 cast), then this file. Do not contradict either. This set **extends** the Data 360 "Advisor 360 Intelligence" set and the Agentforce set: same client, same org, same fictional cast and records. It adds the core CRM processes those sets assume (relationship management, pipeline, forecasting, case management, routing, SLAs, knowledge, the Partner Gateway site). Existing artifacts and files are NOT modified; existing IDs keep their meaning; this file adds new IDs only. Version 1.1 · 18 Dec 2026 · Twopir Consulting. v1.1: UCV2-BR-02 clarification; AP-03 uses an inner `without sharing` helper AdvisorMatcher (security review, To Be Validated); catalogue gaps G-01..G-11 listed in the architecture a14 (custom notification type, User-status flow, custom permission Gateway_Firm_Admin, Case Issue Category, milestone completion, entitlements for new firms, unassigned-case alert, CRD on User, platform event, upload cap/scanning, reopen validation rule) are open decisions.

Data 360, Agentforce and Slack appear in this set **only where they support a core CRM use case**, and always by reference to their existing IDs (CI-, SEG-, DA-, AG-, AF*-, INT-08). Nothing in this set requires Data 360 or Agentforce to be live: every use case works on core CRM alone, and the Data 360 / Agentforce items are marked "enhancement when live".

## 0. Artifact links (reserved 18 Dec 2026; republish with base_version from get_artifact)

| | Title | Slug | URL | Folder |
|---|---|---|---|---|
| A | AEF Core CRM – Business Requirements Document | 17fd1354-cb07-415e-a2b4-ac05247e56dd | https://claude.ai/artifact/3xot3QfL6fDCAH1d1gddtp | aef/core-crm/brd/ |
| B | AEF Core CRM – Solution Architecture | f867e27e-dbb8-41fe-8c1f-d761cbf70c84 | https://claude.ai/artifact/Xg72ujvadbXcFMFYuHFzqq | aef/core-crm/architecture/ |
| C1 | AEF Core CRM – Salesforce Demo | 434aefd1-75d2-4315-a1f7-fdef5b1a70de | https://claude.ai/artifact/9JxU9dNTNQv9ncwk9bFmWD | aef/core-crm/demo/ |
| C2 | AEF Core CRM demo · learning and presentation guide | f1249407-6a6e-4add-b53d-3d69eb2fc274 | https://claude.ai/artifact/Wn61aEn9xDieFRusvhohC7 | aef/core-crm/demo-guide/ |
| D | AEF Core CRM · Potential Implementation Issues & Challenges | 0837d2ce-801f-4ffb-9d5b-41fbeb445e6b | https://claude.ai/artifact/21rnsyazaRfHeUDEaMKvJn | aef/core-crm/issues/ |
| E | AEF Core CRM – Salesforce DevOps & Copado Implementation | 2ea40bf9-7601-43ef-a076-496972d82e0e | https://claude.ai/artifact/6m3eBSWL1XY5pSXSE63vey | aef/core-crm/devops/ |

Prior sets (link as "Foundation" in Related documents; never modify):
- Data 360 Advisor 360 set: BRD https://claude.ai/artifact/GLAafQE5jh4kQxWJ3uQXGi · Architecture https://claude.ai/artifact/9eC81v6fAGgyxw1yJCMjdk · Demo https://claude.ai/artifact/YMqQ7HoFNbgNxmhVhh5rKs
- Agentforce set: BRD https://claude.ai/artifact/3Jww41CEBuN5SNf4DgnAFk · Architecture https://claude.ai/artifact/Xfcj1uWhwbFTfXPV2Ab25B · Demo https://claude.ai/artifact/9iL2UYPFcJH4tJLbaRVDnn · Issues https://claude.ai/artifact/Wh3vrraChTc9tQsxWoBLvV · DevOps https://claude.ai/artifact/XCN94vqpweyvw96s1a7hvW

Related-documents links are plain `<a href>`. Cross-artifact deep links use plain hashes (`…/9JxU9dNTNQv9ncwk9bFmWD#case_c1`, `…/21rnsyazaRfHeUDEaMKvJn#PI-C05`).

## 1. Intake (submitted 18 Dec 2026)
- Industry: Financial Services (donor-advised fund sponsor / philanthropy).
- Products: **Sales Cloud, Service Cloud, Experience Cloud** (core). Existing Data 360, Agentforce and Slack used only where they support a use case.
- Artifacts: A BRD, B Solution Architecture, C Demo + presentation guide, D Potential Problems (**18 issues**), E DevOps & Copado.
- Use cases: **9** (3 Sales, 3 Service, 3 Experience); the skill default range is 3–7, 9 chosen by the user.
- Audience: Mixed (business leaders and technical team).
- Stakeholders / delivery team: none given → roles only, as in the prior sets (AEF Head of Sales, AEF RM lead, AEF Advisor Service lead, AEF Salesforce admin/IT, AEF Compliance; Twopir: Salesforce Apex/Flow developer, Experience Cloud / LWC developer, developer/reviewer/release owner). Never invent personal names for real people.
- Constraints: none given (timeline, licences, editions, compliance → To Be Validated).
- Modes: **Client-specific** (client context + aefonline.org, reused from FOUNDATION.md §3) + **Feature-specific** (Sales, Service, Experience Cloud) + **Industry playbook (Financial Services)** for gaps, labelled Assumption. Builds on the Data 360 and Agentforce foundations.
- Every artifact: tabs **Overview | Sales | Service | Experience** (architecture adds **Shared**: data model, security, integrations). Potential Problems and DevOps are one page each with a cloud filter (All / Sales / Service / Experience / Shared).

## 2. Labels and build types
Exactly one label per substantive statement: **Known Context** · **Assumption** · **Proposed Requirement** · **To Be Validated** · **Recommendation**. Architecture components also carry a build type: **Out of the box** · **Configuration** · **Custom development**.

Known Context sources: the client brief (FOUNDATION.md §3.2, cite "Client brief (16 Dec 2026)"), the intake for this set (cite "Client brief (18 Dec 2026)": Accounts = advisor firms, Contacts = advisors, advisors open and manage DAF applications for their clients; systems Partner Gateway, Pardot / Marketing Cloud, Snowflake), and aefonline.org pages listed in FOUNDATION.md §3.1.

## 3. Client facts reused (do not restate as new research)
- AEF: independent DAF sponsor since 1993, Hudson OH; advisor-led model; AEF hires the advisor at the donor's recommendation; open architecture custodians; minimums $25,000 initial, $1,000 later, $10,000 maintenance, $250 grant; grants typically 5–10 business days. (Known Context, aefonline.org; FOUNDATION.md §3.1)
- Fund opening: register in **Partner Gateway** → online fund application → transfer assets. Partner Gateway (gateway.aefonline.org) = application, status and notifications; paperwork upload/download; real-time status updates. (Known Context, aefonline.org)
- Salesforce today: Account = advisor firm, Contact = advisor, Opportunity = potential business; Won Opportunity → Donor Application → Donor Fund → Investment Account progression; existing Prospecting/Opportunity pipelines, sales dashboards, Flow and Apex automation. Object API names not supplied → descriptive names only (To Be Validated). (Known Context, client brief)
- Whether Service Cloud is licensed/live, and what platform Partner Gateway runs on, are **To Be Validated** (AD-04, AD-11, R-03).

## 4. Processes touched (reuse P-01…P-06 from FOUNDATION.md)
P-01 relationship development (UC-S1, UC-S3) · P-03 fund application (UC-S2, UC-V2, UC-X1) · P-04 fund establishment (UC-S2) · P-05 ongoing servicing (UC-V1, UC-V3, UC-X2) · P-06 performance monitoring (UC-S3, UC-X3). New: **P-07 Partner Gateway access and firm administration** (UC-X3).

## 5. Challenges (new hypotheses; extend CH-01…CH-08)
- CH-09 Advisor–firm relationships are one-to-one in CRM today (Contact.Account), so firm moves, multi-branch firms and advisors at more than one firm lose history. Label: Assumption (common with Account = firm, Contact = advisor).
- CH-10 Opportunities and donor applications are tracked separately; RMs cannot see in one list which deals are blocked by an incomplete application. Label: Assumption.
- CH-11 Pipeline and forecast reviews are spreadsheet-driven; leaders lack a weekly view of what changed. Label: Assumption → To Be Validated with the Head of Sales.
- CH-12 Advisor service requests arrive by email, phone and the gateway without consistent routing, ownership or SLA. Label: Assumption.
- CH-13 Stuck applications are handled one by one; patterns at one firm (e.g. a trust-officer signature step) are spotted late. Label: Assumption (illustrated by the demo canon: 9 of 23 at Harbor Trust).
- CH-14 Answers to repeat advisor questions (IPS, successors, securities transfers) live in people's heads and PDFs, not in a governed knowledge base shared with the gateway. Label: Assumption.
- CH-15 Advisors cannot see everything about their own applications and cases in one place, so they phone or email AEF for status. Label: Assumption.
- CH-16 Advisor firms cannot manage their own advisors' gateway access; AEF staff handle every access change. Label: Assumption.

## 6. Use cases (exactly 9; IDs fixed)

| ID | Cloud | Name | Primary users | Challenges | Hero moment (demo canon) |
|---|---|---|---|---|---|
| UC-S1 | Sales | Advisor & firm relationship management | RMs (Tom Reyes, Ana Patel) | CH-01, CH-09 | Tom opens Sarah Chen; sees her Lakeside relationship, branch, funds, open opportunities, open case and priority 72 (Data 360 enhancement) on one page |
| UC-S2 | Sales | Opportunity-to-application pipeline and stuck-application recovery | RMs | CH-04, CH-10 | Tom's Home shows DAP-2026-04471 stuck 3 days at IPS step, linked to opportunity "Year-end DAF · new client" ($1.2M, Proposal); Ana sees 9 stuck at Harbor Trust |
| UC-S3 | Sales | Pipeline inspection, forecasting and sales leadership | Head of Sales (Ravi Menon) | CH-11 | Ravi reviews team pipeline $14.4M (Tom $7.5M, Ana $6.9M) in Pipeline Inspection and the Q4 forecast; flags James Wu's proposal stalled 41 days |
| UC-V1 | Service | Advisor service request intake and Omni-Channel routing | Advisor Service (Lena Park) | CH-12, CH-07 | Case 00031207 "Help with Investment Policy Statement" from Sarah Chen is routed by skill to Lena in the Service Console with its entitlement |
| UC-V2 | Service | Application exception management with entitlements and milestones | Lena Park, RMs | CH-04, CH-13 | 23 stuck applications; 9 at Harbor Trust roll up to parent case 00031215; milestone warning; swarm in Slack #aef-app-ops; Ana Patel calls the Harbor trust desk |
| UC-V3 | Service | Knowledge-guided resolution and service insights | Lena Park, AEF knowledge authors | CH-14 | Lena attaches article "Completing the Investment Policy Statement step" to 00031207 and runs the "Resolve Document Issue" guided flow; service dashboard shows SLA compliance |
| UC-X1 | Experience | Advisor application tracking and document upload on Partner Gateway | Advisors (Sarah Chen) | CH-15, CH-04 | Sarah signs in, opens DAP-2026-04471 (step 2 of 4, IPS missing), uploads the IPS; status and Tom's work list update |
| UC-X2 | Experience | Advisor help center and case self-service | Advisors (Sarah Chen) | CH-14, CH-15, CH-12 | Sarah searches "investment policy", reads the article, still needs help and submits "Contact AEF" → Case 00031207; she follows it under My Cases |
| UC-X3 | Experience | Firm workspace and delegated advisor administration | Advisor-firm admins (Mark Hollis, Lakeside) | CH-16, CH-15 | Mark Hollis (Managing Partner, Lakeside firm admin) sees Lakeside's applications and approves Aisha Khan's Partner Gateway access request |

Overview story (every artifact's Overview tab tells this end to end): Sarah Chen starts DAP-2026-04471 for the Chen Family Foundation and stops at the IPS step (X1) → the daily stuck check flags it and Tom Reyes sees it on his Home next to the $1.2M opportunity (S2, S1) → Sarah searches the help center and opens Case 00031207 (X2) → Omni-Channel routes it to Lena Park with an entitlement (V1) → Lena resolves it with a knowledge article and guided flow (V3) → Sarah uploads the IPS (X1) → the application advances and the opportunity moves; Ravi Menon sees it in Pipeline Inspection and the forecast (S3). In parallel, 23 stuck applications (9 at Harbor Trust) become exception cases with milestones and a Slack swarm; Ana Patel calls the Harbor trust desk (V2). Mark Hollis manages Lakeside's own advisors in the firm workspace (X3).

### Business rules (IDs fixed; add more beneath)
- UCS1-BR-01 An advisor has one primary firm (Contact.Account) and may have other firm relationships (Account Contact Relationship) with role, start and end dates; history is never deleted (aligns with UC1-BR-02).
- UCS1-BR-02 When an advisor's primary firm changes, ownership follows the new firm's owning RM and both RMs are notified; open applications and cases stay with the advisor.
- UCS1-BR-03 The advisor page shows open opportunities, applications, funds and open cases; fund figures are advisor-level aggregates (UC1-BR-03).
- UCS1-BR-04 Priority score and reasons appear only when Data 360 is live (CI-05 copy field); otherwise the section is hidden, not blank.
- UCS2-BR-01 **Stuck** = Donor Application status Started or In Progress and no gateway activity for **2 or more days** (attention level, matches the existing demo canon). **Stalled** = no activity for **7 or more days** (UC3-BR-01, exception level). Thresholds Proposed Requirement, To Be Validated.
- UCS2-BR-02 A stuck application creates at most one open follow-up task for the owning RM (UC3-BR-02 extended to the 2-day level).
- UCS2-BR-03 When 5 or more applications at one firm are stuck, the firm is flagged for the firm's RM (matches the canon rule used by AG-03).
- UCS2-BR-04 A gateway application is linked to the advisor's open "New Donor Fund" opportunity when exactly one exists; otherwise the RM is asked to link it.
- UCS2-BR-05 An opportunity cannot move to Closed Won until its linked application is Submitted or later (Proposed Requirement).
- UCS3-BR-01 Opportunity Amount = expected initial contribution to the new fund (US$); forecasts use Amount by close month (Proposed Requirement, To Be Validated with the Head of Sales).
- UCS3-BR-02 Forecast categories map from stage: Prospecting–Needs Analysis = Pipeline, Proposal = Best Case, Negotiation = Commit, Closed Won = Closed (Proposed Requirement).
- UCS3-BR-03 Managers see their team's pipeline only (role hierarchy); RMs see their own.
- UCS3-BR-04 A Proposal-stage deal with no activity for 30 days is flagged in Pipeline Inspection (Proposed Requirement).
- UCV1-BR-01 Every advisor request becomes a Case linked to the advisor (Contact), firm (Account) and, when relevant, the Donor Application.
- UCV1-BR-02 Cases route by request type to the matching skill (Investment Policy, Application Paperwork, Fund Servicing, Grants); no case waits unassigned more than 30 minutes in business hours (Proposed Requirement).
- UCV1-BR-03 Every case gets an entitlement on creation; standard advisor service: first response 4 business hours, resolution 2 business days (Proposed Requirement, To Be Validated).
- UCV1-BR-04 Internal comments are never visible on Partner Gateway; only case status, public comments and the case owner's first name are.
- UCV2-BR-01 A **stalled** application (7 days) opens one Application Exception case linked to it; no duplicates while one is open.
- UCV2-BR-02 When 5 or more stuck applications share a firm and an issue category, a parent firm case groups them (e.g. 00031215, Harbor Trust). Each application in such a group gets its own child Application Exception case even before it reaches 7 days (e.g. 00031216 for DAP-2026-04463, idle 4 days); FL-S02 passes Stuck and Stalled applications to AP-02 with an isStalled flag (v1.1 clarification from the architecture build).
- UCV2-BR-03 Application Exception entitlement: first response same business day, resolution 3 business days; pending paperwork older than 14 days escalates to the RM's manager (UC3-BR-03).
- UCV2-BR-04 Slack swarm posts carry application numbers and issue types only, never donor details (SEC-10, UCA3-BR-03).
- UCV3-BR-01 Articles are published to the Internal channel and, if approved for advisors, to the Partner Gateway channel; every published article has an owner and a review date (12 months).
- UCV3-BR-02 Articles never contain investment, tax or legal advice or charity recommendations (UC4-BR-02 principle); policy facts link to AEF's published policy documents (KN-01…KN-04).
- UCV3-BR-03 Closing a case requires a resolution reason; articles used are attached to the case.
- UCX1-BR-01 An advisor sees only applications, funds and cases where they are the advisor of record (UC3-BR-04).
- UCX1-BR-02 Uploads: PDF, JPG, PNG only, up to 25 MB each (Proposed Requirement); every upload updates Last Gateway Activity and notifies the owning RM.
- UCX1-BR-03 Status labels on the gateway use plain language (Started, In progress, Submitted, Under review, Approved, Fund created) and match the Donor Application status.
- UCX2-BR-01 The Contact AEF form suggests articles before the case is submitted; the case records whether an article was viewed.
- UCX2-BR-02 Advisors can add public comments and attachments to their own open cases and can close them; they cannot reopen a case closed more than 14 days ago (a new case is created).
- UCX3-BR-01 A firm admin sees all applications and cases for advisors at their firm (read-only) and none at other firms.
- UCX3-BR-02 A firm admin can approve, deactivate and reset access for their firm's advisors, but cannot grant firm-admin rights (AEF only).
- UCX3-BR-03 Self-registration requires a CRD number and work email that match an existing advisor Contact at the firm; non-matches go to AEF Advisor Service for review.

## 7. Use case × feature matrix ("—" = no contribution; do not force)

| | Sales Cloud | Service Cloud | Experience Cloud | Data 360 (existing) | Agentforce (existing) | Slack (existing) |
|---|---|---|---|---|---|---|
| UC-S1 | Advisor/firm pages, Dynamic Forms, Account Contact Relationships, activity timeline | Open cases related list | — | CI-05 priority + reasons copy field (enhancement) | AG-01 panel on the page (link) | — |
| UC-S2 | Opportunity Path, Donor Application linkage, stuck work list, Flows | — | Gateway activity feeds Last Gateway Activity | Application Abandonment Flag / DA-01 real-time (enhancement) | AFA-05 "what's stuck" (link) | — |
| UC-S3 | Pipeline Inspection, Collaborative Forecasts, dashboards | — | — | — | AG-05 coaching (link) | Weekly pipeline digest (Flow Slack action) |
| UC-V1 | — | Case record types, Email-to-Case, Omni-Channel skills routing, Service Console | Contact AEF form creates cases | — | AG-02 chat handoff lands in the same queue (link) | — |
| UC-V2 | RM tasks | Application Exception cases, entitlements, milestones, Omni Supervisor | — | DA-01 can raise the same exception (enhancement) | AG-03 triage (link) | Swarm post in #aef-app-ops |
| UC-V3 | — | Lightning Knowledge, macros, quick text, guided screen flow, service dashboard | Articles shown in help center | — | — | — |
| UC-X1 | Opportunity progresses | — | Site, My Applications (LWC), File Upload screen flow, notifications | — | — | — |
| UC-X2 | — | Cases, knowledge | Help center, knowledge search, Contact AEF form, My Cases | — | AG-02 chat (link) | — |
| UC-X3 | Firm (Account) | — | Firm workspace, external roles, sharing sets, delegated external user administration, self-registration | — | — | — |

## 8. Component catalogue (ONE name, ONE type; every artifact uses exactly these)

Naming: label shown first, Proposed API name in backticks. All API names are Proposed (our design), never claimed as existing AEF metadata.

### 8.1 Apps and Lightning pages
- APP-01 **AEF Sales** (Lightning app, Configuration) — reused from the prior sets; adds Forecasts and Pipeline Inspection tabs.
- APP-02 **AEF Service Console** (Lightning console app, Configuration) — navigation: Home, Cases, Donor Applications, Knowledge, Contacts, Accounts, Reports, Dashboards; utility bar: Omni-Channel, History, Macros.
- APP-03 **Partner Gateway** (Experience Cloud site, Configuration + Custom development for LWC-01).
- LP-01 **Advisor Record Page** `AEF_Advisor_Record_Page` (Contact; Dynamic Forms + Dynamic Actions; Configuration).
- LP-02 **Firm Record Page** `AEF_Firm_Record_Page` (Account; Configuration).
- LP-03 **Opportunity Record Page** `AEF_Opportunity_Record_Page` (Path + guidance; Configuration).
- LP-04 **Donor Application Record Page** `AEF_Donor_Application_Record_Page` (Path on Gateway Step; Configuration; console and Sales app assignments).
- LP-05 **RM Home** `AEF_RM_Home` (Home page; Configuration).
- LP-06 **Sales Leadership Home** `AEF_Sales_Leadership_Home` (Home page for Head of Sales; Configuration).
- LP-07 **Case Record Page – Console** `AEF_Case_Console_Page` (Configuration).

### 8.2 Data model (Proposed fields on existing objects; existing object API names To Be Validated)
- Account (Firm): Firm Type (RIA, Broker-Dealer, Bank Trust, Family Office), Firm ID, Partner Gateway Enabled (checkbox), Stuck Applications (roll-up or Flow-maintained number), Firm Flag (text).
- Contact (Advisor): CRD Number, Partner Gateway ID, Gateway Access Status (Not registered, Pending approval, Active, Deactivated), Advisor Since.
- Account Contact Relationship (standard): Roles (Advisor, Branch Lead, Firm Admin), Start Date, End Date, Is Direct.
- Opportunity: Type (New Donor Fund, Multiple Donor Funds, Foundation conversion), Donor Application (lookup), Next Step, Forecast Category (standard).
- Donor Application (existing custom object; name To Be Validated): Application Number (DAP-YYYY-NNNNN), Advisor (Contact), Firm (Account), Opportunity (lookup), Status (Started, In Progress, Submitted, Under Review, Approved, Donor Fund Created), Gateway Step (1–4: Donor and fund details; Investment Policy Statement; Successors and grant preferences; Review and submit), Last Gateway Activity (date/time), Days Since Gateway Activity (formula), Stuck Status (On track, Stuck, Stalled), Missing Item, Issue Category (Missing document, Firm paperwork, Advisor question), Exception Case (lookup).
- Case: record types **Advisor Service** and **Application Exception**; Request Type (Investment Policy, Application Paperwork, Fund Servicing, Grants, Access); Donor Application (lookup); Article Viewed Before Submit (checkbox); Resolution Reason.
- Knowledge (Lightning Knowledge): record type **Advisor FAQ**; data categories Applications, Investment Policy, Successors, Securities Transfers, Grants; channels Internal app and Partner (Gateway).

### 8.3 Flows (Configuration unless noted)
- FL-S01 **Donor Application – Link to Opportunity** `Donor_Application_Link_Opportunity` · record-triggered (after save, create) on Donor Application · UC-S2 · UCS2-BR-04.
- FL-S02 **Donor Application – Daily Stuck Check** `Donor_Application_Daily_Stuck_Check` · scheduled-triggered, daily 06:00 ET · UC-S2, UC-V2 · UCS2-BR-01..03, UCV2-BR-01..02; calls AP-02.
- FL-S03 **Advisor – Firm Change Handler** `Advisor_Firm_Change_Handler` · record-triggered (after save, update of Contact.AccountId) · UC-S1 · UCS1-BR-01..02.
- FL-S04 **Opportunity – Closed Won Gate** `Opportunity_Closed_Won_Gate` · record-triggered (before save) on Opportunity · UC-S2 · UCS2-BR-05 (blocks with a custom error).
- FL-S05 **Weekly Pipeline Digest to Slack** `Weekly_Pipeline_Digest_Slack` · scheduled-triggered, Mondays 07:30 ET · UC-S3 · Slack "Send Slack Message" action (INT-08).
- FL-V01 **Case – Omni-Channel Routing** `Case_Omni_Channel_Routing` · Omni-Channel Flow · UC-V1 · UCV1-BR-02.
- FL-V02 **Case – Assign Entitlement** `Case_Assign_Entitlement` · record-triggered (before save, create) on Case · UC-V1, UC-V2 · UCV1-BR-03, UCV2-BR-03.
- FL-V03 **Resolve Document Issue** `Resolve_Document_Issue` · screen flow (console Actions & Recommendations / quick action) · UC-V3, UC-V2 · UCV3-BR-03.
- FL-V04 **Case – Post Swarm Request to Slack** `Case_Post_Swarm_Slack` · autolaunched (quick action on Application Exception parent case) · UC-V2 · UCV2-BR-04. (Same purpose as AFO-06 in the Agentforce set; one Flow in the org, Recommendation.)
- FL-V05 **Milestone – Warning and Violation Actions** `Milestone_Warning_Actions` · autolaunched, called from entitlement process milestone actions (or flow-based alternative, To Be Validated) · UC-V2 · UCV2-BR-03.
- FL-X01 **Gateway – Upload Application Document** `Gateway_Upload_Application_Document` · screen flow on Partner Gateway (File Upload component) · UC-X1 · UCX1-BR-02.
- FL-X02 **Gateway – Contact AEF** `Gateway_Contact_AEF` · screen flow on Partner Gateway · UC-X2 · UCX2-BR-01.
- FL-X03 **Gateway – Access Request Review** `Gateway_Access_Request_Review` · record-triggered (after save) on Contact when Gateway Access Status = Pending approval · UC-X3 · UCX3-BR-03.

### 8.4 Apex (Custom development; `with sharing`, `WITH USER_MODE`; tests ≥ 75% org-wide, target 90% per class)
- AP-01 **GatewayApplicationController** · `@AuraEnabled(cacheable=true)` getMyApplications(), getApplicationDetail(Id) for LWC-01 · test **GatewayApplicationControllerTest** · UC-X1, UC-X3.
- AP-02 **ApplicationExceptionService** · `@InvocableMethod` createExceptionCases(List<Request>) — bulk-safe, de-duplicates open exception cases, creates firm parent cases (UCV2-BR-01..02) · test **ApplicationExceptionServiceTest** · UC-V2 (called by FL-S02).
- AP-03 **AdvisorSelfRegistrationHandler** · implements the Experience Cloud configurable self-registration handler interface (`Auth.ConfigurableSelfRegHandler`, To Be Validated for the chosen template) · matches CRD + email to an existing Contact, creates the user as Pending approval · test **AdvisorSelfRegistrationHandlerTest** · UC-X3.

### 8.5 Lightning Web Components (Custom development; justified)
- LWC-01 **gatewayApplicationTracker** · Partner Gateway My Applications and Application Detail pages · shows each application's 4-step progress, missing items and "Upload document" (launches FL-X01) · reason: standard list/record components cannot render the gateway step tracker with missing items for external users in one view.

### 8.6 Service Cloud configuration
- **Enhanced Omni-Channel** (standard Omni-Channel retires Summer '26, §11): service channel **Case**; queues **Advisor Service**, **Application Operations**, **Fund Servicing**; skills **Investment Policy**, **Application Paperwork**, **Fund Servicing**, **Grants**, **Firm Escalation**; routing configuration **AEF Skills – Cases** (skills-based, most available); presence statuses **Available – Cases**, **Busy**, **Away**; presence configuration capacity 6 cases per agent (Proposed). FL-V01 uses the **Route Work** action with skill requirements. **Command Center for Service** (formerly Omni Supervisor) for the Advisor Service lead.
- Entitlement Management (Help also describes a newer "Simplified SLA Setup" that calls these SLA policies: To Be Validated for the org): business hours **AEF Business Hours (ET)** (Mon–Fri 08:30–17:30 ET, To Be Validated); entitlement processes **EP-01 Advisor Service Standard** (milestones First Response 4 h, Resolution 2 business days) and **EP-02 Application Exception** (First Response same business day = 8 h, Resolution 3 business days; 14-day escalation); entitlement records **Advisor Service – Standard** and **Application Exception** on a single "AEF Advisor Service" entitlement template per firm Account (Proposed).
- Email-to-Case: routing address **advisorservice@aef.example** (placeholder; real mailbox To Be Validated) → Advisor Service record type.
- Knowledge: articles KA-01..KA-04 (§10); macros **MAC-01 Send IPS help article**, **MAC-02 Request signature page**; quick text **QT-01 IPS next steps**.
- **Actions & Recommendations** component on the case page: FL-V03, MAC-01 (Action Launcher is not used: it needs the Industry Service Excellence licence).
- Service dashboard **DB-V01 Advisor Service Overview** (cases by request type, SLA compliance %, first-response time, open exceptions by firm).

### 8.7 Experience Cloud configuration (Partner Gateway)
- Template: **Customer Service** (Aura) recommended for out-of-the-box knowledge (topics from data categories), Contact Support Form/case and flow components and audience targeting; **Build Your Own (LWR)** alternative (enhanced LWR, expression-based visibility; Aura components not supported) (AD-30, To Be Validated). Dynamic Forms is not supported on Experience Cloud pages.
- Licence: **Partner Community (Login)** recommended for advisors and firm admins (role-based: roles, sharing rules, sharing sets, delegated admin; can later share opportunities with advisors); **Customer Community Plus** alternative (same sharing model, no leads/opportunities, cost To Be Validated). Upgrading users to a role-based licence cannot be reversed (AD-22, To Be Validated).
- Site pages: SP-01 **Home**; SP-02 **My Applications** (LWC-01); SP-03 **Application Detail** (LWC-01 + FL-X01); SP-04 **Help Center** (knowledge search, data categories); SP-05 **Article** (Article Detail); SP-06 **Contact AEF** (FL-X02); SP-07 **My Cases** (Case list + Case Detail); SP-08 **Firm Workspace** (firm applications list view, report charts; firm admins only, audience-based visibility); SP-09 **Manage Advisors** (delegated admin, external account management); SP-10 **Request Access** (self-registration, AP-03).
- Profiles (external): **Gateway Advisor** and **Gateway Firm Admin** (cloned from the Partner Community Login User profile).
- Sharing sets: **SS-01 Gateway Advisors – Own Records** (profile Gateway Advisor: Donor Application.Advisor = User.Contact, Donor Fund.Advisor = User.Contact, Case.Contact = User.Contact; Read, Case Read/Write); **SS-02 Gateway Firm Admins – Firm Records** (profile Gateway Firm Admin: Donor Application.Firm = User.Account, Case.Account = User.Account; Read). Sharing sets are available for Customer Community, Customer Community Plus and Partner Community (verified, §11); one sharing set per profile; access does not roll up the role hierarchy.
- External roles: one role per firm account (Executive = firm admin, User = advisor); external OWD Private for Donor Application, Donor Fund, Case.
- Delegated External User Administration on the firm admin profile (UCX3-BR-02).
- Guest user: access only to Login, Request Access and public pages; no object read; "Secure guest user record access" on (SEC-16).
- Audiences: **Firm Admins** (profile = Gateway Firm Admin) controls SP-08/SP-09 visibility.

### 8.8 Permission sets and groups
- PS-01 **AEF Sales – Relationship Manager** (Tom Reyes, Ana Patel)
- PS-02 **AEF Sales – Sales Leadership** (Ravi Menon; forecasts, Pipeline Inspection, dashboards)
- PS-03 **AEF Service – Advisor Service Agent** (Lena Park; console, Omni-Channel, cases, knowledge read)
- PS-04 **AEF Service – Knowledge Author** (create/publish articles)
- PS-05 **Partner Gateway – Advisor** (external; Donor Application read, Case create/read/edit, Knowledge read)
- PS-06 **Partner Gateway – Firm Admin** (external; PS-05 + firm reports + delegated admin)
- PSG-01 **AEF Relationship Manager** (PS-01 + existing Data 360/Agentforce sets when live)
- PSG-02 **AEF Advisor Service** (PS-03 + PS-04 as needed)

### 8.9 Reports and dashboards
- RPT-S01 **Advisor Pipeline by Stage** (reused name from the Agentforce demo); RPT-S02 **Applications Started, Not Submitted** (reused name; by firm); RPT-S03 **Forecast vs Quota by RM**; DB-S01 **AEF Sales Leadership** (pipeline by RM, stuck applications by firm, forecast); DB-V01 (above); RPT-X01 **My Firm's Applications** (site report for firm admins).

## 9. Architecture ID registry (new IDs only)

### Architecture decisions
- AD-21 Partner Gateway runs as an **Experience Cloud site on the AEF org** (Path A of AD-04). Alt: keep a separate portal and integrate via APIs/Ingestion API (Path B). Recommendation; To Be Validated in discovery (R-03, R-19).
- AD-22 External licence **Partner Community (Login)** for advisors and firm admins: advisors are AEF's distribution partners, and the licence supports roles, sharing sets and delegated admin and can later share opportunities. Alt: Customer Community Plus (same sharing model, no leads/opportunities). Share groups do not apply to either licence. To Be Validated with the Salesforce account team.
- AD-23 Model advisor–firm moves with **Account Contact Relationships** (primary firm on Contact.Account). Alt: custom junction object.
- AD-24 Stuck (2 days) and stalled (7 days) are computed in core CRM by FL-S02 from Last Gateway Activity; the Data 360 Application Abandonment Flag / DA-01 adds real-time signals when live, writing the same fields (no duplicate tasks; R-12, R-22). Alt: Data 360 only.
- AD-25 **Collaborative Forecasts** (Help now titles it Pipeline Forecasting) on Opportunity Amount (expected initial contribution) by close month, manager rollup by role hierarchy; **Pipeline Inspection** for weekly reviews. Alt: custom report pack.
- AD-26 **Omni-Channel skills-based routing via an Omni-Channel Flow** for cases. Alt: case assignment rules + queues.
- AD-27 **Entitlement Management** with two entitlement processes and milestones for SLAs. Alt: case-age reports and escalation rules.
- AD-28 Application exceptions are **Cases** (record type Application Exception) linked to the Donor Application, with a firm parent case when 5+ share a firm and issue. Alt: tasks only.
- AD-29 One **Lightning Knowledge** base, data categories and channels (Internal, Partner); the gateway help center reads the same articles. Alt: CMS content for FAQs.
- AD-30 Site template **Customer Service (Aura)** for out-of-the-box knowledge, case and flow components. Alt: Build Your Own (LWR) for performance, if the needed components are available on LWR (To Be Validated).
- AD-31 One custom LWC (LWC-01) backed by AP-01 (`with sharing`, `WITH USER_MODE`); everything else Configuration.
- AD-32 Slack used only for the weekly digest and swarm requests via the Flow core action **Send Slack Message** (INT-08). Swarming (Service Cloud for Slack) is a later option (Recommendation). Slack Sales Elevate is retiring (1 Mar 2027) and is not used.

### Integrations (new; existing INT-01…INT-10 unchanged)
- INT-11 Email-to-Case: advisor service mailbox → Case (Advisor Service record type). Owner AEF IT. Mailbox and forwarding To Be Validated.
- INT-12 Partner Gateway (Experience Cloud, same org) → core CRM objects: native, no middleware (AD-21). If Path B: Gateway → Salesforce REST/Composite API for application status and documents (To Be Validated).
- INT-13 Pardot / Account Engagement ↔ Sales Cloud connector (existing): prospect sync and engagement on the Advisor page (product/edition To Be Validated, R-06).
- INT-14 Email and calendar ↔ Sales Cloud activity capture (Einstein Activity Capture or Outlook/Gmail integration): AEF mail platform To Be Validated; optional for UC-S1.

### Security (new)
- SEC-14 Sharing sets SS-01/SS-02 per external profile; external OWD Private for Donor Application, Donor Fund, Case.
- SEC-15 External role hierarchy per firm; firm admins see their firm only (UCX3-BR-01).
- SEC-16 Guest user locked down: no object access; only login, Request Access and public pages.
- SEC-17 Delegated external user administration limited to the admin's own firm; firm-admin rights granted by AEF only.
- SEC-18 File uploads: allowed types and size (UCX1-BR-02); files shared only with the application's advisor and AEF; malware scanning approach To Be Validated.
- SEC-19 Knowledge visibility by channel and data category; Partner channel only for approved articles.
- SEC-20 Site Apex (AP-01) `with sharing` + `WITH USER_MODE`; no SOQL by Id from the client without access check.
- SEC-21 Internal case comments and internal fields hidden from external users (FLS + page layouts); case feed visibility "Internal users only" by default.
- SEC-22 MFA / SSO for external users (login policy To Be Validated); session timeout per AEF policy.
- SEC-23 Forecast and Pipeline Inspection visibility via role hierarchy and PS-02 only.

### Risks (new)
- R-19 Partner Gateway platform decision (AD-21) changes scope by an order of magnitude.
- R-20 External licence type and count (AD-22) not known; cost model To Be Validated.
- R-21 Sharing set or role misconfiguration exposes another advisor's or firm's applications.
- R-22 Duplicate stuck/stalled signals from Data 360 and Flow (extends R-12).
- R-23 Business hours and SLA targets not agreed; milestones fire wrongly.
- R-24 Knowledge content not ready or not approved by Compliance at launch.
- R-25 Migration of existing gateway users and applications; advisor login change.
- R-26 Forecast definition (Amount = initial contribution vs expected assets) disputed.
- R-27 Omni-Channel capacity and skills model wrong for real volumes (volumes To Be Validated).
- R-28 Email-to-Case loops, spam and auto-replies.
- R-29 Experience site deployment is partly manual (publish, guest settings, audiences) and drifts between orgs.
- R-30 Scheduled Flow volume/limits as applications grow (bulk scan of open applications).

### Screens (new; demo, BRD 7A and architecture UI section use these)
- SCR-C01 RM Home (stuck applications, tasks, key deals). SCR-C02 Advisor record (Sarah Chen). SCR-C03 Firm record (Lakeside; Harbor Trust). SCR-C04 Opportunity record with Path (o1). SCR-C05 Donor Application record (DAP-2026-04471). SCR-C06 Pipeline Inspection (Ravi). SCR-C07 Forecasts (Ravi). SCR-C08 Sales Leadership dashboard DB-S01. SCR-C09 Service Console with Omni-Channel. SCR-C10 Case 00031207 workspace. SCR-C11 Application Exception parent case 00031215. SCR-C12 Command Center for Service (formerly Omni Supervisor). SCR-C13 Knowledge article + Resolve Document Issue flow. SCR-C14 Service dashboard DB-V01. SCR-C15 Gateway Home (Sarah). SCR-C16 My Applications + Application Detail with upload. SCR-C17 Help Center + article. SCR-C18 Contact AEF form. SCR-C19 My Cases. SCR-C20 Firm Workspace (Mark Hollis). SCR-C21 Manage Advisors (approve Aisha Khan). SCR-C22 Request Access. SCR-C23 Slack #aef-app-ops / #aef-sales-leadership (illustrative). SCR-C24 Setup (Flows, Apex, LWC, Omni, entitlements, sharing sets, permission sets, site, solution map).

### User stories (E uses; others may cite)
US-S101.. (UC-S1), US-S201.. (UC-S2), US-S301.. (UC-S3), US-V101.. (UC-V1), US-V201.. (UC-V2), US-V301.. (UC-V3), US-X101.. (UC-X1), US-X201.. (UC-X2), US-X301.. (UC-X3).

### Potential issues: PI-C01…PI-C18 (D defines them; cloud tag Sales/Service/Experience/Shared).

### Build slices
- Phase 0 Foundation: licences (R-20), gateway platform decision (AD-21), data model fields, permission sets, Omni-Channel enablement, entitlement enablement, Knowledge enablement, site creation, DevOps pipeline.
- Slice C1 (recommended thin first slice): UC-S2 + UC-X1 (stuck applications visible to RMs; advisors upload documents) for Lakeside and Harbor Trust.
- Slice C2: UC-V1 + UC-V3 + UC-X2 (cases, routing, knowledge, help center). Slice C3: UC-V2 (exceptions, entitlements, swarm). Slice C4: UC-S1 + UC-S3 (relationships, forecasting). Slice C5: UC-X3 (firm workspace, delegated admin).

## 10. Demo canon (C builds; A, B, D, E refer to it)

**The demo is a copy of the Agentforce demo v2** (`aef/agentforce/demo-v2/`, live at https://claude.ai/artifact/9iL2UYPFcJH4tJLbaRVDnn): same chrome, CSS, Lightning look, presenter bar, cast and records, reused verbatim. Banner on every screen: "Demo org · sample data · not AEF's live Salesforce · reference design". Demo "today" = load date; dates relative (canon dates in Dec 2026 are kept as in v2).

Apps in the App Launcher: **AEF Sales**, **AEF Service Console**, **Partner Gateway** (Experience Cloud site), **Slack** (illustrative), **Setup**. Data 360 and Agentforce screens are not rebuilt; where they support a use case the demo shows the existing element (priority score field, agent button) with a link "Open in the Agentforce demo".

Cast (reuse exactly):
- **Tom Reyes** — Relationship Manager (Lakeside, Keystone, Northbridge, Crescent Lake); pipeline $7.5M.
- **Ana Patel** — Relationship Manager (Harbor Trust, Summit Ridge); pipeline $6.9M. (The user's brief lists "Ana Patel: advisor"; the existing demo canon has her as a relationship manager who owns Harbor Trust, so this set keeps her as an RM. To Be Validated with the user.)
- **Ravi Menon** — Head of Sales; team pipeline $14.4M across 6 open opportunities.
- **Lena Park** — Advisor Service & Operations (Service Console user).
- **Sarah Chen** — Senior Wealth Advisor, Lakeside Wealth Partners (Chicago RIA); Partner Gateway user PG-118204; CRD 5512047; 11 donor funds; $18.4M advised; priority 72.
- **Mark Hollis** — Managing Partner, Lakeside Wealth Partners (existing "other contact" in canon) → Partner Gateway **firm admin**.
- **Aisha Khan** — Financial Advisor, Lakeside (existing "other contact") → requests Partner Gateway access (Pending approval) → approved by Mark.
- **Laura Kim** — Trust Officer, Harbor Trust (existing) → recipient of the signature-page follow-up.
- Other advisors reused: Daniel Ortiz, Marcus Bell, Priya Raman, James Wu, Kevin Doyle, Grace Liu, Omar Haddad, Elena Rossi.

Records (reuse; new ones marked NEW):
- Firms: Lakeside Wealth Partners, Keystone Financial Group, Harbor Trust Private Client, Northbridge Wealth, Summit Ridge Advisors, Crescent Lake Capital (figures as in demo v2 `AC`).
- Opportunities o1–o7 as in v2 (o1 "Year-end DAF · new client", Sarah, $1.2M, Proposal, close Dec 31 2026, linked to a1). Open pipeline $14.4M = Tom $7.5M (o1 1.2 + o2 3.5 + o4 0.4 + o6 2.4) + Ana $6.9M (o3 6.0 + o5 0.9).
- Q4 2026 forecast (NEW, derived from o1–o7 via UCS3-BR-02): Commit $6.0M (o3, Ana); Best Case $2.1M (o1 $1.2M Tom, o5 $0.9M Ana); Closed $0 in Q4 (o7 closed Aug, Q3); Pipeline (Q1 2027) $6.3M (o2, o4, o6). Quota placeholders: Tom $4.0M, Ana $5.0M per quarter (illustrative).
- Pipeline Inspection flags: o5 Client DAF bundle (James Wu, Summit Ridge) Proposal 41 days no activity (UCS3-BR-04); o3 close date Dec 20 within 2 days.
- Donor Applications a1–a4 as in v2: **DAP-2026-04471** Chen Family Foundation (Sarah, Lakeside, step 2 of 4, Investment Policy Statement missing, idle 3 days, Stuck); DAP-2026-04463 Whitfield Charitable Fund (Kevin Doyle, Harbor Trust, step 1, trust officer signature page, idle 4); DAP-2026-04452 Ng Family Giving (Grace Liu, Keystone, step 3, successor designation, idle 5); DAP-2026-04440 Rivera Legacy DAF (Omar Haddad, Northbridge, step 1, securities transfer form, idle 6).
- **23 stuck applications** (idle ≥ 2 days): Harbor Trust 9, Keystone 6, Northbridge 4, Lakeside 2, Summit Ridge 2 (as in v2). 4 are records in the demo; totals are for all 23.
- Cases: **00031207** "Help with Investment Policy Statement" — Sarah Chen / Lakeside, record type Advisor Service, Request Type Investment Policy, origin Partner Gateway (Contact AEF form in this set; the Agentforce set shows the same case arriving via AG-02 chat handoff — both routes create the same case and use FL-V01), linked to DAP-2026-04471, owner Lena Park, entitlement Advisor Service – Standard (first response met in 1 h 12 m; resolution due in 2 business days).
  - NEW **00031215** "Harbor Trust · 9 applications awaiting trust officer signature pages" — Application Exception parent, Harbor Trust, owner Lena Park, 9 child exceptions (only 00031216 is a record in the demo), milestone First Response warning.
  - NEW **00031216** "Exception · DAP-2026-04463 trust officer signature page" — child of 00031215, Kevin Doyle.
  - NEW **00031211** "Successor designation question" — Grace Liu, Keystone, origin Email, Request Type Application Paperwork, linked DAP-2026-04452, routed to Application Paperwork skill.
  - NEW **00031198** "Grant status question" — Daniel Ortiz, Northbridge, Fund Servicing, Closed (resolution: Answered with article KA-04).
- Knowledge (NEW; article text is illustrative; AEF policy specifics To Be Validated): KA-01 "Completing the Investment Policy Statement step"; KA-02 "Trust officer signature page for bank trust advisors"; KA-03 "Transferring appreciated securities to a new donor-advised fund"; KA-04 "Checking the status of a grant recommendation".
- Gateway access: Lakeside gateway users 9 (v2 `gw:9`); Aisha Khan Pending approval → Active after Mark approves.
- Slack: #aef-app-ops (swarm; Ana Patel replies "On it, I'll call their trust desk this afternoon." as in v2) and NEW #aef-sales-leadership (weekly digest).

Hash routes (plain `#name`, underscores as in v2):
- Sales: `#home`, `#contact_sarah` (and other v2 contacts), `#account_lakeside` (and keystone, harbor, northbridge, summit, crescent), `#opportunity_o1`..`o7`, `#application_a1`..`a4`, `#applications`, `#pipeline` (Pipeline Inspection), `#forecasts`, `#leadership` (Ravi's home), `#reports`, `#report_pipe`, `#report_apps`, `#dashboard`.
- Service Console: `#console` (home + Omni), `#cases`, `#case_c1` (00031207), `#case_c2` (00031215), `#case_c3` (00031216), `#case_c4` (00031211), `#case_c5` (00031198), `#supervisor`, `#knowledge`, `#article_k1`..`k4`, `#service-dash`.
- Partner Gateway: `#gw` (Home, as Sarah), `#gw-apps`, `#gw-app_a1`, `#gw-help`, `#gw-article_k1`..`k4`, `#gw-contact`, `#gw-cases`, `#gw-case_c1`, `#gw-firm` (as Mark Hollis), `#gw-users`, `#gw-register`.
- Slack: `#slack_ops`, `#slack_sales`. Setup: `#setup_flows`, `#setup_apex`, `#setup_lwc`, `#setup_omni`, `#setup_entitlements`, `#setup_knowledge`, `#setup_site`, `#setup_sharing`, `#setup_perms`, `#setup_map`.

Walkthrough sections (presenter bar section selector): **Overview** (the challenge, hero story) → **Sales** (UC-S1, UC-S2, UC-S3) → **Service** (UC-V1, UC-V2, UC-V3) → **Experience** (UC-X1, UC-X2, UC-X3) → behind the scenes (Setup) → summary.

## 11. Verified platform facts (official pages, checked 18 Dec 2026)
Rule: link these URLs. Anything not listed, or marked To Be Validated here, carries the To Be Validated label. help.salesforce.com pages render client-side; verification used official URLs and content returned by search restricted to official domains.

Design consequences: Enhanced Omni-Channel + Route Work (standard Omni retires Summer '26); Omni Supervisor = Command Center for Service; Slack Sales Elevate retiring 1 Mar 2027 (not used); Pipeline Inspection included in Enterprise+ but must be enabled and needs historical trending; Sales Engagement is an add-on (not used; quick cadences optional); Einstein Case Classification optional (needs 400+ closed cases); Email-to-Case and Lightning Knowledge cannot be disabled once enabled; Contacts to Multiple Accounts enabled in Account Settings, not Metadata API; File Upload (standard) used, File Upload Enhanced is beta; Send Slack Message from record-triggered flows should run on the async path (To Be Validated).
Checked 2026-12-18. Method: official URLs and content snippets returned by web search, restricted to help.salesforce.com, developer.salesforce.com, trailhead.salesforce.com, salesforce.com, slack.com and docs.copado.com. Direct fetches of help.salesforce.com articleView pages return only a JS shell, so "Verified" here means the official page and its content were returned by search and confirmed the behaviour described. Release-specific dates should be rechecked against the current release notes before go-live.

| # | Feature | Cloud | What it does (verified) | URL | Status | Caveat |
|---|---|---|---|---|---|---|
| 1 | Pipeline Inspection | Sales | Consolidated pipeline view on the Opportunities tab with pipeline metrics (forecast categories and pipeline changes), change indicators, push count and deal insights. | https://help.salesforce.com/s/articleView?language=en_US&id=sales.pipeline_inspection_metrics_and_fields.htm&type=5 ; https://help.salesforce.com/s/articleView?id=release-notes.rn_sales_pipeline_inspection_enterprise_edition.htm&language=en_US&release=242&type=5 | Verified | Included with Sales Cloud Enterprise Edition and above without an add-on, but must be turned on (on by default in orgs created Summer '23 or later). Needs historical trending on Opportunity. The flow chart needs the Revenue Intelligence add-on. Formula fields can't be summary fields. |
| 2 | Collaborative Forecasts (Pipeline Forecasting): forecast types | Sales | Forecast types can roll up Opportunity amount or quantity, product, split or schedule values, including custom currency or number fields. Up to 4 active forecast types. Custom filters on Opportunity fields. | https://help.salesforce.com/apex/HTViewHelpDoc?id=forecasts3_forecast_types_overview.htm&language=en_us ; https://help.salesforce.com/s/articleView?language=en_US&id=sales.forecasts3_definitions.htm&type=5 | Verified | Help now titles this "Pipeline Forecasting". A forecast on a custom Opportunity currency field needs Opportunity Splits with a custom split type (per the community, confirm in the implementation guide). Einstein Forecasting uses only the standard Amount field (community report). |
| 3 | Path (key fields and guidance for success) | Sales | Visual stage bar on records. Each step shows up to 5 key fields and up to 1,000 characters of guidance for success. Set up in Setup > Path Settings, per record type. | https://help.salesforce.com/s/articleView?id=sf.path_create.htm&language=en_US&type=5 | Verified | Lightning Experience only. Salesforce recommends 20 stages or fewer. |
| 4 | Dynamic Forms and Dynamic Actions | Sales / Service | Dynamic Forms splits Record Detail into field and field-section components with visibility rules. Dynamic Actions puts actions in the Lightning App Builder highlights panel, with filters. | https://help.salesforce.com/s/articleView?language=en_US&id=platform.dynamic_forms_overview.htm&type=5 ; https://help.salesforce.com/s/articleView?id=sf.lightning_app_builder_create_dynamic_action.htm&language=en_US&type=5 | Verified | Dynamic Forms supports custom objects and most LWC-enabled standard objects. Not supported on Experience Cloud pages. Dynamic Actions for standard objects is GA on desktop. |
| 5 | Contacts to Multiple Accounts (AccountContactRelation) | Sales | Relates one contact to several accounts. Primary account = direct relationship, others = indirect. Stored as Account Contact Relationship records. | https://help.salesforce.com/s/articleView?id=sales.shared_contacts_overview.htm&language=en_US&type=5 ; https://developer.salesforce.com/docs/atlas.en-us.object_reference.meta/object_reference/sforce_api_objects_accountcontactrelation.htm | Verified | Turned on in Account Settings, not via the Metadata API. Turning it off deletes indirect relationships. Import with Data Loader, not the Data Import Wizard. Duplicate matching ignores indirect relationships. |
| 6 | Account Plans (Sales account plans) | Sales | Standard AccountPlan object with Account Plan Objective, Objective Measure and Measure Relation objects for measurable objectives and steps per account. API v62.0+. | https://help.salesforce.com/s/articleView?language=en_US&id=sales.account_plans_setup.htm&type=5 ; https://developer.salesforce.com/docs/atlas.en-us.object_reference.meta/object_reference/sforce_api_objects_accountplan.htm | Verified | Lightning Experience in Enterprise, Performance and Unlimited editions with Sales Cloud, and Agentforce 1 Sales. Private by default. |
| 7 | Einstein Activity Capture | Sales | Syncs Microsoft or Google email, events and contacts to Salesforce. Emails and events show on the activity timeline of related records. "Sync Email as Salesforce Activity" saves emails as EmailMessage records for reporting. | https://help.salesforce.com/s/articleView?id=sales.einstein_sales_aac.htm&type=5 ; https://help.salesforce.com/s/articleView?id=sf.aac_how_it_works.htm&language=en_US&type=5 | Verified | Without email sync to activity, captured emails can't be reported on. Office 365 setups move to Microsoft Graph authentication (Spring '26). Initial capture can take up to 24 hours. |
| 8 | Sales Engagement (cadences, Work Queue) | Sales | Multi-step cadences put due steps in the rep's Work Queue and To Do List. Supports leads, contacts and person accounts. | https://help.salesforce.com/s/articleView?id=sales.high_velocity_sales.htm&type=5 ; https://help.salesforce.com/s/articleView?id=sales.hvs_setup_enable.htm&type=5 | Verified | Needs the Sales Engagement permission set licence (add-on). Work Queue shows only in console split view or the Outlook and Gmail integrations. Quick cadences (single step) are available in Enterprise and Professional without the add-on. |
| 9 | Schedule-triggered and record-triggered flows | Platform | Record-triggered flows run on create, update or delete (before-save, after-save, before-delete, scheduled paths, async path). Schedule-triggered flows run at a set time or frequency for a batch of records. | https://help.salesforce.com/s/articleView?language=en_US&id=sf.flow_concepts_type.htm&type=5 ; https://help.salesforce.com/s/articleView?id=platform.flow_concepts_trigger.htm&type=5 | Verified | Schedule-triggered flows run once, daily or weekly. No screens. |
| 10 | Lightning reports and dashboards (incl. dynamic dashboards) | Sales / Service | Lightning dashboard builder (up to 9 columns, Lightning tables). Dynamic dashboards show data as each viewer. | https://help.salesforce.com/s/articleView?id=analytics.dashboards_create_lex.htm&type=5 ; https://help.salesforce.com/s/articleView?id=analytics.dashboards_dynamic_lightning.htm&language=en_US&type=5 | Verified | Dynamic dashboards need Enterprise edition or higher and the Manage Dynamic Dashboards permission. They can't be subscribed to. Lightning tables show no data after 7 days without a refresh. |
| 11a | Slack core action in Flow: "Send Slack Message" | Platform / Slack | Flow core action that posts to a Slack channel or DM, as the Slack app or the running user. Returns a message timestamp for threading. | https://help.salesforce.com/s/articleView?id=platform.flow_ref_elements_actions_slack_send_message.htm&language=en_US&type=5 | Verified | Needs Salesforce for Slack integrations enabled and a connected Slack app and workspace. Limit 4,000 characters is recommended. Running as the current user fails if that user isn't connected to Slack. A separate "Send Message to a Slack Channel" action can't post to private or Slack Connect channels. Admin blog says use the async path in record-triggered flows (TBV). |
| 11b | Slack Sales Elevate (now "Sales Home in Slack") | Slack | Slack add-on for pipeline views and Salesforce updates in Slack. | https://slack.com/help/articles/4426294050451-Slack-feature-and-plan-retirements ; https://slack.com/help/articles/18633032273939-Use-Slack-Sales-Elevate | Verified (retiring) | RETIREMENT ANNOUNCED 3 Mar 2026, retires 1 Mar 2027. Do not design on it. Use Flow Slack actions or Salesforce for Slack apps instead. |
| 12 | Activity timeline | Sales / Service | Replaces the Open Activities and Activity History related lists on most Lightning record pages. Supports accounts, contacts, leads, opportunities, cases and activity-enabled custom objects. | https://help.salesforce.com/s/articleView?id=sales.activity_timeline_parent.htm&type=5 | Verified | Case and Asset pages show the related lists by default. Tasks can't be assigned to a queue from the timeline view. |
| 13 | Omni-Channel: skills-based routing and Omni-Channel flows (Route Work action) | Service | Omni-Channel flows use the Route Work action to route to a queue, skills or a specific rep. Skills come from routing config, skills-based routing rules or the Add Skill Requirements action. | https://help.salesforce.com/s/articleView?language=en_US&id=service.omnichannel_how_skills_based_routing_works.htm&type=5 ; https://help.salesforce.com/s/articleView?id=service.omnichannel_add_route_action.htm&language=en&type=5 ; https://help.salesforce.com/s/articleView?id=service.omnichannel_std_vs_enhanced.htm&language=en_US&type=5 | Verified | Standard Omni-Channel retires Summer '26, so design on Enhanced Omni-Channel. Up to 10 skills per Add Skill Requirements action, 20 per work item. Skills-based routing isn't for voice. Turn on "Enable Skills-Based and Direct-to-Agent Routing". |
| 14 | Omni Supervisor, now Command Center for Service | Service | Supervisor view of reps (presence, capacity, queues), Queues Backlog and Wallboard tabs. Supervisors can reassign work and change reps' skills and queues. | https://help.salesforce.com/s/articleView?id=sf.omnichannel_supervisor_intro.htm&language=en_US&type=5 ; https://help.salesforce.com/s/articleView?language=en_US&id=service.omnichannel_supervisor_tabs_intro.htm&type=5 | Verified | RENAMED: help now calls Omni Supervisor "Command Center for Service". Add it to the console app as a tab or utility. |
| 15 | Entitlement Management (entitlement processes, milestones) | Service | Entitlement processes are SLA timelines of milestones (for example first response, resolve). Milestones can have warning, violation and success actions. Limits: 1,000 processes, 10 milestones each. | https://help.salesforce.com/s/articleView?language=en_US&id=service.entitlements_milestones_parent.htm&type=5 ; https://help.salesforce.com/s/articleView?language=en_US&id=entitlements_best_practices.htm&type=5 | Verified | Milestones can't be added or removed after a process is activated, so create a new version instead. Help also describes "Simplified SLA Setup", which renames these to SLA Management and SLA policies, without versioning: https://help.salesforce.com/s/articleView?language=en_US&id=service.entitlements_simplified_sla_setup_parent.htm&type=5 (that renaming is To Be Validated, from a search snippet only). |
| 16 | Lightning Service Console (console apps, utility bar) | Service | Console navigation with workspace tabs and subtabs. Utility bar items (Omni-Channel, Macros, History, flows, LWCs with the lightning__UtilityBar target) set in App Manager. | https://help.salesforce.com/s/articleView?id=service.console_lex_service_intro.htm&type=5 ; https://help.salesforce.com/s/articleView?id=service.console_lex_custom_utilities.htm&language=en_US | Verified | No Visualforce in the utility bar. Salesforce recommends 10 utilities or fewer. |
| 17 | Email-to-Case (On-Demand) | Service | Routing addresses forward a support mailbox to a Salesforce email service address, which creates cases. | https://help.salesforce.com/s/articleView?id=service.setting_up_email-to-case.htm&language=en_US&type=5 | Verified | Can't be turned off after it's enabled. Set the Default Case Owner and Automated Case User first. Email-to-Case Agent is end of life, so use On-Demand. |
| 18 | Lightning Knowledge | Service / Experience | Knowledge base that uses record types (not article types). Knowledge component in the Lightning Service Console to search and attach articles to cases. | https://help.salesforce.com/s/articleView?id=service.knowledge_whatis.htm&language=en_US&type=5 | Verified | Can't be turned off after it's enabled. Data category visibility controls access. |
| 19 | Macros and Quick Text | Service | Macros (console utility) run multi-step instructions on records and can insert quick text and email templates. Quick text gives reusable snippets (Ctrl/Cmd + .). | https://help.salesforce.com/s/articleView?language=en_US&id=service.macros_create_lightning.htm&type=5 ; https://help.salesforce.com/s/articleView?id=service.quick_text_considerations.htm&language=en_US&type=5 | Verified | Macros need a Service Cloud licence and must be shared with reps. Macros don't run from a record's Details tab. |
| 20 | Swarming (Service Cloud for Slack) | Service / Slack | Reps start a Slack swarm from a case and use Expert Finder to add experts by skills, availability and capacity. Swarm records close when the case closes. | https://help.salesforce.com/s/articleView?id=release-notes.rn_swarming_ga.htm&language=en_US&release=240&type=5 | Verified | GA since Summer '22. Needs the Service Cloud for Slack app and the swarming permission sets. Newer "agentic swarming" claims come from marketing pages only. |
| 21 | Actions & Recommendations component (Action Launcher) | Service | Actions & Recommendations shows flows, quick actions and Next Best Action recommendations as a guided to-do list on console record pages, using a deployment set up in Setup. | https://help.salesforce.com/apex/HTViewHelpDoc?id=console_lex_guided_action_list_component.htm&language=en_us ; https://help.salesforce.com/apex/HTViewHelpDoc?id=console_lex_guided_action_deployment.htm | Verified (Actions & Recommendations); Action Launcher To Be Validated | Action Launcher is a separate component that comes with the Industry Service Excellence licence (supports Omniscript), so it isn't core Service Cloud. Use Actions & Recommendations. |
| 22 | Einstein Case Classification | Service | Machine learning on closed cases recommends, selects or saves values for case picklist, checkbox and lookup fields. Can be used in flows. | https://help.salesforce.com/s/articleView?id=sf.cc_service_what_is.htm&language=en_US | Verified | Needs at least 400 closed cases with values (1,000 or more is better), plus the Einstein for Service entitlement and the Einstein Case Classification User permission set. Optional. |
| 23 | Experience Cloud templates: Partner Central, Customer Service, Build Your Own (LWR) | Experience | Partner Central (Aura): channel sales, lead distribution, deal registration. Customer Service (Aura): Knowledge and case self-service. Build Your Own (LWR): minimal, fast, LWC-only. | https://help.salesforce.com/s/articleView?language=en_US&id=experience.siteforce_commtemp_intro.htm&type=5 ; https://developer.salesforce.com/docs/platform/exp-cloud-lwr/guide/intro-overview.html | Verified | Aura components aren't supported in LWR. New LWR sites are "enhanced" (since Winter '23). Existing LWR sites were upgraded by a release update enforced Spring '26. |
| 24 | Sharing sets | Experience | Give external users access to records whose account or contact lookup matches the user's (indirect lookups supported). One sharing set per profile. | https://help.salesforce.com/s/articleView?id=sf.networks_setting_light_users.htm&type=5&language=en_US ; https://help.salesforce.com/s/articleView?language=en_US&id=sf.networks_sharing_CRM_data_cheatsheet.htm&type=5 | Verified | Available for Customer Community, Customer Community Plus and Partner Community. Access doesn't roll up the role hierarchy. Parent Account isn't shared automatically. A license upgrade removes existing sharing set assignments. |
| 25 | Share groups | Experience | Share records owned by high-volume (Customer Community) users with internal and external users. | https://help.salesforce.com/s/articleView?language=en_US&id=sf.networks_sharing_light_users.htm&type=5 | Verified | Applies only to records owned by high-volume users. Not available to Customer Community Plus or Partner Community users, so not relevant if advisors use Partner Community. |
| 26 | Delegated External User Administration | Experience | Partner or customer admins (Partner Community, Customer Community Plus) can create and edit users on their own account, reset passwords and activate or deactivate users, through Account Management in the site. | https://help.salesforce.com/s/articleView?id=networks_DPUA.htm&language=en_US&type=5 ; https://help.salesforce.com/s/articleView?id=sf.networks_account_management_overview.htm&language=en_US&type=5 | Verified | Set the Delegated External User Administrator profile permission and the Delegated External User Profiles list. Needs Manage External Users for creation. |
| 27 | Self-registration (Configurable Self-Reg Page) | Experience | Lets visitors sign up with email or phone. Fields and default profile are configurable. Extend with the Auth.ConfigurableSelfRegHandler Apex interface. | https://help.salesforce.com/s/articleView?id=external_identity_login_discovery_create_config_self.htm&language=en_US&type=5 ; https://developer.salesforce.com/docs/atlas.en-us.apexref.meta/apexref/apex_interface_Auth_ConfigurableSelfRegHandler.htm | Verified | Not available when the login page is an Experience Builder page. Use a cloned, restrictive profile. Advisor onboarding probably needs approval, not open self-registration. |
| 28 | Secure guest user record access | Experience | Always on and can't be turned off. Guest OWD is Private. Guests get Read access only through guest user sharing rules. New guest-created records can be reassigned to a default owner. | https://help.salesforce.com/s/articleView?id=platform.networks_secure_community.htm&type=5 ; https://help.salesforce.com/s/articleView?language=en_US&id=platform.networks_guest_profile_best_practices.htm&type=5 | Verified | Never grant View All, Modify All, update or delete to guests. |
| 29 | Experience Cloud licences: Partner Community, Customer Community Plus | Experience | Both are role-based with standard sharing (roles, sharing rules, sharing sets) and support delegated admin. Partner Community adds leads, opportunities, campaigns and quotes. Customer Community Plus doesn't support these. | https://help.salesforce.com/s/articleView?id=platform.users_license_types_communities.htm&type=5 ; https://help.salesforce.com/s/articleView?language=en_US&id=platform.networks_licenses_limitations.htm&type=5 | Verified | Upgrading to a role-based licence can't be reversed. Account Role Optimization is available. Default 50,000 portal roles. Partner Community is the natural fit for advisors (Accounts = firms). |
| 30 | Knowledge and Contact Support Form in sites | Experience | Contact Support Form (and Case Deflection) creates cases from a site. Knowledge in Aura sites is surfaced through topics mapped from data categories. LWR sites use Knowledge components. | https://help.salesforce.com/s/articleView?language=en_US&id=sf.rss_contact_support_form.htm&type=5 ; https://help.salesforce.com/s/articleView?id=experience.networks_knowledge_access.htm&language=en_US&type=5 ; https://help.salesforce.com/s/articleView?id=sf.networks_lwr_contact_support_form.htm&language=en_US&type=5 | Verified | Guest case creation needs Web-to-Case and an owner-reassignment rule. Guests can't attach files. If Case has record types, the global action must set one. |
| 31 | Audience targeting (Aura) and expression-based visibility (LWR) | Experience | Audiences (user, location, record criteria) target page variations, branding sets and components. Enhanced LWR sites use expression-based component visibility instead. | https://help.salesforce.com/s/articleView?language=en_US&id=sf.community_builder_page_visibilty_manage.htm&type=5 ; https://help.salesforce.com/s/articleView?id=sf.networks_audience_component.htm&language=en_US&type=5 | Verified | Not a security control. Record-based criteria can't be used on components. |
| 32 | File Upload screen component in flows on sites | Experience / Platform | Screen flow component for uploading files. Works in flows on Experience Cloud sites. File Upload Enhanced (beta) works in Aura and LWR sites. | https://help.salesforce.com/s/articleView?id=sf.flow_ref_elements_screencmp_fileupload.htm&language=en_US&type=5 ; https://help.salesforce.com/s/articleView?language=en_US&id=platform.flow_distribute_external_community.htm&type=5 | Verified | Guest uploads are off by default (Setup > Salesforce Files > General Settings). For guests the component returns ContentVersionId, not ContentDocumentId. The Enhanced version is beta. |
| 33 | Enhanced CMS workspaces with enhanced LWR sites | Experience | Shared platform for Salesforce CMS content and LWR sites (default since Winter '23). Gives partial deployment, expression-based visibility and site search. Content delivered with the getContent and getContents wire adapters. | https://help.salesforce.com/s/articleView?id=release-notes.rn_experiences_enhanced.htm&language=en_US&release=240&type=5 ; https://developer.salesforce.com/docs/platform/lwc/guide/reference-wire-adapters-delivery-get-content.html | Verified | Upgrading older LWR sites changes site metadata, so back up and test in a sandbox first. |
| 34 | Login Discovery page and SSO options | Experience | Login Discovery page (passwordless, email or phone first, with a customizable LoginDiscovery handler). SSO buttons for authentication providers or SAML IdPs set in Login Page Setup. | https://help.salesforce.com/s/articleView?language=en_US&id=sf.external_identity_login_discovery_login_types.htm&type=5 ; https://help.salesforce.com/s/articleView?language=en_US&id=xcloud.external_identity_login_pages_configure.htm&type=5 | Verified (page types); To Be Validated (SSO button on the Login Discovery page itself) | Partner Gateway SSO design depends on AEF's identity provider, which is unknown. |
| 35 | Apex 75% code coverage for production deploys | DevOps | At least 75% of Apex covered and all tests passing. Every trigger needs some coverage. Production deploys run local tests by default. | https://developer.salesforce.com/docs/platform/apex-dev/references/apex-dev/apex-code-coverage-intro.html ; https://developer.salesforce.com/docs/platform/apex-dev/references/apex-dev/apex-testing-best-practices.html | Verified | Aim higher than 75%. Test classes don't count toward coverage. |
| 36 | Copado documentation (docs.copado.com) | DevOps | Site is reachable (JS-rendered). Official pages confirm User Stories, Promotions (merge, deploy, validate, PR) and Pipeline Manager. | https://docs.copado.com/article/kyq5uyzluu-how-to-create-a-promotion ; https://docs.copado.com/category/wqcb70qylv-user-stories | Verified | Limit of 8,000 files per promotion. Stories from different releases or projects can't be mixed in one promotion. |
