# -*- coding: utf-8 -*-
DEMO = '<span class="demo">Illustrative · sample data, not AEF\'s live Salesforce</span>'

def ill(scr, uc):
    return f'<p class="ill"><span class="pill">Illustrative</span> {scr} · supports {uc}. A requirement mock-up, not a final design.</p>'

def chat(cid, chips, hello):
    c = ''.join(f'<button type="button" data-chat="{cid}" data-ask="{k}">{t}</button>' for k, t in chips)
    return (f'<div class="chat" id="{cid}" aria-live="polite"><div class="bub">{hello}</div></div>'
            f'<div class="chips">{c}</div>')

home = ill('SCR-A01 RM Home with the agent panel', 'UC-A1') + f'''<div class="mk">
<div class="bar"><b>Home · Tom Reyes</b><span>Agent panel: Advisor Relationship Assistant (AG-01)</span>{DEMO}</div>
<div class="cols"><div>
<div class="box"><h5>Today</h5><table><tbody>
<tr><td><b>Sarah Chen</b> · Lakeside Wealth Partners</td><td>High urgency</td><td><span class="pill hot">Brief ready</span></td></tr>
<tr><td><b>Daniel Ortiz</b> · Northbridge Wealth</td><td>Outreach draft</td><td><span class="pill wait">Approve</span></td></tr>
<tr><td><b>Marcus Bell</b> · Keystone Financial Group</td><td>Medium urgency</td><td><span class="pill">Follow up webinar</span></td></tr>
</tbody></table></div>
<div class="box" style="margin-top:10px"><h5>My tasks</h5><ul id="tasks" style="margin:0;padding-left:18px"><li>Call Sarah Chen · application help (DAP-2026-04471)</li></ul></div>
</div><div class="box" style="padding:0"><h5 style="padding:10px 12px 0">Agentforce · AG-01</h5>
{chat('c1', [('brief', 'Prepare a call brief for Sarah Chen'), ('why', 'Why is Sarah a priority?'), ('log', 'Log a call with Sarah: walked through the IPS step'), ('adv', 'Which charity should the Chens support?')], 'Hi Tom. I can prepare briefs, explain priorities, draft follow-ups and log activity. I only use records you can see.')}
</div></div></div>'''

record = ill('SCR-A02 Advisor record with AG-01 actions', 'UC-A1, UC-A4') + f'''<div class="mk">
<div class="bar"><b>Contact · Sarah Chen</b><span>Lakeside Wealth Partners</span>{DEMO}</div>
<div class="cols"><div>
<div class="box"><h5>Advisor 360 summary (from the Data 360 set)</h5><div class="kpis">
<div class="kpi"><b>11</b><span>Donor Funds advised</span></div><div class="kpi"><b>$18.4M</b><span>Fund assets advised · ▲ 8%</span></div>
<div class="kpi"><b>High</b><span>Urgency</span></div><div class="kpi"><b>78%</b><span>Likelihood to fund (30d)</span></div></div></div>
<div class="box" style="margin-top:10px"><h5>Agent activity on this advisor</h5><table><tbody id="tl">
<tr><td>Today 08:16</td><td>AG-01 prepared a call brief for Tom</td></tr>
<tr><td>Yesterday</td><td>Sarah viewed the IPS guide on Partner Gateway (4th time this week)</td></tr>
<tr><td>3 days ago</td><td>AG-02 answered a program question on Partner Gateway</td></tr></tbody></table></div>
</div><div class="box"><h5>Quick actions (agent)</h5>
<p><button class="btn pri" type="button" data-chat="c2" data-ask="draft">Draft follow-up</button></p>
<p><button class="btn" type="button" data-chat="c2" data-ask="peer">Compare to firm peers</button></p>
<div class="chat" id="c2" aria-live="polite" style="padding:0"><div class="bub">Pick an action. Drafts open in your email; nothing is sent by the agent.</div></div>
</div></div></div>'''

gateway = ill('SCR-A03 Partner Gateway with the advisor service agent', 'UC-A2') + f'''<div class="mk">
<div class="bar"><b>Partner Gateway · Ask AEF</b><span>Signed in as Sarah Chen · Lakeside Wealth Partners</span>{DEMO}</div>
<div class="cols"><div class="box"><h5>DAP-2026-04471 · Chen Family Foundation</h5>
<ol class="steps" id="gw-steps"><li class="d">Donor and fund details</li><li class="c">Investment Policy Statement</li><li>Successors and grant preferences</li><li>Review and submit</li></ol>
<p>Status: <b id="gw-st">Step 2 of 4 · Investment Policy Statement not completed</b></p>
<button class="btn pri" id="gw-up" type="button">Complete step 2</button></div>
<div class="box" style="padding:0"><h5 style="padding:10px 12px 0">AEF advisor assistant (AI agent) · AG-02</h5>
{chat('c3', [('status', 'What is still missing?'), ('ira', 'What is the minimum to open a DAF?'), ('other', 'Show me Daniel Ortiz\'s application'), ('human', 'I\'d like to talk to a person')], 'Hi Sarah. I\'m AEF\'s AI assistant. I can check your applications, list missing documents and answer program questions from AEF\'s published policies. You can ask for a person at any time.')}
</div></div></div>'''

console = ill('SCR-A04 Service Console with an escalated agent conversation', 'UC-A2') + f'''<div class="mk">
<div class="bar"><b>Service Console · Omni-Channel</b><span>Lena Park, AEF Advisor Service</span>{DEMO}</div>
<div class="cols"><div class="box"><h5>Incoming hand-off from AG-02</h5><dl class="kv">
<dt>Advisor</dt><dd>Sarah Chen (verified by gateway sign-in)</dd>
<dt>Reason</dt><dd>Advisor asked for a person about the Investment Policy Statement step</dd>
<dt>Agent summary</dt><dd>Advisor asked about DAP-2026-04471, Chen Family Foundation, at step 2 of 4. Agent listed what is left (investment option, advisor-managed account details, IPS signature) and quoted the program minimums. Advisor wants help choosing the investment option. Case 00031207 opened with this summary.</dd>
<dt>Status</dt><dd><span class="pill wait" id="cs-st">Waiting</span></dd></dl>
<button class="btn pri" id="cs-acc" type="button">Accept hand-off</button></div>
<div class="box"><h5>Context</h5><p style="margin:0">RM: Tom Reyes · High urgency<br>Open application: DAP-2026-04471 (idle 3 days, step 2)<br><span class="small">Full transcript attached to the case; RM notified in Slack.</span></p></div></div></div>'''

ops = ill('SCR-A05 Application operations queue with AG-03', 'UC-A3') + f'''<div class="mk">
<div class="bar"><b>Stalled applications · Operations</b><span>Lena Park · <b id="opsn">3</b> need action · 23 stuck in total</span>{DEMO}</div>
<div class="tbl" style="margin:0;border:0"><table id="opsq"><thead><tr><th>Application</th><th>Days stalled</th><th>Issue (classified by AG-03)</th><th>Draft</th><th>Act</th></tr></thead><tbody>
<tr><td>DAP-2026-04463 · Whitfield Charitable Fund<br><span class="small">Kevin Doyle · Harbor Trust (1 of 9 at this firm)</span></td><td><b>4</b></td><td>Firm paperwork: trust officer signature page</td><td>Follow-up to Harbor Trust ready</td><td><button class="btn pri" data-op="send" type="button">Review and send</button> <button class="btn" data-op="slack" type="button">Swarm in Slack</button></td></tr>
<tr><td>DAP-2026-04440 · Rivera Legacy DAF<br><span class="small">Omar Haddad · Northbridge Wealth</span></td><td><b>6</b></td><td>Missing document: securities transfer form</td><td>Note to advisor ready</td><td><button class="btn pri" data-op="send" type="button">Review and send</button> <button class="btn warn" data-op="esc" type="button">Escalate</button></td></tr>
<tr><td>DAP-2026-04452 · Ng Family Giving<br><span class="small">Grace Liu · Keystone Financial Group</span></td><td><b>5</b></td><td>Advisor question: successor designation</td><td>Note to advisor ready</td><td><button class="btn pri" data-op="send" type="button">Review and send</button></td></tr>
</tbody></table></div>
<p class="small" id="opsmsg" style="padding:0 12px 10px" aria-live="polite">Every send, escalation and Slack post asks you to confirm (UCA3-BR-02).</p></div>'''

slack = ill('SCR-A06 Slack with AG-01 and AG-03', 'UC-A1, UC-A3') + f'''<div class="mk"><div class="slack">
<div class="sb"><div><b>AEF</b></div><div class="on"># aef-app-ops</div><div># aef-advisor-signals</div><div>Agentforce (DM)</div></div>
<div><div class="bar"><b># aef-app-ops</b>{DEMO}</div>
<div class="msg"><div class="av bot">AG</div><div><b>Application Operations Agent</b> · requested by Lena Park<br>Swarm request: 9 Harbor Trust Private Client applications are waiting on trust officer signature pages (oldest <b>DAP-2026-04463</b>, 4 days). Can someone with a Harbor Trust contact help? <span class="small">Application numbers and issue types only; no donor details (SEC-10).</span></div></div>
<div class="msg"><div class="av">AP</div><div><b>Ana Patel</b><br>On it, I'll call their trust desk this afternoon.</div></div>
<div class="msg"><div class="av">TR</div><div><b>Tom Reyes</b> (DM to Agentforce)<br>What's open for Sarah Chen?</div></div>
<div class="msg"><div class="av bot">AG</div><div><b>Advisor Relationship Assistant</b><br>Chen Family Foundation (DAP-2026-04471) is at step 2 of 4, idle 3 days, and Case 00031207 is open from her Partner Gateway chat. A call brief is ready in Salesforce. <span class="small">Sources: application, case · only what you can see.</span></div></div>
</div></div></div>'''

approvals = ill('SCR-A07 Outreach approval queue for AG-04', 'UC-A4') + f'''<div class="mk">
<div class="bar"><b>Outreach approvals · Tom Reyes</b><span><b id="apn">2</b> waiting</span>{DEMO}</div>
<div style="padding:12px" id="apq">
<div class="box" data-ap><h5>Daniel Ortiz · Northbridge Wealth · Charitable Planning · warm (5 Gateway logins, no contact in 31 days)</h5>
<p style="margin:0 0 8px">"Hi Daniel, I noticed you've been exploring our charitable planning resources on Partner Gateway. If one of your clients is thinking about year-end giving, a donor-advised fund can be opened with an initial contribution of $25,000. Would 20 minutes with Tom Reyes this week be useful?"</p>
<p class="small" style="margin:0 0 8px">Consent: Opted In · No active program · Drafted by Advisor Engagement Agent</p>
<button class="btn pri" type="button" data-ap="ok">Approve and send</button> <button class="btn" type="button" data-ap="edit">Edit</button> <button class="btn warn" type="button" data-ap="no">Reject</button></div>
<div class="box" data-ap style="margin-top:10px"><h5>Elena Rossi · Lakeside Wealth Partners · Dormant advisors (no engagement in 120 days)</h5>
<p style="margin:0 0 8px">"Hi Elena, I thought our year-end giving guide might be useful as your clients plan their giving. If it would help, Tom Reyes can walk you through what is new at AEF."</p>
<p class="small" style="margin:0 0 8px">Consent: Opted In · No active program · Kevin Doyle was skipped (opted out) and routed to you as a call task</p>
<button class="btn pri" type="button" data-ap="ok">Approve and send</button> <button class="btn" type="button" data-ap="edit">Edit</button> <button class="btn warn" type="button" data-ap="no">Reject</button></div>
</div></div>'''

coach = ill('SCR-A08 Manager coaching view with AG-05', 'UC-A5') + f'''<div class="mk">
<div class="bar"><b>Coaching · My team</b><span>Ravi Menon · Head of Sales</span>{DEMO}</div>
<div class="cols"><div>
<div class="box"><div class="kpis">
<div class="kpi"><b>412</b><span>Active advisors · ▲ 6%</span></div><div class="kpi"><b>$14.4M</b><span>Open pipeline · 6 opps</span></div>
<div class="kpi"><b>58%</b><span>Application completion · target 70%</span></div><div class="kpi"><b>3</b><span>At-risk relationships</span></div></div></div>
<div class="box prio" style="margin-top:10px"><h5>Open pipeline by relationship manager</h5>
<div class="barrow"><span>Tom Reyes</span><i style="width:52%"></i><b>$7.5M</b></div>
<div class="barrow"><span>Ana Patel</span><i style="width:48%"></i><b>$6.9M</b></div></div>
</div><div class="box" style="padding:0"><h5 style="padding:10px 12px 0">Agentforce · AG-05 Sales Manager Coach</h5>
{chat('c4', [('risk', 'Which relationships are at risk?'), ('one', 'Prepare a coaching brief for Tom Reyes'), ('rank', 'Rank my RMs from best to worst')], 'Hi Ravi. I can summarise your team, find at-risk relationships and prepare coaching briefs. I don\'t rate people.')}
</div></div>
<p class="small" style="padding:0 12px 10px">Sample figures that match the demo org; real baselines are measured before targets are set.</p></div>'''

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
