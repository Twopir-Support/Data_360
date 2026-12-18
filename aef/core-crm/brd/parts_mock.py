# -*- coding: utf-8 -*-
"""Section 7A: clickable illustrative mock-ups per cloud (SCR-C ids from FOUNDATION-CORE)."""
from common import L, DEMO

BAN = '<span class="demo">Illustrative · sample data, not AEF\'s live Salesforce · reference design</span>'

def ill(scr, uc, route):
    return (f'<p class="ill"><span class="pill">Illustrative</span> {scr} · supports {uc}. A requirement mock-up, not a final design. '
            f'{DEMO(route, "Open the full screen in the demo")}</p>')

def tabs(prefix, label, items):
    t = ''.join(f'<button type="button" role="tab" id="t-{prefix}{n}" aria-controls="{prefix}{n}" aria-selected="{"true" if n == 0 else "false"}" tabindex="{0 if n == 0 else -1}">{name}</button>' for n, (name, _) in enumerate(items))
    p = ''.join(f'<div class="panel" role="tabpanel" id="{prefix}{n}" aria-labelledby="t-{prefix}{n}" {"" if n == 0 else "hidden"}>{c}</div>' for n, (_, c) in enumerate(items))
    return f'<div class="tabs" role="tablist" aria-label="{label}">{t}</div>{p}'

def path(steps, cur, pid):
    lis = ''.join(f'<li class="{"d" if i < cur else ("c" if i == cur else "")}">{s}</li>' for i, s in enumerate(steps))
    return f'<ol class="path" id="{pid}">{lis}</ol>'

def section(sid, cloud, concl, reqs, items):
    req = ''.join(f'<li>{r}</li>' for r in reqs)
    return (f'<section class="s" id="{sid}" data-n="7A" data-t="UI and UX requirements · {cloud}"><h2><span class="n">7A</span>UI and UX requirements · {cloud}</h2>'
            f'<p class="concl">{concl}</p><ul>{req}</ul>' + tabs(sid + '-m', f'{cloud} screen mock-ups', items) + '</section>')

# ------------------------------ SALES ------------------------------
rm_home = ill('SCR-C01 RM Home', 'UC-S2, UC-S1', 'home') + f'''<div class="mk">
<div class="bar"><b>AEF Sales · Home</b><span>Tom Reyes · Relationship Manager</span>{BAN}</div>
<div class="cols"><div>
<div class="box"><div class="kpis">
<div class="kpi"><b>$7.5M</b><span>My open pipeline · 4 opportunities</span></div>
<div class="kpi"><b>12</b><span>Stuck applications in my firms</span></div>
<div class="kpi"><b>1</b><span>Firm flag · Keystone Financial Group (6 stuck)</span></div></div></div>
<div class="box" style="margin-top:10px"><h5>Stuck applications (idle 2+ days) <button type="button" class="btn sm" id="rh-filter" aria-pressed="false">Show stalled only (7+ days)</button></h5>
<div class="tbl" style="margin:0"><table id="rh-tbl"><thead><tr><th>Application</th><th>Advisor · firm</th><th>Step and missing item</th><th>Idle</th><th>Act</th></tr></thead><tbody>
<tr data-days="3"><td><b>DAP-2026-04471</b><br>Chen Family Foundation<br><span class="small">Opportunity: Year-end DAF · new client · $1.2M · Proposal</span></td><td>Sarah Chen · Lakeside Wealth Partners</td><td>Step 2 of 4 · Investment Policy Statement</td><td><span class="pill wait">3 days</span></td><td><button type="button" class="btn sm" data-log>Log call</button></td></tr>
<tr data-days="5"><td><b>DAP-2026-04452</b><br>Ng Family Giving</td><td>Grace Liu · Keystone Financial Group</td><td>Step 3 of 4 · successor designation</td><td><span class="pill wait">5 days</span></td><td><button type="button" class="btn sm" data-log>Log call</button></td></tr>
<tr data-days="6"><td><b>DAP-2026-04440</b><br>Rivera Legacy DAF</td><td>Omar Haddad · Northbridge Wealth</td><td>Step 1 of 4 · securities transfer form</td><td><span class="pill wait">6 days</span></td><td><button type="button" class="btn sm" data-log>Log call</button></td></tr>
</tbody></table></div><p class="small" id="rh-msg" aria-live="polite">Showing 3 of 12 · 9 more in Keystone, Northbridge and Lakeside. Stalled applications (7+ days) become exception cases for Advisor Service.</p></div>
</div><div>
<div class="box"><h5>My tasks</h5><ul id="rh-tasks" style="margin:0;padding-left:18px"><li>Call Sarah Chen about the IPS step · DAP-2026-04471 · created by the daily stuck check (one task per application)</li></ul></div>
<div class="box" style="margin-top:10px"><h5>Key deals</h5><p style="margin:0">Year-end DAF · new client · $1.2M · close Dec 31 2026<br>Liquidity event DAF · Bell · $3.5M · close Jan 31 2027</p></div>
</div></div></div>'''

adv = ill('SCR-C02 Advisor record · Sarah Chen', 'UC-S1', 'contact_sarah') + f'''<div class="mk">
<div class="bar"><b>Contact · Sarah Chen</b><span>Senior Wealth Advisor · Lakeside Wealth Partners</span>{BAN}</div>
<div class="hl"><span><b>CRD</b> 5512047</span><span><b>Partner Gateway</b> PG-118204</span><span><b>Gateway access</b> <span class="pill ok">Active</span></span><span><b>Owner</b> Tom Reyes</span>
<span class="acts"><button type="button" class="btn sm">Log a call</button> <button type="button" class="btn sm">New opportunity</button></span></div>
<div class="cols"><div>
<div class="box"><h5>Firm relationships</h5><table><thead><tr><th>Firm</th><th>Role</th><th>Type</th><th>Dates</th></tr></thead><tbody>
<tr><td>Lakeside Wealth Partners</td><td>Advisor</td><td>Primary (direct)</td><td>Current</td></tr>
<tr><td>Lakeside WP · Akron branch</td><td>Advisor</td><td>Branch</td><td>Current</td></tr></tbody></table>
<p class="small" style="margin:6px 0 0">History is kept: ended relationships stay with an end date (UCS1-BR-01).</p></div>
<div class="box" style="margin-top:10px"><h5>Relationship at a glance</h5><div class="kpis">
<div class="kpi"><b>11</b><span>Donor funds advised</span></div><div class="kpi"><b>$18.4M</b><span>Fund assets advised</span></div>
<div class="kpi"><b>2</b><span>Open opportunities · $3.6M</span></div><div class="kpi"><b>1</b><span>Open case · 00031207</span></div></div>
<p class="small" style="margin:6px 0 0">Application DAP-2026-04471 · stuck 3 days · step 2 of 4</p></div>
</div><div>
<div class="box"><h5>Data 360 enhancement</h5><label class="sw"><input type="checkbox" id="d360" checked> Data 360 live in this org</label>
<div id="prio" style="margin-top:8px"><div style="display:flex;gap:12px;align-items:center"><span class="score">72</span><span><b>Priority score</b><br><span class="small">Top reasons: application stuck at IPS step · IPS guide viewed · no RM contact in 22 days</span></span></div></div>
<p class="small" id="prio-off" hidden>Data 360 is not live, so the priority section is hidden rather than shown blank (UCS1-BR-04).</p></div>
<div class="box" style="margin-top:10px"><h5>Activity timeline</h5><ul style="margin:0;padding-left:18px"><li>Upcoming: call about the IPS step (task)</li><li>Email: Giving Season campaign clicked (Pardot)</li><li>Partner Gateway: application saved at step 2</li></ul></div>
</div></div></div>'''

opp = ill('SCR-C04 Opportunity with Path · SCR-C05 Donor Application', 'UC-S2', 'opportunity_o1') + f'''<div class="mk">
<div class="bar"><b>Opportunity · Year-end DAF · new client</b><span>Sarah Chen · Lakeside Wealth Partners · $1.2M · close Dec 31 2026</span>{BAN}</div>
<div style="padding:12px">{path(['Prospecting', 'Qualification', 'Needs Analysis', 'Proposal', 'Negotiation', 'Closed'], 3, 'op-path')}
<div class="guide"><b>Key fields</b> Amount $1.2M · Type New Donor Fund · Next step "Finish Investment Policy Statement" · Donor application DAP-2026-04471<br><b>Guidance for success</b> Help the advisor finish the application; the deal can close as won only once the application is Submitted (UCS2-BR-05).</div>
<p><button type="button" class="btn pri" id="op-won">Mark stage as Closed Won</button></p>
<div class="err" id="op-err" role="alert" hidden></div>
<div class="box" style="margin-top:10px"><h5>Donor Application · DAP-2026-04471 · Chen Family Foundation</h5>
{path(['Donor and fund details', 'Investment Policy Statement', 'Successors and grant preferences', 'Review and submit'], 1, 'ap-path')}
<p style="margin:6px 0">Status <b id="ap-st">In Progress</b> · Stuck status <span class="pill wait" id="ap-stuck">Stuck · 3 days</span> · Missing item <b id="ap-miss">Investment Policy Statement</b></p>
<button type="button" class="btn" id="ap-sub">Simulate: advisor completes and submits on Partner Gateway</button></div>
</div></div>'''

PI = [('Year-end DAF · new client', 'Sarah Chen · Lakeside', 'Tom', 'Proposal', 1.2, 'Dec 31 2026', 'Best Case', ''),
      ('Liquidity event DAF · Bell', 'Marcus Bell · Keystone', 'Tom', 'Needs Analysis', 3.5, 'Jan 31 2027', 'Pipeline', ''),
      ('Foundation transfer', 'Priya Raman · Harbor Trust', 'Ana', 'Negotiation', 6.0, 'Dec 20 2026', 'Commit', 'Closes within 2 days'),
      ('Annual giving program', 'Daniel Ortiz · Northbridge', 'Tom', 'Qualification', 0.4, 'Feb 28 2027', 'Pipeline', ''),
      ('Client DAF bundle', 'James Wu · Summit Ridge', 'Ana', 'Proposal', 0.9, 'Dec 31 2026', 'Best Case', 'Proposal 41 days, no activity'),
      ('Business-owner liquidity event', 'Sarah Chen · Lakeside', 'Tom', 'Needs Analysis', 2.4, 'Mar 31 2027', 'Pipeline', '')]
pirows = ''.join(f'<tr data-rm="{rm}" data-amt="{a}" data-flag="{1 if f else 0}"><td><b>{n}</b></td><td>{adv_}</td><td>{"Tom Reyes" if rm == "Tom" else "Ana Patel"}</td><td>{st}</td><td>${a:.1f}M</td><td>{c}</td><td>{fc}</td><td>{f"<span class=\'pill hot\'>{f}</span>" if f else ""}</td></tr>' for n, adv_, rm, st, a, c, fc, f in PI)
pipe = ill('SCR-C06 Pipeline Inspection', 'UC-S3', 'pipeline') + f'''<div class="mk">
<div class="bar"><b>Opportunities · Pipeline Inspection</b><span>Ravi Menon · Head of Sales · My team</span>{BAN}</div>
<div style="padding:12px"><div class="seg" role="group" aria-label="Filter pipeline"><button type="button" class="btn sm on" data-pi="all">All team</button><button type="button" class="btn sm" data-pi="Tom">Tom Reyes</button><button type="button" class="btn sm" data-pi="Ana">Ana Patel</button><button type="button" class="btn sm" data-pi="flag">Flagged</button></div>
<div class="kpis" style="margin:10px 0"><div class="kpi"><b id="pi-tot">$14.4M</b><span>Open pipeline</span></div><div class="kpi"><b id="pi-n">6</b><span>Open opportunities</span></div><div class="kpi"><b>2</b><span>Flagged deals</span></div></div>
<div class="tbl" style="margin:0"><table id="pi-tbl"><thead><tr><th>Opportunity</th><th>Advisor · firm</th><th>Owner</th><th>Stage</th><th>Amount</th><th>Close</th><th>Forecast category</th><th>Flag</th></tr></thead><tbody>{pirows}</tbody></table></div>
<p class="small">Forecast category comes from stage (UCS3-BR-02). Flags: Proposal with no activity for 30 days (UCS3-BR-04), close date within 2 days. Needs historical trending on Opportunity ({L('pi', 'Pipeline Inspection')}).</p></div></div>'''

fcst = ill('SCR-C07 Forecasts · SCR-C23 Slack digest', 'UC-S3', 'forecasts') + f'''<div class="mk">
<div class="bar"><b>Forecasts · Opportunity Amount by close month</b><span>Ravi Menon</span>{BAN}</div>
<div style="padding:12px"><div class="seg" role="group" aria-label="Forecast period"><button type="button" class="btn sm on" data-fq="q4">Q4 2026</button><button type="button" class="btn sm" data-fq="q1">Q1 2027</button></div>
<div class="tbl" style="margin:10px 0 0"><table><thead><tr><th>Relationship manager</th><th>Quota (illustrative)</th><th>Closed</th><th>Commit</th><th>Best Case</th><th>Pipeline</th></tr></thead><tbody id="fc-body"></tbody></table></div>
<p class="small">Q4 2026: Commit $6.0M (Foundation transfer), Best Case $2.1M (Year-end DAF · new client, Client DAF bundle), Closed $0 (Patel Giving Fund closed in Q3). Quotas are placeholders until AEF confirms them.</p>
<div class="slackmini"><b>#aef-sales-leadership</b> · Weekly pipeline digest (Flow, Mondays 07:30 ET)<br>Team pipeline $14.4M across 6 open opportunities. Flags: Client DAF bundle in Proposal 41 days without activity; Foundation transfer closes Dec 20. Stuck applications: 23 (Harbor Trust 9). <span class="small">No donor details are posted.</span></div>
</div></div>'''

SALES_MOCK = section('s7a-sales', 'Sales', 'Five clickable screens show how RMs and the Head of Sales work: Home with stuck applications, the advisor page, opportunity and application Paths, Pipeline Inspection and Forecasts.', [
  'Every Sales screen opens in the AEF Sales app; RM Home and Sales Leadership Home are separate Home pages by profile. @P@',
  'Stuck applications always show the missing item and idle days, and link to the opportunity they block. @P@',
  'Sections that depend on Data 360 hide when it is not live; they never show empty boxes. @P@',
  'Blocking rules (Closed Won gate) explain themselves in plain language on the page. @P@',
  'Screens follow the Lightning Design System and pass WCAG 2.2 AA contrast and keyboard checks. @R@'],
  [('SCR-C01 RM Home', rm_home), ('SCR-C02 Advisor', adv), ('SCR-C04/05 Path', opp), ('SCR-C06 Pipeline', pipe), ('SCR-C07 Forecasts', fcst)])

# ------------------------------ SERVICE ------------------------------
console = ill('SCR-C09 Service Console with Omni-Channel', 'UC-V1', 'console') + f'''<div class="mk">
<div class="bar"><b>AEF Service Console</b><span>Lena Park · Advisor Service</span>{BAN}</div>
<div class="cols"><div>
<div class="box"><h5>Workspace</h5><div id="cs-ws"><p class="small" style="margin:0">No case open. Set your status to Available – Cases to receive work.</p></div></div>
<div class="box" style="margin-top:10px"><h5>Queues</h5><table><tbody>
<tr><td>Advisor Service</td><td>00031207 Help with Investment Policy Statement</td></tr>
<tr><td>Application Operations</td><td>00031215 Harbor Trust · 9 applications · 00031216</td></tr>
<tr><td>Application Paperwork skill</td><td>00031211 Successor designation question (email)</td></tr></tbody></table></div>
</div><div class="box omni"><h5>Omni-Channel</h5>
<label for="omni-st" class="small">Presence status</label>
<select id="omni-st"><option>Away</option><option>Available – Cases</option><option>Busy</option></select>
<p class="small" style="margin:6px 0">Capacity 6 cases · skills: Investment Policy, Application Paperwork</p>
<div id="omni-work" hidden><div class="work"><b>00031207</b> · Investment Policy<br>Sarah Chen · Lakeside Wealth Partners<br><span class="small">Entitlement: Advisor Service – Standard · routed by skill</span><br>
<button type="button" class="btn pri sm" id="omni-acc">Accept</button> <button type="button" class="btn sm" id="omni-dec">Decline</button></div></div>
<p class="small" id="omni-msg" aria-live="polite"></p></div></div></div>'''

case = ill('SCR-C10 Case 00031207 · SCR-C13 guided flow', 'UC-V1, UC-V3', 'case_c1') + f'''<div class="mk">
<div class="bar"><b>Case 00031207 · Help with Investment Policy Statement</b><span>Sarah Chen · Lakeside · DAP-2026-04471 · Owner Lena Park</span>{BAN}</div>
<div class="cols"><div>
<div class="box"><h5>Milestones · Advisor Service – Standard</h5>
<div class="ms ok"><b>First Response</b><span>Met in 1 h 12 m</span></div>
<div class="ms"><b>Resolution</b><span>Due in 2 business days</span></div></div>
<div class="box" style="margin-top:10px"><h5>Resolve Document Issue (guided flow)</h5><div id="fl">
<div class="fls" data-s="0"><p><b>Step 1 of 3 · Confirm the missing item</b></p><p>Application DAP-2026-04471 · step 2 of 4 · missing: Investment Policy Statement</p><button type="button" class="btn pri sm" data-fl="1">Next</button></div>
<div class="fls" data-s="1" hidden><p><b>Step 2 of 3 · What was done</b></p><label><input type="radio" name="fla" checked> Walked the advisor through the IPS step</label><br><label><input type="radio" name="fla"> Requested a signature page</label><p><button type="button" class="btn pri sm" data-fl="2">Next</button></p></div>
<div class="fls" data-s="2" hidden><p><b>Step 3 of 3 · Resolution and follow-up</b></p><label for="fl-r">Resolution reason (required)</label><br><select id="fl-r"><option value="">Choose…</option><option>Guided advisor to complete the IPS step</option><option>Answered with article</option></select><p class="small">Follow-up task: check DAP-2026-04471 in 1 business day.</p><button type="button" class="btn pri sm" id="fl-done" disabled>Finish</button></div>
<p class="small" id="fl-msg" aria-live="polite"></p></div></div>
</div><div>
<div class="box"><h5>Actions &amp; Recommendations</h5><ul style="margin:0;padding-left:18px"><li>Resolve Document Issue (flow)</li><li>MAC-01 Send IPS help article (macro)</li></ul></div>
<div class="box" style="margin-top:10px"><h5>Knowledge · suggested</h5><p style="margin:0 0 6px">KA-01 Completing the Investment Policy Statement step</p><button type="button" class="btn sm" id="kn-att">Attach to case</button><p class="small" id="kn-msg" aria-live="polite"></p></div>
<div class="box" style="margin-top:10px"><h5>Feed visibility</h5><p class="small" style="margin:0">Internal comments: internal users only. Public replies show on Partner Gateway (UCV1-BR-04).</p></div>
</div></div></div>'''

exc = ill('SCR-C11 Parent case 00031215 · SCR-C23 Slack #aef-app-ops', 'UC-V2', 'case_c2') + f'''<div class="mk">
<div class="bar"><b>Case 00031215 · Harbor Trust · 9 applications awaiting trust officer signature pages</b><span>Application Exception · Owner Lena Park</span>{BAN}</div>
<div class="warnbar">First Response milestone warning · Application Exception entitlement (same business day)</div>
<div class="cols"><div>
<div class="box"><h5>Child exception cases (9)</h5><table><tbody>
<tr><td>00031216</td><td>Exception · DAP-2026-04463 trust officer signature page</td><td>Kevin Doyle</td></tr>
<tr><td colspan="3" class="small">8 more child cases at Harbor Trust Private Client (not individual records in the demo)</td></tr></tbody></table></div>
<div class="box" style="margin-top:10px"><h5>Post swarm request to Slack</h5><p class="small" style="margin:0 0 6px">Preview (application numbers and issue type only, UCV2-BR-04):</p>
<p class="quote" id="sw-text">Swarm request · Harbor Trust Private Client · 9 applications · issue: Firm paperwork (trust officer signature page) · parent case 00031215 · first application DAP-2026-04463</p>
<button type="button" class="btn pri sm" id="sw-post">Post to #aef-app-ops</button></div>
</div><div class="box" style="padding:0"><div class="slackmini" style="margin:0;border:0"><b>#aef-app-ops</b></div><div id="sw-feed" class="chat" aria-live="polite"><div class="bub">No new posts.</div></div></div></div></div>'''

ARTS = [('KA-01', 'Completing the Investment Policy Statement step', 'Investment Policy', 'Internal, Partner'),
        ('KA-02', 'Trust officer signature page for bank trust advisors', 'Applications', 'Internal, Partner'),
        ('KA-03', 'Transferring appreciated securities to a new donor-advised fund', 'Securities Transfers', 'Internal, Partner'),
        ('KA-04', 'Checking the status of a grant recommendation', 'Grants', 'Internal, Partner')]
krows = ''.join(f'<tr><td>{i}</td><td><b>{t}</b></td><td>{c}</td><td>{ch}</td><td>Advisor Service · review in 12 months</td></tr>' for i, t, c, ch in ARTS)
know = ill('SCR-C13 Knowledge', 'UC-V3', 'knowledge') + f'''<div class="mk">
<div class="bar"><b>Knowledge · Advisor FAQ</b><span>Lena Park · Knowledge author permission</span>{BAN}</div>
<div style="padding:12px"><label for="kn-q" class="small">Search articles</label><br><input id="kn-q" type="search" placeholder="e.g. signature" autocomplete="off">
<div class="tbl"><table id="kn-tbl"><thead><tr><th>ID</th><th>Title</th><th>Data category</th><th>Channels</th><th>Owner and review</th></tr></thead><tbody>{krows}</tbody></table></div>
<p class="small">Article text is illustrative; AEF policy specifics are To Be Validated. Partner channel only after Compliance approval (UCV3-BR-01, UCV3-BR-02).</p></div></div>'''

cc = ill('SCR-C12 Command Center for Service · SCR-C14 dashboard', 'UC-V1, UC-V2, UC-V3', 'supervisor') + f'''<div class="mk">
<div class="bar"><b>Command Center for Service (formerly Omni Supervisor)</b><span>AEF Advisor Service lead</span>{BAN}</div>
<div class="cols"><div>
<div class="box"><h5>Specialists</h5><table><thead><tr><th>Specialist</th><th>Presence</th><th>Work</th></tr></thead><tbody><tr><td>Lena Park</td><td><span class="pill ok">Available – Cases</span></td><td id="cc-load">00031207, 00031215 (+ child 00031216)</td></tr></tbody></table></div>
<div class="box" style="margin-top:10px"><h5>Queue backlog</h5><table><tbody><tr><td>Application Paperwork</td><td>00031211 Successor designation question</td><td><button type="button" class="btn sm" id="cc-as">Assign to Lena Park</button></td></tr></tbody></table><p class="small" id="cc-msg" aria-live="polite">Rule: nothing waits unassigned more than 30 minutes in business hours (UCV1-BR-02).</p></div>
</div><div class="box"><h5>Advisor Service Overview (DB-V01)</h5><p class="small" style="margin:0 0 6px">Components; values come from live data once measured.</p><ul style="margin:0;padding-left:18px"><li>Cases by request type</li><li>SLA compliance % (milestones met)</li><li>First-response time</li><li>Open exceptions by firm (demo: Harbor Trust, 1 parent, 9 children)</li></ul></div></div></div>'''

SERVICE_MOCK = section('s7a-service', 'Service', 'Five clickable screens show Lena\'s day in the AEF Service Console: Omni-Channel work arriving, a case with milestones and a guided flow, the Harbor Trust exception with its Slack swarm, Knowledge and the lead\'s Command Center.', [
  'The AEF Service Console opens cases as workspace tabs with the advisor, application and entitlement alongside (' + L('console', 'Service Console') + '). @P@',
  'Omni-Channel sits in the utility bar with Macros and History; keep utilities to ten or fewer (' + L('util', 'utility bar') + '). @K@',
  'Milestones show time remaining in business hours; warnings are visible before a breach. @P@',
  'Every Slack post shows a preview of exactly what will be posted before it is sent. @P@',
  'Internal-only information is visibly marked as such. @P@'],
  [('SCR-C09 Console', console), ('SCR-C10 Case', case), ('SCR-C11 Exception', exc), ('SCR-C13 Knowledge', know), ('SCR-C12 Command Center', cc)])

# ------------------------------ EXPERIENCE ------------------------------
GWNAV = '<nav class="gwnav" aria-label="Partner Gateway (illustrative)"><span>Home</span><span>My Applications</span><span>Help Center</span><span>My Cases</span><span>Contact AEF</span></nav>'
gw_app = ill('SCR-C15 Gateway Home · SCR-C16 My Applications and upload', 'UC-X1', 'gw-app_a1') + f'''<div class="mk gw">
<div class="bar"><b>Partner Gateway</b><span>Signed in as Sarah Chen · Lakeside Wealth Partners</span>{BAN}</div>{GWNAV}
<div class="cols"><div class="box"><h5>DAP-2026-04471 · Chen Family Foundation</h5>
<ol class="steps" id="gw-steps"><li class="d">Donor and fund details</li><li class="c">Investment Policy Statement</li><li>Successors and grant preferences</li><li>Review and submit</li></ol>
<p>Status <b id="gw-st">In progress · step 2 of 4 · Investment Policy Statement needed</b></p>
<h5>Upload document</h5><p class="small" style="margin:0 0 6px">PDF, JPG or PNG, up to 25 MB (UCX1-BR-02). Choose a sample file:</p>
<button type="button" class="btn sm" data-up="IPS-notes.docx" data-ok="0">IPS-notes.docx · 1.1 MB</button>
<button type="button" class="btn pri sm" data-up="IPS-Chen-Family-Foundation.pdf" data-ok="1">IPS-Chen-Family-Foundation.pdf · 2.1 MB</button>
<p class="small" id="gw-up-msg" role="status"></p></div>
<div class="box"><h5>My applications</h5><table><tbody><tr><td>DAP-2026-04471</td><td>Chen Family Foundation</td><td><span class="pill wait" id="gw-pill">In progress</span></td></tr></tbody></table>
<p class="small">You see only applications where you are the advisor of record (UCX1-BR-01).</p><h5>Notifications</h5><ul id="gw-notes" style="margin:0;padding-left:18px"><li>Your application is waiting for the Investment Policy Statement.</li></ul></div></div></div>'''

ARTX = {'KA-01': 'Completing the Investment Policy Statement step', 'KA-02': 'Trust officer signature page for bank trust advisors',
        'KA-03': 'Transferring appreciated securities to a new donor-advised fund', 'KA-04': 'Checking the status of a grant recommendation'}
hlist = ''.join(f'<li><button type="button" class="lnk" data-art="{k}">{v}</button></li>' for k, v in ARTX.items())
gw_help = ill('SCR-C17 Help Center and article', 'UC-X2', 'gw-help') + f'''<div class="mk gw">
<div class="bar"><b>Partner Gateway · Help Center</b><span>Sarah Chen</span>{BAN}</div>{GWNAV}
<div class="cols"><div class="box"><label for="hc-q"><b>Search help</b></label><br><input id="hc-q" type="search" value="" placeholder="Try: investment policy" autocomplete="off">
<ul id="hc-list" class="hcl">{hlist}</ul><p class="small">Topics: Applications · Investment Policy · Successors · Securities Transfers · Grants. Partner channel articles only.</p></div>
<div class="box" id="hc-art"><h5>Article</h5><p class="small">Choose an article. Article text is illustrative; AEF policy specifics are To Be Validated.</p></div></div></div>'''

gw_contact = ill('SCR-C18 Contact AEF', 'UC-X2, UC-V1', 'gw-contact') + f'''<div class="mk gw">
<div class="bar"><b>Partner Gateway · Contact AEF</b><span>Sarah Chen</span>{BAN}</div>{GWNAV}
<div class="cols"><div class="box"><form id="ca-form" novalidate>
<label for="ca-type">Request type</label><br><select id="ca-type"><option>Investment Policy</option><option>Application Paperwork</option><option>Fund Servicing</option><option>Grants</option><option>Access</option></select><br>
<label for="ca-app">Application (optional, yours only)</label><br><select id="ca-app"><option>DAP-2026-04471 · Chen Family Foundation</option><option value="">None</option></select><br>
<label for="ca-sub">Subject</label><br><input id="ca-sub" type="text" value="" placeholder="Type: Help with Investment Policy Statement" autocomplete="off"><br>
<p><button type="submit" class="btn pri">Submit</button></p></form><p class="small" id="ca-msg" role="status"></p></div>
<div class="box"><h5>Suggested articles</h5><div id="ca-sug"><p class="small">Suggestions appear as you type (UCX2-BR-01).</p></div></div></div></div>'''

gw_cases = ill('SCR-C19 My Cases', 'UC-X2', 'gw-case_c1') + f'''<div class="mk gw">
<div class="bar"><b>Partner Gateway · My Cases</b><span>Sarah Chen</span>{BAN}</div>{GWNAV}
<div class="cols"><div class="box"><h5>00031207 · Help with Investment Policy Statement</h5><p style="margin:0 0 6px">Status <b id="mc-st">In progress</b> · Owner Lena · Opened from Contact AEF</p>
<div id="mc-feed" class="chat" style="padding:0" aria-live="polite"><div class="bub">Lena (AEF): Here is our guide to the Investment Policy Statement step. I can walk you through it today.</div></div>
<label for="mc-c" class="small">Add a public comment</label><br><input id="mc-c" type="text" placeholder="Write a comment" autocomplete="off"> <button type="button" class="btn sm" id="mc-add">Add</button> <button type="button" class="btn sm warn" id="mc-close">Close case</button></div>
<div class="box"><h5>What you see</h5><p class="small" style="margin:0">Status, public comments and the owner\'s first name only. Internal notes are never shown (UCV1-BR-04). A case closed more than 14 days ago cannot be reopened (UCX2-BR-02).</p></div></div></div>'''

gw_firm = ill('SCR-C20 Firm Workspace · SCR-C21 Manage Advisors · SCR-C22 Request Access', 'UC-X3', 'gw-users') + f'''<div class="mk gw">
<div class="bar"><b>Partner Gateway · Firm Workspace</b><span>Signed in as Mark Hollis · Managing Partner · Lakeside firm admin</span>{BAN}</div>{GWNAV}
<div class="cols"><div>
<div class="box"><div class="kpis"><div class="kpi"><b>2</b><span>Lakeside applications stuck</span></div><div class="kpi"><b id="fw-n">9</b><span>Gateway users</span></div><div class="kpi"><b>14</b><span>Advisors at the firm</span></div></div>
<p class="small">Read-only view of Lakeside applications and cases (UCX3-BR-01). Shown to the Firm Admins audience; access itself is enforced by roles and sharing sets.</p></div>
<div class="box" style="margin-top:10px"><h5>Manage advisors</h5><table><thead><tr><th>Advisor</th><th>Access</th><th>Act</th></tr></thead><tbody>
<tr><td>Sarah Chen</td><td><span class="pill ok">Active</span></td><td><button type="button" class="btn sm">Reset access</button></td></tr>
<tr><td>Aisha Khan</td><td><span class="pill wait" id="ak-st">Pending approval</span></td><td><button type="button" class="btn pri sm" id="ak-ok">Approve</button> <button type="button" class="btn sm" disabled aria-describedby="fa-note">Make firm admin</button></td></tr>
<tr><td>Mark Hollis</td><td><span class="pill">Firm admin</span></td><td>—</td></tr></tbody></table>
<p class="small" id="fa-note">Firm-admin rights are granted by AEF only (UCX3-BR-02).</p><p class="small" id="ak-msg" role="status"></p></div>
</div><div class="box"><h5>Request Access (what Aisha saw)</h5><p class="small" style="margin:0 0 6px">CRD number and work email must match an advisor at the firm (UCX3-BR-03).</p>
<button type="button" class="btn sm" data-ra="1">Try a matching request</button> <button type="button" class="btn sm" data-ra="0">Try a non-matching request</button><p class="small" id="ra-msg" role="status"></p></div></div></div>'''

EXP_MOCK = section('s7a-experience', 'Experience', 'Five clickable Partner Gateway screens show the advisor and firm-admin experience: application tracking with upload, the help center, Contact AEF, My Cases and the firm workspace.', [
  'Partner Gateway keeps AEF branding and plain-language status labels that match the application status (UCX1-BR-03). @P@',
  'Every page works on a phone at 390 px, because advisors check status between meetings. @R@',
  'Advisors only ever see their own records; firm admins see their firm\'s, read-only. @P@',
  'Help appears before the contact form, and the form remembers what the advisor already read. @P@',
  'The site is built on the Customer Service (Aura) template; Build Your Own (LWR) is the alternative if the needed components exist there (' + L('tmpl', 'templates') + ', AD-30). @V@'],
  [('SCR-C16 Applications', gw_app), ('SCR-C17 Help Center', gw_help), ('SCR-C18 Contact AEF', gw_contact), ('SCR-C19 My Cases', gw_cases), ('SCR-C20/21 Firm', gw_firm)])
