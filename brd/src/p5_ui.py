# Section 7A: UI and user experience requirements (added in v0.2), with illustrative mockups.

UI_INTRO = """
<p>[K] Gopal asked that the solution's screens take inspiration from the Salesforce Data 360 demonstration on salesforce.com (<a href="https://www.salesforce.com/in/marketing/data/">Salesforce Data 360 for marketing</a>), and that a similar, improved experience is designed for AEF across the five use cases wherever technically and functionally possible.</p>
<p>[C] The reference demo shows a retail loyalty customer (a coffee chain member) on a heavily customised Contact page. AEF's subject is different: an <strong>external financial advisor</strong>, viewed by an <strong>internal AEF sales representative</strong>. We therefore adopt the demo's layout patterns – profile banner, alert band, metric tiles, tabbed detail, unified timeline, right-hand context cards, insight dashboards – and replace its retail content with AEF advisor content. We do not copy retail concepts such as stock levels or loyalty points.</p>
<p>[A] This analysis is based on the six screenshots supplied and the public page text. The page itself has no embedded demo video (its video link is a Marketing Cloud keynote), so the screenshots are taken to come from a separate Salesforce demo video that was not reviewed frame by frame. Anything visible only in the video should be added at review.</p>
<p>[K] Points from the page that support this BRD: one unified profile across Salesforce clouds; identity resolution; Zero Copy access to Snowflake without moving data (relevant to UC-02); segments built in plain language through Agentforce; and a profile card showing lifetime value, propensity and engagement score, which corresponds to AEF's advisor tiles and Why Now band.</p>
"""

PATTERNS = [
    ["Profile banner with avatar, key identifiers and badge chips (member since, lifetime visits, channel preference)", "Advisor banner: name, firm, location, relationship owner, chips such as 'AEF advisor since', segment, 'Gateway active this week', top product interest", "UC-01"],
    ["Red flag chip on the banner ('Flagged for Agency Activation')", "Signal chip for the single most important current signal, for example 'Application started – not submitted'", "UC-03, UC-04"],
    ["Churn-risk band: large percentage, progress bar and 'Action needed' line", "'Why Now' band: urgency label, Why Now headline, the 2–4 signals behind it with sources, and the recommended action. [C] No bare percentage: AEF requires explainable recommendations (UC4-BR-01).", "UC-04"],
    ["Metric tiles (points, monthly spend, tier status)", "Metric tiles: open opportunities, applications in progress, business contribution trend, engagement tier", "UC-01, UC-02, UC-03, UC-05"],
    ["Tabbed record body (Details, Inventory, Order History, Service History, Campaign Engagement)", "Tabs: Overview, Lifecycle and pipeline, Performance, Engagement, Activity", "All"],
    ["Summary stat strip above each tab's table (orders YTD, spend, locations, points)", "Each tab opens with a stat strip, for example 'Gateway logins 30d · product views · emails clicked · rep calls'", "All"],
    ["Order history table with channel icons (in-store, web, mobile) and amounts", "Lifecycle table: opportunities, applications, Donor Funds and Investment Accounts with status pill, days in stage and channel (Gateway or representative)", "UC-05"],
    ["Cross-channel engagement timeline with channel chips and status pills (resolved, pending, not opened)", "Advisor engagement timeline across Gateway, email, events and representative activity, filterable by channel, with status pills", "UC-03"],
    ["Right-hand 'Most Recent Service Interaction' card", "Right-hand Next Best Action card with Accept, Reject and Snooze, then last-interaction card", "UC-04"],
    ["'Store and Region Activity' list", "Firm context card (advisors at the firm, firm trend) and product interest list", "UC-01, UC-02"],
    ["Details with highlighted address fields from more than one source", "Unified details with a source badge on each value and a visible marker where sources disagree", "UC-01"],
    ["Agentforce builds a segment from a plain-language request (shown on the reference page)", "A manager asks Agentforce for 'advisors who viewed the mid-cap fund this month with no open opportunity' and saves the result as a focus list. [V] Segment creation by agent depends on licence and governance.", "UC-03, UC-02"],
    ["'Reach and Segment Analysis' dashboard: metric with sparkline, plain-language note against an expected range, segment bars", "Manager dashboard: metric cards with sparkline and a plain-language note, advisor segment bars, lifecycle funnel with stall counts", "UC-02, UC-05"],
]

PRINCIPLES = [
    "UI-P1 [R] One glance: the banner, Why Now band and tiles answer 'who is this advisor and why should I act today?' without scrolling.",
    "UI-P2 [R] Explain, never just score: every urgency, score or flag shows the signals behind it.",
    "UI-P3 [R] Source and freshness: every number and timeline item shows its source system and last refresh.",
    "UI-P4 [R] Action next to insight: the recommended action and its Accept, Reject and Snooze controls sit beside the evidence.",
    "UI-P5 [R] Progressive detail: headline on top, detail in tabs, raw records one click away in standard Salesforce.",
    "UI-P6 [R] Permission-aware: anything the user may not see is omitted, not shown blank or masked inconsistently.",
    "UI-P7 [R] Honest empty states: 'No Gateway activity linked for this advisor' rather than zeros that look like facts.",
    "UI-P8 [C] Feels like Salesforce: built on the Salesforce Lightning Design System so it stays consistent and upgrade-safe, with AEF colours used sparingly.",
    "UI-P9 [R] Accessible and mobile-ready: colour is never the only signal; layouts work in the Salesforce mobile app.",
]

SCREENS = [
    ["SCR-01", "Advisor 360 (Contact record page)", "Representatives, managers", "Understand an advisor and act", "UC-01 to UC-05", "Lightning record page for Contact"],
    ["SCR-02", "Today – my priorities (home page)", "Representatives", "Decide whom to contact first", "UC-04, UC-03", "Lightning home page or app page"],
    ["SCR-03", "Firm 360 (Account record page)", "Representatives, managers", "Understand a firm and its advisors", "UC-02, UC-05", "Lightning record page for Account"],
    ["SCR-04", "Performance and pipeline dashboard", "Managers, leadership", "Spot trends, stalls and segments", "UC-02, UC-05", "Dashboard (standard, CRM Analytics or Tableau Next – to be decided)"],
    ["SCR-05", "Agentforce panel", "Representatives, managers", "Ask questions, get briefs and drafts", "All", "Agentforce side panel in Lightning Experience"],
]

ADV_COMPONENTS = [
    ["UI-01", "Advisor banner", "Name, firm, location, owner, badge chips, one signal chip", "Salesforce; Data 360 unified profile", "UC-01", "Custom component [C]"],
    ["UI-02", "Why Now band", "Urgency, headline, 2–4 sourced signals, recommended action", "Existing NBA fields; Data 360 insights", "UC-04", "Custom component reading existing NBA fields [C]"],
    ["UI-03", "Metric tiles", "Open opportunities, applications in progress, contribution trend, engagement tier", "Salesforce; Data 360 calculated insights", "UC-01, 02, 03, 05", "Custom component; values copied to the Contact where possible [C]"],
    ["UI-04", "Overview tab – unified details", "Identity, firm, identifiers linked, consent, each with source badge and conflict marker", "Data 360 unified profile", "UC-01", "Custom component or Data 360 enrichment [V]"],
    ["UI-05", "Lifecycle tab", "Stepper (opportunity → application → Donor Fund → Investment Account) with counts; table with status, days in stage, channel", "Salesforce lifecycle objects; Gateway events", "UC-05", "Custom component over standard related records [C]"],
    ["UI-06", "Performance tab", "Stat strip, quarterly trend chart, products distributed, rank within firm", "Warehouse via Data 360 [V]", "UC-02", "Custom component; hidden for roles without permission"],
    ["UI-07", "Engagement tab", "Channel filter chips, stat strip, unified timeline with status pills", "Gateway, marketing, Salesforce activities via Data 360", "UC-03", "Custom component; Data 360 related list enrichment as fallback [V]"],
    ["UI-08", "Activity tab", "Recent calls and meetings, Next Best Action history and responses", "Salesforce", "UC-04", "Standard activity timeline plus custom history list"],
    ["UI-09", "Next Best Action card", "Why Now headline, call objective, talk track line 1, email subject; Accept, Reject (with reason), Snooze", "Existing NBA fields and actions [K]", "UC-04", "Reuse existing NBA component, restyled [C]"],
    ["UI-10", "Last interaction card", "Most recent representative interaction and open follow-ups", "Salesforce activities", "UC-01", "Custom or standard component"],
    ["UI-11", "Firm context card", "Advisors at the firm, firm trend, firm conversion", "Salesforce; Data 360", "UC-02, UC-05", "Custom component"],
    ["UI-12", "Agentforce prompts", "Suggested questions on the record ('Prepare call brief', 'Why is this advisor a priority?')", "Agentforce grounded in the above", "All", "Agentforce panel with record context [C]"],
]

OTHER_COMPONENTS = [
    ["UI-13", "SCR-02", "Ranked priority list", "Advisor, firm, Why Now headline, urgency pill, signal icons, Accept / Snooze inline", "UC-04"],
    ["UI-14", "SCR-02", "Urgency and signal filters", "Filter by urgency, signal type (application, engagement, performance, pipeline)", "UC-04, UC-03"],
    ["UI-15", "SCR-03", "Firm banner and tiles", "Firm, owner, number of advisors, active advisors, firm contribution trend, conversion", "UC-02, UC-05"],
    ["UI-16", "SCR-03", "Advisor league table", "Advisors at the firm with trend arrow, engagement tier, open items", "UC-02"],
    ["UI-17", "SCR-04", "Metric cards with sparkline and narrative", "Value, change vs prior period, 12-month sparkline, one-sentence plain-language note", "UC-02, UC-05"],
    ["UI-18", "SCR-04", "Segment bars", "Advisors by segment (high potential, growing, declining, dormant) per team or region", "UC-02, UC-03"],
    ["UI-19", "SCR-04", "Lifecycle funnel with stalls", "Counts per stage, conversion between stages, stalled items per stage with drill-down", "UC-05"],
    ["UI-20", "SCR-05", "Agent answers with sources", "Answers cite source and refresh date; record-changing actions need confirmation", "All"],
]

TRACE = [
    ["UC-01 Advisor 360", "SCR-01, SCR-05", "UI-01, UI-03, UI-04, UI-10, UI-12"],
    ["UC-02 Performance", "SCR-01, SCR-03, SCR-04", "UI-03, UI-06, UI-11, UI-15, UI-16, UI-17, UI-18"],
    ["UC-03 Engagement", "SCR-01, SCR-02", "UI-01 signal chip, UI-03, UI-07, UI-14, UI-18"],
    ["UC-04 Next Best Action", "SCR-01, SCR-02, SCR-05", "UI-02, UI-08, UI-09, UI-13, UI-14, UI-20"],
    ["UC-05 Pipeline", "SCR-01, SCR-03, SCR-04", "UI-03, UI-05, UI-11, UI-15, UI-19"],
]

NFR = [
    "UI-NF-01 [R] The banner, Why Now band and tiles appear within an agreed time target on a typical connection [V]; tabs load only when opened.",
    "UI-NF-02 [C] Headline values come from pre-calculated insights (copied to the Contact where possible) rather than live queries, so the page stays fast.",
    "UI-NF-03 [R] Meets WCAG 2.1 AA: contrast, keyboard use, screen-reader labels; status never shown by colour alone.",
    "UI-NF-04 [R] Usable in the Salesforce mobile app: banner, Why Now band and NBA card first; tabs stack.",
    "UI-NF-05 [R] Custom components enforce the user's record access and field-level security, and Data 360 query access, before rendering.",
    "UI-NF-06 [R] Every component has defined loading, empty, error and no-permission states.",
    "UI-NF-07 [R] Accept, Reject and Snooze responses, and agent actions, are logged for audit and tuning.",
    "UI-NF-08 [C] Components are configurable in Lightning App Builder (which tiles, which tabs) so AEF admins can adjust without code.",
]

BUILD_OPTIONS = [
    ["Standard Lightning pages, related lists and Data 360 enrichments (related lists, copied fields)", "Fast, low maintenance, upgrade-safe", "Plain look; cannot reproduce the demo's banner, bands or timeline", "Use for raw detail and as fallback"],
    ["Custom Lightning Web Components (LWC) on standard Lightning pages", "Delivers the demo-style experience; tailored to AEF", "Build and maintenance effort; must enforce security and performance carefully", "[C] Recommended for UI-01, UI-02, UI-03, UI-05, UI-07"],
    ["Analytics dashboards (standard, CRM Analytics or Tableau Next)", "Rich trend and segment visuals for managers", "Licence dependent; separate skill set", "[V] Choose after licensing review"],
    ["Agentforce panel", "Standard, secure conversational access in context", "Answers depend on grounding quality", "[C] Use as is; add record-specific prompts"],
]

UI_QUESTIONS = [
    "Which of the reference demo's patterns matter most to Gopal: banner, Why Now band, timeline or dashboard?",
    "Which fields do representatives want in the banner and tiles (maximum four tiles)?",
    "Is AEF permitted to show business contribution to representatives, or only to managers?",
    "Which Salesforce licences are available for dashboards (CRM Analytics, Tableau Next)?",
    "Does AEF have brand or UI guidelines for internal Salesforce screens?",
    "How much of the existing Next Best Action component can be restyled rather than rebuilt?",
    "Which devices do representatives use on the road (phone, tablet)?",
]

UX_OVERRIDE = {
"UC-01": "[R] Advisor 360 page (SCR-01, see Section 7A mockup): advisor banner with badge chips (UI-01), metric tiles (UI-03), Overview tab with source badges and conflict markers (UI-04), last-interaction and firm context cards (UI-10, UI-11), and Agentforce prompts (UI-12). No new application to learn.",
"UC-02": "[R] Performance tab on the advisor page (UI-06) with stat strip and quarterly trend; firm league table on the Firm 360 page (UI-16); manager dashboard with sparkline metric cards, plain-language notes and segment bars (UI-17, UI-18). Sensitive measures hidden for roles without permission.",
"UC-03": "[R] Engagement tab (UI-07): channel filter chips (Gateway, email, events, representative), stat strip and a unified timeline with status pills; signal chip on the banner (UI-01) for the strongest current signal; incomplete-application filter on the Today page (UI-14).",
"UC-04": "[R] Today page (SCR-02) with a ranked list of advisors and Why Now headlines (UI-13, UI-14); on the advisor page, a Why Now band (UI-02) showing urgency, signals and recommended action, and the Next Best Action card with Accept, Reject and Snooze (UI-09); Agentforce expands the reasoning (UI-20).",
"UC-05": "[R] Lifecycle tab (UI-05) with a stage stepper and table showing status, days in stage and channel; stall flags; manager funnel with stalled counts and drill-down (UI-19); firm conversion on the Firm 360 page (UI-15).",
}

# ---------- Illustrative mockups (fictional data) ----------

MOCK_ADVISOR = """
<div class="mk" aria-label="Illustrative Advisor 360 mockup">
 <div class="mk-top"><span class="mk-app">AEF Sales</span><span class="mk-tabs"><span>Home</span><b>Advisors</b><span>Firms</span><span>Opportunities</span><span>Dashboards</span></span></div>
 <div class="mk-rec"><small>Contact</small><h5>Sarah Chen</h5>
  <div class="mk-hl"><div><span>Title</span>Senior Wealth Advisor</div><div><span>Firm (Account)</span>Lakeside Advisory</div><div><span>Location</span>Chicago, IL</div><div><span>Relationship owner</span>Tom Reyes</div></div></div>
 <div class="mk-body"><div>
  <div class="mk-hero"><div class="mk-av">SC</div><div><h6>Sarah Chen</h6><div class="mk-sub">Lakeside Advisory · Chicago · Segment: Growth</div>
   <div class="mk-chips"><span class="mk-chip">AEF advisor since 2021</span><span class="mk-chip">3 funded accounts</span><span class="mk-chip">Gateway active this week</span><span class="mk-chip">Top interest: Mid-Cap Fund</span><span class="mk-chip flag">Application started · not submitted</span></div></div></div>
  <div class="mk-why"><div class="mk-urg"><b>HIGH</b><span>urgency</span></div><div><div class="mk-whyh">Application started 3 days ago and not submitted</div>
   <ul class="mk-sig"><li>4 views of Mid-Cap Fund information in 7 days <i class="mk-src">Gateway · today</i></li><li>Clicked the November product email <i class="mk-src">Marketing · 2 Dec</i></li><li>No representative contact for 21 days <i class="mk-src">Salesforce</i></li></ul>
   <div class="mk-act">Recommended action: call to help complete the application</div></div></div>
  <div class="mk-tiles"><div class="mk-tile"><span>Open opportunities</span><b>2</b><small>oldest 34 days</small></div><div class="mk-tile"><span>Applications in progress</span><b>1</b><small>started 7 Dec</small></div><div class="mk-tile"><span>Business contribution</span><b>▲ 8%</b><small>vs last quarter · warehouse</small></div><div class="mk-tile"><span>Engagement</span><b>High</b><small>12 actions in 30 days</small></div></div>
  <div class="mk-card"><div class="mk-tabbar" role="tablist">
   <button role="tab" data-tab="ov" aria-selected="true">Overview</button><button role="tab" data-tab="lc" aria-selected="false">Lifecycle</button><button role="tab" data-tab="pf" aria-selected="false">Performance</button><button role="tab" data-tab="en" aria-selected="false">Engagement</button><button role="tab" data-tab="ac" aria-selected="false">Activity</button></div>
   <div class="mk-pane" data-pane="ov"><div class="mk-dl">
    <div><span>Firm</span>Lakeside Advisory <i class="mk-src">Salesforce</i></div><div><span>Email</span>s.chen@lakeside.example <i class="mk-src">Salesforce · matched in Gateway ✓</i></div>
    <div><span>Gateway user</span>Linked by Contact ID <i class="mk-src">Gateway</i></div><div><span>Marketing subscriber</span>Linked <i class="mk-src">Marketing</i></div>
    <div class="mk-conf"><span>Phone</span>2 values found – Salesforce value shown <i class="mk-src">Salesforce · Gateway differ ⚠</i></div><div><span>Email consent</span>Opted in <i class="mk-src">Marketing · 1 Dec</i></div>
    <div><span>Segment and score</span>Growth · existing score 72 <i class="mk-src">Salesforce</i></div><div><span>Profile refreshed</span>Today 06:00</div></div></div>
   <div class="mk-pane" data-pane="lc" hidden><ol class="mk-step"><li><b>2</b>Opportunities open</li><li><b>1</b>Application in progress</li><li><b>3</b>Donor Funds</li><li><b>3</b>Investment Accounts</li></ol>
    <div class="scroll"><table class="mk-t"><thead><tr><th>Record</th><th>Status</th><th class="num">Days in stage</th><th>Channel</th></tr></thead><tbody>
    <tr><td>Application – Mid-Cap Fund</td><td><span class="mk-p bad">Started, not submitted</span></td><td class="num">3</td><td>Gateway</td></tr>
    <tr><td>Opportunity – Q1 fund review</td><td><span class="mk-p warn">Proposal · stalled</span></td><td class="num">34</td><td>Representative</td></tr>
    <tr><td>Opportunity – New donor referral</td><td><span class="mk-p info">Discovery</span></td><td class="num">9</td><td>Representative</td></tr>
    <tr><td>Donor Fund – Chen Family (sample)</td><td><span class="mk-p ok">Funded</span></td><td class="num">–</td><td>Gateway</td></tr></tbody></table></div></div>
   <div class="mk-pane" data-pane="pf" hidden><div class="mk-stats"><div><b>▲ 8%</b>vs last quarter</div><div><b>2 of 14</b>rank in firm</div><div><b>3</b>products distributed</div><div><b>9 Dec</b>warehouse refresh</div></div>
    <div class="mk-bars" aria-label="Quarterly contribution index"><div><i style="height:55%"></i><span>Q1</span></div><div><i style="height:62%"></i><span>Q2</span></div><div><i style="height:70%"></i><span>Q3</span></div><div><i style="height:76%"></i><span>Q4</span></div></div>
    <p class="mk-note">Contribution index by quarter, illustrative. Visible only to roles permitted to see performance data.</p></div>
   <div class="mk-pane" data-pane="en" hidden><div class="mk-filt"><button data-ch="all" aria-pressed="true">All</button><button data-ch="gw" aria-pressed="false">Gateway</button><button data-ch="em" aria-pressed="false">Email</button><button data-ch="ev" aria-pressed="false">Events</button><button data-ch="rp" aria-pressed="false">Representative</button></div>
    <div class="mk-stats"><div><b>5</b>Gateway logins (30d)</div><div><b>9</b>product views</div><div><b>2 / 1</b>emails opened / clicked</div><div><b>1</b>representative call</div></div>
    <ul class="mk-tl"><li data-c="gw"><b>Application started – Mid-Cap Fund</b><span>Gateway · stopped at step 2</span><span class="mk-p bad">Not submitted</span><time>7 Dec</time></li>
    <li data-c="gw"><b>Viewed Mid-Cap Fund fact sheet (×4)</b><span>Gateway</span><span class="mk-p info">Interest</span><time>3–9 Dec</time></li>
    <li data-c="em"><b>November product update email</b><span>Marketing · clicked fund link</span><span class="mk-p ok">Clicked</span><time>2 Dec</time></li>
    <li data-c="ev"><b>Mid-cap outlook webinar</b><span>Events · registered</span><span class="mk-p mute">Did not attend</span><time>20 Nov</time></li>
    <li data-c="rp"><b>Call with Tom Reyes</b><span>Salesforce · asked for fact sheet</span><span class="mk-p ok">Completed</span><time>18 Nov</time></li></ul></div>
   <div class="mk-pane" data-pane="ac" hidden><ul class="mk-tl"><li><b>Call – discussed mid-cap fund</b><span>Tom Reyes</span><span class="mk-p ok">Completed</span><time>18 Nov</time></li>
    <li><b>NBA: re-engage after webinar</b><span>Next Best Action</span><span class="mk-p mute">Snoozed 7 days</span><time>21 Nov</time></li>
    <li><b>NBA: share fact sheet</b><span>Next Best Action</span><span class="mk-p ok">Accepted</span><time>15 Nov</time></li></ul></div>
  </div></div>
  <aside class="mk-rail">
   <div class="mk-card mk-nba"><div class="mk-ch">Next Best Action <span class="mk-p bad">High</span></div>
    <p><b>Why now:</b> application started 3 days ago, not submitted.</p><p><b>Call objective:</b> help Sarah complete the Mid-Cap Fund application.</p><p><b>Talk track:</b> “I saw you began a Donor Fund Application – can I help with the remaining steps?”</p><p><b>Email subject:</b> Finishing your Mid-Cap Fund application</p>
    <div class="mk-btns"><button data-nba="acc">Accept</button><button data-nba="rej">Reject</button><button data-nba="snz">Snooze</button></div><p class="mk-nbas" role="status"></p></div>
   <div class="mk-card"><div class="mk-ch">Ask Agentforce</div><div class="mk-btns"><button data-ask="brief">Prepare call brief</button><button data-ask="why">Why is she a priority?</button></div>
    <div class="mk-ans" data-ans="brief" hidden><b>Call brief – Sarah Chen</b><br>Context: 3 funded accounts; contribution up 8% (warehouse, 9 Dec). Open: application started 7 Dec, one stalled opportunity (34 days). Interest: Mid-Cap Fund (4 Gateway views, email click). Objective: help complete the application; review Q1 opportunity.</div>
    <div class="mk-ans" data-ans="why" hidden>Three signals: an unsubmitted application (Gateway, 7 Dec), repeated Mid-Cap Fund views (Gateway, last 7 days) and no representative contact for 21 days (Salesforce).</div></div>
   <div class="mk-card"><div class="mk-ch">Last interaction</div><p>Call · 18 Nov · Tom Reyes<br>Discussed mid-cap fund; Sarah asked for the fact sheet.</p></div>
   <div class="mk-card"><div class="mk-ch">Lakeside Advisory</div><ul class="mk-mini"><li><span>Advisors</span><b>14</b></li><li><span>Active on Gateway this week</span><b>3</b></li><li><span>Firm trend vs last quarter</span><b>▲ 5%</b></li><li><span>Opportunity → account conversion</span><b>41%</b></li></ul></div>
  </aside></div>
</div>"""

MOCK_TODAY = """
<div class="mk" aria-label="Illustrative Today page mockup">
 <div class="mk-top"><span class="mk-app">AEF Sales</span><span class="mk-tabs"><b>Home</b><span>Advisors</span><span>Firms</span><span>Dashboards</span></span></div>
 <div class="mk-rec"><h5>Today – Tom Reyes</h5><div class="mk-hl"><div><span>Need attention</span>5 advisors</div><div><span>High urgency</span>2</div><div><span>Applications to rescue</span>1</div></div>
  <div class="mk-filt"><button aria-pressed="true">All</button><button aria-pressed="false">Applications</button><button aria-pressed="false">Engagement</button><button aria-pressed="false">Performance</button><button aria-pressed="false">Pipeline</button></div></div>
 <ol class="mk-list">
  <li><b class="mk-rank">1</b><div><b>Sarah Chen</b> · Lakeside Advisory<br><span>Application started 3 days ago, not submitted</span></div><span class="mk-p bad">High</span><span class="mk-btns"><button>Accept</button><button>Snooze</button></span></li>
  <li><b class="mk-rank">2</b><div><b>Daniel Ortiz</b> · Northbridge Wealth Partners<br><span>5 Gateway logins in 30 days on mid-cap pages; no open opportunity</span></div><span class="mk-p bad">High</span><span class="mk-btns"><button>Accept</button><button>Snooze</button></span></li>
  <li><b class="mk-rank">3</b><div><b>Priya Raman</b> · Harbor Bank Wealth<br><span>Business down 3 quarters in a row; last call 60 days ago</span></div><span class="mk-p warn">Medium</span><span class="mk-btns"><button>Accept</button><button>Snooze</button></span></li>
  <li><b class="mk-rank">4</b><div><b>James Wu</b> · Summit Advisors<br><span>Opportunity in Proposal for 41 days</span></div><span class="mk-p warn">Medium</span><span class="mk-btns"><button>Accept</button><button>Snooze</button></span></li>
  <li><b class="mk-rank">5</b><div><b>Elena Rossi</b> · Lakeside Advisory<br><span>No engagement in 120 days; previously high potential</span></div><span class="mk-p info">Low</span><span class="mk-btns"><button>Accept</button><button>Snooze</button></span></li>
 </ol>
</div>"""

def _spark(pts):
    return f'<svg viewBox="0 0 300 60" preserveAspectRatio="none" class="mk-spk" aria-hidden="true"><polyline points="{pts}"/></svg>'

MOCK_DASH = f"""
<div class="mk" aria-label="Illustrative manager dashboard mockup">
 <div class="mk-top"><span class="mk-app">AEF Sales</span><span class="mk-tabs"><span>Home</span><span>Advisors</span><span>Firms</span><b>Dashboards</b></span></div>
 <div class="mk-dash">
  <div class="mk-card"><div class="mk-ch">Active advisors</div><b class="mk-big">412</b> <span class="mk-p ok">▲ 6% vs prior quarter</span>{_spark("0,44 30,42 60,45 90,40 120,41 150,36 180,37 210,33 240,30 270,28 300,22")}<p class="mk-note">412 advisors placed business this quarter, above the range of the last four quarters.</p></div>
  <div class="mk-card"><div class="mk-ch">Application completion</div><b class="mk-big">58%</b> <span class="mk-p bad">▼ 7 pts</span>{_spark("0,22 30,24 60,20 90,25 120,23 150,27 180,30 210,29 240,34 270,38 300,41")}<p class="mk-note">Completion fell below the usual 62–70% range; 23 applications started but not submitted.</p></div>
  <div class="mk-card"><div class="mk-ch">Opportunity → Investment Account</div><b class="mk-big">37%</b> <span class="mk-p mute">no change</span>{_spark("0,30 30,31 60,29 90,30 120,32 150,30 180,29 210,31 240,30 270,30 300,30")}<p class="mk-note">Stable; most stalls are at the Donor Fund stage.</p></div>
  <div class="mk-card mk-wide"><div class="mk-ch">Advisors by segment</div>
   <div class="mk-seg"><span>Midwest</span><div><i class="a" style="width:28%"></i><i class="b" style="width:34%"></i><i class="c" style="width:22%"></i><i class="d" style="width:16%"></i></div></div>
   <div class="mk-seg"><span>Northeast</span><div><i class="a" style="width:22%"></i><i class="b" style="width:38%"></i><i class="c" style="width:18%"></i><i class="d" style="width:22%"></i></div></div>
   <div class="mk-seg"><span>West</span><div><i class="a" style="width:31%"></i><i class="b" style="width:29%"></i><i class="c" style="width:25%"></i><i class="d" style="width:15%"></i></div></div>
   <p class="mk-key"><i class="a"></i>High potential <i class="b"></i>Growing <i class="c"></i>Declining <i class="d"></i>Dormant</p></div>
  <div class="mk-card mk-wide"><div class="mk-ch">Lifecycle funnel and stalls</div>
   <div class="mk-fun"><div style="width:100%"><span>Opportunities</span><b>240</b><em>12 stalled</em></div><div style="width:72%"><span>Applications</span><b>173</b><em>23 not submitted</em></div><div style="width:55%"><span>Donor Funds</span><b>132</b><em>7 delayed</em></div><div style="width:37%"><span>Investment Accounts</span><b>89</b></div></div></div>
 </div>
</div>"""

def ui_section_body(t, ul, table):
    return (UI_INTRO
        + "<h3>7A.1 What the reference UI shows and how AEF adapts it</h3>" + table(["Pattern in the Salesforce demo", "AEF adaptation", "Use cases"], PATTERNS)
        + "<h3>7A.2 Design principles</h3>" + ul(PRINCIPLES)
        + "<h3>7A.3 Screen inventory</h3>" + table(["ID", "Screen", "Users", "Purpose", "Use cases", "Salesforce surface"], SCREENS)
        + '<h3>7A.4 Advisor 360 page (SCR-01)</h3><p class="mk-lbl">Illustrative mockup · fictional advisor and figures · not a final design. Tabs, channel filters, Next Best Action buttons and Agentforce prompts are clickable.</p>'
        + MOCK_ADVISOR
        + table(["ID", "Component", "Shows", "Data from", "Use case", "Build option"], ADV_COMPONENTS)
        + '<h3>7A.5 Today page (SCR-02)</h3><p class="mk-lbl">Illustrative mockup · fictional data.</p>' + MOCK_TODAY
        + '<h3>7A.6 Manager dashboard (SCR-04)</h3><p class="mk-lbl">Illustrative mockup · fictional figures and ranges. Narrative notes follow the reference demo\'s "above the expected range" style.</p>' + MOCK_DASH
        + "<h3>7A.7 Components for the other screens</h3>" + table(["ID", "Screen", "Component", "Shows", "Use case"], OTHER_COMPONENTS)
        + "<h3>7A.8 Use case to UI traceability</h3>" + table(["Use case", "Screens", "Components"], TRACE)
        + "<h3>7A.9 Non-functional UI requirements</h3>" + ul(NFR)
        + "<h3>7A.10 Build approach options (for architecture stage)</h3>" + table(["Option", "Strengths", "Limitations", "Proposed use"], BUILD_OPTIONS)
        + "<h3>7A.11 UI questions to validate</h3>" + ul(UI_QUESTIONS, True))
