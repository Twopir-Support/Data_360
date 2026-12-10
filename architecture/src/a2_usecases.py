# Technical architecture per use case.

UC_FIELDS = [("func", "Business objective and functionality"), ("products", "Salesforce products and capabilities"),
             ("data", "Data sources, objects and data model"), ("transform", "Ingestion, transformation, mapping and processing"),
             ("integration", "Data flows and integration requirements"), ("ui", "User interface (see Section 8)"),
             ("deps", "Dependencies, permissions and prerequisites")]

UCS = [
{
"id": "UC-01", "name": "Unified Financial Advisor 360",
"func": "Give representatives one sourced view of each advisor on the Contact record: banner, metric tiles, unified details with source and conflict markers, lifecycle, engagement and context cards, with Agentforce summaries. BRD rules UC1-BR-01 to UC1-BR-06 apply.",
"products": ["Sales Cloud [OOTB]", "Data 360: connectors, DMOs, identity resolution, CI-01 and CI-02, Copy Field and Related List Enrichment, data graph [CFG]", "Lightning App Builder record page [CFG]", "Custom LWCs [DEV]", "Agentforce (UC-01 actions) [CFG] [DEV]"],
"components": [["CRM connector data streams for Account, Contact, Opportunity, lifecycle objects, Task", "Data 360", "CFG"], ["Ingestion API connector and Gateway schema", "Data 360", "CFG"], ["Gateway event client", "Gateway", "DEV"], ["Marketing connector streams", "Data 360", "CFG"], ["DMO mappings incl. Party Identification", "Data 360", "CFG"], ["Identity resolution ruleset MR-1 to MR-3", "Data 360", "CFG"], ["CI-01, CI-02 SQL", "Data 360", "DEV"], ["Copy Field Enrichment to AEF_ Contact fields", "Data 360", "CFG"], ["Data graph 'AEF Advisor Profile'", "Data 360", "CFG"], ["AEF_AdvisorProfileService Apex (user-mode access check + ConnectApi query)", "CRM", "DEV"], ["LWCs c-advisor-banner, c-metric-tiles, c-unified-details, c-source-badge, c-last-interaction, c-firm-context-card, c-advisor-workspace", "CRM", "DEV"], ["Contact Lightning record page and assignment", "CRM", "CFG"], ["Agent actions Summarise Advisor, Prepare Call Brief", "Agentforce", "CFG + DEV"]],
"steps": ["Confirm Data 360 provisioning, data space and permission sets (Section 11).", "Create CRM connector data streams for Account, Contact, Opportunity, Task and the three lifecycle objects; map to DMOs (Section 4.2).", "Define the Gateway Ingestion API schema (Section 5.2), create the connector and the AEF Gateway Event stream; load history by bulk job.", "Connect the marketing platform and select the engagement bundles [V].", "Map identifiers to Party Identification; configure identity resolution with MR-1 first, run, and review match statistics before adding MR-2 or MR-3.", "Write CI-01 and CI-02; validate results against synthetic data.", "Create AEF_ fields on Contact; configure Copy Field Enrichment; configure Related List Enrichment for Gateway events as fallback.", "Build the data graph for the advisor profile (used by Agentforce grounding and detail tabs).", "Build Apex service and LWCs; assemble the Contact record page; assign by app and profile.", "Configure Agentforce actions for summary and call brief (Section 9)."],
"data": ["CRM: Account, Contact, Opportunity, Donor Application Fund, Donor Fund, Investment Account, Task, Event", "DMOs: Individual, Party Identification, Contact Point Email/Phone, Account, Opportunity, AEF Donor Application, AEF Donor Fund, AEF Investment Account, AEF Gateway Event, Email Engagement", "Unified Individual (identity resolution output)", "CI-01, CI-02"],
"transform": ["Gateway events land in a DLO; formula fields normalise event_type values and convert timestamps to UTC.", "Email and phone normalised (lower-case, trimmed) before mapping to Contact Point DMOs.", "Each source maps its own record ID to Individual and its foreign identifiers to Party Identification (type = Salesforce Contact ID, Gateway User ID, Subscriber Key).", "Duplicates removed by event_id at the DLO (primary key)."],
"integration": ["INT-01, INT-02, INT-03 (Section 5).", "Unmatched Gateway or marketing records stay un-unified and are not shown; a weekly data-steward report lists them."],
"ui": "SCR-01 Advisor 360: banner (UI-01), tiles (UI-03), Overview tab (UI-04), last interaction (UI-10), firm context (UI-11), Agentforce prompts (UI-12).",
"deps": ["Contact ID or mappable advisor ID present in Gateway and marketing data [V]", "Duplicate Contact clean-up plan", "Users: Sales Cloud licence; Data 360 user permission to view Data 360 data through Apex and enrichments [V]; permission set 'AEF Advisor Intelligence User' (proposed)"],
"seq": """sequenceDiagram
  participant Rep as Sales rep
  participant Page as Contact page LWCs
  participant LDS as Lightning Data Service
  participant Apx as AEF_AdvisorProfileService
  participant D3 as Data 360
  Rep->>Page: Open advisor record
  Page->>LDS: getRecord Contact incl. AEF_ insight fields
  LDS-->>Page: Values filtered by sharing and FLS
  Page-->>Rep: Banner, tiles, source badges
  Rep->>Page: Open Overview tab
  Page->>Apx: getUnifiedDetails(contactId)
  Apx->>Apx: Check access in user mode
  Apx->>D3: ConnectApi query by Contact ID
  D3-->>Apx: Unified attributes and sources
  Apx-->>Page: DTO with source and freshness
  Page-->>Rep: Unified details, conflict markers""",
},
{
"id": "UC-02", "name": "Advisor Business Performance Intelligence",
"func": "Show advisor and firm contribution, trends, rank and conversion from Snowflake data joined to unified advisors; flag declining and high-potential advisors; manager dashboard and Agentforce performance answers. Visible only to permitted roles (UC2-BR-05).",
"products": ["Data 360 Zero Copy data federation (Snowflake) [CFG]", "CI-04, CI-05 [DEV]", "Copy Field Enrichment [CFG]", "Custom LWCs; optional CRM Analytics or Tableau Next [DEV] / [V]", "Custom permission AEF_View_Performance [CFG]", "Agentforce performance actions [DEV]"],
"components": [["Snowflake views exposing approved performance data", "Snowflake", "DEV (AEF data team)"], ["Zero Copy connection and external DLOs", "Data 360", "CFG"], ["AEF Advisor Performance and AEF Product DMOs", "Data 360", "CFG"], ["CI-04, CI-05 SQL", "Data 360", "DEV"], ["Copy fields to Contact and Account", "Data 360", "CFG"], ["AEF_PerformanceService Apex (permission check, ConnectApi query)", "CRM", "DEV"], ["LWCs c-performance-panel, c-firm-league-table, c-metric-spark-card, c-segment-bars", "CRM", "DEV"], ["Firm 360 page (Account) and Dashboard app page", "CRM", "CFG"], ["Segments: High potential, Growing, Declining, Dormant", "Data 360", "CFG"], ["Agent actions Summarise Performance, Firm Summary", "Agentforce", "DEV"]],
"steps": ["Agree contribution definition and grain with AEF (BRD UC2-BR-01) [V].", "AEF data team publishes Snowflake views keyed by advisor identifier, firm identifier, product and period.", "Configure Zero Copy connection; create external DLOs; map to AEF Advisor Performance and AEF Product DMOs; relate to Individual via the advisor identifier.", "Write CI-04 and CI-05; schedule after the warehouse refresh.", "Create performance fields (FLS limited to permitted profiles) and copy field mappings.", "Create custom permission AEF_View_Performance and assign through permission set.", "Build performance LWCs, Firm 360 page and dashboard page.", "Define segments; configure Agentforce performance actions with permission checks."],
"data": ["Snowflake: performance by advisor, firm, product, period (datasets TBC)", "DMOs: AEF Advisor Performance, AEF Product, Account, Opportunity, AEF Investment Account", "CI-04, CI-05; segments"],
"transform": ["Advisor identifier in Snowflake mapped to Party Identification so performance joins the unified advisor.", "Periods normalised to calendar quarter in the Snowflake view [V].", "Growth % and decline flags computed in CI SQL; ranks with window functions where supported, otherwise in Apex [V]."],
"integration": ["INT-04 (Section 5). Query cost and latency sit on the Snowflake warehouse; insight schedule controls how often it is read."],
"ui": "SCR-01 Performance tab (UI-06) and tile (UI-03); SCR-03 Firm 360 (UI-15, UI-16); SCR-04 dashboard (UI-17, UI-18).",
"deps": ["Snowflake confirmed as warehouse; advisor-level grain; identifier present [V]", "Data owner approval to use performance data in Salesforce [V]", "Snowflake service account and network policy", "Analytics licence decision for dashboards (AD-09)"],
"seq": """sequenceDiagram
  participant SN as Snowflake views
  participant D3 as Data 360
  participant CRM as Contact and Account
  participant Mgr as Sales manager
  participant AG as Agentforce
  D3->>SN: Federated query at CI-04 and CI-05 run
  SN-->>D3: Performance rows
  D3->>D3: Join to unified advisor, compute growth, decline, rank
  D3->>CRM: Copy fields to Contact and Account
  Mgr->>CRM: Open dashboard or Firm 360
  CRM-->>Mgr: Cards, league table, segments
  Mgr->>AG: Which advisors declined most this quarter
  AG->>AG: Check AEF_View_Performance
  AG->>D3: Query CI-04 for permitted advisors
  AG-->>Mgr: Ranked list with periods and refresh date""",
},
{
"id": "UC-03", "name": "Advisor Engagement Intelligence",
"func": "Turn Gateway and marketing events into engagement tiers, product interest and abandonment signals; show a unified, filterable engagement timeline; feed NBA and Today list; enable plain-language focus lists.",
"products": ["Data 360 Ingestion API (streaming and bulk) [CFG]", "Marketing connectors [OOTB]", "CI-01, CI-02, CI-03, SI-01 [DEV]", "Data 360-triggered Flow [CFG]", "Related List Enrichment [CFG]", "Custom LWC timeline [DEV]", "Segments [CFG]"],
"components": [["AEF Gateway Event schema and stream", "Data 360", "CFG"], ["Gateway client and retry queue", "Gateway", "DEV"], ["Email Engagement mapping", "Data 360", "CFG"], ["CI-01, CI-02, CI-03, SI-01", "Data 360", "DEV"], ["AEF_EngagementTimelineService Apex (merges Data 360 events and CRM activities, paginated)", "CRM", "DEV"], ["LWC c-engagement-timeline with channel filters", "CRM", "DEV"], ["Data 360-triggered Flow 'AEF Urgent Signal'", "CRM", "CFG"], ["Segment templates (viewed product X, no open opportunity)", "Data 360", "CFG"]],
"steps": ["Agree event catalogue and abandonment threshold with AEF [V].", "Build streaming ingestion from Gateway; bulk-load 12 months of history if available.", "Map marketing engagement; confirm subscriber key to Contact ID mapping.", "Write CI-01 to CI-03 and SI-01; test thresholds on synthetic data.", "Create Data 360-triggered Flow on SI-01 output to call the NBA urgent path (UC-04).", "Build timeline Apex service and LWC; add to Engagement tab.", "Create starter segments; enable Agentforce segment creation only if licensed and approved [V]."],
"data": ["Gateway events; marketing sends, opens, clicks; CRM Task/Event", "DMOs: AEF Gateway Event, Email Engagement, AEF Donor Application", "CI-01, CI-02, CI-03, SI-01"],
"transform": ["Bot and duplicate filtering by session_id and event_id.", "Email opens weighted lower than clicks and Gateway actions in tier logic (UC3-BR-03).", "Product codes mapped to AEF Product for readable names."],
"integration": ["INT-02, INT-03. Streaming events are processed in near real time (minutes); insights then refresh on schedule."],
"ui": "SCR-01 Engagement tab (UI-07) and banner signal chip (UI-01); SCR-02 filters (UI-14); SCR-04 segment bars (UI-18).",
"deps": ["Gateway event logging and advisor identifier [V]", "Active marketing platform confirmed [V]", "Consent source of truth [V]"],
"seq": """sequenceDiagram
  participant Adv as Advisor on Gateway
  participant GW as Gateway client
  participant D3 as Data 360
  participant FL as Triggered Flow
  participant CRM as Contact and NBA fields
  participant Rep as Sales rep
  Adv->>GW: Starts application, stops at step 2
  GW->>D3: Ingestion API event application_started
  D3->>D3: SI-01 window sees no submit
  D3->>FL: Data 360-triggered Flow fires
  FL->>CRM: Set abandoned flag, request urgent NBA
  Rep->>CRM: Opens Today page
  CRM-->>Rep: Advisor ranked first with Why Now""",
},
{
"id": "UC-04", "name": "Advisor Next Best Action and Sales Prioritisation",
"func": "Produce at most one explainable recommendation per advisor per day in the existing NBA fields, rank a Today list per representative, capture Accept / Reject / Snooze, and let Agentforce explain and draft. No investment advice (UC4-BR-04).",
"products": ["Existing NBA fields, components and prompt templates [K]", "Scheduled Flow or Apex batch rules engine [CFG] / [DEV]", "Data 360-triggered Flow (urgent path) [CFG]", "Prompt Builder field generation for text fields [CFG]", "Custom LWCs c-why-now-band, c-nba-card, c-priority-list [DEV]", "Agentforce prioritisation topic [CFG]"],
"components": [["Custom metadata AEF_NBA_Rule__mdt (signal, condition, urgency, action, suppression days)", "CRM", "CFG (proposed)"], ["AEF_NBAEngine Apex batch (daily) reading AEF_ fields and CRM data", "CRM", "DEV"], ["Urgent path invocable Apex from triggered Flow", "CRM", "DEV"], ["Prompt template 'AEF NBA Text' for headline, summary, talk track, email subject", "CRM", "CFG"], ["AEF NBA Response object and Flow for Accept / Reject / Snooze", "CRM", "CFG"], ["Accept Flow creating Task (reuse existing if present)", "CRM", "CFG"], ["LWCs c-why-now-band, c-nba-card, c-priority-list", "CRM", "DEV"], ["Home page for representatives", "CRM", "CFG"]],
"steps": ["Review current NBA implementation and adoption; document fields and logic [V].", "Agree rules, urgency and suppression with sales leadership; store in custom metadata.", "Build NBA engine batch: select signals, apply rules, enforce one per advisor per day and suppression, write NBA fields.", "Generate text fields with the prompt template grounded in the signals (or keep existing template).", "Build urgent path from SI-01 / CI-03 triggered Flow.", "Build response capture, Accept Flow and LWCs; add Today list to Home page.", "Add Agentforce prioritisation topic and actions."],
"data": ["AEF_ insight fields on Contact (from CI-01 to CI-06)", "Opportunity, Task, Event, AEF NBA Response", "Existing NBA fields and scores"],
"transform": ["Rules evaluate in priority order; highest-urgency match wins; signals and their sources stored in Why Now Summary for explainability.", "Suppression: no repeat of a rejected or snoozed recommendation before its interval unless a new signal arrives (UC4-BR-03)."],
"integration": ["INT-05 only; NBA runs entirely in CRM on Data 360-supplied fields."],
"ui": "SCR-01 Why Now band (UI-02), NBA card (UI-09), Activity tab (UI-08); SCR-02 Today list (UI-13, UI-14); SCR-05 explanations (UI-20).",
"deps": ["Existing NBA review [V]", "UC-01 and UC-03 insight fields", "Prompt Builder and Agentforce licensing for generated text [V]"],
"seq": """sequenceDiagram
  participant B as AEF_NBAEngine daily
  participant C as Contact AEF_ fields
  participant P as Prompt template
  participant N as NBA fields
  participant Rep as Sales rep
  participant F as Accept Flow
  B->>C: Read signals for owned advisors
  B->>B: Apply rules, one per advisor per day, suppression
  B->>P: Generate headline and talk track from signals
  P-->>B: Text grounded in signals
  B->>N: Write NBA fields and urgency
  Rep->>N: Sees Today list and Why Now band
  Rep->>F: Accept
  F->>F: Create Task, log AEF NBA Response""",
},
{
"id": "UC-05", "name": "Advisor Opportunity and Pipeline Intelligence",
"func": "Track movement from Opportunity to Donor Application Fund, Donor Fund and Investment Account; compute stage age, conversion and stalls; combine with Gateway application events; show lifecycle tab, firm conversion and manager funnel.",
"products": ["Sales Cloud objects and field history tracking [OOTB]", "CRM connector streams [CFG]", "CI-06 and CI-03 [DEV]", "Custom LWCs c-lifecycle-stepper, c-lifecycle-funnel [DEV]", "Reports and dashboards for detail [OOTB]", "Agentforce pipeline topic [CFG]"],
"components": [["Field history or status-date fields on lifecycle objects", "CRM", "CFG [V]"], ["CRM streams for lifecycle objects", "Data 360", "CFG"], ["CI-06 SQL", "Data 360", "DEV"], ["AEF_LifecycleService Apex (records per advisor with stage age)", "CRM", "DEV"], ["LWCs c-lifecycle-stepper, c-lifecycle-funnel", "CRM", "DEV"], ["Stall thresholds in custom metadata AEF_Stage_Threshold__mdt", "CRM", "CFG (proposed)"], ["Agent actions List Stalled Opportunities, Applications Needing Attention", "Agentforce", "CFG (Flow-based)"]],
"steps": ["Confirm lifecycle objects, relationships, statuses and whether status dates are tracked [V].", "Enable history tracking or add status-date fields where missing.", "Stream lifecycle objects to Data 360; write CI-06; join Gateway application events.", "Store stall thresholds in custom metadata.", "Build lifecycle Apex, stepper and funnel LWCs; add to Contact, Account and dashboard pages.", "Configure Flow-based agent actions for stalled items."],
"data": ["Opportunity, Donor Application Fund, Donor Fund, Investment Account (+ history)", "AEF Gateway Event (application events)", "CI-06, CI-03"],
"transform": ["Days in stage = today − date entered current stage (UC5-BR-01).", "Conversion by cohort and period (UC5-BR-03); values shown only where AEF uses amounts consistently (UC5-BR-04)."],
"integration": ["INT-01, INT-02."],
"ui": "SCR-01 Lifecycle tab (UI-05); SCR-03 firm tiles (UI-15); SCR-04 funnel (UI-19).",
"deps": ["Lifecycle data model and status history [V]", "Agreed stall thresholds [V]"],
"seq": """sequenceDiagram
  participant CRM as Lifecycle objects
  participant D3 as Data 360
  participant Mgr as Sales manager
  participant UI as Funnel LWC
  participant AG as Agentforce
  CRM->>D3: Stream status and dates
  D3->>D3: CI-06 stage age, conversion, stalls
  D3->>CRM: Copy stalled counts to Contact and Account
  Mgr->>UI: Open dashboard funnel
  UI-->>Mgr: Counts per stage and stalled items
  Mgr->>UI: Click Applications stalled
  UI-->>Mgr: Drill-down list with owners
  Mgr->>AG: Which applications need attention
  AG-->>Mgr: List within manager's access""",
},
]
