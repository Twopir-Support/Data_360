# AEF Advisor 360 Intelligence: shared foundation (single source of truth)

Every AEF artifact (A BRD, B Architecture, C Demo + Guide, D Potential Problems, E DevOps) MUST use the facts, labels, IDs, names and links in this file. Do not renumber, rename or contradict anything here. You may add detail beneath an ID (e.g. extra business rules UCn-BR-05+, extra SCR/UI ids SCR-11+) but never change the meaning of an existing ID. Version 1.0 · 16 Dec 2026 · prepared by Twopir Consulting.

## 0. Artifact links (reserved; republish to these slugs with base_version from get_artifact)

| Artifact | Title | Slug | URL | Repo folder |
|---|---|---|---|---|
| A | AEF – Business Requirements Document | 7c261d9b-2f32-474f-ab1e-ee85e938459f | https://claude.ai/artifact/GLAafQE5jh4kQxWJ3uQXGi | aef/brd/ |
| B | AEF – Solution Architecture | 45fa7b78-6a01-4ed0-a11b-582a2996ccab | https://claude.ai/artifact/9eC81v6fAGgyxw1yJCMjdk | aef/architecture/ |
| C1 | AEF – Salesforce Demo | fdf4001d-44e7-4d3e-b7fb-48e09f8add4a | https://claude.ai/artifact/YMqQ7HoFNbgNxmhVhh5rKs | aef/demo/ (index.html) |
| C2 | AEF demo · learning and presentation guide | 747585a9-37d4-493c-a0b6-212829dfacf0 | https://claude.ai/artifact/FP6DrWPrsYBpSThEu3wEkF | aef/demo-guide/ |
| D | AEF · Potential Implementation Issues & Challenges | b8449614-bf01-477e-be3a-9170f96ac892 | https://claude.ai/artifact/Pkk65Q8zUCE1doC9QUSnSV | aef/issues/ |
| E | AEF – Salesforce DevOps & Copado Implementation | b454aac5-d93b-4dc2-8b88-04f3eafa1503 | https://claude.ai/artifact/PGYaTzisXyGaXKQjp9A2jL | aef/devops/ |

Each page links to the others ("Related documents") with plain `<a href>` (they open outside the page). Deep links into another artifact use a plain `#name` hash (e.g. demo `.../YMqQ7HoFNbgNxmhVhh5rKs#contact-maya-brennan`, issues `...#PI-05`).

## 1. Intake (from the Step 4 review the user submitted)

- Industry: Financial Services: donor-advised fund (DAF) sponsor with an advisor-led distribution model.
- Features in scope: Sales Cloud, Service Cloud, Experience Cloud, Agentforce, Slack (chosen in Step 1); Data 360, Marketing Cloud Next, Tableau Next (added because the client context names them as priorities; the user confirmed at Submit). Snowflake and other external sources are integrations. MuleSoft is NOT in scope (do not design with it; mention only as an alternative).
- Use cases: 5. Audience: mixed, business leaders and technical team, with detailed implementation depth.
- Stakeholders / delivery team: none given. Use roles only: AEF Head of Sales, AEF Relationship Manager lead, AEF Marketing lead, AEF Salesforce admin/IT, AEF Compliance. Twopir default delivery team: Data 360 / data developer, Salesforce Apex/Flow developer, developer/reviewer/release owner. Never invent personal names for real people.
- Constraints: none given (timeline, licences, compliance all To Be Validated). Potential Problems: 15 issues.
- Modes: **Client-specific** (website + client context supplied) + **Feature-specific** (named products) + **Industry playbook (Financial Services)** for gaps, labelled Assumption.
- Client identification: the user wrote "American Endowment Foundation (AEF) – likely identification based on the supplied business context; verify against the actual project/client record". Label the identification itself **To Be Validated** in Document information.

## 2. Evidence labels (exactly one per substantive statement)

Known Context (client brief or aefonline.org) · Assumption · Proposed Requirement · To Be Validated · Recommendation. Architecture adds build types: Out of the box · Configuration · Custom development.

Facts from the **client brief** (supplied by the user) are Known Context and cite "Client brief (16 Dec 2026)". Facts from **aefonline.org** are Known Context and cite the URL. Everything else is labelled accordingly.

## 3. Client profile

### 3.1 Known Context from aefonline.org (public website, read 16 Dec 2026)
- Founded 1993; "one of the nation's largest independent donor-advised fund sponsors"; solely focused on DAF administration; cause-neutral. HQ Hudson, Ohio. (https://www.aefonline.org/about-aef/)
- Independence: free from brokerage benefits, commissions/finder fees, proprietary product sales, and from giving financial/tax/legal advice. (https://www.aefonline.org/about-aef/)
- Scale: "$1.79 billion granted in 2025"; "$7+ million granted each business day"; "47,000+ distinct charities received grants from AEF in 2025"; "$15 billion" entrusted since 1993. No AUM, fund count or advisor/firm count is published on the pages read → those are To Be Validated. (https://www.aefonline.org/ and /about-aef/)
- Advisor model: "AEF does not manage assets gifted to us by our donors. AEF hires you at the recommendation of our donor to open an investment account managed by you." Open architecture: accounts open "on various custodial platforms" (no custodian named). AEF is the sole legal owner of the DAF's accounts and assets; moves need AEF's written authorization. Advisors manage under the AEF Investment Policy Statement. (https://www.aefonline.org/advisors/)
- Minimums: initial $25,000; later contributions $1,000+; minimum maintenance fund balance $10,000; minimum grant $250. Fee: asset-based administrative fee, "typically below one percent". Existing DAFs can transfer in. No IRA distributions (RMD/QCD) during the donor's lifetime. (https://www.aefonline.org/advisors/, https://www.aefonline.org/)
- Fund opening: register in **Partner Gateway** → submit an online fund application → transfer the assets. (https://www.aefonline.org/donors/)
- Partner Gateway (gateway.aefonline.org): "The donor-advised fund application, status and notifications"; upload/download of investment account paperwork; "Real-Time Status Updates". (https://www.aefonline.org/partner-gateway-welcome/)
- Donor tools: "AEF DAF Platform" (portal.aefonline.org, "our secure granting portal") and "DonorCentral"; banner "AEF has transitioned to a new donor-advised fund platform". (https://www.aefonline.org/donors/)
- Grants: to IRS-qualified public charities; AEF due diligence; typically processed in 5–10 business days. (https://www.aefonline.org/granting-guidelines/)
- Partners in the news: "American Endowment Foundation Selects Ren as a Strategic Partner" (23 Jul 2025); "Ren Brings American Endowment Foundation Fully onto Its Technology Platform" (8 Apr 2026); Rockefeller Charitable Giving Fund "in Partnership with American Endowment Foundation" (22 May 2024). (https://www.aefonline.org/news/)
  - Inference (Assumption, To Be Validated): the DAF administration platform (funds, contributions, grants, balances) is the Ren-based platform, so fund-level and grant data likely originates outside Salesforce. Whether it lands in Snowflake is To Be Validated.

### 3.2 Known Context from the client brief
- Users: AEF's internal sales representatives and relationship managers (RMs) are the primary Salesforce users. They work with financial firms and individual financial advisors, who are the distribution partners. They are not a direct retail sales team.
- Entities: Financial Firms, Financial Advisors, Donors, Donor-Advised Funds, Donor Applications, Investment Accounts, Custodians, Contributions, Investment Portfolios, Charitable Grants.
- Salesforce today: Sales Cloud; Account = financial firm; Contact = financial advisor; Opportunity = potential business with an advisor relationship. Internal flow Won Opportunity → Donor Application Fund → Donor Fund → Investment Account (object names/API names not supplied → To Be Validated; use descriptive names only).
- Advisor Gateway / Partner Gateway: advisor registration, applications, status, notifications, document exchange. Underlying platform not stated → To Be Validated (could be Experience Cloud on the same org, or a separate application).
- Existing capabilities: Prospecting Pipeline, Opportunity Pipeline, Advisor Segmentation and Scoring, Digital Engagement Tracking, Contact Next Best Action, Opportunity Next Best Action, Advisor Relationship Management, Sales Dashboards, Agentforce and Prompt Templates, Flow and Apex automation. (How these are built is To Be Validated → "enhance before replace".)
- Data sources: Sales Cloud, Service Cloud, Advisor/Partner Gateway, Pardot / Marketing Cloud (which products and editions: To Be Validated), Snowflake (integration and data availability To Be Validated), possibly other analytical platforms.
- Objective: an **Advisor 360 Intelligence** platform on Data 360 + Agentforce; Marketing Cloud Next activation from Data 360 segments; Slack and Tableau Next supporting. Priorities: 1 Data 360, 2 Agentforce, 3 Snowflake/external integrations, 4 Marketing Cloud Next, 5 Slack and Tableau Next.
- Must be a **reusable reference implementation** adaptable to other financial-services clients (so separate AEF-specific config from the reusable pattern; call the pattern "Advisor 360 reference pattern").

### 3.3 Industry playbook (Assumption): FINRA/SEC books-and-records rules apply to the advisors' firms, not necessarily to AEF; AEF as a public charity is subject to IRS rules for sponsoring organizations (IRC 4966/4967 context) → applicability To Be Validated with AEF Compliance. PII and donor confidentiality (anonymity option is Known Context), consent for marketing (CAN-SPAM), AI output review.

## 4. Core processes (P-nn)
- P-01 Firm and advisor prospecting and relationship development (Sales Cloud: Accounts, Contacts, Opportunities, Activities).
- P-02 Advisor engagement and education (Pardot / Marketing Cloud, events, web, Partner Gateway activity).
- P-03 Fund application: advisor registers on Partner Gateway, submits the fund application and paperwork; AEF reviews; status and notifications back to the advisor.
- P-04 Fund establishment and investment account opening at the advisor's custodian; asset transfer; the Won Opportunity → Donor Application → Donor Fund → Investment Account progression.
- P-05 Ongoing servicing: contributions, grant recommendations, paperwork, advisor and donor service requests (Service Cloud cases; AEF DAF Platform).
- P-06 Business performance monitoring: fund assets, contributions, grants, new funds by advisor/firm; sales dashboards; Snowflake/analytics.

## 5. Challenges (hypotheses; each with evidence + label)
- CH-01 No single advisor view: relationship, application, fund, performance and engagement data are spread across Sales Cloud, Partner Gateway, Pardot/Marketing Cloud, the DAF platform and Snowflake. Evidence: multiple systems in brief; objective is a 360. Label: Assumption (strongly implied).
- CH-02 Prioritisation and NBA rely on CRM-only signals; scoring does not see fund performance or gateway behaviour. Evidence: scoring and NBA exist (Known Context); data outside CRM. Label: Assumption.
- CH-03 Advisor identity is inconsistent across systems (advisors change firms, register on the gateway with different emails, appear in marketing lists separately). Label: Assumption → To Be Validated by data profiling.
- CH-04 Application funnel friction is visible too late: incomplete or stalled applications and pending paperwork are not surfaced to the RM in time. Evidence: gateway has status/notifications (Known Context). Label: Assumption.
- CH-05 Advisor marketing is not driven by business behaviour (new registrants, dormant advisors, stalled applications). Label: Assumption.
- CH-06 Business performance (fund assets, contributions, grants per advisor/firm) lives outside Salesforce (DAF platform / Snowflake); reps cannot see it at the moment of contact. Label: To Be Validated.
- CH-07 Service context is disconnected from relationship context: RMs may call an advisor with an open service issue they do not know about. Label: Assumption.
- CH-08 Existing Agentforce prompts are not grounded in unified data and lack governed actions and testing. Evidence: Agentforce and prompt templates exist (Known Context). Label: Assumption.

## 6. Use cases (exactly 5)

| ID | Name | Primary users | Challenges | Core products |
|---|---|---|---|---|
| UC-01 | Advisor 360 Intelligence profile | RMs, sales reps | CH-01, CH-03, CH-06, CH-07 | Data 360, Sales Cloud, Service Cloud, Snowflake |
| UC-02 | Advisor prioritisation and Next Best Action | RMs, Head of Sales | CH-02, CH-06 | Data 360 insights, Sales Cloud, Tableau Next, Slack |
| UC-03 | Application-to-fund funnel and stalled-application alerts | RMs, operations, advisors (gateway) | CH-04, CH-07 | Experience Cloud (Partner Gateway), Data 360 data actions, Flow, Slack, Service Cloud |
| UC-04 | Agentforce relationship assistant for RMs | RMs | CH-08, CH-01 | Agentforce, Data 360 grounding, Sales/Service Cloud, Slack |
| UC-05 | Segment-driven advisor onboarding, nurture and re-engagement | Marketing, RMs | CH-05 | Data 360 segments, Marketing Cloud Next, Sales Cloud |

Key business rules (add more beneath; keep these IDs):
- UC1-BR-01 One unified advisor profile per real person, linked to every source record; source records are never overwritten by Data 360.
- UC1-BR-02 An advisor's current firm is the most recently confirmed firm affiliation; history is retained.
- UC1-BR-03 Fund-level figures shown to RMs are advisor-level aggregates (count of funds, total fund assets, 12-month contributions and grants); donor names are shown only where the RM's existing access already allows (To Be Validated with Compliance).
- UC1-BR-04 Every metric shows its source and as-of date.
- UC2-BR-01 Priority score 0–100 = weighted blend of business value, engagement and momentum; weights configurable and approved by the Head of Sales (initial weights are a Proposed Requirement: 40/35/25).
- UC2-BR-02 Each score shows its top three reasons in plain language.
- UC2-BR-03 NBA list is limited to the RM's owned advisors; max 10 open recommendations per RM per day.
- UC2-BR-04 A recommendation dismissed with a reason is suppressed for 30 days.
- UC3-BR-01 An application is "stalled" when no status change or document upload for 7 days (threshold a Proposed Requirement, To Be Validated).
- UC3-BR-02 A stalled application creates one follow-up task for the owning RM and one Slack alert; no duplicates while open.
- UC3-BR-03 Pending-paperwork applications older than 14 days escalate to the RM's manager.
- UC3-BR-04 Advisors see application status only through Partner Gateway, with their own applications only.
- UC4-BR-01 The assistant answers only from records and data the user is allowed to see, and cites sources.
- UC4-BR-02 The assistant never gives investment, tax or legal advice and never recommends specific charities (aligned to AEF's independence statement).
- UC4-BR-03 Any write (log call, create task) requires user confirmation; emails are drafts the RM sends.
- UC4-BR-04 Every agent conversation is auditable (Einstein Trust Layer audit; retention To Be Validated).
- UC5-BR-01 Only advisors with valid marketing consent on the contact point are activated.
- UC5-BR-02 An advisor is in at most one onboarding/nurture journey at a time; priority: stalled application > new registrant > re-engagement.
- UC5-BR-03 RMs are notified when an owned advisor enters a journey; RM can exclude an advisor.
- UC5-BR-04 Journey engagement flows back to the advisor's 360 profile within 24 hours.

## 7. Use case × feature matrix (contribution; "—" = none, do not force)

| | Sales Cloud | Service Cloud | Experience Cloud | Data 360 | Agentforce | MC Next | Slack | Tableau Next | Snowflake |
|---|---|---|---|---|---|---|---|---|---|
| UC-01 | Advisor/firm records, pages | Open cases in profile | Gateway data feeds profile | Ingest, unify (IR), CIs, enrichments | Summary on demand | Journey status in profile | — | Advisor performance tab | Fund/contribution/grant aggregates (federated) |
| UC-02 | Work list, tasks, NBA surface | Open-case dampener | — | CI-01..CI-05 scores, reasons | Explain priority | — | Daily digest to RM | Manager priority dashboard | Business value inputs |
| UC-03 | Application records, tasks | Case for blocked paperwork | Gateway status, notifications | SI-01, data action DA-01 | Ask "what's stalled?" | Stalled-app nudge (UC-05) | Alert + swarm channel | Funnel dashboard | — |
| UC-04 | Actions on records | Case summaries | — | Data graph grounding | Agent, topics, AF-01..AF-08 | — | Agent in Slack | — | Via Data 360 only |
| UC-05 | RM notified, exclusion field | — | Gateway landing pages | SEG-01..SEG-04, consent | Draft content (Recommendation) | Journeys, sends | Journey alerts (optional) | Journey KPIs | — |

Flags: no feature is unused; Snowflake contributes only via Data 360 (no direct Salesforce-Snowflake integration).

## 8. Architecture ID registry (used by B, C, D, E; BRD may reference)

### Architecture decisions
- AD-01 Data 360 is the unification and insight layer; Sales Cloud stays the system of action. Alt: custom objects + Snowflake marts surfaced via reports.
- AD-02 Advisor identity on the Individual (Contact) ruleset, ID `ADV1`; firms on Account ruleset `FRM1`. Party Identification on FINRA CRD number where captured (To Be Validated). Alt: email-only matching.
- AD-03 Snowflake via Data 360 **zero-copy query federation** (the Snowflake connector is zero-copy only: query federation, file federation, data share; no batch ingestion connector), with acceleration for frequently used tables. Alt: Snowflake exports to S3 + S3 ingestion stream.
- AD-04 Partner Gateway data: if Experience Cloud on the same org, CRM connector; if a separate app, Ingestion API (streaming for events, bulk for history). Decision pending discovery (To Be Validated).
- AD-05 Scores as batch calculated insights (daily); real-time signal only for gateway activity via streaming insight SI-01 → data action.
- AD-06 Surface Data 360 in CRM with Related List and Copy Field enrichments first; one LWC only for the 360 summary header. Alt: Apex calling the Query API.
- AD-07 One employee agent, "Advisor Relationship Assistant", in Lightning and Slack; actions reuse secured Flows; grounding via data graph + prompt templates; drafts only, no autonomous external sends.
- AD-08 Marketing Cloud Next for activation from Data 360 segments; coexistence with Pardot/Account Engagement until migration decision (To Be Validated which product AEF owns).
- AD-09 Slack via Salesforce for Slack + Flow Slack actions; alerts to a private channel per sales team; agent in Slack.
- AD-10 Tableau Next for manager analytics on a Data 360 semantic model; standard reports for operational lists. Alt: CRM Analytics / existing Sales Dashboards.
- AD-11 Reuse Service Cloud cases for advisor service requests; show in 360 via related list (whether Service Cloud is live is To Be Validated).
- AD-12 One default data space in phase 1; design names to allow a later "reference pattern" data space per client. Alt: separate data spaces per business line.

### Integrations
- INT-01 Sales Cloud → Data 360: CRM connector (Sales starter bundle + custom objects for applications, funds, investment accounts). Incremental ~10 min; streaming optional.
- INT-02 Service Cloud → Data 360: CRM connector (Case, Service starter bundle).
- INT-03 Partner Gateway → Data 360: per AD-04 (events: registration, login, application started/submitted/status changed, document uploaded).
- INT-04 Pardot / Account Engagement or Marketing Cloud Engagement → Data 360: engagement (email sends/opens/clicks, forms, page views) via the matching Data 360 connector (exact connector To Be Validated).
- INT-05 Snowflake ↔ Data 360: query federation for fund, contribution, grant and asset tables (source DAF platform data, To Be Validated); optional data share back to Snowflake.
- INT-06 Data 360 → Sales Cloud: copy field + related list enrichments; data action DA-01 → platform event → record-triggered/platform-event Flow (tasks, alerts).
- INT-07 Data 360 → Marketing Cloud Next: segments SEG-01..SEG-04.
- INT-08 Salesforce ↔ Slack: Salesforce for Slack app, Flow Slack actions, Agentforce in Slack.
- INT-09 DAF administration platform (Ren-based, Assumption) → Snowflake: existing or to-be-built pipeline owned by AEF IT; out of Salesforce scope (To Be Validated).
- INT-10 Marketing Cloud Next engagement → Data 360 → CRM profile (journey status, engagement).

### Identity match rules (ADV1 unless stated)
- MR-1 Party Identification: CRD number (exact) [To Be Validated that CRD is captured].
- MR-2 Exact Normalized email + Fuzzy (medium) first name + Exact last name.
- MR-3 Exact Normalized phone + Exact last name + Fuzzy first name.
- MR-4 (FRM1, Account) Party Identification firm ID / firm CRD, or Exact name + Exact Normalized website domain (To Be Validated).
- Reconciliation: Source Priority (Sales Cloud > Partner Gateway > marketing) for names; Last Updated for contact points.

### Insights, segments, data actions
- CI-01 Advisor Engagement Score (90-day weighted email, web, gateway, meetings).
- CI-02 Advisor Business Value (funds count, total fund assets, 12-month contributions, 12-month grants).
- CI-03 Application Funnel Metrics per advisor (started, submitted, approved, funded, avg days per stage).
- CI-04 Firm Roll-up (CI-02 + CI-03 aggregated to unified firm).
- CI-05 Advisor Momentum and Priority Score (combines CI-01/02/03 per UC2-BR-01, days since last touch, reasons).
- SI-01 Gateway Activity Spike (application started/document events in a 1-hour window).
- DA-01 Data action: stalled application / SI-01 trigger → platform event → Flow (task + Slack).
- SEG-01 New registrants, no fund within 60 days. SEG-02 High value, low engagement. SEG-03 Dormant advisors (no new fund 12 months). SEG-04 Advisors with a stalled application.

### Agentforce
- Agent: Advisor Relationship Assistant (employee agent). Topics: Advisor Insights; Applications & Funds; Follow-up Actions; Service Context. Out of scope: investment, tax, legal advice; charity recommendations; donor PII beyond need.
- AF-01 Summarise advisor relationship (prompt template, data graph grounded).
- AF-02 Explain priority and next best action (CI-05 reasons).
- AF-03 Get application and fund status (Flow, user mode).
- AF-04 Draft follow-up email (prompt template; draft only).
- AF-05 Log call (Flow; confirmation).
- AF-06 Create follow-up task (Flow; confirmation).
- AF-07 Find my advisors by criteria (Flow, owner-restricted).
- AF-08 Summarise open service cases (prompt template / Flow).

### Screens and UI components
- SCR-01 Advisor (Contact) record page: Advisor 360. SCR-02 Firm (Account) record page. SCR-03 RM Home: priority work list / NBA. SCR-04 Donor application list and record. SCR-05 Manager dashboard (Tableau Next). SCR-06 Agentforce assistant panel. SCR-07 Slack channel #aef-advisor-signals. SCR-08 Partner Gateway (Experience Cloud) application status page. SCR-09 Service console: advisor case. SCR-10 Marketing Cloud Next segments and journey. SCR-11 Data 360 app (streams, mapping, identity resolution, insights, segments, activations).
- UI-01 Advisor 360 summary header (LWC, Custom development). UI-02 Priority score + reasons badge (Copy field enrichment + Dynamic Forms, Configuration). UI-03 Engagement timeline (Related list enrichment, Configuration). UI-04 Application-to-fund funnel strip (Configuration or LWC, To Be Validated). UI-05 NBA work list (Configuration: list view/Einstein Next Best Action reuse To Be Validated). UI-06 Firm roll-up panel (Copy field enrichment, Configuration).

### Security
- SEC-01 Role-based permission sets (RM, Sales Manager, Marketing, Data 360 Admin, Service Agent, Integration user).
- SEC-02 Data 360 access via Data 360 permission sets and data spaces; record sharing does NOT protect Data 360 data, enrichment related lists or agent answers.
- SEC-03 Field-level security on copy-field enrichment fields.
- SEC-04 Agent actions enforce user access explicitly (Flows run in user context; Apex `WITH USER_MODE`).
- SEC-05 Einstein Trust Layer, prompt template review, audit trail, Testing Center before activation.
- SEC-06 Consent per contact point; suppression honoured at send.
- SEC-07 Donor data minimisation in federated tables and agent grounding.
- SEC-08 Shield Platform Encryption / Event Monitoring (licence To Be Validated).
- SEC-09 Experience Cloud external user sharing; guest user locked down.
- SEC-10 Slack governance: no donor PII in channels; retention policy.

### Risks
- R-01 Snowflake / DAF platform data availability, structure and ownership unknown.
- R-02 No reliable advisor key (CRD) → over/under-matching.
- R-03 Partner Gateway platform unknown → integration pattern undecided.
- R-04 Data 360 credit consumption (federation, CI frequency, segments).
- R-05 Agent inaccurate or over-reaching answers; data exposure.
- R-06 Pardot vs Marketing Cloud Next ownership and migration.
- R-07 RM adoption and trust in scores.
- R-08 Licences/editions (Data 360, Agentforce, MC Next, Tableau Next, Slack) not confirmed.
- R-09 CRM activity data quality (meetings/calls not logged).
- R-10 Deployment: data kits, agent activation, Slack/MC setup are not ordinary metadata.
- R-11 Compliance applicability (IRS sponsor rules, advisor firms' FINRA obligations, donor anonymity).
- R-12 Change in existing NBA/scoring logic duplicates or conflicts with new scores.

### Build phases
- Phase 0 Foundation: licences, Data 360 provisioning, data space, permission sets, CRM connector, DevOps pipeline, discovery answers.
- Slice 1 (recommended thin first slice): UC-01 Advisor 360 for one RM team, CRM + gateway data.
- Slice 2: UC-02 scoring + Snowflake federation. Slice 3: UC-04 agent. Slice 4: UC-03 alerts + Slack. Slice 5: UC-05 Marketing Cloud Next.

### User stories (E uses; others may cite): US-101..US-1nn per use case (US-101 = UC-01 first story; US-201 = UC-02 …).

## 9. Demo canon (C builds it; A, B, D, E refer to it)

- Every demo screen shows "Demo · sample data, not AEF's live Salesforce". All names are fictional; emails `@<firm>.example`; phones 555-01xx.
- Hero: advisor **Maya Brennan, CFP®** (Contact) at **Harborline Wealth Partners** (Account, independent RIA, Columbus OH, fictional). RM user: **Jordan Ellis** (fictional AEF RM). Manager: **Priya Nair** (fictional Head of Sales East).
- Maya shows every use case: unified from 3 source records (Sales Cloud contact, gateway registration with a personal email, marketing prospect) [UC-01]; priority score 86 with reasons [UC-02]; application "Okafor Family Giving Fund" stalled 9 days awaiting custodian paperwork [UC-03]; assistant prepares her meeting brief [UC-04]; she is in SEG-04 / journey "Stalled application assist" [UC-05].
- Demo hash routes (plain #names): `#home`, `#contact-maya-brennan`, `#account-harborline`, `#application-app-1042`, `#applications`, `#advisors`, `#reports`, `#dashboard`, `#data360`, `#console`, `#slack`, `#marketing`, `#gateway`, `#metadata`; other records `#contact-<first>-<last>`, `#account-<slug>`. Assistant opens via header button (any route).
- Demo "today" is computed at load; all dates relative.

## 10. Official references (use these; verify wording)
Reuse the verified URL list in `guide/SPEC.md` §2 (Data 360 facts and URLs, read but never modify that file) plus:
- Data kits / packaging Data 360: https://help.salesforce.com/s/articleView?id=data.c360_a_data_kits.htm&language=en_US&type=5 (verify path)
- Agentforce Testing Center: https://help.salesforce.com/s/articleView?id=ai.testing_center_overview.htm&language=en_US&type=5 (verify)
- Apex code coverage 75% for production: https://developer.salesforce.com/docs/atlas.en-us.apexcode.meta/apexcode/apex_code_coverage_intro.htm
- Quick deploy: https://developer.salesforce.com/docs/atlas.en-us.api_meta.meta/api_meta/meta_deployRecentValidation.htm
- Salesforce for Slack: https://help.salesforce.com/s/articleView?id=sf.slack_apps_salesforce_for_slack.htm&type=5 (verify)
- Tableau Next: https://help.salesforce.com/s/articleView?id=analytics.tableau_next.htm&type=5 (verify)
- Experience Cloud guest user security: https://help.salesforce.com/s/articleView?id=sf.networks_guest_user_sharing.htm&type=5 (verify)
- Copado docs: https://docs.copado.com/
Where a URL is marked "verify" and you cannot confirm it, link the product's help home or developer guide instead rather than an invented deep link.
