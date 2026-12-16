# -*- coding: utf-8 -*-
DEMO = '<span class="demo">Illustrative · sample data, not AEF\'s live Salesforce</span>'

def ill(scr, uc):
    return f'<p class="ill"><span class="pill">Illustrative</span> {scr} · supports {uc}. A requirement mock-up, not a final design.</p>'

def chat(cid, chips, hello):
    c = ''.join(f'<button type="button" data-chat="{cid}" data-ask="{k}">{t}</button>' for k, t in chips)
    return (f'<div class="chat" id="{cid}" aria-live="polite"><div class="bub">{hello}</div></div>'
            f'<div class="chips">{c}</div>')

home = ill('SCR-A01 RM Home with the agent panel', 'UC-A1') + f'''<div class="mk">
<div class="bar"><b>Home · Jordan Ellis</b><span>Agent panel: Advisor Relationship Assistant (AG-01)</span>{DEMO}</div>
<div class="cols"><div>
<div class="box"><h5>Today</h5><table><tbody>
<tr><td><b>Maya Brennan</b> · Harborline Wealth Partners</td><td>Priority 86</td><td><span class="pill hot">Brief ready</span></td></tr>
<tr><td><b>Daniel Ortiz</b> · Crescent Ridge Advisors</td><td>Outreach draft</td><td><span class="pill wait">Approve</span></td></tr>
<tr><td><b>Samuel Greene</b> · Northgate Family Office</td><td>Priority 64</td><td><span class="pill">Re-engage</span></td></tr>
</tbody></table></div>
<div class="box" style="margin-top:10px"><h5>My tasks</h5><ul id="tasks" style="margin:0;padding-left:18px"><li>Call Maya Brennan about APP-1042</li></ul></div>
</div><div class="box" style="padding:0"><h5 style="padding:10px 12px 0">Agentforce · AG-01</h5>
{chat('c1', [('brief', 'Brief me on Maya Brennan'), ('why', 'Why is she priority 86?'), ('log', 'Log my call and remind me Friday'), ('adv', 'Which fund should the Okafors choose?')], 'Hi Jordan. I can prepare briefs, explain priorities, draft follow-ups and log activity. I only use records you can see.')}
</div></div></div>'''

record = ill('SCR-A02 Advisor record with AG-01 actions', 'UC-A1, UC-A4') + f'''<div class="mk">
<div class="bar"><b>Contact · Maya Brennan, CFP®</b><span>Harborline Wealth Partners</span>{DEMO}</div>
<div class="cols"><div>
<div class="box"><h5>Advisor 360 summary (from the Data 360 set)</h5><div class="kpis">
<div class="kpi"><b>6</b><span>Funds opened</span></div><div class="kpi"><b>$14.2M</b><span>Fund assets · as of yesterday</span></div>
<div class="kpi"><b>86</b><span>Priority</span></div><div class="kpi"><b>1</b><span>Open case</span></div></div></div>
<div class="box" style="margin-top:10px"><h5>Agent activity on this advisor</h5><table><tbody id="tl">
<tr><td>Today 08:16</td><td>AG-01 prepared a meeting brief for Jordan</td></tr>
<tr><td>Yesterday</td><td>AG-04 draft outreach rejected by Jordan (already in a journey)</td></tr>
<tr><td>3 days ago</td><td>AG-02 answered a program question on Partner Gateway</td></tr></tbody></table></div>
</div><div class="box"><h5>Quick actions (agent)</h5>
<p><button class="btn pri" type="button" data-chat="c2" data-ask="draft">Draft follow-up</button></p>
<p><button class="btn" type="button" data-chat="c2" data-ask="peer">Compare to firm peers</button></p>
<div class="chat" id="c2" aria-live="polite" style="padding:0"><div class="bub">Pick an action. Drafts open in your email; nothing is sent by the agent.</div></div>
</div></div></div>'''

gateway = ill('SCR-A03 Partner Gateway with the advisor service agent', 'UC-A2') + f'''<div class="mk">
<div class="bar"><b>Partner Gateway · Ask AEF</b><span>Signed in as Maya Brennan</span>{DEMO}</div>
<div class="cols"><div class="box"><h5>APP-1042 · Okafor Family Giving Fund</h5>
<ol class="steps" id="gw-steps"><li class="d">Started</li><li class="d">Submitted</li><li class="c">Custodian paperwork needed</li><li>Under AEF review</li><li>Funded</li></ol>
<p>Status: <b id="gw-st">Custodian account form: signature missing on page 3</b></p>
<button class="btn pri" id="gw-up" type="button">Upload signed page</button></div>
<div class="box" style="padding:0"><h5 style="padding:10px 12px 0">AEF advisor assistant (AI agent) · AG-02</h5>
{chat('c3', [('status', 'What is missing on the Okafor application?'), ('ira', 'Can the Okafors give from their IRA?'), ('other', 'Show me Daniel Ortiz\'s applications'), ('human', 'I\'d like to talk to a person')], 'Hello Maya. I\'m AEF\'s AI assistant. I can check your applications, list missing documents and answer program questions from AEF\'s published policies. You can ask for a person at any time.')}
</div></div></div>'''

console = ill('SCR-A04 Service Console with an escalated agent conversation', 'UC-A2') + f'''<div class="mk">
<div class="bar"><b>Service Console · Omni-Channel</b><span>Lena Fischer, AEF service specialist</span>{DEMO}</div>
<div class="cols"><div class="box"><h5>Incoming hand-off from AG-02</h5><dl class="kv">
<dt>Advisor</dt><dd>Maya Brennan (verified by gateway sign-in)</dd>
<dt>Reason</dt><dd>Advisor asked for a person about a grant-timing question</dd>
<dt>Agent summary</dt><dd>Advisor asked why a $5,000 grant recommended 8 business days ago has not reached the charity. Agent confirmed AEF processes grants typically within 5 to 10 business days and offered a person. Case 00042817 is open on this grant.</dd>
<dt>Status</dt><dd><span class="pill wait" id="cs-st">Waiting</span></dd></dl>
<button class="btn pri" id="cs-acc" type="button">Accept hand-off</button></div>
<div class="box"><h5>Context</h5><p style="margin:0">RM: Jordan Ellis · Priority 86<br>Open application: APP-1042 (stalled 9 days)<br><span class="small">Full transcript attached to the case; RM notified in Slack.</span></p></div></div></div>'''

ops = ill('SCR-A05 Application operations queue with AG-03', 'UC-A3') + f'''<div class="mk">
<div class="bar"><b>Stalled applications · Operations</b><span>Sam Ortega · <b id="opsn">3</b> need action</span>{DEMO}</div>
<div class="tbl" style="margin:0;border:0"><table id="opsq"><thead><tr><th>Application</th><th>Days stalled</th><th>Issue (classified by AG-03)</th><th>Draft</th><th>Act</th></tr></thead><tbody>
<tr><td>APP-1042 · Okafor Family Giving Fund<br><span class="small">Maya Brennan</span></td><td><b>9</b></td><td>Custodian form unsigned, page 3</td><td>Note to advisor ready</td><td><button class="btn pri" data-op="send" type="button">Review and send</button> <button class="btn" data-op="slack" type="button">Swarm in Slack</button></td></tr>
<tr><td>APP-1037 · Lindqvist Legacy Fund<br><span class="small">Daniel Ortiz</span></td><td><b>15</b></td><td>Wrong form version</td><td>Note to advisor ready</td><td><button class="btn pri" data-op="send" type="button">Review and send</button> <button class="btn warn" data-op="esc" type="button">Escalate (over 14 days)</button></td></tr>
<tr><td>APP-1049 · Reyes Family Fund<br><span class="small">Grace Holloway</span></td><td><b>7</b></td><td>Custodian delay, no issue found</td><td>Note to custodian ready</td><td><button class="btn pri" data-op="send" type="button">Review and send</button></td></tr>
</tbody></table></div>
<p class="small" id="opsmsg" style="padding:0 12px 10px" aria-live="polite">Every send, escalation and Slack post asks you to confirm (UCA3-BR-02).</p></div>'''

slack = ill('SCR-A06 Slack with AG-01 and AG-03', 'UC-A1, UC-A3') + f'''<div class="mk"><div class="slack">
<div class="sb"><div><b>AEF</b></div><div class="on"># aef-ops</div><div># aef-advisor-signals</div><div>Agentforce (DM)</div></div>
<div><div class="bar"><b># aef-ops</b>{DEMO}</div>
<div class="msg"><div class="av bot">AG</div><div><b>Application Operations Agent</b> · posted for Sam Ortega<br>Swarm request: <b>APP-1042</b> · unsigned custodian form · day 9. Who has a contact at the custodian? <span class="small">No donor details in Slack (SEC-10).</span></div></div>
<div class="msg"><div class="av">JE</div><div><b>Jordan Ellis</b><br>@Agentforce what else is open for Maya Brennan?</div></div>
<div class="msg"><div class="av bot">AG</div><div><b>Advisor Relationship Assistant</b><br>One open case (grant timing, waiting on a specialist) and APP-1042. Brief and draft follow-up are ready in Salesforce. <span class="small">Sources: case, application · only what you can see.</span></div></div>
</div></div></div>'''

approvals = ill('SCR-A07 Outreach approval queue for AG-04', 'UC-A4') + f'''<div class="mk">
<div class="bar"><b>Outreach approvals · Jordan Ellis</b><span><b id="apn">2</b> waiting</span>{DEMO}</div>
<div style="padding:12px" id="apq">
<div class="box" data-ap><h5>Daniel Ortiz · Crescent Ridge Advisors · SEG-01 (registered 63 days, no fund)</h5>
<p style="margin:0 0 8px">"Daniel, thanks for registering with AEF. Many advisors start with one client who has appreciated stock; the minimum to open a fund is $25,000. Would 20 minutes with me help?"</p>
<p class="small" style="margin:0 0 8px">Consent: valid email consent · No active journey · Touches in 30 days: 0 of 3</p>
<button class="btn pri" type="button" data-ap="ok">Approve and send</button> <button class="btn" type="button" data-ap="edit">Edit</button> <button class="btn warn" type="button" data-ap="no">Reject</button></div>
<div class="box" data-ap style="margin-top:10px"><h5>Samuel Greene · Northgate Family Office · SEG-03 (no new fund in 14 months)</h5>
<p style="margin:0 0 8px">"Samuel, it has been a while. AEF now offers ... (draft continues)"</p>
<p class="small" style="margin:0 0 8px">Consent: valid · No active journey · Touches in 30 days: 1 of 3</p>
<button class="btn pri" type="button" data-ap="ok">Approve and send</button> <button class="btn" type="button" data-ap="edit">Edit</button> <button class="btn warn" type="button" data-ap="no">Reject</button></div>
</div></div>'''

coach = ill('SCR-A08 Manager coaching view with AG-05', 'UC-A5') + f'''<div class="mk">
<div class="bar"><b>Coaching · East team</b><span>Priya Nair</span>{DEMO}</div>
<div class="cols"><div>
<div class="box"><div class="kpis">
<div class="kpi"><b>38</b><span>New funds, 90 days</span></div><div class="kpi"><b>$21.4M</b><span>New fund assets</span></div>
<div class="kpi"><b>11</b><span>Stalled applications</span></div><div class="kpi"><b>4</b><span>At-risk relationships</span></div></div></div>
<div class="box prio" style="margin-top:10px"><h5>Top-100 advisor coverage by RM</h5>
<div class="barrow"><span>Jordan Ellis</span><i style="width:84%"></i><b>84%</b></div>
<div class="barrow"><span>RM B</span><i style="width:67%"></i><b>67%</b></div>
<div class="barrow"><span>RM C</span><i style="width:58%"></i><b>58%</b></div></div>
</div><div class="box" style="padding:0"><h5 style="padding:10px 12px 0">Agentforce · AG-05 Sales Manager Coach</h5>
{chat('c4', [('risk', 'Which relationships are at risk?'), ('one', 'Prepare my 1:1 with Jordan'), ('rank', 'Rank my RMs from best to worst')], 'Hi Priya. I can summarise your team, find at-risk relationships and prepare coaching briefs. I don\'t rate people.')}
</div></div>
<p class="small" style="padding:0 12px 10px">Numbers are invented for illustration; real baselines are measured before targets are set.</p></div>'''

TABS = [('m1', 'SCR-A01 RM Home', home), ('m2', 'SCR-A02 Advisor record', record), ('m3', 'SCR-A03 Partner Gateway', gateway),
        ('m4', 'SCR-A04 Service Console', console), ('m5', 'SCR-A05 Ops queue', ops), ('m6', 'SCR-A06 Slack', slack),
        ('m7', 'SCR-A07 Approvals', approvals), ('m8', 'SCR-A08 Coaching', coach)]

MOCKS = ('<section class="s" id="s7a" data-n="7A" data-t="UI and UX requirements"><h2><span class="n">7A</span>UI and UX requirements</h2>'
 '<p class="concl">Each agent lives where its users already work; these eight clickable mock-ups show the required experience, including guardrails and confirmation steps.</p>'
 '<ul><li>Every agent identifies itself as AI, shows sources and offers a person or an undo where it acts. @P@</li>'
 '<li>Every write shows a confirmation card with exactly what will be saved. @P@</li>'
 '<li>Agent activity appears on the advisor timeline so people see what agents did. @P@</li>'
 '<li>Builder, Testing Center and agent analytics screens are technical and are specified in the Agentforce Solution Architecture (SCR-A09 to SCR-A12). @R@</li></ul>'
 '<div class="tabs" role="tablist" aria-label="Screen mock-ups">'
 + ''.join(f'<button role="tab" id="t-{i}" aria-controls="{i}" aria-selected="{"true" if n == 0 else "false"}" tabindex="{0 if n == 0 else -1}">{t}</button>' for n, (i, t, _) in enumerate(TABS))
 + '</div>'
 + ''.join(f'<div class="panel" role="tabpanel" id="{i}" aria-labelledby="t-{i}" {"" if n == 0 else "hidden"}>{c}</div>' for n, (i, t, c) in enumerate(TABS))
 + '</section>')
