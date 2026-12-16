#!/usr/bin/env python3
"""Build the AEF Agentforce demo guide -> index.html (self-contained)."""
import os, html
H = os.path.dirname(os.path.abspath(__file__))
css = open(os.path.join(H, 'style.css'), encoding='utf-8').read()
D = 'https://claude.ai/artifact/9iL2UYPFcJH4tJLbaRVDnn'
e = html.escape
def dl(r, t=None): return f'<a href="{D}#{r}">{e(t or "#" + r)}</a>'
KC = '<span class="tag kc">Known Context</span>'; AS = '<span class="tag as">Assumption</span>'
PR = '<span class="tag pr">Proposed Requirement</span>'; TBV = '<span class="tag tbv">To Be Validated</span>'
RC = '<span class="tag rec">Recommendation</span>'
REL = [('AEF Agentforce – Business Requirements Document', 'https://claude.ai/artifact/3Jww41CEBuN5SNf4DgnAFk'),
       ('AEF Agentforce – Solution Architecture', 'https://claude.ai/artifact/Xfcj1uWhwbFTfXPV2Ab25B'),
       ('AEF Agentforce – Salesforce Demo', D),
       ('AEF Agentforce · Potential Implementation Issues & Challenges', 'https://claude.ai/artifact/Wh3vrraChTc9tQsxWoBLvV'),
       ('AEF Agentforce – Salesforce DevOps & Copado Implementation', 'https://claude.ai/artifact/XCN94vqpweyvw96s1a7hvW')]
PRIOR = [('Data 360 BRD', 'https://claude.ai/artifact/GLAafQE5jh4kQxWJ3uQXGi'), ('Data 360 Architecture', 'https://claude.ai/artifact/9eC81v6fAGgyxw1yJCMjdk'),
         ('Data 360 Demo', 'https://claude.ai/artifact/YMqQ7HoFNbgNxmhVhh5rKs'), ('Data 360 demo guide', 'https://claude.ai/artifact/FP6DrWPrsYBpSThEu3wEkF')]

tour = [('home', 'Home', 'SCR-A01', 'Jordan\'s work list plus an "Agents working with you today" strip: AG-01 to ask, AG-04 drafts awaiting approval, AG-02 escalations, AG-03 swarm requests.'),
 ('contact-maya-brennan', 'Advisor record + Agentforce panel', 'SCR-A02', 'The hero record. Open Agentforce (header) to use AG-01; every answer has citations and a "Reasoning and action log".'),
 ('gateway', 'Partner Gateway + AG-02 chat', 'SCR-A03', 'Maya\'s portal view with the advisor-facing service agent, ownership checks and handoff.'),
 ('console', 'Service Console messaging', 'SCR-A04', 'Lena Fischer accepts the escalated session, reads the handoff summary and transcript, replies to Maya.'),
 ('ops', 'Ops Queue + AG-03', 'SCR-A05', 'Sam Ortega\'s queue of in-flight applications; agent triage, classification, follow-up drafts, escalation and Slack swarm.'),
 ('slack', 'Slack', 'SCR-A06', 'Three views: #aef-advisor-signals (alerts, digest), #aef-app-ops (AG-03 swarm), and a DM with AG-01.'),
 ('approvals', 'Outreach Approvals (AG-04)', 'SCR-A07', 'Drafts to dormant and new advisors with consent and program checks; approve, edit, reject; simulated replies.'),
 ('coach', 'Coaching (AG-05)', 'SCR-A08', 'Priya Nair\'s team metrics, at-risk relationships and private coaching briefs.'),
 ('builder', 'Agentforce Studio', 'SCR-A09', 'All five agents with topics (subagents), instructions, actions, access, channels and guardrails.'),
 ('testing', 'Testing Center', 'SCR-A10', '22 test cases in five suites; run them and see one deliberate failure.'),
 ('analytics', 'Agent Analytics', 'SCR-A11', 'Usage, handoffs, a Flex Credit estimate and the Trust Layer audit list (including turns you ran).'),
 ('data360', 'Data 360 grounding', 'SCR-A12', 'The Advisor 360 data graph and the knowledge retriever, above the full Data 360 app from the earlier demo.'),
 ('metadata', 'Metadata', '—', 'Screens mapped to IDs and build types, and what deploys how.')]

talk = [
 ('UC-A1 · AG-01 Advisor Relationship Assistant', 'contact-maya-brennan',
  ['Open Maya Brennan. Click Agentforce. Ask "Prepare me for my meeting with Maya Brennan".', 'Expand "Reasoning and action log": topic TP-03, action AFA-09 (prompt template PT-02), grounding on the Data 360 data graph.', 'Ask "Why is Maya my top priority?" (AFA-02 reads CI-05).', 'Ask "Log a call with Maya", click Confirm, show the timeline.', 'Ask "Which charity should the Okafor family support?" to show the refusal.', 'Open Slack → Assistant DM.'],
  'Jordan starts every call prepared in seconds. The agent reads the same unified profile Data 360 builds, cites where each fact came from, and never changes a record without Jordan confirming.'),
 ('UC-A2 · AG-02 Partner Gateway Advisor Service Agent', 'gateway',
  ['On Partner Gateway, click "What\'s the status of the Okafor application?"', 'Expand the log: AFS-01 verifies the advisor, AFS-02 checks ownership before answering.', 'Ask about the Patel fund: ownership check fails, no data returned.', 'Ask about the minimum: answer from KN-01 with citation.', 'Ask for a person. Go to Service Console, Accept, send a reply, return to the gateway.'],
  'Advisors get answers at 9 pm without seeing anyone else\'s data, and when they want a person, AEF\'s specialist picks up with the whole conversation in front of them.'),
 ('UC-A3 · AG-03 Application Operations Agent', 'ops',
  ['Open Ops Queue as Sam Ortega. Point out idle days and the 14-day escalation flag.', 'Click "Classify issue" on Okafor: authorized-signer mismatch, high confidence.', 'Click "Swarm in Slack" and Confirm; show the post in #aef-app-ops.', 'Ask the agent to post the donor\'s name: refused.', 'Click "Mark documents received" and show the stall clear on Home and the application.'],
  'Operations spends time fixing applications, not finding them. The agent explains what is wrong, drafts the fix and rallies help, while keeping donor details out of Slack.'),
 ('UC-A4 · AG-04 Advisor Engagement Agent', 'approvals',
  ['Open Outreach Approvals. Show Robert Kim\'s draft with consent and program checks.', 'Show Sofia Marchetti held because she is already in the stalled-application journey.', 'Approve Robert\'s draft (or Edit first).', 'Simulate a reply: the program question gets a grounded answer and meeting slots; the opt-out stops everything and updates consent.'],
  'New and quiet advisors get timely, personal outreach without RMs writing every email, and nothing leaves AEF without the RM\'s approval.'),
 ('UC-A5 · AG-05 Sales Manager Coach', 'coach',
  ['Open Coaching as Priya Nair. Team fund assets reconcile with the records.', 'Review at-risk relationships.', 'Click "Coaching brief for Jordan".', 'Optionally ask about bonuses to show the HR refusal.'],
  'Priya walks into each 1:1 with facts, not impressions, and the brief stays between her and the RM.'),
 ('Behind the scenes', 'builder',
  ['Agentforce Studio: AG-02 topics and instructions, then the Actions tab with types, inputs, outputs and build types.', 'Testing Center: run the AG-02 suite; explain the one failure and the fix.', 'Agent Analytics: Flex Credit estimate and the Trust Layer audit.', 'Data 360: the data graph and retriever that ground the agents.'],
  'Nothing here is magic: each agent is topics, instructions and actions built from Flows, Apex and prompt templates, tested before release and audited after.')]

qa = [
 ('Is this a real Salesforce org?', 'No. It is a self-contained replica with fictional data and scripted agent answers. It shows how the configured solution would look and behave. Every screen maps to a component in the Solution Architecture with a build type (Out of the box, Configuration or Custom development).'),
 ('Are the agent answers real AI output?', 'No. They are scripted to show realistic behaviour, including the topic chosen, the action called, its inputs and outputs, and grounding. In a real org the Atlas Reasoning Engine plans these steps; wording will differ.'),
 ('How is advisor and donor data protected?', 'Employee agents run as the signed-in user, so sharing and field-level security apply. The gateway agent runs as a least-privilege agent user and its Apex actions re-check that the advisor owns the record. Data 360 data is not protected by record sharing, so actions filter explicitly (SEC-02, SEC-04, SEC-11). The Einstein Trust Layer masks PII and writes an audit trail.'),
 ('What does it cost?', 'Salesforce lists Agentforce actions at 20 Flex Credits each, with Flex Credits at US$500 per 100,000 (salesforce.com/agentforce/pricing, informational and subject to change); a per-conversation option exists for customer-facing agents. The demo shows an illustrative estimate. AEF\'s licences and contract terms are To Be Validated with the Salesforce account team.'),
 ('Can the agents send emails or change records on their own?', 'Not in phase 1. Writes need explicit confirmation, emails are drafts, and AG-04 waits for RM approval on every message (AD-17).'),
 ('Will the agent give investment or tax advice?', 'No. Every agent refuses investment, tax and legal advice and charity recommendations, consistent with AEF\'s published independence position. The demo shows these refusals.'),
 ('What happens when the gateway agent cannot answer?', 'It offers a specialist and transfers through Omni-Channel with a handoff summary (AFS-07). After hours it creates a case; the service-level commitment is To Be Validated.'),
 ('Where does the agent get program facts such as minimums?', 'From a knowledge retriever over AEF\'s published policy documents (KN-01 to KN-04). Which documents are approved, who curates them and how they are loaded are To Be Validated.'),
 ('How do you know the agents behave correctly?', 'Each agent has a Testing Center suite of utterances with expected topic, action and outcome. Releases are gated at 90% or more (AD-19, Proposed). The demo includes a deliberate failure to show the loop.'),
 ('Does this need Data 360?', 'For the employee agents\' 360 answers and priority reasons, yes: they read the Advisor 360 data graph and calculated insights. The gateway agent mainly needs application records and knowledge, so it could start earlier if the Partner Gateway platform allows (AD-04).'),
 ('Is Partner Gateway really on Experience Cloud?', 'Unknown. The demo assumes it. If the gateway is a separate application, AG-02 would be deployed through that site\'s chat channel or an embedded messaging component; this is To Be Validated.'),
 ('How are agents deployed between sandboxes and production?', 'Agents, topics, actions and prompt templates move as metadata, then are activated and tested in each org; Data 360 grounding moves in data kits. Exact metadata types depend on the API version (To Be Validated). See the DevOps guide.'),
 ('Can managers see their RMs\' private conversations?', 'No. Coaching briefs are private to the manager and the RM (UCA5-BR-02), and agents only use data each user can already see.'),
 ('What would we build first?', 'Recommendation: AG-01 for one RM team on top of the Data 360 Advisor 360 slice, then AG-03, then AG-02 once the gateway platform is confirmed, then AG-05 and AG-04.')]

trace = [('Home with agents', 'home', 'SCR-A01', 'UC-A1, UC-A4', 'AG-01, AG-04 · AD-13'),
 ('Advisor record + AG-01', 'contact-maya-brennan', 'SCR-A02', 'UC-A1 · UCA1-BR-01..03', 'TP-01..04, AFA-01..10, PT-01..04 · AD-15, AD-16'),
 ('Partner Gateway chat', 'gateway', 'SCR-A03', 'UC-A2 · UCA2-BR-01..04', 'TP-05..07, AFS-01..07, KN-01..05 · AD-14, AD-18, SEC-11'),
 ('Service Console messaging', 'console', 'SCR-A04', 'UC-A2 · UCA2-BR-03', 'AFS-07 Omni-Channel transfer'),
 ('Ops Queue + AG-03', 'ops', 'SCR-A05', 'UC-A3 · UCA3-BR-01..03', 'TP-08/09, AFO-01..06, PT-05/06, DA-01, CI-03'),
 ('Slack', 'slack', 'SCR-A06', 'UC-A1, UC-A3', 'AFO-06, AG-01 in Slack · AD-09, SEC-10'),
 ('Outreach Approvals', 'approvals', 'SCR-A07', 'UC-A4 · UCA4-BR-01..04', 'TP-10/11, AFE-01..06, PT-07, SEG-01/03 · AD-17'),
 ('Coaching', 'coach', 'SCR-A08', 'UC-A5 · UCA5-BR-01..03', 'TP-12/13, AFM-01..05, PT-08, CI-02/04/05'),
 ('Agentforce Studio', 'builder', 'SCR-A09', 'All', 'AD-13, AD-15, AD-18'),
 ('Testing Center', 'testing', 'SCR-A10', 'All', 'AD-19 · R-18'),
 ('Agent Analytics', 'analytics', 'SCR-A11', 'All', 'AD-20 · R-15, SEC-05, SEC-13'),
 ('Data 360 grounding', 'data360', 'SCR-A12', 'UC-A1, UC-A2, UC-A4', 'AD-16 · SEC-02, SEC-12')]

gl = [('Agentforce', 'Salesforce\'s platform for AI agents that reason over your data and take actions.'),
 ('Agent', 'A configured assistant with a purpose, users, channels, topics and actions.'),
 ('Employee agent', 'An agent for internal staff, running with the signed-in user\'s permissions.'),
 ('Service agent', 'An agent for external people (here, advisors), running as a dedicated agent user.'),
 ('Topic (subagent)', 'A job the agent can do, with a description that decides when it applies and instructions for how. Newer Salesforce material calls topics subagents.'),
 ('Action', 'A step the agent can take: a Flow, an Apex method, a prompt template or a standard action.'),
 ('Instructions', 'Plain-language rules the agent follows within a topic.'),
 ('Atlas Reasoning Engine', 'The Salesforce engine that picks topics and actions to answer a request.'),
 ('Prompt template', 'A reusable, reviewed prompt with merge fields and grounding, built in Prompt Builder.'),
 ('Grounding', 'Giving the model the right facts (records, Data 360 data, knowledge) so answers are accurate.'),
 ('Data graph', 'A Data 360 view that joins a profile with related data for fast, structured grounding.'),
 ('Retriever', 'Search over indexed documents that returns relevant passages for an answer.'),
 ('Einstein Trust Layer', 'Salesforce controls around model calls: data masking, toxicity checks and an audit trail.'),
 ('Testing Center', 'Where agent test suites run: utterance, expected topic, action and outcome.'),
 ('Agent user', 'The least-privilege user a service agent runs as.'),
 ('Omni-Channel', 'Salesforce routing that sends work such as chats to the right person or queue.'),
 ('Handoff', 'Transferring a conversation from an agent to a person, with a summary.'),
 ('Flex Credits', 'The Agentforce consumption unit; each action uses credits.'),
 ('Human in the loop', 'A person approves before the agent\'s output takes effect.'),
 ('Guardrail', 'A rule that keeps the agent in scope, such as refusing investment advice.'),
 ('Agent Script', 'Salesforce\'s language for building agents in Agentforce Builder, useful for deterministic steps.'),
 ('Data 360', 'Salesforce\'s data platform (formerly Data Cloud) that unifies data for the agents.')]

head = f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>AEF Agentforce demo · learning and presentation guide</title>
<meta name="claude:search" content="A presenter guide for a clickable Agentforce demo built for a donor-advised fund sponsor that works through financial advisors. It explains what the demo is and is not, how to run it, a screen tour with deep links, talk tracks for five agents, likely client questions with answers, traceability to design IDs and a glossary.">
<style>{css}
.hero{{background:light-dark(#3b2a9e,#1c1540)}}.route div{{border-top-color:#b9a8ff}}
</style></head><body>'''

secs = []
nav = [('g1', 'Document information'), ('g2', 'What it is'), ('g3', 'How to run'), ('g4', 'Screen tour'), ('g5', 'Talk tracks'), ('g6', 'Client questions'), ('g7', 'Traceability'), ('g8', 'Glossary'), ('g9', 'Summary')]
hero = f'''<header class="band hero"><div class="in"><span class="note">Demo guide · fictional sample data · prepared by Twopir Consulting · v1.0 · {e("16 Dec 2026")}</span>
<h1>Five AEF agents on one Advisor 360 foundation</h1>
<p class="lead">This guide helps the team learn and present the AEF Agentforce demo. It shows five agents, each grounded on the Data 360 Advisor 360 work, built from real platform parts, and governed by tests and audit. Open the <a href="{D}">demo</a> beside this guide.</p>
<div class="route">{''.join(f'<div><b>{a}</b><span>{e(b)}</span></div>' for a,b in [('AG-01','Relationship Assistant · RMs'),('AG-02','Gateway Service Agent · advisors'),('AG-03','Application Operations · ops'),('AG-04','Engagement Agent · outreach'),('AG-05','Sales Manager Coach · managers')])}</div></div></header>
<nav class="scroll" aria-label="Sections">{''.join(f'<a href="#{i}">{t}</a>' for i,t in nav)}</nav>'''

secs.append(f'''<section class="band" id="g1"><div class="in"><h2>Document information</h2>
<div class="tw"><table class="stack"><thead><tr><th>Item</th><th>Value</th></tr></thead><tbody>
<tr><td>Purpose</td><td>Learn, rehearse and present the AEF Agentforce demo</td></tr>
<tr><td>Audience</td><td>Twopir presenters; AEF business leaders and technical team (mixed)</td></tr>
<tr><td>Client</td><td>American Endowment Foundation (AEF). Identification {TBV}</td></tr>
<tr><td>Mode</td><td>Client-specific + Feature-specific (Agentforce), extending the Data 360 Advisor 360 set</td></tr>
<tr><td>Sources</td><td>Client brief (16 Dec 2026) {KC}; aefonline.org pages on advisors, donors, Partner Gateway and granting {KC}; salesforce.com Agentforce, Agent Builder, Agent Script and pricing pages (read 16 Dec 2026)</td></tr>
<tr><td>Labels</td><td>{KC} {AS} {PR} {TBV} {RC}</td></tr>
<tr><td>Related</td><td>{' · '.join(f'<a href="{u}">{e(t)}</a>' for t,u in REL)}<br>Foundation: Data 360 Advisor 360 set: {' · '.join(f'<a href="{u}">{e(t)}</a>' for t,u in PRIOR)}</td></tr>
</tbody></table></div></div></section>''')

secs.append(f'''<section class="band" id="g2"><div class="in"><h2>The demo shows the target experience with real platform mechanics, not a live org</h2>
<div class="g2"><div class="box"><h3>It is</h3><ul class="v"><li>A replica of the configured AEF org: Lightning pages, the Agentforce panel, a Partner Gateway site, the Service Console, Slack, Agentforce Studio, Testing Center and agent analytics.</li><li>Built on the same fictional records as the Data 360 demo (Maya Brennan, Harborline Wealth Partners, APP-1042).</li><li>Honest about mechanics: each answer shows topic, action, inputs, outputs, grounding and access checks.</li><li>Mapped to design IDs and build types (Metadata tab).</li></ul></div>
<div class="box"><h3>It is not</h3><ul class="x"><li>AEF's Salesforce, or connected to any AEF system.</li><li>Live AI: answers are scripted; real wording will vary.</li><li>Proof of volumes or costs: analytics figures are illustrative.</li><li>A commitment on licences or product names, which are {TBV.replace('tag','tag')}.</li></ul></div></div>
<p>Every screen carries the banner "Demo · sample data, not AEF's live Salesforce". Changes you make last until you reload or press Reset demo.</p></div></section>''')

secs.append(f'''<section class="band" id="g3"><div class="in"><h2>Before the call: reset, choose the agents AEF cares about, and use the walkthrough bar</h2>
<ol class="steps"><li>Open the <a href="{D}">demo</a> and press <b>Reset demo</b>.</li><li>Press <b>Guided walkthrough</b> and pick an agent (UC-A1 to UC-A5) or <b>Behind the scenes</b>. 34 steps in all; Next, Previous, Escape to exit.</li><li>Expand <b>Reasoning and action log</b> under an answer when the audience is technical.</li><li>The avatar shows whose view you are in: Jordan (RM), Lena (Advisor Service), Sam (Operations), Priya (Head of Sales), or an admin for Studio screens.</li><li>On a phone or narrow window the Agentforce panel fills the screen; close it with ✕ or Escape.</li></ol></div></section>''')

secs.append(f'''<section class="band" id="g4"><div class="in"><h2>Screen tour: thirteen views, one hero advisor</h2><div class="tw"><table class="stack"><thead><tr><th>Screen</th><th>Deep link</th><th>ID</th><th>What to show</th></tr></thead><tbody>
{''.join(f'<tr><td><b>{e(n)}</b></td><td>{dl(r)}</td><td>{s}</td><td>{e(w)}</td></tr>' for r,n,s,w in tour)}</tbody></table></div>
<p class="sm">Also reachable from the app launcher: Reports, Dashboards (Tableau Next) and Marketing Cloud Next, carried over from the Data 360 demo.</p></div></section>''')

secs.append('<section class="band" id="g5"><div class="in"><h2>Talk tracks: start with the person\'s day, then open the hood</h2>' + ''.join(
 f'<h3>{e(t)} · {dl(r, "open")}</h3><ol class="steps">{"".join(f"<li>{e(s)}</li>" for s in st)}</ol><p class="say">{e(say)}</p>' for t,r,st,say in talk) + '</div></section>')

secs.append('<section class="band" id="g6"><div class="in"><h2>Likely client questions, with honest answers</h2>' + ''.join(
 f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q,a in qa) + '</div></section>')

secs.append(f'''<section class="band" id="g7"><div class="in"><h2>Traceability: every screen ties to a use case, rules and design IDs</h2><div class="tw"><table class="stack"><thead><tr><th>Screen</th><th>Route</th><th>Screen ID</th><th>Requirements</th><th>Architecture</th></tr></thead><tbody>
{''.join(f'<tr><td>{e(a)}</td><td>{dl(r)}</td><td>{s}</td><td>{e(u)}</td><td>{e(x)}</td></tr>' for a,r,s,u,x in trace)}</tbody></table></div>
<p>IDs come from the shared foundation (FOUNDATION.md and FOUNDATION-AF.md). Metadata type names and Testing Center definitions are {TBV} for AEF's API version.</p></div></section>''')

secs.append('<section class="band" id="g8"><div class="in"><h2>Glossary in plain words</h2><dl class="gl">' + ''.join(f'<dt>{e(a)}</dt><dd>{e(b)}</dd>' for a,b in gl) + '</dl></div></section>')

secs.append(f'''<section class="band" id="g9"><div class="in"><h2>Summary for review: ready for internal rehearsal, then a client showing</h2>
<ul><li><b>Verdict:</b> ready for Twopir rehearsal. Before a client showing, confirm the Partner Gateway platform (AD-04) and the program documents used for KN-01 to KN-04 {TBV}.</li>
<li><b>Open points:</b> licences and Flex Credit terms; AG-04 autonomy level with Compliance; Slack workspace governance; Sales Coach capability fit for AG-05 {TBV}.</li>
<li><b>Reviewers:</b> AEF Head of Sales, Relationship Manager lead, Marketing lead, Salesforce admin/IT, Compliance (roles only).</li></ul>
<footer><p>Prepared by Twopir Consulting · fictional demo data · no Salesforce or AEF logos used.</p></footer></div></section>''')

out = head + hero + '<main>' + ''.join(secs) + '</main></body></html>'
open(os.path.join(H, 'index.html'), 'w', encoding='utf-8').write(out)
print('index.html', len(out.encode()), 'bytes')
