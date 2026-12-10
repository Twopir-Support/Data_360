# Section 8: UI architecture and design.

UI_INTRO = """<p>[K] Gopal asked for an interactive, visually rich Salesforce UI inspired by the Salesforce Data 360 demonstration, across all five use cases (BRD Section 7A). The reference screens show a customised Contact page: gradient profile banner with badge chips, a risk band with a call to action, metric tiles, tabbed detail (details, inventory, orders, service, campaign engagement), a cross-channel timeline with status pills, right-hand context cards, and an insight dashboard with sparklines, narrative notes and segment bars.</p>
<p>[C] <strong>Feasibility verdict:</strong> every pattern can be built in Lightning Experience, but not with standard components alone. The reference look requires custom Lightning Web Components placed on standard Lightning pages. Standard components (record header, related lists, activity timeline, Related List Enrichment, report charts) are used where the reference look is not essential, and as fallbacks.</p>"""

STACK = [
    ["Page shells", "Lightning record pages (Contact, Account), Home page, Lightning app page 'AEF Insights'", "[CFG] Lightning App Builder; assigned by app, record type and profile"],
    ["Layout and styling", "Salesforce Lightning Design System (SLDS) classes and styling hooks inside LWCs; AEF colour tokens limited to banner and status", "[DEV]"],
    ["Custom components", "Lightning Web Components (LWC) with Lightning base components (lightning-tabset, lightning-button, lightning-datatable, lightning-formatted-*)", "[DEV]"],
    ["CRM data access", "Lightning Data Service (getRecord, getRelatedListRecords) and @AuraEnabled(cacheable=true) Apex with sharing and USER_MODE", "[DEV]"],
    ["Data 360 data access", "Apex services calling ConnectApi Data 360 query methods (ANSI SQL) and data graph retrieval; results returned as DTOs [V] exact methods against current release", "[DEV]"],
    ["Charts", "SVG drawn in LWC templates for sparklines and bars; Chart.js loaded as a static resource only if richer charts are needed; CRM Analytics or Tableau Next dashboards optional (AD-09)", "[DEV] / [V]"],
    ["Component communication", "Lightning Message Service channel AEF_AdvisorContext__c (tab selection, NBA changed, filter changed)", "[DEV]"],
    ["Actions", "Screen and autolaunched Flows invoked from LWC (lightning-flow or Apex), LightningModal for reject reason and snooze", "[CFG] / [DEV]"],
    ["Navigation", "NavigationMixin to records, list views and reports", "[DEV]"],
    ["Conversational", "Standard Agentforce panel in Lightning Experience plus an in-page prompt card that opens it with a suggested question [V] supported launch method", "[OOTB] / [DEV]"],
]

UI_ARCH_MM = """flowchart TB
  subgraph PAGE["Contact Lightning record page"]
    HDR["Standard record header<br/>highlights panel"]
    WS["c-advisor-workspace<br/>container LWC"]
    subgraph MAIN["Main column"]
      BAN["c-advisor-banner"]
      WHY["c-why-now-band"]
      TIL["c-metric-tiles"]
      TABS["lightning-tabset<br/>Overview, Lifecycle, Performance,<br/>Engagement, Activity"]
    end
    subgraph RAIL["Right rail"]
      NBAC["c-nba-card"]
      AGP["c-agent-prompts"]
      LST["c-last-interaction"]
      FIRM["c-firm-context-card"]
    end
  end
  WS --> MAIN
  BAN -- "getRecord" --> LDS["Lightning Data Service"]
  WHY -- "getRecord" --> LDS
  TIL -- "getRecord" --> LDS
  NBAC -- "getRecord, Flow" --> LDS
  TABS -- "Apex on tab open" --> APX["Apex services<br/>with sharing, USER_MODE"]
  FIRM -- "Apex" --> APX
  LDS --> CRM["Contact, Account,<br/>AEF_ copy fields, NBA fields"]
  APX --> CRM
  APX -- "ConnectApi after access check" --> D3["Data 360<br/>DMOs, CIs, data graph"]
  AGP -- "open with prompt" --> AF["Agentforce panel"]
  NBAC -- "LMS: nbaChanged" --> WHY
  TIL -- "LMS: selectTab" --> WS"""

COMPONENTS = [
    ["c-advisor-workspace", "Container", "SCR-01", "Hosts banner, band, tiles and tabset so tiles can switch tabs (standard Tabs component cannot be switched by code)", "recordId", "LMS selectTab; remembers last tab per user (session)", "UI-03, UI-05 to UI-08"],
    ["c-advisor-banner", "Display", "SCR-01", "LDS: Contact name, Account, owner, AEF_ fields (tier, top product, abandoned applications)", "recordId", "Chips click → relevant tab; signal chip shows the highest-urgency signal", "UI-01"],
    ["c-why-now-band", "Display + action", "SCR-01", "LDS: existing NBA fields (Urgency, Why Now Headline/Summary, Recommended Action)", "recordId", "Expand signals; 'Ask why' opens Agentforce; refreshes on nbaChanged", "UI-02"],
    ["c-metric-tiles", "Display", "SCR-01, SCR-03", "LDS: AEF_ copy fields; config via @api tile list", "recordId, tiles (CSV of field API names)", "Tile click → selectTab; hidden if field not readable", "UI-03, UI-15"],
    ["c-source-badge", "Utility", "All", "Props", "source, refreshedAt, conflict", "Tooltip with source system and time", "UI-P3"],
    ["c-unified-details", "Tab content", "SCR-01 Overview", "Apex AEF_AdvisorProfileService.getUnifiedDetails → Data 360", "recordId", "Conflict marker opens list of values per source", "UI-04"],
    ["c-lifecycle-stepper", "Tab content", "SCR-01 Lifecycle", "Apex AEF_LifecycleService (CRM objects) + CI-03", "recordId", "Stage click filters table; row click navigates to record; stalled rows highlighted", "UI-05"],
    ["c-performance-panel", "Tab content", "SCR-01 Performance", "Apex AEF_PerformanceService → Data 360 CI-04 (permission-gated)", "recordId", "Period toggle (quarters, years); no-permission state", "UI-06"],
    ["c-engagement-timeline", "Tab content", "SCR-01 Engagement", "Apex AEF_EngagementTimelineService → Data 360 events + CRM Task/Event", "recordId, pageSize", "Channel chips, date range (30/90/365), load more, item click → source", "UI-07"],
    ["c-nba-history", "Tab content", "SCR-01 Activity", "Apex over AEF NBA Response", "recordId", "Shows past recommendations and responses", "UI-08"],
    ["c-nba-card", "Action", "SCR-01", "LDS NBA fields; Flows for responses", "recordId", "Accept → Flow creates Task; Reject → modal reason; Snooze → date (default 7 days); publishes nbaChanged", "UI-09"],
    ["c-last-interaction", "Display", "SCR-01", "getRelatedListRecords Task/Event", "recordId", "Link to activity", "UI-10"],
    ["c-firm-context-card", "Display", "SCR-01", "LDS Account AEF_ fields", "recordId", "Click → Account page", "UI-11"],
    ["c-agent-prompts", "Action", "SCR-01, SCR-03", "Static prompt list per page", "prompts", "Opens Agentforce with prompt and record context [V]; fallback: copy prompt", "UI-12"],
    ["c-priority-list", "List", "SCR-02", "Apex AEF_PriorityService: owned Contacts with current NBA, ordered by urgency and signal age", "filter defaults", "Filters (urgency, signal type), inline Accept / Snooze, row → Contact", "UI-13, UI-14"],
    ["c-firm-banner", "Display", "SCR-03", "LDS Account and AEF_ fields", "recordId", "Chips → sections", "UI-15"],
    ["c-firm-league-table", "List", "SCR-03", "Apex: Contacts of Account with AEF_ fields; performance columns permission-gated", "recordId", "Sort, row → Contact", "UI-16"],
    ["c-metric-spark-card", "Chart", "SCR-04", "Apex AEF_DashboardService → CI-04/05/06 aggregates", "metric", "Hover values; narrative sentence vs prior periods", "UI-17"],
    ["c-segment-bars", "Chart", "SCR-04", "Apex → segment counts by team or region", "groupBy", "Segment click → list view", "UI-18"],
    ["c-lifecycle-funnel", "Chart", "SCR-03, SCR-04", "Apex → CI-06 aggregates", "scope (firm or team)", "Stage click → stalled list", "UI-19"],
]

# Wireframe boxes: (label, source class, grid area or span)
WIREFRAMES = {
"SCR-01 Advisor 360 – Contact record page (UC-01 to UC-05)": """<div class="wf wf1">
<div class="w std" style="grid-area:h">Standard record header / highlights panel [OOTB]</div>
<div class="w d3" style="grid-area:b">c-advisor-banner · CRM + Data 360 copy fields</div>
<div class="w crm" style="grid-area:y">c-why-now-band · existing NBA fields</div>
<div class="w d3" style="grid-area:t">c-metric-tiles × 4 · copy fields</div>
<div class="w d3 tall" style="grid-area:x">lightning-tabset in c-advisor-workspace<br>Overview → c-unified-details (Data 360)<br>Lifecycle → c-lifecycle-stepper (CRM + CI-03)<br>Performance → c-performance-panel (CI-04, gated)<br>Engagement → c-engagement-timeline (Data 360 + CRM)<br>Activity → c-nba-history + standard activity</div>
<div class="w crm" style="grid-area:n">c-nba-card · Accept / Reject / Snooze</div>
<div class="w af" style="grid-area:a">c-agent-prompts → Agentforce panel</div>
<div class="w crm" style="grid-area:l">c-last-interaction</div>
<div class="w d3" style="grid-area:f">c-firm-context-card</div>
</div>""",
"SCR-02 Today – Home page (UC-04, UC-03)": """<div class="wf wf2">
<div class="w crm" style="grid-area:s">Today summary: need attention, high urgency, applications to rescue</div>
<div class="w crm" style="grid-area:f">Filter chips: urgency, signal type</div>
<div class="w crm tall" style="grid-area:l">c-priority-list · ranked rows with Why Now headline, urgency pill, signal icons, inline Accept / Snooze</div>
<div class="w af" style="grid-area:a">Agentforce: 'Who should I contact today?'</div>
<div class="w std" style="grid-area:r">Standard: Tasks due today, recent records</div>
</div>""",
"SCR-03 Firm 360 – Account record page (UC-02, UC-05)": """<div class="wf wf3">
<div class="w std" style="grid-area:h">Standard record header</div>
<div class="w d3" style="grid-area:b">c-firm-banner</div>
<div class="w d3" style="grid-area:t">c-metric-tiles (firm mode): advisors, active, trend, conversion</div>
<div class="w d3 tall" style="grid-area:x">c-firm-league-table (performance columns gated)</div>
<div class="w d3" style="grid-area:u">c-lifecycle-funnel (firm scope)</div>
<div class="w af" style="grid-area:a">c-agent-prompts: 'Summarise this firm'</div>
<div class="w std" style="grid-area:r">Standard related lists: Contacts, Opportunities</div>
</div>""",
"SCR-04 AEF Insights – manager dashboard app page (UC-02, UC-05, UC-03)": """<div class="wf wf4">
<div class="w d3">c-metric-spark-card: active advisors</div>
<div class="w d3">c-metric-spark-card: application completion</div>
<div class="w d3">c-metric-spark-card: opportunity → account</div>
<div class="w d3 span3">c-segment-bars: advisors by segment per team or region</div>
<div class="w d3 span3">c-lifecycle-funnel: stage counts, conversion, stalled items</div>
<div class="w std span3">Optional later: embedded CRM Analytics or Tableau Next dashboard [V]</div>
</div>""",
}

WF_BEHAVIOUR = {
"SCR-01 Advisor 360 – Contact record page (UC-01 to UC-05)": ["Above the tabs loads only from LDS (no Data 360 call), so first paint does not wait for Data 360.", "Tabs load their Apex data the first time they are opened and cache it for the session (cacheable Apex + refreshApex on demand).", "Clicking a tile selects its tab (LMS selectTab).", "Accept / Reject / Snooze in c-nba-card publish nbaChanged; c-why-now-band and c-nba-history refresh.", "Any component whose data the user cannot read renders nothing (no blank boxes); performance tab shows a short 'restricted' note.", "Mobile: banner, band, NBA card, tiles, then tabs (single column)."],
"SCR-02 Today – Home page (UC-04, UC-03)": ["List shows only Contacts the user owns (or team for managers), max one recommendation each.", "Filters update the list client-side; Accept / Snooze act inline and remove the row with undo for 5 seconds.", "Row click opens the advisor's Contact page on the Why Now band."],
"SCR-03 Firm 360 – Account record page (UC-02, UC-05)": ["League table sorts by any column; performance columns appear only with AEF_View_Performance.", "Funnel stage click opens a filtered list of stalled records for this firm."],
"SCR-04 AEF Insights – manager dashboard app page (UC-02, UC-05, UC-03)": ["Scope selector: my team, region, all (as permitted).", "Each card shows value, change vs prior period, 12-period sparkline and one generated sentence (rule-based text, not AI).", "Segment and funnel clicks drill to list views or reports."],
}

LMS = [
    ["selectTab", "c-metric-tiles, c-advisor-banner", "c-advisor-workspace", "{recordId, tab}"],
    ["nbaChanged", "c-nba-card, c-priority-list", "c-why-now-band, c-nba-history, c-priority-list", "{recordId, response}"],
    ["filterChanged", "c-engagement-timeline chips", "c-engagement-timeline", "{channel, range}"],
]

IMPROVEMENTS = [
    "Explainable Why Now band with sourced signals instead of the reference's bare churn percentage.",
    "Source and freshness badge on every value; conflict markers where systems disagree.",
    "Action next to insight: Accept / Reject / Snooze in place, with reasons captured for tuning.",
    "Tiles act as navigation to the matching tab.",
    "Permission-aware rendering and explicit empty states instead of zeros.",
    "Keyboard and screen-reader support; status shown by text and icon, not colour alone.",
    "Agentforce prompts in context, answered with citations.",
    "Mobile order designed for representatives on the road.",
]

FEAS = [
    ["Gradient banner, chips, bands, tiles", "Yes – LWC with SLDS and styling hooks", "[DEV]", "Keep within SLDS so it survives releases"],
    ["Tabbed detail", "Yes – lightning-tabset inside a container LWC", "[DEV]", "Standard Tabs component is configurable but cannot be switched by code"],
    ["Unified timeline across systems", "Yes – Apex merges Data 360 events and CRM activities", "[DEV]", "Pagination required; latency of Data 360 queries [V]"],
    ["Sparklines and bars", "Yes – SVG in LWC; Chart.js via static resource if needed", "[DEV]", "No external CDN under Lightning Web Security"],
    ["Insight dashboard like 'Reach and Segment'", "Yes as LWC cards; richer analytics via CRM Analytics or Tableau Next", "[DEV] / [V]", "Licence dependent"],
    ["Data 360 related lists without code", "Yes – Related List Enrichment", "[CFG]", "Standard look only; fallback"],
    ["Agentforce launched from a page button with a prompt", "Panel is standard; programmatic launch with a pre-filled prompt [V]", "[V]", "Fallback: show suggested prompts users can click in the panel"],
    ["Segments built in plain language by Agentforce", "Feature shown on the reference page; availability depends on licence [V]", "[V]", "Fallback: segment builder by Data 360 user"],
]
