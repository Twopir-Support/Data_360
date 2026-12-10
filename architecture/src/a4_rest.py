# Sections 9-15.

AGENT_INTRO = """<p>[C] One Agentforce employee agent, 'AEF Advisor Assistant', available in the Lightning Experience panel for representatives and managers. It uses topics to group actions, each action enforces the user's access, and responses pass through the Einstein Trust Layer. No advisor-facing or investor-facing agent in this phase (BRD AF-10).</p>"""

TOPICS = [
    ["Advisor insights", "Summaries, interests, engagement, call briefs", "UC-01, UC-03"],
    ["Prioritisation", "Who to contact today, why, NBA explanation", "UC-04"],
    ["Pipeline and applications", "Stalled opportunities, applications needing attention", "UC-05"],
    ["Performance (restricted)", "Advisor and firm performance; requires AEF_View_Performance", "UC-02"],
    ["Communication drafting", "Follow-up email drafts for review; never sent automatically", "UC-01, UC-04"],
]

ACTIONS = [
    ["Summarise Advisor", "Prompt template (record summary or flex) grounded by Apex AEF_AdvisorProfileService DTO", "[CFG] + [DEV]", "Advisor insights", "Give me a complete summary of advisor X"],
    ["Prepare Call Brief", "Prompt template grounded by profile DTO, NBA fields, last activity", "[CFG] + [DEV]", "Advisor insights", "Prepare a call brief for this advisor"],
    ["Get Product Interest", "Invocable Apex → CI-02 for accessible Contact", "[DEV]", "Advisor insights", "What products has this advisor shown interest in?"],
    ["Get Gateway Engagement", "Invocable Apex → AEF Gateway Event via ConnectApi", "[DEV]", "Advisor insights", "Show me this advisor's recent Gateway engagement"],
    ["Get Today's Priorities", "Invocable Apex AEF_PriorityService", "[DEV]", "Prioritisation", "Which advisors should I contact today?"],
    ["Explain Priority", "Prompt template over NBA fields and signals", "[CFG]", "Prioritisation", "Why is this advisor a priority?"],
    ["Record NBA Response", "Autolaunched Flow; requires user confirmation", "[CFG]", "Prioritisation", "Accept this recommendation"],
    ["List Applications Needing Attention", "Flow querying lifecycle objects + AEF_ fields", "[CFG]", "Pipeline and applications", "Which applications need attention?"],
    ["List Stalled Opportunities", "Flow using stage thresholds", "[CFG]", "Pipeline and applications", "Which opportunities are stalled?"],
    ["Summarise Performance", "Invocable Apex AEF_PerformanceService (permission check)", "[DEV]", "Performance (restricted)", "Summarise this advisor's business performance"],
    ["Summarise Firm", "Invocable Apex over CI-05 and league table data", "[DEV]", "Performance (restricted)", "Summarise performance across a financial firm"],
    ["Draft Follow-up Email", "Sales email prompt template; output into email composer for review", "[CFG]", "Communication drafting", "Draft a follow-up email"],
]

AGENT_MM = """flowchart LR
  U["Rep or manager<br/>in Agentforce panel"] --> AG["AEF Advisor Assistant<br/>employee agent"]
  AG --> T1["Topic: Advisor insights"]
  AG --> T2["Topic: Prioritisation"]
  AG --> T3["Topic: Pipeline"]
  AG --> T4["Topic: Performance<br/>restricted"]
  AG --> T5["Topic: Drafting"]
  T1 --> A1["Apex and prompt<br/>template actions"]
  T2 --> A2["Apex, Flow,<br/>prompt template"]
  T3 --> A3["Flows"]
  T4 --> A4["Apex with<br/>permission check"]
  T5 --> A5["Sales email<br/>prompt template"]
  A1 --> SEC["Access check<br/>user mode"]
  A2 --> SEC
  A3 --> SEC
  A4 --> SEC
  SEC --> CRM["CRM records"]
  SEC --> D3["Data 360"]
  AG --- TL["Einstein Trust Layer<br/>masking, audit, zero retention"]"""

SECURITY = [
    ["CRM record access", "Existing sharing model, ownership and territories govern Contacts, Accounts and lifecycle records.", "[OOTB]"],
    ["Field-level security", "AEF_ performance and contribution fields readable only by permitted permission sets.", "[CFG]"],
    ["Data 360 access", "Data 360 permission sets for admins and builders; end users get the minimum permission needed for Apex queries and enrichments [V]. Data space: default (AD-10).", "[CFG]"],
    ["Data 360 vs CRM sharing gap", "Data 360 query results are not filtered by CRM sharing. Pattern: every Apex service first resolves the Contact IDs the user can access with a USER_MODE SOQL query, then queries Data 360 only for those IDs; DTOs are built server-side.", "[DEV]"],
    ["Apex standards", "with sharing; WITH USER_MODE / Security.stripInaccessible; no dynamic SQL from user input (bind and allow-list values in ConnectApi queries).", "[DEV]"],
    ["Custom permissions", "AEF_View_Performance (performance data), AEF_Manage_NBA_Rules (rule metadata), checked in Apex and LWC.", "[CFG]"],
    ["Agentforce", "Agent runs as the signed-in user; actions reuse the same Apex services; Trust Layer masking and audit enabled; record-changing actions need confirmation.", "[CFG]"],
    ["Integration identities", "Dedicated integration user for Ingestion API (JWT connected app, least privilege); Snowflake read-only service user on approved views.", "[CFG]"],
    ["Audit and retention", "Field history on NBA fields; AEF NBA Response log; Data 360 retention per source [V]; agent audit trail.", "[CFG]"],
    ["Separation", "No Data 360 insight is exposed on the Advisor Gateway or any external site.", "[R]"],
]

SECURITY_MM = """sequenceDiagram
  participant L as LWC or Agent action
  participant A as Apex service
  participant S as SOQL USER_MODE
  participant D as Data 360 ConnectApi
  L->>A: Request for Contact IDs
  A->>S: Select Id from Contact where Id in requested
  S-->>A: Only IDs the user can access
  A->>D: Query DMO or CI filtered to accessible IDs
  D-->>A: Rows
  A->>A: Strip fields the user cannot read
  A-->>L: DTO with source and freshness"""

PERMSETS = [
    ["AEF Advisor Intelligence User", "Representatives", "Read AEF_ fields (non-performance), run Apex services, NBA response Flows, Agentforce agent access", "Proposed"],
    ["AEF Performance Viewer", "Managers and permitted roles", "Adds AEF_View_Performance and performance field access", "Proposed"],
    ["AEF Advisor Intelligence Admin", "Salesforce admins", "Manage NBA rule metadata, stage thresholds, page assignment", "Proposed"],
    ["Data 360 standard permission sets", "Data 360 admins, architects, data stewards", "Configure streams, mappings, identity resolution, insights, segments; names per current Salesforce release [V]", "Standard"],
    ["Agentforce / generative AI permission set licences", "All agent users", "Access to the agent and prompt templates; exact licence names per AEF contract [V]", "Standard"],
    ["Integration user permission set", "Gateway integration user", "Ingestion API access only", "Proposed"],
]

LICENCES = [
    ["Sales Cloud user licences", "All users", "[K] Existing", "Required"],
    ["Data 360 (Data Cloud) entitlement and consumption credits", "Org", "Ingestion, unification, insights, federation queries and enrichments consume credits; size from volumes [V]", "Required"],
    ["Data 360 user access for CRM users", "Representatives, managers", "Needed to view Data 360 data in CRM through Apex or enrichments; confirm whether a permission set licence is required [V]", "Required [V]"],
    ["Agentforce entitlement and credits / generative AI user licences", "Org and agent users", "Agent, prompt templates and Prompt Builder; per-action consumption [V]", "Required for UC-01 brief, UC-04 text, all agent features"],
    ["Marketing Cloud Engagement and/or Account Engagement", "Marketing", "[V] Which is active; connector included with product [V]", "Required for marketing signals"],
    ["CRM Analytics or Tableau Next", "Managers", "Optional (AD-09)", "Optional"],
    ["Snowflake", "AEF", "AEF-owned; federation queries use AEF Snowflake compute", "Required for UC-02"],
    ["MuleSoft or other middleware", "—", "Only if AEF already uses it for Gateway integration", "Optional"],
]

LIMITS = [
    ["Data 360 data does not follow CRM sharing", "Leak through custom UI or agent", "Access-check pattern (Section 10); copy headline values to CRM fields"],
    ["Calculated insights run on schedules, not instantly", "Signals hours old", "Streaming insight and triggered Flow for urgent abandonment; show refresh time"],
    ["Identity resolution runs as a batch job", "New advisors match after next run", "Use Contact ID rule so most data joins deterministically; show 'not yet linked' state"],
    ["Data 360 query latency from Apex (seconds) and Apex limits", "Slow tabs", "Lazy-load tabs, cacheable Apex, pagination, copy headline values"],
    ["Copy Field Enrichment field count and refresh cadence [V]", "Not all values can be copied", "Copy only headline fields; rest on demand"],
    ["Related List Enrichment has standard look", "Does not match reference", "Use as fallback only"],
    ["Lightning Web Security blocks external scripts", "Chart libraries", "SVG in templates or static resources"],
    ["Zero Copy performance and cost depend on Snowflake", "Slow insights, unexpected cost", "Pre-aggregated Snowflake views; schedule after warehouse refresh; monitor"],
    ["Agentforce per-action consumption and response time", "Cost, wait", "Limit agent to listed actions; precomputed DTOs"],
    ["Data 360 metadata deployment between orgs uses data kits / packaging [V]", "Manual rework across sandboxes", "Plan deployment with data kits; document manual steps"],
]

RISKS = [
    ["R-01", "Gateway cannot provide advisor identifier or events", "High", "UC-01, UC-03, UC-04 lose key signals", "Alternative: ingest Gateway data already synced to Salesforce; add Contact ID to Gateway login"],
    ["R-02", "Snowflake not available or not advisor-level", "High", "UC-02 blocked", "Alternative: batch extract to Ingestion API; firm-level only"],
    ["R-03", "Wrong identity merges", "High", "Wrong data on wrong advisor", "Deterministic rules first; steward review; no email-only matching"],
    ["R-04", "Existing NBA logic conflicts", "Medium", "Duplicate recommendations", "Review first; reuse fields; single engine"],
    ["R-05", "Custom UI effort and maintenance", "Medium", "Cost and release risk", "Shared component library; SLDS; standard fallbacks"],
    ["R-06", "Licence or credit costs exceed budget", "Medium", "Scope cut", "Size from volumes; phase rollout; monitor consumption"],
    ["R-07", "Security gap through Data 360 queries", "High", "Data exposure", "Mandatory access-check pattern, code review, security tests"],
    ["R-08", "Marketing platform uncertainty", "Medium", "Weaker engagement signals", "Start with Gateway; add marketing when confirmed"],
]

PHASES = [
    ["Phase 0 – Foundation", "Data 360 provisioning, data space, permission sets; CRM streams; DMO mappings; identity resolution MR-1; synthetic data load", "All"],
    ["Phase 1 – Demo 1: stalled application", "Gateway Ingestion API (synthetic), CI-01, CI-03, SI-01, copy fields, SCR-01 banner/band/tiles/engagement tab, NBA urgent path, Agentforce call brief", "UC-01, UC-03, UC-04"],
    ["Phase 2 – NBA and Today", "NBA engine, rule metadata, response capture, SCR-02, Agentforce prioritisation topic", "UC-04"],
    ["Phase 3 – Pipeline", "CI-06, lifecycle tab, firm funnel, dashboard funnel, pipeline agent actions", "UC-05"],
    ["Phase 4 – Performance (Demo 2)", "Snowflake Zero Copy, CI-04, CI-05, performance tab, Firm 360, dashboard cards, segments", "UC-02"],
    ["Phase 5 – Hardening", "Security review, performance testing, accessibility, mobile, admin guide, deployment to production", "All"],
]

ENVIRONMENTS = [
    "Demo: a Salesforce org with Data 360 and Agentforce enabled, synthetic data only (no AEF production data).",
    "Build: AEF sandbox with Data 360 enabled [V]; source-controlled metadata (SFDX project) for Apex, LWC, Flows, custom metadata, pages.",
    "Data 360 configuration promoted with data kits where supported; remaining steps scripted in a deployment runbook [V].",
    "Testing approach (to be executed later): Apex unit tests with mocked ConnectApi responses, Jest tests for LWCs, identity-resolution match review, security tests per role, UAT with representatives.",
]

TRACE = [
    ["UC1-BR-01 anchor on Contact ID", "AD-02, MR-1, Party Identification"],
    ["UC1-BR-02 no weak matching", "IDR rules MR-1 to MR-3"],
    ["UC1-BR-03 source and refresh shown", "c-source-badge, AEF_Profile_Refreshed_At__c"],
    ["UC1-BR-06 / SEC-03 / SEC-04 access", "Access-check pattern, permission sets, Agent actions"],
    ["UC2-BR-05 sensitive measures", "AEF_View_Performance, FLS on performance fields"],
    ["UC3-BR-02 incomplete application", "CI-03, SI-01, triggered Flow"],
    ["UC3-BR-03 opens weak signal", "CI-01 weighting"],
    ["UC4-BR-01 explainable", "Why Now Summary stores signals; c-why-now-band"],
    ["UC4-BR-02 one per day", "AEF_NBAEngine rule"],
    ["UC4-BR-03 suppression", "AEF NBA Response, rule metadata"],
    ["UC5-BR-01 stage age", "History tracking, CI-06"],
    ["AF-01 to AF-10 agent guardrails", "Section 9 actions, Trust Layer, confirmation"],
    ["UI-01 to UI-20 (BRD 7A)", "Section 8 component library"],
]

QUESTIONS = [
    "Is Data 360 provisioned (or to be provisioned) in AEF's Sales Cloud org, and in which sandboxes?",
    "API names, relationships, status values and history tracking for Donor Application Fund, Donor Fund and Investment Account.",
    "Where do the existing NBA fields live, how are they populated, and which component shows them?",
    "Can the Gateway send events with the Salesforce Contact ID, and what technology does it run on?",
    "Which marketing platform(s) are active and what is the subscriber key?",
    "Snowflake account, approved views, grain, refresh time and network policy.",
    "Licences: Data 360 credits, Agentforce, analytics, and the permission set licences assigned to users.",
    "Expected data volumes: advisors, events per month, history depth.",
    "Agentforce launch-with-prompt from a custom component: supported in AEF's release? [V]",
    "Any AEF standards for Apex, LWC, naming and deployment.",
]

READY = [
    ("Use cases and requirements taken from BRD v0.2", "Done"),
    ("Target architecture and key decisions drafted", "Done"),
    ("CRM lifecycle data model confirmed", "Open"),
    ("Source systems, identifiers and volumes confirmed", "Open"),
    ("Licences and permission set licences confirmed", "Open"),
    ("Existing NBA implementation reviewed", "Open"),
    ("UI direction approved by Gopal", "Proposed"),
    ("Security pattern reviewed by Ganesh", "Open"),
]
