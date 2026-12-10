# Solution Architecture – core sections. Tokens: [K] [A] [R] [V] [C] evidence; [OOTB] [CFG] [DEV] build type.

DOC_INFO = [
    ("Document title", "AEF – Unified Financial Advisor Intelligence: Solution Architecture (Salesforce Data 360, Agentforce and Lightning UI)"),
    ("Version", "0.1 (first draft)"),
    ("Date", "10 December 2026"),
    ("Prepared by", "Twopir Consulting"),
    ("Status", "Draft for technical review by Ganesh. Not approved for build. Nothing described here has been built or tested."),
    ("Primary input", "AEF BRD version 0.2 (five use cases UC-01 to UC-05, data requirements, Section 7A UI requirements, security requirements). This document does not change the use cases."),
    ("UI reference", "Salesforce Data 360 demonstration screenshots supplied by the Twopir team and the Salesforce Data 360 marketing page (salesforce.com/in/marketing/data). The demo video itself was not reviewed frame by frame."),
    ("Audience", "Ganesh (technical review), Twopir Salesforce developers and Data 360 consultants, AEF Salesforce administration and IT."),
    ("Naming convention", "Existing AEF objects and fields are referred to by business name with 'API name TBC'. Names prefixed AEF_ or c- are proposed new components and are subject to review."),
]

BUILD_LABELS = [
    ("OOTB", "Out of the box", "Standard Salesforce functionality used as delivered."),
    ("CFG", "Configuration", "Set up through Setup, Data 360 or App Builder without code."),
    ("DEV", "Custom development", "Apex, Lightning Web Components, SQL insights or integration code."),
]

STATEMENT = """<p class="lede">AEF's advisor data from Salesforce, the Advisor Gateway, the marketing platform and Snowflake is brought into Salesforce Data 360 in the same org, matched to one profile per advisor anchored on the Salesforce Contact, and turned into calculated insights. Headline insights are copied onto the Contact for speed and security. Custom Lightning Web Components then present them in a Data 360 demo-style interface, existing Flows keep Next Best Action current, and an Agentforce employee agent answers questions with only the data each user may see.</p>"""

DECISIONS = [
    ["AD-01", "Provision Data 360 in AEF's existing Sales Cloud org (same-org model)", "Native CRM connector, enrichments, Data 360-triggered Flows and Agentforce grounding all work in the home org; fewer moving parts.", "Separate Data 360 org connected to CRM", "[V] Confirm AEF's org strategy and Data 360 provisioning"],
    ["AD-02", "Anchor identity on the Salesforce Contact ID; map external IDs to Party Identification", "Deterministic, auditable matching; avoids weak name-only merges (BRD UC1-BR-02).", "Email-based matching as primary key", "[V] Gateway and marketing must carry the Contact ID or a mappable advisor ID"],
    ["AD-03", "Access Snowflake performance data with Data 360 Zero Copy data federation", "No duplicate copy; data stays governed in Snowflake.", "Batch ingestion of Snowflake extracts into Data 360", "[V] Snowflake account, network and cost model"],
    ["AD-04", "Send Gateway events to Data 360 through the Ingestion API (streaming for events, bulk for history)", "Near real-time engagement and abandonment signals; standard, secured API.", "Reuse any existing Gateway-to-Salesforce sync and ingest via the CRM connector", "[V] Gateway technology, event catalogue and identifiers"],
    ["AD-05", "Show headline values from fields copied onto the Contact (Copy Field Enrichment); load detail on demand from Data 360 through Apex", "Fast page load; CRM sharing and field-level security apply to headline values automatically.", "Query Data 360 live for every value", "[V] Copy Field Enrichment support for the chosen insight fields"],
    ["AD-06", "Build the demo-style UI as custom Lightning Web Components on standard Lightning record, home and app pages", "Standard components cannot reproduce the banner, Why Now band, tiles or unified timeline.", "Standard pages with related list enrichments only (plain look)", "[C] Standard components remain as fallback"],
    ["AD-07", "Keep AEF's existing Next Best Action fields and actions; compute them with a CRM-side rules engine (scheduled Flow or Apex) fed by Data 360 insights, with an urgent path from Data 360-triggered Flows", "Reuses what exists (BRD Section 12); rules stay visible and tunable by admins.", "Move NBA logic into Data 360 or a new product", "[V] Review the current NBA build first"],
    ["AD-08", "One Agentforce employee agent with five topics and actions built from Flows, invocable Apex and prompt templates", "Reuses existing prompt templates; every data action enforces user access.", "Several separate agents", "[V] Agentforce licensing and existing templates"],
    ["AD-09", "Manager dashboard: start with custom LWC cards on a Lightning app page; decide CRM Analytics or Tableau Next after licensing review", "Delivers the reference look without a licence dependency for the demo.", "CRM Analytics or Tableau Next from day one", "[V] Analytics licences"],
    ["AD-10", "Use the default Data 360 data space initially", "Single business unit and audience; simpler permissions.", "Separate data spaces per region or brand", "[V] Any need to separate data by business unit"],
]

LAYERS = [
    ["Sources", "Salesforce CRM, Advisor Gateway, marketing platform (Marketing Cloud Engagement and/or Account Engagement), Snowflake, other systems if confirmed", "[K] Salesforce; [V] others"],
    ["Connect and ingest (Data 360)", "Data streams through the Salesforce CRM connector, marketing connectors and the Ingestion API; Zero Copy federation for Snowflake; raw data lands in data lake objects (DLOs)", "[OOTB] connectors, [CFG] streams, [DEV] Gateway client"],
    ["Harmonise and unify (Data 360)", "DLOs mapped to standard and custom data model objects (DMOs); identity resolution produces one unified advisor profile", "[CFG]"],
    ["Analyse (Data 360)", "Calculated insights (scheduled SQL), a streaming insight for abandoned applications, segments, a data graph for the advisor profile", "[DEV] insight SQL, [CFG] graph and segments"],
    ["Act (Data 360 to CRM)", "Copy Field and Related List Enrichments on Contact and Account; Data 360-triggered Flows; data actions", "[CFG]"],
    ["CRM platform", "Account, Contact, Opportunity, lifecycle custom objects, existing NBA fields, Flows, Apex services, permission sets", "[K] objects, [CFG] Flows, [DEV] Apex"],
    ["Experience", "Lightning record pages (Contact, Account), Home page, Dashboard app page with custom LWCs; Agentforce panel", "[CFG] pages, [DEV] LWCs"],
    ["Intelligence", "Agentforce employee agent: topics, actions, prompt templates, Einstein Trust Layer", "[CFG] agent, [DEV] Apex actions"],
]

OVERALL_MM = """flowchart TB
  subgraph EXT["External and source systems"]
    GW["Advisor Gateway"]
    MKT["Marketing platform<br/>MC Engagement / Account Engagement"]
    SNW["Snowflake<br/>performance data"]
  end
  subgraph ORG["AEF Salesforce org"]
    subgraph CRM["Sales Cloud"]
      OBJ["Account, Contact, Opportunity<br/>lifecycle custom objects"]
      NBA["Existing NBA fields<br/>and actions"]
      FLW["Flows and Apex services"]
    end
    subgraph D360["Data 360"]
      DS["Data streams and DLOs"] --> DMO["Data model objects"] --> IR["Identity resolution<br/>Unified advisor"] --> CI["Calculated and<br/>streaming insights"]
      CI --> ENR["Enrichments and<br/>triggered Flows"]
      IR --> DG["Data graph"]
    end
    subgraph UX["Experience"]
      PG["Lightning pages<br/>custom LWCs"]
      AF["Agentforce<br/>employee agent"]
    end
  end
  OBJ -- "CRM connector" --> DS
  GW -- "Ingestion API" --> DS
  MKT -- "marketing connector" --> DS
  SNW -. "Zero Copy federation" .-> DS
  ENR -- "copy fields, related lists" --> OBJ
  ENR -- "triggers" --> FLW
  FLW -- "writes" --> NBA
  PG -- "LDS and Apex" --> OBJ
  PG -- "Apex ConnectApi query" --> CI
  AF -- "actions" --> FLW
  AF -- "grounding" --> DG
  REP["AEF sales rep<br/>and manager"] --> PG
  REP --> AF"""

DATA360_MM = """flowchart LR
  subgraph S["Data streams"]
    S1["CRM: Account, Contact,<br/>Opportunity, lifecycle objects, Task"]
    S2["Ingestion API: Gateway events<br/>streaming and bulk"]
    S3["Marketing: email sends,<br/>opens, clicks, subscribers"]
    S4["Snowflake: performance<br/>federated view"]
  end
  S1 --> L1["DLOs"]
  S2 --> L1
  S3 --> L1
  S4 --> L2["External DLO"]
  L1 --> M["DMOs<br/>Individual, Party Identification,<br/>Contact Point Email, Account,<br/>Email Engagement, custom DMOs"]
  L2 --> M
  M --> R["Identity resolution ruleset<br/>match on Contact ID, then email"]
  R --> U["Unified Individual<br/>= unified advisor"]
  U --> C["Calculated insights<br/>CI-01 to CI-06"]
  M --> SI["Streaming insight<br/>SI-01 abandoned application"]
  U --> G["Data graph<br/>advisor profile"]
  C --> E1["Copy Field Enrichment<br/>to Contact and Account"]
  M --> E2["Related List Enrichment<br/>on Contact"]
  SI --> T["Data 360-triggered Flow<br/>urgent NBA"]
  C --> SEG["Segments<br/>focus lists, later activation"]"""

DMOS = [
    ["Individual", "Standard", "Profile", "CRM Contact; Gateway user; marketing subscriber", "One row per source person record; key = source record ID", "UC-01 to UC-05"],
    ["Party Identification", "Standard", "Profile", "CRM Contact ID; Gateway user ID; marketing subscriber key; regulatory ID if available [V]", "Carries external identifiers used by match rules", "UC-01"],
    ["Contact Point Email / Phone", "Standard", "Profile", "CRM; Gateway; marketing", "Normalised email and phone for secondary matching and conflict display", "UC-01"],
    ["Account (and Account Contact)", "Standard", "Profile", "CRM Account; advisor-to-firm link", "Firm and affiliation", "UC-01, UC-02, UC-05"],
    ["Opportunity", "Standard", "Other", "CRM Opportunity", "Pipeline for lifecycle insights", "UC-05"],
    ["AEF Donor Application", "Custom (proposed)", "Other", "CRM Donor Application Fund object (API name TBC)", "Application status, dates, channel", "UC-03, UC-05"],
    ["AEF Donor Fund", "Custom (proposed)", "Other", "CRM Donor Fund object (API name TBC)", "Fund status and link to application", "UC-05"],
    ["AEF Investment Account", "Custom (proposed)", "Other", "CRM Investment Account object (API name TBC)", "Outcome records", "UC-02, UC-05"],
    ["AEF Gateway Event", "Custom (proposed)", "Engagement", "Ingestion API", "Event ID, advisor ID, event type (login, product view, application start / step / submit), product code, timestamp", "UC-01, UC-03, UC-04, UC-05"],
    ["Email Engagement (and related standard engagement DMOs)", "Standard", "Engagement", "Marketing connector", "Sends, opens, clicks per subscriber and campaign", "UC-03"],
    ["AEF Advisor Performance", "Custom (proposed)", "Other", "Snowflake federated view", "Advisor ID, firm ID, product code, period, contribution measure (definition TBC)", "UC-02, UC-04"],
    ["AEF Product", "Custom (proposed)", "Other", "Product master or Snowflake [V]", "Product code, name, asset class", "UC-01, UC-02, UC-03"],
    ["Sales activity (Task / Event)", "Standard or custom DMO [V]", "Engagement", "CRM Task and Event", "Representative calls and meetings for recency", "UC-01, UC-04"],
]

IDR_RULES = [
    ["MR-1", "Exact", "Party Identification: Salesforce Contact ID", "Gateway and marketing records that carry the Contact ID join the CRM Contact directly", "[C] Primary rule; requires source systems to store the Contact ID [V]"],
    ["MR-2", "Exact", "Party Identification: Gateway advisor ID mapped in CRM", "If CRM stores the Gateway user ID on the Contact (field TBC), Gateway records join through it", "[V] Field exists or is added"],
    ["MR-3", "Exact normalised", "Contact Point Email + last name", "Fallback for marketing records without IDs", "[C] Enable only after data quality review; never email alone"],
    ["—", "Not used", "Fuzzy name only, phone only", "Too weak for financial advisor identity", "[R] BRD UC1-BR-02"],
]
RECON = [
    ["Name, title", "Source priority: Salesforce first"],
    ["Email, phone", "Source priority: Salesforce, then Gateway; conflicts flagged in UI (UI-04)"],
    ["Firm affiliation", "Salesforce only (Account Contact)"],
    ["Consent", "Most recent from marketing platform [V] source of truth"],
]

CIS = [
    ["CI-01", "Advisor Engagement Summary", "Unified Individual", "Gateway logins 7/30/90 days; product views 30 days; emails opened and clicked 30 days; last engagement date; engagement tier (High, Medium, Low, Dormant by agreed thresholds)", "AEF Gateway Event, Email Engagement", "Scheduled, daily minimum; more often if needed [V]", "UC-01, UC-03, UC-04"],
    ["CI-02", "Advisor Product Interest", "Unified Individual × product", "Views and clicks per product in 30 days; last interaction date; rank → top product", "AEF Gateway Event, Email Engagement, AEF Product", "Daily", "UC-01, UC-03"],
    ["CI-03", "Application Status", "Unified Individual", "Applications started and not submitted after N days [V]; oldest open application age; submitted not progressed", "AEF Gateway Event, AEF Donor Application", "Several times a day [V]", "UC-03, UC-04, UC-05"],
    ["CI-04", "Advisor Performance Trend", "Unified Individual", "Contribution current quarter, prior quarter, same quarter last year; growth %; consecutive-decline count; rank within firm", "AEF Advisor Performance (federated)", "Daily or after warehouse refresh", "UC-02, UC-04"],
    ["CI-05", "Firm Performance", "Account", "Firm contribution and trend; advisors; active advisors; opportunity-to-account conversion", "AEF Advisor Performance, Opportunity, AEF Investment Account", "Daily", "UC-02, UC-05"],
    ["CI-06", "Lifecycle Stage Metrics", "Unified Individual and Account", "Open items per stage; median days in stage; stalled counts by agreed thresholds; stage-to-stage conversion", "Opportunity, AEF Donor Application, AEF Donor Fund, AEF Investment Account", "Daily", "UC-05"],
    ["SI-01", "Application Abandonment (streaming)", "Unified Individual", "Application start events with no submit in the streaming window; triggers urgent path", "AEF Gateway Event (streaming)", "Near real-time window [V]", "UC-03, UC-04"],
]

ENRICH = [
    ["AEF_Engagement_Tier__c", "Contact", "CI-01", "Banner chip, tile, NBA rules"],
    ["AEF_Last_Gateway_Activity__c", "Contact", "CI-01", "Tile, NBA rules, Today list"],
    ["AEF_Gateway_Logins_30d__c", "Contact", "CI-01", "Tile, stat strip"],
    ["AEF_Top_Product_Interest__c", "Contact", "CI-02", "Banner chip, NBA talk track"],
    ["AEF_Open_Abandoned_Applications__c", "Contact", "CI-03", "Banner flag, Why Now, Today list"],
    ["AEF_Contribution_Growth_QoQ__c", "Contact", "CI-04", "Tile (permission-gated)"],
    ["AEF_Consecutive_Declines__c", "Contact", "CI-04", "NBA rules, dashboard"],
    ["AEF_Rank_In_Firm__c", "Contact", "CI-04", "Performance tab"],
    ["AEF_Firm_Contribution_Trend__c", "Account", "CI-05", "Firm banner, firm card"],
    ["AEF_Firm_Conversion_Rate__c", "Account", "CI-05", "Firm tiles, dashboard"],
    ["AEF_Stalled_Items__c", "Contact and Account", "CI-06", "Tiles, Today list, funnel"],
    ["AEF_Profile_Refreshed_At__c", "Contact", "CI-01 run time", "Source and freshness badge"],
]

INTEGRATIONS = [
    ["INT-01", "Salesforce CRM → Data 360", "Salesforce CRM connector (Sales Cloud data streams)", "[OOTB] connector, [CFG] streams for custom objects", "Incremental refresh on platform schedule", "Internal, no credentials", "Data 360 Admin"],
    ["INT-02", "Advisor Gateway → Data 360", "Ingestion API connector: streaming for live events, bulk CSV jobs for history", "[CFG] connector and schema, [DEV] Gateway-side client", "Streaming (minutes); bulk one-off and catch-up", "OAuth 2.0 connected app (JWT bearer) with the Data 360 ingestion scope; dedicated integration user", "Gateway team and Twopir"],
    ["INT-03", "Marketing platform → Data 360", "Marketing Cloud Engagement connector and/or Account Engagement connector [V]", "[OOTB] connector, [CFG] bundles and mapping", "Platform schedule", "Connector authorisation by marketing admin", "Marketing operations"],
    ["INT-04", "Snowflake → Data 360", "Zero Copy data federation to approved Snowflake views", "[CFG] connection and external DLOs; Snowflake-side views", "Queried in place; insight schedule drives reads", "Snowflake service user with read access to approved views only; key-pair or OAuth per current connector options [V]; network policy", "AEF data engineering"],
    ["INT-05", "Data 360 → CRM", "Copy Field Enrichment, Related List Enrichment, Data 360-triggered Flows", "[CFG]", "After each insight run; triggered Flows on change", "Internal", "Twopir"],
    ["INT-06", "Data 360 → marketing (later)", "Segment activation to Marketing Cloud", "[CFG]", "Later phase (Marketing Cloud Next)", "—", "Out of scope now"],
]

INTEGRATION_MM = """flowchart LR
  GW["Advisor Gateway<br/>event emitter"] -- "HTTPS POST JSON<br/>streaming" --> IA["Ingestion API<br/>connector"]
  GW -- "CSV bulk job<br/>history" --> IA
  IA --> D["Data 360"]
  MKT["MC Engagement /<br/>Account Engagement"] -- "standard connector" --> D
  SNW["Snowflake<br/>approved views"] -. "Zero Copy<br/>federated query" .- D
  CRM["Sales Cloud objects"] -- "CRM connector" --> D
  D -- "Copy Field and<br/>Related List Enrichment" --> CRM
  D -- "Data 360-triggered Flow" --> CRM
  D -. "later: segment activation" .-> MKT"""

GATEWAY_EVENT = """{
  "event_id": "uuid",                 // unique, for de-duplication
  "event_type": "application_started", // login | product_view | application_started | application_step | application_submitted
  "event_ts": "2026-12-07T15:42:10Z",  // UTC
  "advisor_ref": "Salesforce Contact ID or Gateway advisor ID",
  "gateway_user_id": "gateway user key",
  "product_code": "product code from product master",
  "application_ref": "Gateway application ID, when relevant",
  "step": 2,
  "session_id": "for bot and duplicate filtering"
}"""

CRM_MODEL = [
    ["Account", "Financial firm", "Standard", "[K] Exists", "Add AEF_ firm insight fields (copy targets)"],
    ["Contact", "Financial advisor", "Standard", "[K] Exists", "Add AEF_ insight fields; optional Gateway advisor ID field [V]"],
    ["Opportunity", "Distribution opportunity", "Standard", "[K] Exists; links to Contact and/or Account [V]", "Stage history tracking enabled [V]"],
    ["Donor Application Fund", "Application", "Custom, API name TBC", "[K] Exists", "Status and date history needed for stage age [V]"],
    ["Donor Fund", "Fund", "Custom, API name TBC", "[K] Exists", "Link to application [V]"],
    ["Investment Account", "Outcome", "Custom, API name TBC", "[K] Exists", "Link to fund [V]"],
    ["Task / Event", "Representative activity", "Standard", "[K] Exists", "Used for last-contact and NBA suppression"],
    ["Existing NBA fields (Why Now Headline, Why Now Summary, Urgency Label, Recommended Action, Call Objective, Email Subject, Talk Track Line 1)", "Next Best Action", "Custom fields, object and API names TBC", "[K] Discussed; build status [V]", "Reused as the NBA output"],
    ["AEF NBA Response (proposed)", "Accept / Reject / Snooze log", "Custom object, proposed – only if no equivalent exists", "[V]", "Fields: Contact, recommendation key, response, reason, snooze-until, responded by, timestamp"],
]

CRM_MM = """flowchart LR
  ACC["Account<br/>financial firm"] -->|"1 to many"| CON["Contact<br/>advisor"]
  CON -->|"1 to many"| OPP["Opportunity"]
  OPP -->|"won, rule TBC"| DAF["Donor Application Fund<br/>API name TBC"]
  DAF --> DF["Donor Fund<br/>API name TBC"]
  DF --> IA["Investment Account<br/>API name TBC"]
  CON --> NBA["NBA fields<br/>existing, location TBC"]
  CON --> RESP["AEF NBA Response<br/>proposed"]
  CON --> ACT["Task / Event"]"""
