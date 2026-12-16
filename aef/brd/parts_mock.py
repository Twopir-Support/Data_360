# -*- coding: utf-8 -*-
DEMO = '<span class="demo">Illustrative · sample data, not AEF\'s live Salesforce</span>'

def ill(scr, uc):
    return f'<p class="ill"><span class="pill">Illustrative</span> {scr} · supports {uc}. A requirement mock-up, not a final design.</p>'

record = ill('SCR-01 Advisor (Contact) record page', 'UC-01, UC-02, UC-04, UC-05') + f'''<div class="mk">
<div class="bar"><b>Contact · Maya Brennan, CFP®</b><span>Harborline Wealth Partners · Columbus, OH</span>{DEMO}</div>
<div class="cols"><div>
<div class="box"><h5>Advisor 360 summary (UI-01)</h5><div class="kpis">
<div class="kpi"><b>6</b><span>Funds opened</span></div><div class="kpi"><b>$14.2M</b><span>Fund assets · Snowflake · as of yesterday</span></div>
<div class="kpi"><b>$1.1M</b><span>Contributions, 12 mo</span></div><div class="kpi"><b>3</b><span>Source records unified</span></div></div></div>
<div class="box" style="margin-top:10px"><h5>Application-to-fund funnel (UI-04)</h5><ul class="steps"><li class="d">Started</li><li class="d">Submitted</li><li class="c">Pending custodian paperwork · 9 days</li><li>Under review</li><li>Funded</li></ul></div>
<div class="box" style="margin-top:10px"><h5>Engagement timeline (UI-03)</h5><table><tbody>
<tr><td>2 days ago</td><td>Opened "Stalled application assist" email</td><td>Marketing Cloud Next</td></tr>
<tr><td>6 days ago</td><td>Attended Q4 advisor webinar</td><td>Marketing</td></tr>
<tr><td>12 days ago</td><td>Submitted Okafor Family Giving Fund application</td><td>Partner Gateway</td></tr>
<tr><td>47 days ago</td><td>Meeting with Jordan Ellis</td><td>Sales Cloud</td></tr></tbody></table></div>
</div><div>
<div class="box"><h5>Priority (UI-02)</h5><p style="display:flex;gap:12px;align-items:center;margin:0"><span class="score">86</span><span>1. Application stalled 9 days<br>2. Attended Q4 webinar<br>3. No meeting for 47 days</span></p></div>
<div class="box" style="margin-top:10px"><h5>Related</h5><p style="margin:0">Open cases: 1 · <span class="pill wait">Grant status question</span><br>Journey: <span class="pill">Stalled application assist</span><br>Firm: Harborline Wealth Partners (12 advisors)</p></div>
</div></div></div>'''

worklist = ill('SCR-03 RM Home: priority work list', 'UC-02, UC-03') + f'''<div class="mk">
<div class="bar"><b>Home · Jordan Ellis</b><span>Open recommendations: <b id="wl-open">4</b> of 10 max</span>{DEMO}</div>
<div class="tbl" style="margin:0;border:0"><table id="wl"><thead><tr><th>Advisor</th><th>Priority</th><th>Recommended action and reasons</th><th>Status</th><th>Act</th></tr></thead><tbody>
<tr><td>Maya Brennan<br><span class="small">Harborline Wealth Partners</span></td><td><b>86</b></td><td>Call about the stalled Okafor application · webinar attendee · 47 days since meeting</td><td class="st"><span class="pill hot">New</span></td><td><button class="btn" data-act="done">Done</button> <button class="btn" data-act="dismiss">Dismiss</button></td></tr>
<tr><td>Daniel Ortiz<br><span class="small">Crescent Ridge Advisors</span></td><td><b>78</b></td><td>Invite to a planning session · $4.6M fund assets · engagement up 40%</td><td class="st"><span class="pill">New</span></td><td><button class="btn" data-act="done">Done</button> <button class="btn" data-act="dismiss">Dismiss</button></td></tr>
<tr><td>Lena Fischer<br><span class="small">Bayview Private Wealth</span></td><td><b>71</b></td><td>Resolve open case first · grant-timing complaint</td><td class="st"><span class="pill wait">Resolve first</span></td><td><button class="btn" data-act="done">Done</button> <button class="btn" data-act="dismiss">Dismiss</button></td></tr>
<tr><td>Samuel Greene<br><span class="small">Northgate Family Office</span></td><td><b>64</b></td><td>Re-engage · no new fund in 14 months · opened 2 emails</td><td class="st"><span class="pill">New</span></td><td><button class="btn" data-act="done">Done</button> <button class="btn" data-act="dismiss">Dismiss</button></td></tr>
</tbody></table></div><p class="small" style="padding:0 12px 10px">Try Done or Dismiss: a dismissed item is hidden for 30 days (UC2-BR-04).</p></div>'''

dash = ill('SCR-05 Manager dashboard (Tableau Next)', 'UC-02, UC-03, UC-05') + f'''<div class="mk">
<div class="bar"><b>Advisor growth · East team</b><span>Priya Nair · last 90 days</span>{DEMO}</div>
<div style="padding:12px"><div class="kpis">
<div class="kpi"><b>38</b><span>New funds</span></div><div class="kpi"><b>$21.4M</b><span>New fund assets</span></div>
<div class="kpi"><b>72%</b><span>Recommendations acted on</span></div><div class="kpi"><b>11</b><span>Stalled applications open</span></div></div>
<div class="g2"><div class="box funnel"><h5>Application funnel</h5>
<div class="barrow"><span>Started</span><i style="width:100%"></i><b>64</b></div>
<div class="barrow"><span>Submitted</span><i style="width:78%"></i><b>50</b></div>
<div class="barrow"><span>Paperwork</span><i style="width:61%"></i><b>39</b></div>
<div class="barrow"><span>Funded</span><i style="width:59%"></i><b>38</b></div></div>
<div class="box prio"><h5>Top-100 advisor coverage by RM</h5>
<div class="barrow"><span>Jordan Ellis</span><i style="width:84%"></i><b>84%</b></div>
<div class="barrow"><span>RM B</span><i style="width:67%"></i><b>67%</b></div>
<div class="barrow"><span>RM C</span><i style="width:58%"></i><b>58%</b></div></div></div>
<p class="small">Numbers are invented for illustration. Real baselines are measured before targets are set.</p></div></div>'''

gateway = ill('SCR-08 Partner Gateway application status (advisor view)', 'UC-03, UC-05') + f'''<div class="mk">
<div class="bar"><b>Partner Gateway · My applications</b><span>Signed in as Maya Brennan</span>{DEMO}</div>
<div style="padding:12px"><div class="box"><h5>Okafor Family Giving Fund · Application APP-1042</h5>
<ol class="steps" id="gw-steps"><li class="d">Started</li><li class="d">Submitted</li><li class="c">Custodian paperwork needed</li><li>Under AEF review</li><li>Funded</li></ol>
<p>Status: <b id="gw-st">Waiting for the investment account paperwork from your custodian</b></p>
<button class="btn pri" id="gw-up">Upload document</button> <span class="small">Advisors see only their own applications (UC3-BR-04).</span></div></div></div>'''

console = ill('SCR-09 Service console: advisor case', 'UC-01, UC-02, UC-04') + f'''<div class="mk">
<div class="bar"><b>Service Console · Case 00042817</b><span>Grant status question</span>{DEMO}</div>
<div class="cols"><div class="box"><h5>Case</h5><dl class="kv"><dt>Advisor</dt><dd>Maya Brennan, Harborline Wealth Partners</dd><dt>Status</dt><dd><span class="pill wait" id="cs-st">Open</span></dd><dt>Subject</dt><dd>Grant to a public charity not yet received, 8 business days</dd></dl>
<button class="btn pri" id="cs-res">Resolve case</button></div>
<div class="box"><h5>Advisor context</h5><p style="margin:0">Priority 86 · RM Jordan Ellis<br>Stalled application: Okafor Family Giving Fund<br><span class="small">Shown so service and sales see the same story (CH-07).</span></p></div></div></div>'''

slack = ill('SCR-07 Slack channel #aef-advisor-signals', 'UC-02, UC-03, UC-04') + f'''<div class="mk"><div class="bar"><b>Slack · AEF workspace</b>{DEMO}</div>
<div class="slack"><div class="sb"><div>Channels</div><div class="on"># aef-advisor-signals</div><div># east-team</div><div>Apps</div><div>Relationship Assistant</div></div>
<div><div class="msg"><span class="av bot">SF</span><div><b>Salesforce</b> · 8:02 AM<br>Stalled application: <b>Okafor Family Giving Fund</b> (Maya Brennan, Harborline) · Pending custodian paperwork · 9 days. Task created for @Jordan Ellis. <br><span class="pill">Open record</span> <span class="pill">I\'m on it</span></div></div>
<div class="msg"><span class="av">JE</span><div><b>Jordan Ellis</b> · 8:10 AM<br>On it, calling Maya at 10.</div></div>
<div class="msg"><span class="av bot">AI</span><div><b>Relationship Assistant</b> · 8:30 AM<br>Your top 5 today: Maya Brennan (86), Daniel Ortiz (78), Lena Fischer (71, resolve case first), Samuel Greene (64), Ava Collins (61).</div></div>
<p class="small" style="padding:8px 12px">No donor financial detail in Slack (UC3-BR-05, SEC-10).</p></div></div></div>'''

agent = ill('SCR-06 Agentforce assistant panel', 'UC-04') + f'''<div class="mk"><div class="bar"><b>Relationship Assistant</b><span>Topics: Advisor Insights · Applications & Funds · Follow-up Actions · Service Context</span>{DEMO}</div>
<div class="chat" id="chat" aria-live="polite"><div class="bub">Hi Jordan. Ask about an advisor, or pick a suggestion.<cite>Answers use only data you can access, with sources.</cite></div></div>
<div class="chips"><button data-ask="brief">Meeting brief for Maya</button><button data-ask="stall">What is stalled?</button><button data-ask="draft">Draft follow-up email</button><button data-ask="adv">Investment question (out of scope)</button></div></div>'''

TABS = [('m-rec', 'Advisor record', record), ('m-wl', 'Work list', worklist), ('m-dash', 'Manager dashboard', dash),
        ('m-gw', 'Partner Gateway', gateway), ('m-cs', 'Service console', console), ('m-sl', 'Slack', slack), ('m-ag', 'Agent panel', agent)]

tabs = ''.join(f'<button role="tab" id="t-{i}" aria-controls="{i}" aria-selected="{"true" if n == 0 else "false"}" tabindex="{0 if n == 0 else -1}">{t}</button>' for n, (i, t, _) in enumerate(TABS))
panels = ''.join(f'<div class="panel" role="tabpanel" id="{i}" aria-labelledby="t-{i}"{"" if n == 0 else " hidden"}>{c}</div>' for n, (i, t, c) in enumerate(TABS))

MOCKS = ('<section class="s" id="s7a" data-n="7A" data-t="UI and UX requirements"><h2><span class="n">7A</span>UI and UX requirements</h2>'
 '<p class="concl">Seven illustrative screens show what users should see and do. They fix the requirement, not the pixel design, which the Solution Architecture and demo refine.</p>'
 '<p>Use the tabs or the left and right arrow keys. Buttons respond, so reviewers can test the intended behaviour. Interactive versions of every screen are in the <a href="https://claude.ai/artifact/YMqQ7HoFNbgNxmhVhh5rKs">demo</a>. @P@</p>'
 f'<div class="tabs" role="tablist" aria-label="Illustrative screens">{tabs}</div>{panels}'
 '<h3>UX requirements across screens</h3><ul>'
 '<li>Every metric shows its source and as-of date, and every score its top three reasons. @P@</li>'
 '<li>Empty and error states say what is missing, for example "Fund data not yet available from Snowflake", rather than showing zeros. @P@</li>'
 '<li>Pages load the summary first. Heavier sections load on demand (performance target To Be Validated in architecture). @V@</li>'
 '<li>Screens meet AEF\'s accessibility statement and WCAG 2.1 AA as the working standard. @R@</li></ul></section>')
