# -*- coding: utf-8 -*-
FEAT = ['Sales Cloud', 'Service Cloud', 'Experience Cloud', 'Data 360', 'Agentforce', 'Marketing Cloud Next', 'Slack', 'Tableau Next', 'Snowflake (via Data 360)']

def uc(i, name, col, f):
    rows = ''.join(f'<tr><td>{k}</td><td>{v}</td></tr>' for k, v in zip(FEAT, f['feat']))
    br = ''.join(f'<li><b>{a}</b> {b}</li>' for a, b in f['br'])
    wf = ''.join(f'<li>{x}</li>' for x in f['wf'])
    data = ''.join(f'<li>{x}</li>' for x in f['data'])
    def ul(xs): return '<ul>' + ''.join(f'<li>{x}</li>' for x in xs) + '</ul>'
    return f'''<article class="uc" id="{i.lower()}" style="--c:{col}"><header><span class="id">{i}</span><h3>{name}</h3></header><div class="body"><dl class="kv">
<dt>Business objective</dt><dd>{f['obj']}</dd>
<dt>Business problem</dt><dd>{f['prob']}</dd>
<dt>Primary users</dt><dd>{f['pu']}</dd>
<dt>Secondary users</dt><dd>{f['su']}</dd>
<dt>Preconditions</dt><dd>{ul(f['pre'])}</dd>
<dt>Trigger</dt><dd>{f['trig']}</dd>
<dt>Workflow</dt><dd><ol class="wf">{wf}</ol></dd>
<dt>Data required</dt><dd><ul>{data}</ul></dd>
<dt>Business rules</dt><dd><ul>{br}</ul></dd>
<dt>Feature contribution</dt><dd><div class="tbl fit"><table><thead><tr><th>Feature</th><th>Contribution</th></tr></thead><tbody>{rows}</tbody></table></div></dd>
<dt>Expected outcome</dt><dd>{f['out']}</dd>
<dt>Success metrics</dt><dd>{ul(f['met'])}</dd>
<dt>Risks</dt><dd>{ul(f['risk'])}</dd>
<dt>Open questions</dt><dd>{ul(f['q'])}</dd>
<dt>Example scenario</dt><dd><div class="persona">{f['ex']}</div></dd>
</dl></div></article>'''

U1 = dict(
 obj='Give every RM one complete, trusted profile of each advisor and firm, in Salesforce, before any conversation. @P@',
 prob='Advisor data is split across five or more systems and identities don\'t line up, so RMs assemble the picture by hand or go without it (CH-01, CH-03, CH-06, CH-07). @A@',
 pu='AEF relationship managers and sales representatives. @K@', su='Sales leadership, marketing, service agents. @A@',
 pre=['Data 360 is provisioned with a data space and connected to Sales Cloud and Service Cloud. @P@', 'The Partner Gateway data feed is agreed (platform To Be Validated). @V@', 'Snowflake tables for funds, contributions and grants are identified and accessible. @V@', 'Advisor identifiers are profiled: email, phone and FINRA CRD number if captured. @V@'],
 trig='An RM opens an advisor or firm record. Profiles also refresh on schedule as source data changes. @P@',
 wf=['Source data lands in Data 360: Salesforce accounts, contacts, opportunities, activities, applications, funds and cases; gateway registrations and applications; marketing engagement. @P@',
     'Fund, contribution and grant figures are read from Snowflake in place, without copying, where the data allows (To Be Validated). @V@',
     'Identity resolution links records for the same advisor (CRD, normalised email, phone and name) and the same firm into unified profiles. @P@',
     'Calculated insights produce advisor-level business value, funnel and engagement figures (CI-01 to CI-03) and firm roll-ups (CI-04). @P@',
     'Key figures and related engagement are shown on the advisor and firm pages, each with its source and as-of date. @P@',
     'The RM reviews the profile and opens linked records: applications, funds, cases and journeys. @P@',
     'Data stewards review match exceptions (possible over- or under-matching) weekly in phase 1. @P@'],
 data=['Firm and advisor records, opportunities, activities: Sales Cloud. @K@', 'Donor applications, donor funds, investment accounts: Sales Cloud custom records (names To Be Validated). @K@', 'Gateway registrations, logins, application events, documents: Partner Gateway. @V@', 'Email, web and event engagement: Pardot / Marketing Cloud. @V@', 'Fund assets, contributions, grants: DAF platform via Snowflake. @V@', 'Service cases: Service Cloud. @V@', 'FINRA CRD number per advisor and firm, if held. @V@'],
 br=[('UC1-BR-01', 'One unified advisor profile per real person, linked to every source record. Source records are never overwritten by Data 360. @P@'),
     ('UC1-BR-02', 'An advisor\'s current firm is the most recently confirmed firm affiliation, and the history is kept. @P@'),
     ('UC1-BR-03', 'Fund figures shown to RMs are advisor-level totals: number of funds, total fund assets, 12-month contributions and grants. Donor names appear only where the RM\'s existing access allows. @V@'),
     ('UC1-BR-04', 'Every metric shows its source and as-of date. @P@'),
     ('UC1-BR-05', 'Where two sources disagree on a name, Salesforce wins over Partner Gateway, which wins over marketing. For email and phone, the most recently updated value wins. @P@')],
 feat=['Firm and advisor pages host the profile; reuses existing relationship records. @P@', 'Open cases appear in the profile (AD-11). @P@', 'Gateway registration and application data feeds the profile. @P@', 'Ingests, unifies identities, calculates insights, enriches CRM pages. @P@', 'Summarises the profile on request (see UC-04). @P@', 'Journey membership and engagement appear in the profile (UC5-BR-04). @P@', '— (no contribution in this use case)', 'Advisor performance tab for deeper analysis. @R@', 'Provides fund, contribution and grant totals in place, without copying. @V@'],
 out='RMs stop assembling advisor context by hand. One profile per advisor, with fund performance visible at the point of contact. @P@',
 met=['Share of active advisors with a unified profile (baseline: To Be Validated). @V@', 'Duplicate advisor rate before and after unification. @V@', 'RM time to prepare for an advisor meeting (measure before setting a target). @V@', 'Weekly active RMs viewing the profile. @P@'],
 risk=['No reliable advisor key leads to over- or under-matching (R-02). @A@', 'Snowflake data is unavailable or not at advisor grain (R-01). @V@', 'Displaying donor-level data may breach confidentiality expectations (R-11). @A@'],
 q=['Is the FINRA CRD number captured for advisors and firms, and where? (Salesforce admin)', 'Which Snowflake tables hold fund, contribution and grant data, and at what grain and refresh? (IT / data)', 'What may an RM see about donors behind an advisor\'s funds? (Compliance)'],
 ex='<b>Jordan Ellis</b>, a fictional AEF RM, opens <b>Maya Brennan, CFP®</b> of <b>Harborline Wealth Partners</b> (fictional). Three source records (a Salesforce contact, a gateway registration under a personal email, and a marketing prospect) appear as one person. The header shows 6 funds, $14.2M fund assets and $1.1M 12-month contributions (as of yesterday, from Snowflake), an open service case and her journey. <span class="small">Sample scenario, fictional.</span>')

U2 = dict(
 obj='Help RMs spend their time on the advisors most likely to open or grow funds, with reasons they trust. @P@',
 prob='Existing scoring and NBA use CRM-only signals and don\'t explain themselves, so RMs fall back on habit (CH-02, CH-06). @A@',
 pu='RMs. @K@', su='Head of Sales (weights, oversight), sales managers. @A@',
 pre=['UC-01 profiles exist. @P@', 'Score weights are approved by the Head of Sales. @P@', 'The existing scoring and NBA logic is documented, so the two can be compared (R-12). @V@'],
 trig='Daily score refresh. The RM opens Home or the advisor page, or receives the morning Slack digest. @P@',
 wf=['Data 360 calculates engagement (CI-01), business value (CI-02), funnel (CI-03) and a combined priority and momentum score with reasons (CI-05), daily. @P@',
     'Scores and top three reasons are copied onto the advisor record for use in lists, reports and the work list. @P@',
     'The RM\'s Home shows up to 10 recommended actions for owned advisors, ranked by priority. @P@',
     'The RM acts (call, meeting, task) or dismisses with a reason. Dismissed items are hidden for 30 days. @P@',
     'A morning Slack digest summarises the top five advisors for each RM. @P@',
     'Managers review priority coverage and outcomes on the Tableau Next dashboard. @P@'],
 data=['CI-01 to CI-03 outputs (Data 360). @P@', 'Activity history and opportunity stage (Sales Cloud). @K@', 'Open case count (Service Cloud). @V@', 'Fund assets and contributions (Snowflake via Data 360). @V@', 'Recommendation outcomes: acted, dismissed, reason (Sales Cloud). @P@'],
 br=[('UC2-BR-01', 'Priority score 0–100 is a weighted blend of business value, engagement and momentum. Weights are configurable and approved by the Head of Sales. Initial weights are 40/35/25. @P@'),
     ('UC2-BR-02', 'Each score shows its top three reasons in plain language. @P@'),
     ('UC2-BR-03', 'The NBA list covers only the RM\'s owned advisors, with at most 10 open recommendations per RM per day. @P@'),
     ('UC2-BR-04', 'A recommendation dismissed with a reason is suppressed for 30 days. @P@'),
     ('UC2-BR-05', 'An advisor with an open high-priority service case gets a "resolve first" recommendation rather than a sales action. @P@')],
 feat=['Work list, tasks and recommendation outcomes; reuses existing Contact and Opportunity NBA where suitable. @P@', 'Open-case signal holds back sales actions (UC2-BR-05). @P@', '—', 'Calculates scores and reasons (CI-01 to CI-05) and copies them to CRM. @P@', 'Explains a score and the next best action on request (AF-02). @P@', '—', 'Morning digest to each RM. @P@', 'Manager priority and coverage dashboard. @P@', 'Business value inputs (fund assets, contributions). @V@'],
 out='RM effort concentrates on high-value, high-momentum advisors. Managers can see coverage and outcomes. @P@',
 met=['Share of recommendations acted on within 5 business days. @P@', 'New funds and contributions from top-quartile-priority advisors versus the baseline. @V@', 'Dismissal rate and top dismissal reasons (a signal of trust). @P@', 'Coverage: share of top-100 advisors contacted in 30 days. @P@'],
 risk=['RMs distrust a "black box" score (R-07). @A@', 'New scores conflict with existing scoring and NBA (R-12). @A@', 'Missing activity logging understates engagement (R-09). @A@'],
 q=['How are today\'s Advisor Segmentation and Scoring and both NBA capabilities built, and who owns them? (Salesforce admin)', 'Who approves score weights and reviews them, and how often? (Head of Sales)', 'Are RM territories and ownership clean enough to restrict lists to owned advisors? (Sales ops)'],
 ex='At 8:30 Jordan\'s Home shows Maya Brennan first, priority 86. Reasons: "Application stalled 9 days", "Attended Q4 advisor webinar", "No RM meeting logged for 47 days". Third on the list is a dormant advisor at another firm with a "resolve open case first" recommendation. <span class="small">Sample scenario, fictional.</span>')

U3 = dict(
 obj='Spot stalled fund applications within days and resolve them before donor momentum is lost. @P@',
 prob='Application status lives in Partner Gateway, and RMs learn about stalls late, often from the advisor (CH-04, CH-07). @A@',
 pu='RMs, AEF operations. @A@', su='Advisors (through Partner Gateway), sales managers. @A@',
 pre=['Gateway application events and status changes are available to Data 360 (AD-04, To Be Validated). @V@', 'Application stages and service levels are agreed with operations. @V@', 'A Slack workspace with Salesforce for Slack is approved by AEF IT. @V@'],
 trig='No status change or document upload on an application for 7 days, or pending paperwork older than 14 days. @P@',
 wf=['Gateway events (started, submitted, status changed, document uploaded) flow into Data 360. @P@',
     'The funnel insight (CI-03) tracks time in stage. The gateway activity signal (SI-01) catches bursts of activity. @P@',
     'When an application meets the stalled rule, a data action triggers a Salesforce automation. @P@',
     'The automation creates one follow-up task for the owning RM and posts one alert to #aef-advisor-signals, with no duplicates while the task is open. @P@',
     'If paperwork is blocked on AEF\'s side, operations opens a service case linked to the application. @P@',
     'The RM contacts the advisor. The advisor completes the step in Partner Gateway and sees the updated status there. @P@',
     'Pending paperwork older than 14 days escalates to the RM\'s manager. @P@'],
 data=['Application stage, dates, owner, firm and advisor (Sales Cloud / Partner Gateway). @V@', 'Document upload events (Partner Gateway). @V@', 'Linked service cases (Service Cloud). @V@', 'RM ownership and manager hierarchy (Sales Cloud). @K@'],
 br=[('UC3-BR-01', 'An application is "stalled" when it has no status change or document upload for 7 days. The threshold is To Be Validated with operations. @P@'),
     ('UC3-BR-02', 'A stalled application creates one follow-up task for the owning RM and one Slack alert, with no duplicates while the task is open. @P@'),
     ('UC3-BR-03', 'Pending-paperwork applications older than 14 days escalate to the RM\'s manager. @P@'),
     ('UC3-BR-04', 'Advisors see application status only through Partner Gateway, and only for their own applications. @P@'),
     ('UC3-BR-05', 'Slack alerts carry the application name, stage and days stalled only. No donor financial detail goes into Slack (SEC-10). @P@')],
 feat=['Application records, tasks, escalation. @P@', 'Case for paperwork blocked on AEF\'s side. @P@', 'Partner Gateway status and notifications for advisors (if Experience Cloud, To Be Validated). @V@', 'Funnel insight, gateway activity signal, data action trigger. @P@', 'Answers "what is stalled for my advisors?" (AF-03). @P@', 'Feeds the stalled-application nudge journey (see UC-05). @P@', 'Team alert and swarm channel. @P@', 'Funnel conversion and time-in-stage dashboard. @P@', '—'],
 out='Stalled applications are seen and acted on within one business day of crossing the threshold. @P@',
 met=['Median days from application start to funded (baseline To Be Validated). @V@', 'Share of stalled applications actioned within 1 business day. @P@', 'Application abandonment rate. @V@', 'Alert precision: share of alerts RMs mark useful. @P@'],
 risk=['The gateway platform and its data feed are unknown (R-03). @V@', 'Alert fatigue if thresholds are too tight. @A@', 'Slack governance not yet approved (SEC-10, R-08). @V@'],
 q=['What platform runs Partner Gateway (Experience Cloud on AEF\'s org or separate), and who owns it? (IT)', 'What are the application stages and target durations? (Operations)', 'Can the gateway emit events or must we read status changes? (IT)'],
 ex='The fictional "Okafor Family Giving Fund" application, introduced by Maya Brennan, has waited 9 days at "Pending custodian paperwork". The alert lands in #aef-advisor-signals and Jordan gets a task. Maya uploads the form in Partner Gateway that afternoon, and the status changes to "Under AEF review". <span class="small">Sample scenario, fictional.</span>')

U4 = dict(
 obj='Let RMs prepare, follow up and log activity in minutes, using a governed assistant that cites its sources. @P@',
 prob='Existing prompts are not grounded in unified data and have no governed actions, so RMs still assemble briefs and log activity by hand (CH-08, CH-01). @A@',
 pu='RMs. @K@', su='Sales managers; AEF Compliance as reviewers of agent behaviour. @A@',
 pre=['UC-01 profile and insights are available for grounding. @P@', 'Agentforce licences and the Einstein Trust Layer are enabled (To Be Validated). @V@', 'Compliance approves topics, out-of-scope rules and review process. @V@', 'Existing prompt templates are inventoried for reuse. @V@'],
 trig='The RM opens the assistant in Salesforce or Slack and asks a question or picks a suggested action. @P@',
 wf=['The RM asks, for example, "Prepare my meeting brief for Maya Brennan". @P@',
     'The assistant identifies the topic (Advisor Insights, Applications & Funds, Follow-up Actions or Service Context). @P@',
     'It retrieves only data the RM may see and composes an answer that cites its sources and as-of dates. @P@',
     'For writes (log call, create task) it shows the proposed record and waits for confirmation. @P@',
     'For email it produces a draft the RM edits and sends. It never sends on its own. @P@',
     'Out-of-scope requests (investment, tax or legal advice, charity recommendations) are politely refused. @P@',
     'Conversations are audited, and a sample is reviewed monthly by Compliance in phase 1. @P@'],
 data=['Unified advisor profile and insights (Data 360). @P@', 'Applications, funds, activities, tasks (Sales Cloud). @K@', 'Cases (Service Cloud). @V@', 'Approved prompt templates and response guidelines (AEF). @V@'],
 br=[('UC4-BR-01', 'The assistant answers only from records and data the user is allowed to see, and cites its sources. @P@'),
     ('UC4-BR-02', 'The assistant never gives investment, tax or legal advice and never recommends specific charities, in line with AEF\'s independence statement. @P@'),
     ('UC4-BR-03', 'Any write (log call, create task) requires user confirmation. Emails are drafts the RM sends. @P@'),
     ('UC4-BR-04', 'Every agent conversation is auditable. Retention is To Be Validated with Compliance. @V@')],
 feat=['Actions on records: log call, create task. @P@', 'Case summaries (AF-08). @P@', '—', 'Grounding data: unified profile and insights. @P@', 'The Advisor Relationship Assistant: topics and actions AF-01 to AF-08. @P@', '—', 'Assistant available in Slack. @P@', '—', 'Through Data 360 only, never queried directly by the agent. @P@'],
 out='Meeting preparation and post-call admin drop from tens of minutes to a few, with governed, auditable AI. @P@',
 met=['RM time on meeting preparation (baseline before target). @V@', 'Assistant weekly active RMs. @P@', 'Share of answers rated helpful; refusal accuracy in testing. @P@', 'Calls logged per RM per week. @P@'],
 risk=['Inaccurate or over-reaching answers (R-05). @A@', 'Data exposure if actions don\'t enforce user access. @A@', 'Usage-based cost (R-04, R-08). @V@'],
 q=['Which existing prompt templates are in use and by whom? (Salesforce admin)', 'What retention and review does Compliance require for AI conversations? (Compliance)', 'Which Slack workspace and channels may host the assistant? (IT)'],
 ex='Ten minutes before the call, Jordan asks the assistant for Maya\'s brief and gets a five-line summary with sources. After the call Jordan says "log the call and remind me Friday". The assistant shows both records and Jordan confirms. Asked which fund the Okafors should invest in, the assistant declines and explains why. <span class="small">Sample scenario, fictional.</span>')

U5 = dict(
 obj='Reach the right advisors at the right stage with onboarding, nurture and re-engagement, coordinated with RMs. @P@',
 prob='Advisor communications are not driven by behaviour such as registration, stalls or dormancy, and RMs don\'t see what marketing sends (CH-05). @A@',
 pu='AEF Marketing. @A@', su='RMs (notified, can exclude), Head of Sales. @A@',
 pre=['Marketing Cloud Next is licensed and connected to Data 360 (To Be Validated against current Pardot / Marketing Cloud). @V@', 'Advisor consent is captured per email address. @V@', 'Journey content and owners are agreed. @V@'],
 trig='An advisor enters a Data 360 segment: new registrant, high value with low engagement, dormant, or stalled application. @P@',
 wf=['Marketing builds segments SEG-01 to SEG-04 on unified advisors in Data 360. @P@',
     'Only advisors with valid marketing consent are activated (UC5-BR-01). @P@',
     'Marketing Cloud Next places each advisor in at most one journey, by priority (UC5-BR-02). @P@',
     'The owning RM is notified and can exclude the advisor (UC5-BR-03). @P@',
     'Journey engagement (sends, opens, clicks, gateway visits) flows back to the profile within 24 hours. @P@',
     'Advisors who convert, for example by completing an application, leave the journey automatically. @P@'],
 data=['Segments and consent per email address (Data 360). @P@', 'Gateway registration and application status (Partner Gateway). @V@', 'RM ownership and exclusion flag (Sales Cloud). @P@', 'Journey engagement (Marketing Cloud Next). @P@'],
 br=[('UC5-BR-01', 'Only advisors with valid marketing consent on the contact point are activated. @P@'),
     ('UC5-BR-02', 'An advisor is in at most one onboarding or nurture journey at a time. Priority: stalled application, then new registrant, then re-engagement. @P@'),
     ('UC5-BR-03', 'RMs are notified when an owned advisor enters a journey and can exclude that advisor. @P@'),
     ('UC5-BR-04', 'Journey engagement flows back to the advisor\'s 360 profile within 24 hours. @P@')],
 feat=['RM notification and exclusion field on the advisor record. @P@', '—', 'Gateway landing pages the journeys link to. @V@', 'Segments SEG-01 to SEG-04 and consent. @P@', 'Content drafting for marketers, if adopted later. @R@', 'Journeys, sends and engagement capture. @P@', 'Optional journey alerts to RMs. @R@', 'Journey KPIs. @P@', '—'],
 out='Behaviour-driven journeys move advisors from registration to first fund, and from dormancy back to activity, without clashing with RM outreach. @P@',
 met=['Registration to first-fund conversion within 90 days. @V@', 'Dormant-advisor reactivation rate. @V@', 'Journey engagement rates versus today\'s campaigns. @V@', 'Share of activated advisors with valid consent: target 100%. @P@'],
 risk=['Pardot / Marketing Cloud Next ownership and migration path unclear (R-06). @V@', 'Consent data incomplete (SEC-06). @A@', 'Conflicting RM and marketing contact. @A@'],
 q=['Which marketing products and editions does AEF own today, and what is the plan for Pardot? (Marketing lead)', 'Where is advisor email consent captured today? (Marketing / Compliance)', 'Who writes and approves advisor journey content? (Marketing lead)'],
 ex='Because her application is stalled, Maya enters SEG-04 and the "Stalled application assist" journey: one email with a checklist and a gateway link. Jordan is notified and leaves her in. She clicks through, and the engagement shows on her profile the next morning. <span class="small">Sample scenario, fictional.</span>')

UCS = ('<section class="s" id="s7" data-n="7" data-t="Detailed use cases"><h2><span class="n">7</span>Detailed use cases</h2>'
 '<p class="concl">Five use cases turn the eight challenges into buildable requirements. They share one hero advisor so the whole story can be followed end to end.</p>'
 '<p>Example scenarios use fictional people and firms: RM Jordan Ellis, advisor Maya Brennan, CFP® of Harborline Wealth Partners, and manager Priya Nair. They match the <a href="https://claude.ai/artifact/YMqQ7HoFNbgNxmhVhh5rKs#contact-maya-brennan">demo</a>.</p>'
 + uc('UC-01', 'Advisor 360 Intelligence profile', 'var(--blue)', U1)
 + uc('UC-02', 'Advisor prioritisation and Next Best Action', 'var(--red)', U2)
 + uc('UC-03', 'Application-to-fund funnel and stalled-application alerts', '#b07a00', U3)
 + uc('UC-04', 'Agentforce relationship assistant for RMs', '#111418', U4)
 + uc('UC-05', 'Segment-driven advisor onboarding, nurture and re-engagement', 'var(--grn)', U5)
 + '</section>')
