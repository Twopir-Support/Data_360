# AEF Agentforce: shared foundation (extends ../FOUNDATION.md)

Every AEF **Agentforce** artifact MUST read `aef/FOUNDATION.md` first (client facts, labels, Data 360 registry: AD-01..12, INT-01..10, MR-1..4, CI-01..05, SI-01, DA-01, SEG-01..04, SEC-01..10, R-01..12, demo cast) and then this file, which adds the Agentforce layer. Do not contradict either file. This set is an **enhanced implementation on top of the Data 360 Advisor 360 work**: same client, same data, same fictional demo records, now with several agents. Existing Data 360 artifacts are NOT modified. Version 1.0 · 16 Dec 2026 · Twopir Consulting.

## 0. Artifact links (reserved; republish with base_version from get_artifact)

| | Title | Slug | URL | Folder |
|---|---|---|---|---|
| A | AEF Agentforce – Business Requirements Document | 12b3c63f-edc2-4762-ba49-920c18c54c53 | https://claude.ai/artifact/3Jww41CEBuN5SNf4DgnAFk | aef/agentforce/brd/ |
| B | AEF Agentforce – Solution Architecture | f8567062-d023-46bc-a427-ad48b9539a96 | https://claude.ai/artifact/Xfcj1uWhwbFTfXPV2Ab25B | aef/agentforce/architecture/ |
| C1 | AEF Agentforce – Salesforce Demo | 468e5424-d075-41f5-95de-ebe36e8abe8f | https://claude.ai/artifact/9iL2UYPFcJH4tJLbaRVDnn | aef/agentforce/demo/ |
| C2 | AEF Agentforce demo · learning and presentation guide | cb3e540d-e19b-4748-a060-532c5c8f7255 | https://claude.ai/artifact/S6eZ5zdr52M71nZNq7mcDr | aef/agentforce/demo-guide/ |
| D | AEF Agentforce · Potential Implementation Issues & Challenges | f07093a6-a723-4321-9d31-b54a30b1b91a | https://claude.ai/artifact/Wh3vrraChTc9tQsxWoBLvV | aef/agentforce/issues/ |
| E | AEF Agentforce – Salesforce DevOps & Copado Implementation | f4885e63-43ff-4206-bbf0-a6f125175abf | https://claude.ai/artifact/XCN94vqpweyvw96s1a7hvW | aef/agentforce/devops/ |

Prior Data 360 set (link as "Foundation: Data 360 Advisor 360 set"; never modify): BRD https://claude.ai/artifact/GLAafQE5jh4kQxWJ3uQXGi · Architecture https://claude.ai/artifact/9eC81v6fAGgyxw1yJCMjdk · Demo https://claude.ai/artifact/YMqQ7HoFNbgNxmhVhh5rKs · Guide https://claude.ai/artifact/FP6DrWPrsYBpSThEu3wEkF · Issues https://claude.ai/artifact/Pkk65Q8zUCE1doC9QUSnSV · DevOps https://claude.ai/artifact/PGYaTzisXyGaXKQjp9A2jL

## 1. Intake (submitted)
Client AEF (identification To Be Validated, as before). Focus: Agentforce, grounded on Data 360; supporting Sales Cloud, Service Cloud, Experience Cloud (Partner Gateway), Slack, Marketing Cloud Next, Tableau Next. Artifacts A–E. 5 use cases = 5 agents. Mixed audience, detailed implementation depth ("must be buildable on the real platform, nothing imaginary"). D = 15 issues. Modes: Client-specific + Feature-specific (Agentforce), reusing the Data 360 foundation.

## 2. Verified platform facts (official salesforce.com pages read 16 Dec 2026) — cite these URLs
- Agentforce Builder prebuilt templates: "Service Agent, Employee Agent, Campaign Agent, Sales Development Rep, Sales Coach, Guided Shopping …, and Setup Agent." Builder sits inside **Agentforce Studio** (App Launcher). Three ways to build on the same metadata: AI assistance, a natural-language canvas, and **Agent Script** ("the new language for building and powering agents in Agentforce Builder"). Testing: "Generate reusable test cases from real interactions, run batch tests directly in the builder, and track results over time"; simulator + trace show subagents selected, actions triggered, variable changes, timing. Agents connect to Flows, Apex, MuleSoft APIs, knowledge articles, prompt templates. Service agents "serve customers in chat and voice"; employee agents "in Slack, apps, and portals". — https://www.salesforce.com/agentforce/agent-builder/ and https://www.salesforce.com/agentforce/script/
- Reasoning engine: **Atlas Reasoning Engine**; agents use external data from **Data 360**. — https://www.salesforce.com/agentforce/
- Terminology: newer Salesforce copy calls topics **subagents**. In our artifacts write "topic (subagent)" on first use, then "topic".
- Pricing (informational, subject to change): Flex Credits US$500 per 100k credits; an Agentforce action = 20 Flex Credits (voice action 30); per-conversation option US$2/conversation for customer-facing agents; Agentforce User License US$5/user/month (requires Flex Credits); Flex Credits and Conversations cannot be used in the same org. — https://www.salesforce.com/agentforce/pricing/ (AEF licensing To Be Validated with the Salesforce account team.)

**Not confirmed from official pages this session (label To Be Validated, say "per Agentforce DX docs; confirm for the org's API version")**: deployment metadata types (Bot, BotVersion, GenAiPlannerBundle, GenAiPlugin, GenAiFunction, GenAiPromptTemplate, AiAuthoringBundle for Agent Script, AiEvaluationDefinition for tests); `sf agent` CLI commands (generate agent-spec, create, preview, test run, publish); Prompt Builder template types (Field Generation, Sales Email, Record Summary, Flex); Agentforce Data Library / Data 360 retrievers; Messaging for In-App and Web (Enhanced Chat) as the service agent web channel; the service agent's dedicated agent user; Einstein Trust Layer audit/feedback data stored in Data 360. These are well-established in Salesforce docs, so you may design with them, but each carries the To Be Validated label and links to https://developer.salesforce.com/docs/einstein/genai/guide/ (Agentforce Developer Guide home) or https://help.salesforce.com/ rather than invented deep links.

Engineering principles (Recommendation, Salesforce best practice): actions reuse secured Flows (run in user context for employee agents) and Apex `@InvocableMethod` classes with `with sharing` + `WITH USER_MODE` / `Security.stripInaccessible`; service agents run as a least-privilege agent user and every action re-checks that the requesting advisor owns the record (do not rely on the agent to filter); prompt templates grounded on record merge fields, Flow/Apex grounding, Data 360 data graph, and a knowledge retriever; no autonomous external sends without human approval at AEF; Testing Center (batch tests) before every activation; LWC only where standard components cannot do it.

## 3. The five agents = five use cases (IDs fixed)

| UC | Agent (AG-nn) | Template base | Users / channel | Data 360 enhancement used |
|---|---|---|---|---|
| UC-A1 | AG-01 Advisor Relationship Assistant | Employee Agent | AEF RMs and sales reps; Lightning panel on Advisor/Firm/Home, Slack, mobile | Data graph of unified advisor (UC-01), CI-01..05 reasons, related-list enrichments, SEG membership |
| UC-A2 | AG-02 Partner Gateway Advisor Service Agent | Service Agent | Authenticated financial advisors on Partner Gateway (Experience Cloud site; web chat). Escalates to AEF service team in Service Console | Advisor's own applications/funds (DMO via data graph, record-scoped), knowledge retrieval over AEF program documents, gateway events |
| UC-A3 | AG-03 Application Operations Agent | Employee Agent | AEF operations / application processing team; Service Console + Slack | DA-01 stalled signal, CI-03 funnel metrics, document status, custodian paperwork |
| UC-A4 | AG-04 Advisor Engagement Agent (SDR-style) | Sales Development Rep | Works SEG-01 (new registrants no fund 60 days) and SEG-03 (dormant); drafts outreach for RM approval; answers advisor replies with program facts; books meetings with the RM | SEG-01/03 membership, CI-01 engagement, consent per contact point |
| UC-A5 | AG-05 Sales Manager Coach | Sales Coach (+ Employee Agent topics) | AEF Head of Sales / sales managers; Lightning, Slack, Tableau Next | CI-02/04/05, firm roll-ups, Tableau Next semantic model metrics |

Optional Recommendation (not a use case): Agentforce **Setup Agent** for AEF admins during build; Campaign Agent for Marketing Cloud Next only if AEF licenses it (R-06).

### Topics (subagents) and actions — IDs fixed; builders may add detail, not renumber
AG-01 Advisor Relationship Assistant
- TP-01 Advisor Insights: AFA-01 Summarise advisor relationship (prompt template, data graph grounded); AFA-02 Explain priority score and NBA (Flow reading CI-05 copy fields); AFA-03 Compare advisor to firm peers (Flow on CI-04).
- TP-02 Applications & Funds: AFA-04 Get application and fund status (Flow, user mode); AFA-05 List stalled applications for my advisors (Flow).
- TP-03 Follow-up Actions: AFA-06 Draft follow-up email (prompt template; draft only); AFA-07 Log call (Flow, confirm); AFA-08 Create task (Flow, confirm); AFA-09 Prepare meeting brief (prompt template).
- TP-04 Service Context: AFA-10 Summarise open cases (prompt template/Flow).

AG-02 Partner Gateway Advisor Service Agent (external)
- TP-05 Application Status: AFS-01 Verify advisor identity from session (Apex, agent user; maps logged-in external user → Contact); AFS-02 Get my application status (Apex `@InvocableMethod`, checks ownership); AFS-03 List missing documents (Flow).
- TP-06 Program Questions: AFS-04 Answer from AEF program knowledge (knowledge/retriever over Program Description, Gift Acceptance, Granting, Investment policies — Known Context that these policies exist at aefimpact.org; content To Be Validated) .
- TP-07 Requests: AFS-05 Create service case (Flow); AFS-06 Request document re-upload link (Flow); AFS-07 Escalate to AEF specialist (Omni-Channel transfer).
- Guardrails: no investment/tax/legal advice, no charity recommendations, no other advisors' or donors' data, no grant approvals; minimums and fees only quoted from knowledge with source.

AG-03 Application Operations Agent
- TP-08 Intake Triage: AFO-01 Summarise application and checklist gaps (prompt template); AFO-02 Classify document issue (prompt template, Flex); AFO-03 Draft custodian/advisor follow-up (prompt template, draft).
- TP-09 Queue Management: AFO-04 Show stalled queue by age (Flow on DA-01/CI-03); AFO-05 Reassign or escalate (Flow, confirm); AFO-06 Post swarm request to Slack (Flow Slack action).

AG-04 Advisor Engagement Agent (SDR-style)
- TP-10 Outreach: AFE-01 Build outreach plan from segment (Flow reading SEG membership via enrichment); AFE-02 Draft personalised email (prompt template; RM approval queue); AFE-03 Check consent and journey conflict (Flow; UC5-BR-01/02).
- TP-11 Replies & Meetings: AFE-04 Answer program question (knowledge); AFE-05 Propose meeting with owning RM (Flow; calendar To Be Validated); AFE-06 Hand off to RM (task + Slack).
- Rule: at AEF the SDR-style agent never sends without RM approval in phase 1 (Recommendation; autonomy level To Be Validated with Compliance).

AG-05 Sales Manager Coach
- TP-12 Team Performance: AFM-01 Team pipeline and funded-funds summary (Flow on CI-02/04 + opportunities); AFM-02 Find at-risk relationships (Flow on CI-05 momentum drop); AFM-03 Explain a Tableau Next metric (Tableau Next / semantic model, To Be Validated).
- TP-13 Coaching: AFM-04 Prepare 1:1 coaching brief for an RM (prompt template); AFM-05 Review recent call notes for coaching themes (prompt template; Sales Coach capability fit To Be Validated).

### Business rules (UC-An-BR-nn; add more beneath)
- UCA1-BR-01 Answers only from data the user can access; cite sources (record, CI, as-of date). UCA1-BR-02 No investment/tax/legal advice or charity recommendations. UCA1-BR-03 Writes need explicit confirmation; emails are drafts.
- UCA2-BR-01 Only authenticated gateway advisors; agent sees only that advisor's applications/funds. UCA2-BR-02 Program answers only from approved knowledge, with citation; otherwise hand off. UCA2-BR-03 Handoff to a human within business hours; after hours create a case and tell the advisor the response time (SLA To Be Validated). UCA2-BR-04 Donor PII never shown beyond what the gateway already shows the advisor.
- UCA3-BR-01 Stalled = UC3-BR-01 (7 days). UCA3-BR-02 Reassignment and escalation need user confirmation. UCA3-BR-03 Slack swarm posts contain application ID and issue type only, no donor PII (SEC-10).
- UCA4-BR-01 Consent checked per contact point before any draft (UC5-BR-01). UCA4-BR-02 One active program per advisor (UC5-BR-02). UCA4-BR-03 RM approves every outbound message in phase 1. UCA4-BR-04 Stop on opt-out or reply "not interested"; suppress 90 days.
- UCA5-BR-01 Managers see their team only (role hierarchy). UCA5-BR-02 Coaching briefs are private to manager and RM. UCA5-BR-03 Metrics show definition and as-of date.

### Other new IDs
- KN-01..KN-04 knowledge sources: KN-01 Program Description, KN-02 Gift Acceptance Policy, KN-03 Granting Policy, KN-04 Investment Policy Statement (exist publicly per aefonline.org/advisors → aefimpact.org; ingestion route To Be Validated); KN-05 Partner Gateway FAQ (Proposed).
- PT-01..PT-08 prompt templates: PT-01 Advisor relationship summary; PT-02 Meeting brief; PT-03 Follow-up email draft; PT-04 Case summary; PT-05 Application checklist summary; PT-06 Document issue classifier; PT-07 Outreach email draft; PT-08 Coaching brief.
- AD-13 Five purpose-built agents rather than one mega-agent (alt: single employee agent with many topics). AD-14 Service agent on Partner Gateway runs as dedicated least-privilege agent user, with Apex ownership checks (alt: no agent; static FAQ). AD-15 Actions = Flow first, Apex `@InvocableMethod` for ownership checks / multi-object reads, prompt templates for generation. AD-16 Grounding = record merge fields + Data 360 data graph + knowledge retriever (alt: Apex-assembled context). AD-17 Human-in-the-loop for all outbound communication in phase 1. AD-18 Agent Script for deterministic steps (identity check, handoff) where available (To Be Validated). AD-19 Testing Center batch tests as a release gate (≥ 90% expected-topic/action pass rate, Proposed). AD-20 Flex Credits consumption monitored; action budget per agent (Proposed).
- SEC-11 Agent user least privilege for AG-02. SEC-12 Prompt injection defences: knowledge sources curated; instructions forbid following instructions in user content/documents. SEC-13 Conversation transcripts retention and audit (To Be Validated with Compliance).
- R-13 Agent hallucination on program rules. R-14 External agent data leakage across advisors. R-15 Flex Credit overrun. R-16 SDR-style outreach compliance (CAN-SPAM, advisor firm rules). R-17 Agent metadata/version drift between orgs. R-18 Testing coverage insufficient for non-deterministic answers.
- SCR-A01 RM Home with agent panel; SCR-A02 Advisor record + AG-01; SCR-A03 Partner Gateway with AG-02 chat; SCR-A04 Service Console with escalated AG-02 conversation; SCR-A05 Application ops queue with AG-03; SCR-A06 Slack with AG-01/AG-03; SCR-A07 AG-04 approval queue; SCR-A08 Manager coaching view with AG-05 + Tableau Next; SCR-A09 Agentforce Builder (topics, actions, instructions); SCR-A10 Testing Center results; SCR-A11 Agent analytics / audit (Trust Layer) ; SCR-A12 Data 360 grounding view (data graph, retriever).
- US-A101.. user stories per agent (US-A1nn for AG-01 … US-A5nn for AG-05).
- Build slices: Phase 0 (Data 360 slice 1 done or in flight, Agentforce enablement, Trust Layer, agent users, Testing Center), Slice A1 AG-01, Slice A2 AG-03, Slice A3 AG-02 (external; needs gateway decision AD-04), Slice A4 AG-05, Slice A5 AG-04.

## 4. Demo canon (C builds; others link)
Same cast and records as the Data 360 demo (Maya Brennan / Harborline Wealth Partners / Jordan Ellis RM / Priya Nair manager / APP-1042 Okafor Family Giving Fund stalled 9 days). Add: ops specialist **Sam Ortega** (fictional AEF ops); service specialist **Lena Fischer** (fictional). Banner "Demo · sample data, not AEF's live Salesforce" on every screen. Agent conversations are scripted but must show real platform mechanics: topic selected, action called with inputs/outputs, grounding sources, confirmation step, Trust Layer note, handoff.
Hash routes: `#home`, `#contact-maya-brennan`, `#account-harborline`, `#application-app-1042`, `#gateway` (AG-02 chat as Maya), `#console` (escalation), `#ops` (AG-03 queue), `#slack`, `#approvals` (AG-04), `#coach` (AG-05), `#builder` (Agentforce Builder: agents, topics, actions, instructions), `#testing` (Testing Center), `#analytics` (agent analytics/audit), `#data360` (grounding), `#metadata` (screens → IDs, build types).
