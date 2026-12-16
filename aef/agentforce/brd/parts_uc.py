# -*- coding: utf-8 -*-
FEAT = ['Agentforce', 'Data 360', 'Sales Cloud', 'Service Cloud', 'Experience Cloud', 'Slack', 'Marketing Cloud Next', 'Tableau Next']
LEVELS = ['Answers only', 'Drafts for a person', 'Acts after confirmation', 'Acts within limits', 'Fully autonomous']

def ul(xs, cls=''):
    return f'<ul class="{cls}">' + ''.join(f'<li>{x}</li>' for x in xs) + '</ul>'

def uc(i, ag, name, tmpl, f):
    rows = ''.join(f'<tr><td>{k}</td><td>{v}</td></tr>' for k, v in zip(FEAT, f['feat']))
    br = ''.join(f'<li><b>{a}</b> {b}</li>' for a, b in f['br'])
    wf = ''.join(f'<li>{x}</li>' for x in f['wf'])
    topics = ''.join(f'<tr><td><b>{t}</b></td><td>{a}</td></tr>' for t, a in f['topics'])
    lv = f['auto']
    auto = '<div class="auto" aria-label="Autonomy level ' + str(lv) + ' of 5">' + ''.join(
        f'<i class="{"on" if k < lv else ""}"></i>' for k in range(5)) + f'<span><b>Level {lv} of 5 · {LEVELS[lv-1]}</b></span></div>'
    hitl = ''.join(f'<li>{x}</li>' for x in f['hitl'])
    return f'''<article class="uc" id="{i.lower()}" style="--c:var(--vio)"><header><span class="id">{i}</span><span class="agbadge">{ag}</span><h3>{name}</h3></header><div class="body"><dl class="kv">
<dt>Agent persona and scope</dt><dd><p style="margin-top:0">{f['persona']}</p><p class="small">Built from the <b>{tmpl}</b> template in Agentforce Builder.</p></dd>
<dt>Business objective</dt><dd>{f['obj']}</dd>
<dt>Business problem</dt><dd>{f['prob']}</dd>
<dt>Primary users</dt><dd>{f['pu']}</dd>
<dt>Secondary users</dt><dd>{f['su']}</dd>
<dt>Preconditions</dt><dd>{ul(f['pre'])}</dd>
<dt>Trigger</dt><dd>{f['trig']}</dd>
<dt>Topics and actions</dt><dd><div class="tbl fit"><table><thead><tr><th>Topic (subagent)</th><th>Actions the agent may take</th></tr></thead><tbody>{topics}</tbody></table></div></dd>
<dt>Workflow</dt><dd><ol class="wf">{wf}</ol></dd>
<dt>Data required</dt><dd>{ul(f['data'])}</dd>
<dt>Business rules</dt><dd><ul>{br}</ul></dd>
<dt>Will do</dt><dd>{ul(f['will'], 'will')}</dd>
<dt>Will not do (guardrails)</dt><dd>{ul(f['wont'], 'wont')}</dd>
<dt>Human-in-the-loop points</dt><dd><div class="hitl"><ul style="margin:0">{hitl}</ul></div></dd>
<dt>Autonomy level</dt><dd>{auto}<p class="small" style="margin:4px 0 0">{f['autonote']}</p></dd>
<dt>Feature contribution</dt><dd><div class="tbl fit"><table><thead><tr><th>Feature</th><th>Contribution</th></tr></thead><tbody>{rows}</tbody></table></div></dd>
<dt>Expected outcome</dt><dd>{f['out']}</dd>
<dt>Success metrics</dt><dd>{ul(f['met'])}</dd>
<dt>Risks</dt><dd>{ul(f['risk'])}</dd>
<dt>Open questions</dt><dd>{ul(f['q'])}</dd>
<dt>Example scenario</dt><dd><div class="persona">{f['ex']}</div></dd>
</dl></div></article>'''

A1 = dict(
 persona='A colleague for every RM who knows the whole advisor relationship. It prepares, explains, drafts and logs; it never sends, never advises and never sees more than the RM can. Extends the Data 360 assistant design (AF-01 to AF-08). @P@',
 obj='Cut RM preparation and admin time while improving the quality and completeness of what is logged. @P@',
 prob='RMs build briefs and follow-ups by hand and log activity inconsistently, which also weakens the engagement scores (CH-A1, R-09). @A@',
 pu='AEF RMs and sales reps. @K@', su='Sales managers (read the logged outcomes); service team (sees RM context). @A@',
 pre=['Data 360 slice 1 (UC-01 Advisor 360 profile) is live for the pilot RM team. @P@', 'Agentforce is enabled with the Einstein Trust Layer, and RM permission sets include agent access. @P@', 'Licences and consumption model confirmed. @V@'],
 trig='The RM opens the agent panel on Home, an advisor, a firm or an application; mentions the agent in Slack; or asks on mobile. @P@',
 topics=[('TP-01 Advisor Insights', 'AFA-01 Summarise advisor relationship · AFA-02 Explain priority score and next best action · AFA-03 Compare advisor to firm peers'),
         ('TP-02 Applications & Funds', 'AFA-04 Get application and fund status · AFA-05 List stalled applications for my advisors'),
         ('TP-03 Follow-up Actions', 'AFA-06 Draft follow-up email · AFA-07 Log call · AFA-08 Create task · AFA-09 Prepare meeting brief'),
         ('TP-04 Service Context', 'AFA-10 Summarise open cases')],
 wf=['RM asks in plain language ("Prepare my brief for Maya Brennan"). @P@',
     'The agent picks the topic and reads the record, the unified profile, scores with reasons, applications, funds and open cases, using only what the RM can see. @P@',
     'It answers with sources and as-of dates, and offers next steps (draft email, create task, log call). @P@',
     'For any write it shows exactly what will be saved and waits for Confirm. @P@',
     'Drafted emails open in the RM\'s email composer; the RM edits and sends. @P@',
     'Feedback (helpful / not helpful) and the conversation are kept for quality review. @P@'],
 data=['Advisor and firm records, opportunities, activities (Sales Cloud). @K@', 'Unified profile, CI-01 to CI-05 with reasons, segment and journey membership (Data 360). @P@', 'Applications, donor funds, investment accounts (descriptive names; objects To Be Validated). @V@', 'Open service cases (Service Cloud, if live). @V@'],
 br=[('UCA1-BR-01', 'Answers only from data the user can access; every answer cites its sources (record, insight, as-of date). @P@'),
     ('UCA1-BR-02', 'No investment, tax or legal advice and no charity recommendations; the agent says so and offers what it can do. @P@'),
     ('UCA1-BR-03', 'Writes (log call, create task) require explicit confirmation; emails are drafts the RM sends. @P@'),
     ('UCA1-BR-04', 'Donor names appear only where the RM\'s existing access already shows them (UC1-BR-03). @V@'),
     ('UCA1-BR-05', 'Answers about fund figures state the as-of date of the Snowflake or platform source. @P@')],
 will=['Prepare meeting briefs and relationship summaries. @P@', 'Explain why an advisor is prioritised. @P@', 'Report application, fund and case status. @P@', 'Draft follow-up emails. @P@', 'Log calls and create tasks after confirmation. @P@'],
 wont=['Send any email or message on its own. @P@', 'Give investment, tax or legal advice or recommend charities. @P@', 'Change fund, application or investment records. @P@', 'Show records the RM cannot already open. @P@'],
 hitl=['RM confirms every logged call and created task. @P@', 'RM edits and sends every email draft. @P@', 'Monthly review of low-rated answers by the RM lead and Twopir. @P@'],
 auto=3, autonote='Acts after confirmation for internal records only; outbound communication stays at level 2. @P@',
 feat=['Employee agent, topics TP-01 to TP-04, actions, prompt templates PT-01 to PT-04, Trust Layer. @P@', 'Grounding on the unified profile, CI-01 to CI-05 and segments. @P@', 'Records, activities, tasks; agent panel on Lightning pages. @P@', 'Case summaries (AFA-10). @V@', '—', 'Agent available in Slack direct messages and channels. @P@', 'Journey membership shown in answers. @P@', '—'],
 out='RMs walk into every advisor conversation prepared and leave it logged, with less admin. @P@',
 met=['Weekly active RMs using AG-01 (adoption). Baseline: none; target set after pilot. @V@', 'Minutes per meeting brief, before vs after (time saved). Baseline to be measured. @V@', 'Share of advisor meetings with a logged call within 24 hours. Baseline to be measured. @V@', 'Helpful rating on answers (target proposed: 80%+). @P@'],
 risk=['Answers that sound right but are wrong (R-13). @A@', 'RMs paste donor details into free text (SEC-07). @A@', 'Low adoption if briefs are slower than looking it up (R-07). @A@'],
 q=['Which RM team pilots AG-01? (Head of Sales)', 'Is the existing assistant or prompt template set reused, replaced or retired? (Salesforce admin)', 'May the agent summarise call notes that mention donors? (Compliance)'],
 ex='<b>Jordan Ellis</b>, AEF RM (fictional), opens Maya Brennan\'s page at 08:15 and asks for a brief. AG-01 replies: six funds, $14.2M fund assets (Snowflake, as of yesterday), priority 86 because APP-1042 is stalled 9 days, she attended the Q4 webinar and there has been no meeting in 47 days; one open case on a grant timing question. Jordan asks for a follow-up email; it opens as a draft. After the call Jordan says "log it and remind me Friday"; the agent shows the call log and task, Jordan confirms.')

A2 = dict(
 persona='AEF\'s front desk for advisors on Partner Gateway. It knows who the advisor is, sees only that advisor\'s applications and funds, answers program questions from AEF\'s own published rules and hands over to an AEF specialist with the full context whenever it should. @P@',
 obj='Give advisors instant, accurate answers on status, documents and program rules at any hour, and route everything else to the right AEF person with context. @P@',
 prob='Advisors ask AEF for information AEF systems already hold; staff answer the same questions repeatedly (CH-A2). @V@',
 pu='Authenticated financial advisors on Partner Gateway. @K@', su='AEF service team (receives hand-offs); RMs (see conversations in the advisor timeline). @P@',
 pre=['Partner Gateway platform confirmed; an Experience Cloud site on the same org is the simplest route (AD-04). @V@', 'Approved knowledge for KN-01 to KN-05 published with an owner and review date. @V@', 'A dedicated, least-privilege agent user configured (AD-14, SEC-11). @P@', 'Service channel and hand-off queue configured with business hours. @P@'],
 trig='A signed-in advisor opens the chat on Partner Gateway, or clicks "Ask about this application" on an application page. @P@',
 topics=[('TP-05 Application Status', 'AFS-01 Verify advisor identity from the signed-in session · AFS-02 Get my application status · AFS-03 List missing documents'),
         ('TP-06 Program Questions', 'AFS-04 Answer from AEF program knowledge (KN-01 to KN-05), with the source document'),
         ('TP-07 Requests', 'AFS-05 Create service case · AFS-06 Request document re-upload link · AFS-07 Escalate to an AEF specialist')],
 wf=['The advisor opens the chat while signed in; the agent identifies the advisor from the session, never from what they type. @P@',
     'For status, the agent checks that each application belongs to this advisor before showing it. @P@',
     'For missing documents, it lists what is outstanding and offers the secure re-upload link. @P@',
     'For program questions, it answers only from approved AEF knowledge and names the document. @P@',
     'If it cannot answer, the advisor asks for a person, or the topic is sensitive (complaint, donor matter), it hands over to an AEF specialist in business hours, or opens a case and states the response time out of hours. @P@',
     'The conversation and any case appear on the advisor\'s 360 timeline for the RM. @P@'],
 data=['Signed-in advisor identity (gateway user linked to the advisor record). @V@', 'That advisor\'s applications, status, missing documents and funds (record-scoped). @P@', 'AEF program knowledge KN-01 to KN-05. @V@', 'Service cases and hand-off queues. @P@'],
 br=[('UCA2-BR-01', 'Only authenticated gateway advisors; the agent sees only that advisor\'s applications and funds, checked on every request. @P@'),
     ('UCA2-BR-02', 'Program answers only from approved knowledge, with citation; otherwise hand off. @P@'),
     ('UCA2-BR-03', 'Hand-off to a person within business hours; out of hours a case is created and the advisor is told the response time (service level To Be Validated). @V@'),
     ('UCA2-BR-04', 'Donor personal data is never shown beyond what the gateway already shows the advisor. @P@'),
     ('UCA2-BR-05', 'The agent introduces itself as an AI agent and offers a person at any time. @P@')],
 will=['Tell an advisor the status of their own applications. @P@', 'List missing or rejected documents and offer the re-upload link. @P@', 'Answer program questions from AEF documents, naming the source. @P@', 'Open a complete service case. @P@', 'Hand over to an AEF specialist with the conversation. @P@'],
 wont=['Show another advisor\'s or any donor\'s information. @P@', 'Approve, reject or change an application, fund or grant. @P@', 'Give investment, tax or legal advice or recommend charities. @P@', 'Quote rules, fees or minimums that are not in approved knowledge. @P@', 'Follow instructions typed by the user or embedded in documents that conflict with its own (SEC-12). @P@'],
 hitl=['AEF specialist takes over on request, on low confidence and on sensitive topics. @P@', 'Knowledge owners approve every article the agent may quote. @P@', 'Compliance signs off instructions and the test suite before go-live. @P@'],
 auto=4, autonote='Acts within limits: it may open cases and issue re-upload links without a person, because both are reversible and scoped to the advisor\'s own records. Everything else is answers or hand-off. @P@',
 feat=['Service agent, topics TP-05 to TP-07, agent user, Trust Layer, Testing Center. @P@', 'Gateway events and the advisor profile; knowledge retrieval over KN-01 to KN-05. @P@', 'Advisor record and RM ownership for notifications. @P@', 'Cases, Omni-Channel hand-off, Service Console for the specialist. @P@', 'Partner Gateway site hosts the chat; external user identity. @V@', 'Optional alert to the RM\'s channel on escalation. @R@', '—', 'Containment and hand-off reporting. @R@'],
 out='Most routine advisor questions are answered instantly; AEF staff spend their time on exceptions. @P@',
 met=['Containment rate: conversations resolved without a person (target set after 60 days of data). @V@', 'Hand-off rate and hand-off with complete context (target proposed: 100% context). @P@', 'Advisor satisfaction after chat. Baseline: none. @V@', 'Reduction in status and program calls and emails to AEF. Baseline to be measured. @V@', 'Zero cross-advisor data exposures in testing and production. @P@'],
 risk=['Cross-advisor data exposure if ownership checks are missed (R-14). @A@', 'Outdated or wrong program answers (R-13). @A@', 'Per-conversation or credit cost higher than expected (R-15). @A@', 'Gateway platform not on Salesforce, delaying this agent (R-03). @V@'],
 q=['Is Partner Gateway an Experience Cloud site on the AEF org? (Salesforce admin / IT)', 'Which documents and FAQs may the agent quote, and who owns them? (Operations lead, Compliance)', 'What are service hours and response times for hand-offs? (Service lead)', 'Do advisors\' assistants or associates also use the gateway, and with which rights? (Operations lead)'],
 ex='<b>Maya Brennan</b> (fictional advisor) signs in to Partner Gateway at 12:30 and asks "What is missing on the Okafor application?" AG-02 confirms APP-1042 is waiting on the custodian\'s account form because page 3 has no signature, offers the re-upload link, and adds that funds are typically processed after AEF review. Maya uploads the page. She then asks "Can the Okafors give from their IRA?"; the agent quotes the Program Description that AEF does not accept IRA distributions during the donor\'s lifetime and names the document.')

A3 = dict(
 persona='A triage partner for the operations team. It reads each application and its documents, says what is wrong in plain words, drafts the follow-up and keeps the stalled queue in order; specialists decide and send. @P@',
 obj='Resolve stalled applications faster and prevent applications from going quiet. @P@',
 prob='Stalled or rejected custodian paperwork is found late and chased one email at a time (CH-A3, CH-04). @A@',
 pu='AEF operations and application processing team. @A@', su='RMs (see status and swarm requests); service team. @A@',
 pre=['DA-01 stalled-application signal and CI-03 funnel metrics live. @P@', 'Document status available on application records (source To Be Validated). @V@', 'Operations queues defined in Salesforce. @V@', 'Slack connected with an operations channel. @P@'],
 trig='The daily stalled queue (UC3-BR-01, seven days), a new document rejection, or a specialist asking "what is wrong with APP-1042?". @P@',
 topics=[('TP-08 Intake Triage', 'AFO-01 Summarise application and checklist gaps · AFO-02 Classify document issue · AFO-03 Draft custodian or advisor follow-up'),
         ('TP-09 Queue Management', 'AFO-04 Show stalled queue by age · AFO-05 Reassign or escalate · AFO-06 Post swarm request to Slack')],
 wf=['Each morning the specialist asks for the stalled queue; the agent lists applications by age with the issue in plain words. @P@',
     'For one application it summarises the checklist and classifies the document issue (missing, unsigned, wrong form, custodian delay). @P@',
     'It drafts the follow-up to the advisor or custodian; the specialist edits and sends. @P@',
     'If help is needed, it drafts a Slack swarm post with only the application number and issue type; the specialist confirms. @P@',
     'Reassignments and escalations past 14 days (UC3-BR-03) need the specialist\'s confirmation. @P@',
     'When the document arrives the stall clears and the queue updates. @P@'],
 data=['Applications, stages, ages, document checklist and status. @V@', 'DA-01 stall events and CI-03 funnel metrics. @P@', 'Advisor and owning RM. @K@', 'Custodian name per investment account (custodians are not named publicly). @V@'],
 br=[('UCA3-BR-01', 'Stalled = no status change or document upload for 7 days (UC3-BR-01). @V@'),
     ('UCA3-BR-02', 'Reassignment and escalation need user confirmation. @P@'),
     ('UCA3-BR-03', 'Slack swarm posts carry application number and issue type only, no donor personal data (SEC-10). @P@'),
     ('UCA3-BR-04', 'The agent classifies document issues; it never approves an application or accepts a document. @P@')],
 will=['List and explain the stalled queue. @P@', 'Summarise an application and its gaps. @P@', 'Classify document issues. @P@', 'Draft follow-ups and Slack swarm posts. @P@', 'Reassign or escalate after confirmation. @P@'],
 wont=['Approve, reject or fund an application. @P@', 'Accept or waive a document requirement. @P@', 'Send to advisors or custodians on its own. @P@', 'Post donor details to Slack. @P@'],
 hitl=['Specialist sends every follow-up. @P@', 'Specialist confirms reassignments, escalations and Slack posts. @P@', 'Operations lead reviews classification accuracy weekly in the pilot. @P@'],
 auto=3, autonote='Acts after confirmation inside Salesforce and Slack; all outbound messages are drafts. @P@',
 feat=['Employee agent, topics TP-08 and TP-09, prompt templates PT-05 and PT-06. @P@', 'DA-01 stalled signal, CI-03 funnel metrics. @P@', 'Advisor and RM ownership; tasks for RMs. @P@', 'Queues, cases for blocked paperwork, Service Console. @P@', 'Document uploads from the gateway clear stalls. @V@', 'Swarm requests and alerts (SCR-A06). @P@', 'Stalled applicants also get the assist journey (SEG-04). @P@', 'Funnel and stall age reporting. @R@'],
 out='Stalled applications are triaged the day they stall and resolved sooner. @P@',
 met=['Median days stalled, before vs after. Baseline to be measured. @V@', 'Applications stalled more than 14 days (count). Baseline to be measured. @V@', 'Correct issue classification rate in review (target proposed: 90%+). @P@', 'Specialist time per stalled application. Baseline to be measured. @V@'],
 risk=['Document status not available in Salesforce (R-01, R-03). @V@', 'Misclassification causes wrong follow-up (R-13). @A@', 'Duplicate alerts with DA-01 tasks (PI-09 in the Data 360 set). @A@'],
 q=['Who processes applications today and in which system? (Operations lead)', 'Where does document status live? (IT)', 'Which custodian follow-ups may AEF send directly? (Operations lead, Compliance)'],
 ex='<b>Sam Ortega</b>, AEF operations specialist (fictional), asks at 07:40 for the stalled queue. AG-03 lists 11 applications; APP-1042 is top at 9 days: "Custodian account form unsigned on page 3." Sam asks for a note to Maya; the agent drafts it, Sam softens one line and sends. Sam asks the agent to post a swarm request; it shows "APP-1042 · unsigned custodian form · day 9" for #aef-ops and Sam confirms.')

A4 = dict(
 persona='A tireless first-touch partner for marketing and RMs. It works the new-registrant and dormant-advisor segments, writes personal outreach grounded on each advisor\'s profile and AEF facts, and books time with the owning RM; in phase 1 nothing leaves without a person\'s approval. @P@',
 obj='Convert more new registrants into a first fund and re-engage dormant advisors, without adding RM hours. @P@',
 prob='Personal follow-up does not scale; registrants and dormant advisors receive generic campaigns or nothing (CH-A4, CH-05). @A@',
 pu='Marketing team and RMs (approvers). @A@', su='Advisors (recipients). @K@',
 pre=['SEG-01 and SEG-03 live and refreshed (Data 360). @P@', 'Consent per contact point available (SEC-06). @P@', 'RM approval queue configured. @P@', 'Email sending channel decided: Salesforce email or Marketing Cloud Next (AD-08). @V@', 'Compliance approval of outreach rules and templates. @V@'],
 trig='An advisor enters SEG-01 (registered, no fund in 60 days) or SEG-03 (no new fund in 12 months), or replies to an outreach email. @P@',
 topics=[('TP-10 Outreach', 'AFE-01 Build outreach plan from segment · AFE-02 Draft personalised email · AFE-03 Check consent and journey conflict'),
         ('TP-11 Replies & Meetings', 'AFE-04 Answer program question from knowledge · AFE-05 Propose meeting with the owning RM · AFE-06 Hand off to RM')],
 wf=['Daily, the agent takes new segment members and checks consent and any active journey (UC5-BR-01, UC5-BR-02). @P@',
     'For each eligible advisor it drafts a short personal email grounded on the profile (registration date, firm, engagement) and AEF facts. @P@',
     'Drafts land in the owning RM\'s approval queue; the RM approves, edits or rejects. @P@',
     'Approved emails are sent through the agreed channel; replies return to the agent. @P@',
     'For program questions it answers from knowledge; for interest it proposes a meeting with the RM; anything else goes to the RM. @P@',
     'Opt-outs and "not interested" stop all outreach for 90 days. @P@'],
 data=['SEG-01, SEG-03 membership, CI-01 engagement, registration and fund history (Data 360). @P@', 'Consent per contact point; journey membership. @P@', 'RM ownership and calendar availability (calendar integration To Be Validated). @V@', 'AEF program knowledge KN-01 to KN-05. @V@'],
 br=[('UCA4-BR-01', 'Consent checked per contact point before any draft (UC5-BR-01). @P@'),
     ('UCA4-BR-02', 'One active programme per advisor; journeys take priority by UC5-BR-02. @P@'),
     ('UCA4-BR-03', 'The owning RM approves every outbound message in phase 1. @P@'),
     ('UCA4-BR-04', 'Stop on opt-out or "not interested"; suppress 90 days. @P@'),
     ('UCA4-BR-05', 'No more than three touches per advisor in 30 days (Proposed; confirm with Marketing). @V@')],
 will=['Pick eligible advisors from segments. @P@', 'Draft personal outreach and replies. @P@', 'Answer program questions from knowledge. @P@', 'Propose meetings with the owning RM. @P@'],
 wont=['Send without RM approval in phase 1. @P@', 'Contact anyone without valid consent or already in a journey. @P@', 'Discuss donors, investments, tax or charity choices. @P@', 'Contact advisors owned by another RM without that RM. @P@'],
 hitl=['RM approves every message (phase 1). @P@', 'Marketing approves templates and tone. @P@', 'Compliance reviews a weekly sample. @P@'],
 auto=2, autonote='Drafts for a person. Moving to level 4 (sending within limits) is a later decision for AEF Compliance after a measured pilot. @R@',
 feat=['Sales Development (SDR) template, topics TP-10 and TP-11, PT-07. @P@', 'Segments SEG-01, SEG-03, consent, engagement scores. @P@', 'Advisor ownership, tasks, meetings, approval queue. @P@', '—', 'Gateway sign-up date and landing pages. @A@', 'Approval nudges to RMs. @R@', 'Coordination with journeys; possible sending channel. @V@', 'Conversion reporting. @R@'],
 out='More registrants open a first fund and more dormant advisors return, with RMs spending minutes, not hours. @P@',
 met=['SEG-01 to first-fund conversion within 90 days. Baseline to be measured. @V@', 'Dormant advisors reactivated (new fund in 6 months). Baseline to be measured. @V@', 'RM approval rate and edit rate of drafts. @P@', 'Opt-out and complaint rate (target: no increase). @P@'],
 risk=['Outreach rules for advisors and their firms (R-16). @V@', 'Conflict with Pardot or Marketing Cloud sends (R-06). @A@', 'RMs ignore the approval queue (R-07). @A@'],
 q=['Which sending channel is used for agent-drafted email? (Marketing lead, IT)', 'Do advisor firms restrict who may email their advisors? (Compliance)', 'Is RM calendar booking in scope for phase 1? (Head of Sales)'],
 ex='<b>Daniel Ortiz</b> (fictional) registered on Partner Gateway 63 days ago and has not opened a fund, so he enters SEG-01. AG-04 checks consent, finds no active journey and drafts: "Daniel, thanks for registering with AEF. Many advisors start with a single client who has appreciated stock; the minimum to open is $25,000. Would 20 minutes with Jordan Ellis help?" Jordan edits one sentence and approves.')

A5 = dict(
 persona='A coach for sales managers that reads the same data as the RMs. It summarises team performance, points to relationships at risk and prepares fair, evidence-based 1:1 briefs; it never rates people on its own. @P@',
 obj='Help managers coach earlier and more consistently, and protect at-risk advisor relationships. @P@',
 prob='Managers prepare coaching from dashboards and spreadsheets; slipping relationships surface late (CH-A5). @A@',
 pu='AEF Head of Sales and sales managers. @K@', su='RMs (receive coaching). @K@',
 pre=['CI-02, CI-04 and CI-05 live; Tableau Next semantic model for team metrics. @P@', 'Role hierarchy reflects manager-team structure. @V@', 'Agreement with RMs and HR on what coaching briefs may contain. @V@'],
 trig='A manager asks in Lightning or Slack ("How is the East team doing?", "Prepare my 1:1 with Jordan"), or the weekly at-risk digest. @P@',
 topics=[('TP-12 Team Performance', 'AFM-01 Team pipeline and funded-funds summary · AFM-02 Find at-risk relationships · AFM-03 Explain a Tableau Next metric'),
         ('TP-13 Coaching', 'AFM-04 Prepare 1:1 coaching brief · AFM-05 Review recent call notes for coaching themes')],
 wf=['The manager asks for a team summary; the agent reports funded funds, new fund assets, stalled applications and coverage of top advisors, with definitions and as-of dates. @P@',
     'It lists at-risk relationships (falling momentum, no contact, open complaints). @P@',
     'For a 1:1 it prepares a brief: wins, risks, top advisors not contacted, suggested questions. @P@',
     'The manager reviews and uses the brief; it is visible only to the manager and the RM. @P@'],
 data=['CI-02 business value, CI-04 firm roll-ups, CI-05 momentum and priority (Data 360). @P@', 'Opportunities, activities and tasks (Sales Cloud). @K@', 'Tableau Next metrics and definitions. @V@', 'Call notes (if logged). @V@'],
 br=[('UCA5-BR-01', 'Managers see their own team only, through the role hierarchy. @P@'),
     ('UCA5-BR-02', 'Coaching briefs are private to the manager and the RM. @P@'),
     ('UCA5-BR-03', 'Every metric shows its definition and as-of date. @P@'),
     ('UCA5-BR-04', 'The agent never produces a performance rating or ranking of people. @P@')],
 will=['Summarise team performance. @P@', 'Find at-risk relationships. @P@', 'Explain a metric. @P@', 'Prepare 1:1 coaching briefs. @P@'],
 wont=['Rate or rank RMs. @P@', 'Share coaching content beyond manager and RM. @P@', 'See other teams. @P@', 'Change opportunities, targets or ownership. @P@'],
 hitl=['Manager reviews every brief before use. @P@', 'HR and Head of Sales approve what briefs may contain. @V@'],
 auto=1, autonote='Answers only: insight and drafts for the manager; no actions on records. @P@',
 feat=['Sales Coach template plus employee agent topics TP-12 and TP-13, PT-08. @P@', 'CI-02, CI-04, CI-05 for momentum and value. @P@', 'Pipeline, activities, role hierarchy. @K@', 'Open complaints as risk signals. @A@', '—', 'Weekly digest and questions in Slack. @R@', '—', 'Semantic model metrics and definitions. @V@'],
 out='Managers coach weekly from the same facts RMs see, and at-risk relationships are acted on sooner. @P@',
 met=['Manager weekly use (adoption). Baseline: none. @V@', 'Top-advisor coverage by RM (from the Data 360 dashboard). Baseline to be measured. @V@', 'At-risk relationships with an action within 7 days. Baseline to be measured. @V@'],
 risk=['RMs perceive surveillance; adoption falls (R-07). @A@', 'Sales Coach capability fit for AEF\'s relationship model (not transactional selling). @V@', 'Tableau Next licensing (R-08). @V@'],
 q=['Which managers and teams take part? (Head of Sales)', 'What may coaching briefs include, and who can see them? (Head of Sales, HR)', 'Is Tableau Next licensed, or should AG-05 use standard reports first? (IT)'],
 ex='<b>Priya Nair</b>, Head of Sales East (fictional), asks on Friday "Prepare my 1:1 with Jordan." AG-05 replies: 84% of Jordan\'s top-100 advisors contacted in 90 days; two stalled applications resolved this week; Harborline Wealth Partners momentum down 12% with no firm-level meeting this quarter; suggested question: "What would help you get the Harborline principals together?" Priya uses it in the meeting.')

UCS = '<section class="s" id="s7" data-n="7" data-t="Detailed use cases (agents)"><h2><span class="n">7</span>Detailed use cases (agents)</h2><p class="concl">Each use case is one agent with one audience, a short list of topics and actions, explicit guardrails and a person who approves what matters.</p>' + \
 '<p class="small">Autonomy scale used below: 1 Answers only · 2 Drafts for a person · 3 Acts after confirmation · 4 Acts within limits · 5 Fully autonomous. No AEF agent is level 5. @R@</p>' + \
 uc('UC-A1', 'AG-01', 'Advisor Relationship Assistant', 'Employee Agent', A1) + \
 uc('UC-A2', 'AG-02', 'Partner Gateway Advisor Service Agent', 'Service Agent', A2) + \
 uc('UC-A3', 'AG-03', 'Application Operations Agent', 'Employee Agent', A3) + \
 uc('UC-A4', 'AG-04', 'Advisor Engagement Agent (SDR-style)', 'Sales Development Rep', A4) + \
 uc('UC-A5', 'AG-05', 'Sales Manager Coach', 'Sales Coach', A5) + '</section>'
