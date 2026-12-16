from helpers import table, ul, code, sec

DOCS = 'https://developer.salesforce.com/docs/einstein/genai/guide/'
BUILDER = 'https://www.salesforce.com/agentforce/agent-builder/'
SCRIPT = 'https://www.salesforce.com/agentforce/script/'
AFHOME = 'https://www.salesforce.com/agentforce/'
PRICING = 'https://www.salesforce.com/agentforce/pricing/'

D360 = [('BRD', 'https://claude.ai/artifact/GLAafQE5jh4kQxWJ3uQXGi'), ('Architecture', 'https://claude.ai/artifact/9eC81v6fAGgyxw1yJCMjdk'),
        ('Demo', 'https://claude.ai/artifact/YMqQ7HoFNbgNxmhVhh5rKs'), ('Demo guide', 'https://claude.ai/artifact/FP6DrWPrsYBpSThEu3wEkF'),
        ('Potential Problems', 'https://claude.ai/artifact/Pkk65Q8zUCE1doC9QUSnSV'), ('DevOps', 'https://claude.ai/artifact/PGYaTzisXyGaXKQjp9A2jL')]
NEW = [('A · Agentforce BRD', 'Agents, use cases, rules', 'https://claude.ai/artifact/3Jww41CEBuN5SNf4DgnAFk'),
       ('C · Agentforce Demo', 'Clickable sample org with all five agents', 'https://claude.ai/artifact/9iL2UYPFcJH4tJLbaRVDnn'),
       ('C · Demo guide', 'Talk tracks and screen map', 'https://claude.ai/artifact/S6eZ5zdr52M71nZNq7mcDr'),
       ('D · Potential Problems', 'Agentforce implementation issues', 'https://claude.ai/artifact/Wh3vrraChTc9tQsxWoBLvV'),
       ('E · DevOps &amp; Copado', 'Agent lifecycle and releases', 'https://claude.ai/artifact/XCN94vqpweyvw96s1a7hvW')]

RAIL = [('a1', 'Document info'), ('a2', 'Decisions'), ('a3', 'Overall'), ('a4', 'Features'), ('a5', 'Integration'), ('a6', 'Data model'),
        ('a7', 'By agent'), ('a8', 'UI'), ('a9', 'Security'), ('a10', 'Licences'), ('a11', 'Risks'), ('a12', 'Build &amp; deploy'),
        ('a13', 'NFRs'), ('a14', 'Traceability'), ('a15', 'Readiness')]

HERO = '''<header>
<div class="strip"><div class="wrap"><b>AEF Agentforce – Solution Architecture</b><span>Five agents on the Advisor 360 foundation</span><span>Version 1.1 · draft for review</span><span>16 Dec 2026</span><span>Prepared by Twopir Consulting</span></div></div>
<div class="wrap hero">
<h1>Five governed agents act on one Data 360 advisor profile</h1>
<p class="lead">This design adds five purpose-built agents to the Advisor 360 platform designed in the Data 360 set. Each agent has a narrow job, reads the same unified advisor, firm, application and fund data, and acts only through Flows and Apex actions that re-check access. Everything an agent sends to an advisor is a draft a person approves in phase 1. The build is mostly configuration in Agentforce Builder; custom code is two Apex invocable classes, used where an ownership check cannot be expressed in a Flow. [[REC]]</p>
<div class="verdict">
<div><b>Readiness</b>Ready for discovery validation, not for build. The Data 360 Slice 1 profile and six answers gate Phase 0 (a15).</div>
<div><b>Decision needed</b>Confirm the Partner Gateway platform (AD-04), the Agentforce consumption model for the org (AD-20) and the outreach autonomy AEF Compliance accepts (AD-17).</div>
<div><b>First slice</b>AG-01 Advisor Relationship Assistant for one RM team, read-only topics first, then confirmed write actions.</div>
</div>
<div class="dgm" id="hero-dgm">
<p class="cap">Overall architecture (a3): channels on top, the Data 360 foundation at the bottom. Select any box to jump to its design.</p>
<svg id="arch" role="group" aria-label="Layered architecture: users and channels, five agents, Agentforce platform, system of action, Data 360 foundation"></svg>
</div>
</div>
</header>
<nav class="rail" aria-label="Sections"><div class="scroll" id="rail">%s</div></nav>
<main>''' % ''.join('<a href="#%s"><span>%s</span>%s</a>' % (i, i, t) for i, t in RAIL)

A1 = '''<div class="grid2">
<div class="card"><h4>About this document</h4>
<dl class="kv">
<dt>Purpose</dt><dd>Turn the Agentforce requirements (UC-A1 to UC-A5, one per agent) into a design the delivery team can build on the real platform and AEF can approve.</dd>
<dt>Audience</dt><dd>AEF business leaders and technical team; Twopir delivery team. Each agent tab in a7 is detailed enough to configure from.</dd>
<dt>Version</dt><dd>1.1, 16 Dec 2026, draft for review. v1.1 aligns the fictional people and records with the Agentforce demo v2 (Sarah Chen, Lakeside Wealth Partners, Tom Reyes, Lena Park, Ravi Menon).</dd>
<dt>Client</dt><dd>American Endowment Foundation (AEF). The identification was supplied as “likely”; confirm against the project record. [[TBV]]</dd>
<dt>Reviewers</dt><dd>AEF Head of Sales, RM lead, operations lead, service lead, Marketing lead, Salesforce admin/IT, Compliance; Twopir solution architect. Names to be added.</dd>
<dt>Modes</dt><dd><b>Client-specific</b> (client brief + aefonline.org) and <b>Feature-specific</b> (Agentforce), extending the Data 360 foundation. Industry patterns are labelled Assumption.</dd>
<dt>Builds on</dt><dd>The Data 360 set: decisions AD-01 to AD-12, integrations INT-01 to INT-10, match rules MR-1 to MR-4, insights CI-01 to CI-05, SI-01, DA-01, segments SEG-01 to SEG-04, controls SEC-01 to SEC-10, risks R-01 to R-12. They are reused here, not redefined.</dd>
</dl></div>
<div class="card"><h4>Inputs and sources</h4>
<ul>
<li>Client brief supplied to Twopir, 16 Dec 2026 [[KC]]</li>
<li>aefonline.org pages read 16 Dec 2026: <a href="https://www.aefonline.org/about-aef/">About</a>, <a href="https://www.aefonline.org/advisors/">Advisors</a>, <a href="https://www.aefonline.org/donors/">Donors</a>, <a href="https://www.aefonline.org/partner-gateway-welcome/">Partner Gateway</a>, <a href="https://www.aefonline.org/granting-guidelines/">Granting guidelines</a>, <a href="https://www.aefonline.org/news/">News</a> [[KC]]</li>
<li>Official Salesforce pages read 16 Dec 2026: <a href="''' + BUILDER + '''">Agentforce Builder</a>, <a href="''' + SCRIPT + '''">Agent Script</a>, <a href="''' + AFHOME + '''">Agentforce</a>, <a href="''' + PRICING + '''">Agentforce pricing</a></li>
<li>Agentforce Developer Guide: <a href="''' + DOCS + '''">developer.salesforce.com</a>. This page could not be read during preparation, so every metadata, CLI and template-type detail taken from it is marked To Be Validated.</li>
</ul>
<p class="small">Product names: Agentforce (agents built in Agentforce Builder inside Agentforce Studio), Atlas Reasoning Engine, Agent Script, Einstein Trust Layer, Data 360 (formerly Data Cloud), Marketing Cloud Next, Tableau Next, Experience Cloud, Salesforce for Slack. Newer Salesforce copy calls topics “subagents”; we write “topic”.</p>
</div>
</div>
<div class="zone">
<p><b>Evidence labels.</b> One per substantive statement: [[KC]] stated by AEF, its website or an official Salesforce page read for this work · [[AS]] unconfirmed · [[PR]] what Twopir recommends AEF require · [[TBV]] confirm before relying on it · [[REC]] Twopir’s judgement.</p>
<p><b>Build types.</b> [[OOB]] standard feature, switched on · [[CFG]] declarative setup (Agentforce Builder, Flows, prompt templates, pages) · [[CUS]] code (Apex, LWC).</p>
<p class="small">Object and field names in code are placeholders marked as such; AEF’s real API names are not known and are To Be Validated. Code samples are illustrative and must be validated in a sandbox.</p>
</div>
<h4>Related documents</h4>
<div class="rel">''' + ''.join('<a href="%s"><b>%s</b>%s</a>' % (u, t, s) for t, s, u in NEW) + '''</div>
<p class="small">Foundation: Data 360 Advisor 360 set · ''' + ' · '.join('<a href="%s">%s</a>' % (u, t) for t, u in D360) + '''</p>'''

ADS_REUSED = [
 ('AD-01', 'Data 360 is the unification and insight layer; Sales Cloud is the system of action.', 'Agents ground on the unified profile instead of each assembling context from five systems.'),
 ('AD-02', 'Advisor identity ruleset ADV1, firms FRM1, CRD where captured.', 'AG-01, AG-04 and AG-05 depend on one advisor, not three source records.'),
 ('AD-03', 'Snowflake read through zero-copy query federation.', 'Fund figures reach agents only as CI-02 / CI-04 results, never by a direct agent query to Snowflake.'),
 ('AD-04', 'Partner Gateway path decided in discovery.', 'Gates AG-02: the advisor-facing agent needs a channel on the gateway.'),
 ('AD-05', 'Daily insights; DA-01 for real-time gateway signals.', 'AG-03 works the stalled queue DA-01 and the daily Flow create.'),
 ('AD-06', 'Enrichments first; one LWC (UI-01).', 'Agent actions read copy-field enrichments through Flows, the cheapest grounding path.'),
 ('AD-07', 'One employee agent in Lightning and Slack.', '<b>Superseded in scope by AD-13</b>: AG-01 is that agent; four more are added.'),
 ('AD-08', 'Marketing Cloud Next activates segments; Pardot coexists.', 'AG-04 drafts outreach that must not collide with journeys (UCA4-BR-02).'),
 ('AD-09', 'Slack via Salesforce for Slack and Flow actions.', 'AG-01, AG-03 and AG-05 are also deployed in Slack.'),
 ('AD-10', 'Tableau Next for managers.', 'AG-05 explains metrics from the same semantic model.'),
 ('AD-11', 'Service Cloud cases for advisor requests.', 'AG-02 creates cases and hands off through Omni-Channel.'),
 ('AD-12', 'One default data space in phase 1.', 'Agents ground in the default data space only.'),
]

ADS = [
 ('AD-13', 'Five purpose-built agents (AG-01 to AG-05), each with 2 to 4 topics, instead of one agent with every topic.', 'Each audience (RMs, advisors, operations, managers) has different data rights, channels and risk. Small agents route more reliably, test faster and can be activated one at a time.', 'One employee agent with 13 topics plus one service agent.', 'Agent count against AEF’s licence and Flex Credit budget [[TBV]]', '[[REC]]'),
 ('AD-14', 'AG-02 on Partner Gateway runs as a dedicated, least-privilege agent user. Every action resolves the advisor from the verified messaging session and filters records to that advisor in Apex.', 'An external agent must never rely on the model to keep one advisor’s data from another (R-14). The ownership filter is code, tested like any other access rule.', 'No external agent; a static FAQ and status page only.', 'Gateway platform and authenticated messaging support (AD-04) [[TBV]]', '[[REC]]'),
 ('AD-15', 'Actions are Flows first. Apex <code>@InvocableMethod</code> classes only for ownership checks or multi-object reads. Prompt templates for any generated text.', 'Flows are configuration AEF admins can maintain. Apex where a Flow cannot express a secure, testable query.', 'Apex for every action (more code, more coverage to maintain).', 'Existing Flow and Apex inventory that can be reused [[TBV]]', '[[REC]]'),
 ('AD-16', 'Grounding layers: record merge fields, then Flow or Apex grounding, then the Data 360 data graph for the unified advisor, then a knowledge retriever for AEF program documents.', 'Use the cheapest, most exact source first; retrieval only for policy text where wording matters.', 'Apex assembles all context into one large prompt (harder to maintain, costlier).', 'Data graph and retriever availability in AEF’s Data 360 edition [[TBV]]', '[[REC]]'),
 ('AD-17', 'Human in the loop for every outbound communication in phase 1: AG-04 drafts, an RM approves and sends; AG-01 drafts only; AG-02 replies only inside the authenticated chat.', 'AEF’s independence position and advisors’ own firm rules make unsupervised outreach a compliance risk (R-16).', 'Autonomous SDR sending with guardrails.', 'AEF Compliance sign-off on the autonomy level [[TBV]]', '[[PR]]'),
 ('AD-18', 'Deterministic steps (identity verification, hand-off conditions, approval routing) are written in Agent Script or enforced in action logic, not left to free reasoning.', 'Agent Script is “the new language for building and powering agents in Agentforce Builder” [[KC]]; fixed steps should not vary run to run.', 'Instructions only, with tests to catch drift.', 'Agent Script availability and syntax for AEF’s org [[TBV]]', '[[REC]]'),
 ('AD-19', 'Testing Center batch tests are a release gate: at least 90% of test cases select the expected topic and action before activation in UAT and production.', 'Agent behaviour is not deterministic; a measured pass rate replaces “it looked fine”.', 'Manual scripted testing only.', 'Threshold agreed with AEF; test case count per agent [[TBV]]', '[[PR]]'),
 ('AD-20', 'One Agentforce consumption model for the org, chosen before AG-02 goes live, with an action budget per agent and monthly monitoring.', 'Salesforce states Flex Credits and per-conversation pricing cannot be used in the same org [[KC]]; AG-02 is customer-facing, the others are employee agents.', 'Per-conversation for AG-02 with a separate org (not recommended).', 'AEF contract and consumption forecast with the Salesforce account team [[TBV]]', '[[REC]]'),
]

INTS = [
 {'id': 'c-panel', 'ref': 'Channel', 'name': 'Lightning agent panel', 'short': 'AG-01, AG-03, AG-05', 'dir': 'User ↔ agent', 'pat': 'Standard Agentforce panel on Lightning record pages and Home', 'ag': 'AG-01, AG-03, AG-05', 'auth': 'Salesforce login; agent runs actions as the user', 'err': 'Action errors shown in the conversation; no partial writes (Flow fault paths)', 'st': '[[OOB]]'},
 {'id': 'c-slack', 'ref': 'INT-08', 'name': 'Agentforce in Slack', 'short': 'DMs and #aef-advisor-signals', 'dir': 'User ↔ agent', 'pat': 'Agentforce deployed to Slack through the Salesforce for Slack connection', 'ag': 'AG-01, AG-03, AG-05', 'auth': 'Slack user mapped to Salesforce user', 'err': 'Unmapped users refused with a link to connect accounts', 'st': '[[CFG]] [[TBV]]'},
 {'id': 'c-chat', 'ref': 'Channel', 'name': 'Partner Gateway web chat', 'short': 'Messaging for In-App and Web (TBV)', 'dir': 'Advisor ↔ AG-02', 'pat': 'Embedded messaging deployment on the Experience Cloud site, routed by Omni-Channel to AG-02', 'ag': 'AG-02', 'auth': 'Authenticated advisor; verified identity passed to the messaging session', 'err': 'If verification fails, the agent answers public program questions only and offers a case', 'st': '[[CFG]] [[TBV]]'},
 {'id': 'c-mobile', 'ref': 'Channel', 'name': 'Salesforce mobile app', 'short': 'AG-01 on the go', 'dir': 'User ↔ agent', 'pat': 'Same employee agent in the mobile app', 'ag': 'AG-01', 'auth': 'Salesforce login', 'err': 'As Lightning', 'st': '[[OOB]] [[TBV]]'},
 {'id': 'c-actions', 'ref': 'Runtime', 'name': 'Agent actions', 'short': 'Flows and Apex', 'dir': 'Agent → platform', 'pat': 'Autolaunched Flows and Apex invocable methods registered as agent actions', 'ag': 'All', 'auth': 'Employee agents: the user. AG-02: the agent user', 'err': 'Fault paths return a plain message and log to the action log object', 'st': '[[CFG]] [[CUS]]'},
 {'id': 'c-prompt', 'ref': 'Runtime', 'name': 'Prompt templates', 'short': 'PT-01 to PT-08', 'dir': 'Agent → LLM via Trust Layer', 'pat': 'Prompt Builder templates grounded by merge fields, Flow/Apex and data graph', 'ag': 'All', 'auth': 'Runs with the invoking user’s access to merge fields', 'err': 'Empty grounding returns “no data” wording, never a guess', 'st': '[[CFG]]'},
 {'id': 'c-handoff', 'ref': 'Runtime', 'name': 'Hand-off to a human', 'short': 'Omni-Channel transfer', 'dir': 'AG-02 → service specialist', 'pat': 'Escalation routes the messaging session to an Omni-Channel queue in the Service Console', 'ag': 'AG-02', 'auth': 'Service specialist licence and queue membership', 'err': 'Out of hours: case created, advisor told the response time', 'st': '[[CFG]]'},
 {'id': 'INT-01', 'ref': 'INT-01', 'name': 'Sales Cloud → Data 360', 'short': 'CRM connector', 'dir': 'Into Data 360', 'pat': 'Reused from the Data 360 set', 'ag': 'All (via data graph and enrichments)', 'auth': 'Data 360 integration', 'err': 'As Data 360 set', 'st': '[[CFG]]'},
 {'id': 'INT-03', 'ref': 'INT-03', 'name': 'Partner Gateway → Data 360', 'short': 'Gateway events', 'dir': 'Into Data 360', 'pat': 'CRM connector or Ingestion API (AD-04)', 'ag': 'AG-02, AG-03', 'auth': 'Per AD-04', 'err': 'As Data 360 set', 'st': '[[TBV]]'},
 {'id': 'INT-06', 'ref': 'INT-06', 'name': 'Data 360 → Sales Cloud', 'short': 'Enrichments, DA-01', 'dir': 'Out of Data 360', 'pat': 'Copy fields, related lists, platform event to Flow', 'ag': 'AG-01, AG-03, AG-04, AG-05', 'auth': 'Data 360 permission sets (SEC-02)', 'err': 'As Data 360 set', 'st': '[[CFG]]'},
 {'id': 'INT-08', 'ref': 'INT-08', 'name': 'Salesforce ↔ Slack', 'short': 'Flow Slack actions', 'dir': 'Both', 'pat': 'Salesforce for Slack app; Flow Slack actions for swarm posts (AFO-06)', 'ag': 'AG-03, AG-04', 'auth': 'Slack workspace admin approval', 'err': 'Failed post logged; task still created', 'st': '[[CFG]]'},
 {'id': 'c-know', 'ref': 'KN-01..05', 'name': 'Knowledge and retriever', 'short': 'AEF program documents', 'dir': 'Into Salesforce', 'pat': 'Program documents loaded as Knowledge articles, indexed for retrieval', 'ag': 'AG-02, AG-04', 'auth': 'Knowledge visibility per channel', 'err': 'No match: agent says it cannot confirm and offers a person', 'st': '[[CFG]] [[TBV]]'},
 {'id': 'c-email', 'ref': 'Runtime', 'name': 'Approved outbound email', 'short': 'RM sends AG-04 drafts', 'dir': 'Salesforce → advisor', 'pat': 'Email sent from the RM’s connected mailbox or Salesforce email after approval', 'ag': 'AG-04, AG-01', 'auth': 'RM user; consent checked (UCA4-BR-01)', 'err': 'Bounce and opt-out update the contact point', 'st': '[[CFG]]'},
 {'id': 'c-audit', 'ref': 'SEC-13', 'name': 'Audit and analytics', 'short': 'Trust Layer audit, transcripts', 'dir': 'Agent → storage', 'pat': 'Trust Layer audit and feedback data; agent analytics', 'ag': 'All', 'auth': 'Admins and Compliance only', 'err': 'Retention per AEF policy', 'st': '[[OOB]] [[TBV]]'},
]


def a4():
    o = []
    o.append('<h3 id="a4-platform">a4.1 Agentforce platform services</h3>')
    o.append('<p>All five agents are built in <b>Agentforce Builder</b>, inside Agentforce Studio in the App Launcher. Builder offers prebuilt templates including Service Agent, Employee Agent, Sales Development Rep, Sales Coach, Campaign Agent and Setup Agent, and three ways to build on the same metadata: AI assistance, a natural-language canvas and Agent Script. [[KC]] (<a href="' + BUILDER + '">Agentforce Builder</a>). The <b>Atlas Reasoning Engine</b> classifies each request to a topic, then plans and calls actions [[KC]] (<a href="' + AFHOME + '">Agentforce</a>).</p>')
    o.append(table(['Building block', 'How AEF uses it', 'Build type'], [
        ('Agent', 'Five agents, one per use case (AD-13). Each has a name, a role description, a running user and channels.', '[[CFG]]'),
        ('Topic', 'A job the agent can do, with a classification description (when to pick it), scope (what it may do) and instructions (how). 13 topics, TP-01 to TP-13.', '[[CFG]]'),
        ('Action', 'What a topic calls: Flow, Apex invocable method, prompt template or standard action. 34 actions in total (a7).', '[[CFG]] [[CUS]]'),
        ('Instructions', 'Natural-language rules per topic plus agent-wide rules (no advice, cite sources, confirm writes). Written out in each a7 tab.', '[[CFG]]'),
        ('Variables / context', 'Record Id from the page, the user, and for AG-02 the messaging session that identifies the advisor.', '[[CFG]] [[TBV]]'),
        ('Agent Script', 'Fixed steps: AG-02 identity verification, hand-off rules, AG-04 approval routing (AD-18).', '[[CFG]] [[TBV]]'),
        ('Testing', 'Batch test cases run in Builder; simulator and trace show topic selected, actions called, variable changes and timing [[KC]].', '[[OOB]]'),
    ], idcol=False))
    o.append('<h3 id="a4-channels">a4.2 Channels and running context</h3>')
    o.append(table(['Agent', 'Template base', 'Runs actions as', 'Channels', 'Hand-off'], [
        ('AG-01', 'Employee Agent [[KC]]', 'The signed-in RM (user context)', 'Lightning panel on Home, Advisor and Firm pages; Slack; mobile [[TBV]]', 'None needed; RM is the human'),
        ('AG-02', 'Service Agent [[KC]]', 'Dedicated agent user with a minimal permission set (SEC-11)', 'Partner Gateway web chat through Messaging for In-App and Web [[TBV]]', 'Omni-Channel queue “Advisor Service” in the Service Console'),
        ('AG-03', 'Employee Agent [[KC]]', 'The signed-in operations specialist', 'Lightning panel on the application queue and record; Slack', 'Escalation to the RM or manager via task'),
        ('AG-04', 'Sales Development Rep [[KC]]', 'Runs for the owning RM; drafts only (AD-17)', 'Works in the background on segment lists; drafts appear in the RM approval queue (SCR-A07)', 'RM approves, edits or rejects every draft'),
        ('AG-05', 'Sales Coach [[KC]] with Employee Agent topics', 'The signed-in manager (role hierarchy)', 'Lightning panel on the coaching page; Slack; Tableau Next context [[TBV]]', 'None'),
    ]))
    o.append('<p class="small">Whether an employee agent’s Flow actions run in the user’s context, and how the service agent user is configured, follow the Agentforce Developer Guide; confirm both in the sandbox for the org’s release. [[TBV]]</p>')

    o.append('<h3 id="a4-d360">a4.3 Data 360 grounding (from the Data 360 set)</h3>')
    o.append('<p>The agents do not query source systems. They read what the Data 360 set already builds: the unified advisor and firm (ADV1, FRM1), insights CI-01 to CI-05 copied to Contact and Account fields, segment membership SEG-01 to SEG-04, related-list enrichments of applications, funds and engagement, and the DA-01 stalled-application signal. [[REC]]</p>')
    o.append(table(['Grounding source', 'Used by', 'How the agent reaches it', 'Freshness', 'Build type'], [
        ('Copy-field enrichments (priority score, reasons, business value, engagement)', 'AG-01, AG-04, AG-05', 'Flow reads Contact fields in user context', 'Daily, after CI runs', '[[CFG]]'),
        ('Related-list enrichments (applications, funds, engagement timeline)', 'AG-01, AG-03', 'Flow or prompt template merge', 'Per Data 360 refresh', '[[CFG]]'),
        ('Data graph: unified advisor with applications, funds, cases, engagement', 'AG-01 (PT-01, PT-02), AG-05', 'Prompt template grounding on the data graph [[TBV]]', 'Per graph refresh', '[[CFG]] [[TBV]]'),
        ('Segment membership SEG-01, SEG-03', 'AG-04', 'Segment flag copied to Contact, read by Flow', 'Segment publish (12 or 24 h)', '[[CFG]]'),
        ('DA-01 platform event and stalled flag', 'AG-03', 'Flow on the application object', 'Event-driven plus daily Flow', '[[CFG]]'),
        ('Search index and retriever over KN-01 to KN-05', 'AG-02, AG-04', 'Knowledge retrieval action [[TBV]]', 'On article publish', '[[CFG]] [[TBV]]'),
    ], idcol=False))
    o.append('<div class="zone"><b>Access warning.</b> Record sharing does not protect Data 360 data or data-graph grounding. Agents therefore never pass a record Id chosen from free text to a Data 360 read: Flows and Apex first confirm the user can see the Contact (or, for AG-02, that the advisor owns the application), then read. (SEC-02, SEC-04) [[REC]]</div>')

    o.append('<h3 id="a4-knowledge">a4.4 Knowledge sources KN-01 to KN-05</h3>')
    o.append(table(['ID', 'Source', 'Status', 'Ingestion route', 'Owner', 'Audience'], [
        ('KN-01', 'Program Description', 'Exists publicly, linked from aefonline.org/advisors [[KC]]; current text to be supplied by AEF [[TBV]]', 'Knowledge article per section, with effective date', 'AEF Compliance', 'Advisors (AG-02), RMs'),
        ('KN-02', 'Gift Acceptance Policy', 'As KN-01 [[KC]]', 'As KN-01', 'AEF Compliance', 'Advisors, RMs'),
        ('KN-03', 'Granting Policy', 'As KN-01 [[KC]]', 'As KN-01', 'AEF Compliance', 'Advisors, RMs'),
        ('KN-04', 'Investment Policy Statement', 'As KN-01 [[KC]]', 'As KN-01', 'AEF Compliance / Investments', 'Advisors, RMs'),
        ('KN-05', 'Partner Gateway FAQ', 'Proposed [[PR]]', 'New articles written from service case themes', 'AEF Service lead', 'Advisors'),
    ]))
    o.append('<p>Articles are the single source of program facts (minimums, fees, accepted assets, grant rules). The agent quotes them with a citation and never paraphrases a number from memory (UCA2-BR-02). Articles are indexed for retrieval; only published articles with the “Agent: Advisor” channel flag are retrievable by AG-02. [[PR]] Retriever and search index configuration follows the Agentforce Data Library / Data 360 retriever docs [[TBV]].</p>')

    o.append('<h3 id="a4-prompts">a4.5 Prompt templates PT-01 to PT-08</h3>')
    o.append('<p>Template types follow Prompt Builder (Record Summary, Sales Email, Field Generation, Flex); the exact type names available depend on the org’s release. [[TBV]] Every template carries the same guardrail block (below) and returns “no data” wording when grounding is empty.</p>')
    o.append(table(['ID', 'Template', 'Type', 'Grounding', 'Used by'], [
        ('PT-01', 'Advisor relationship summary', 'Record Summary on Contact [[TBV]]', 'Contact merge fields, CI-05 reasons, data graph (applications, funds, cases)', 'AFA-01'),
        ('PT-02', 'Meeting brief', 'Flex [[TBV]]', 'PT-01 grounding + last 5 activities + open tasks (Flow)', 'AFA-09'),
        ('PT-03', 'Follow-up email draft', 'Sales Email [[TBV]]', 'Contact, last activity, application status (Flow)', 'AFA-06'),
        ('PT-04', 'Case summary', 'Record Summary on Case [[TBV]]', 'Case fields, last 10 messages', 'AFA-10'),
        ('PT-05', 'Application checklist summary', 'Flex [[TBV]]', 'Application, documents, custodian status (Flow)', 'AFO-01'),
        ('PT-06', 'Document issue classifier', 'Flex [[TBV]]', 'Document rejection reason text; returns one of a fixed picklist', 'AFO-02'),
        ('PT-07', 'Outreach email draft', 'Sales Email [[TBV]]', 'Contact, segment reason, engagement (CI-01), approved KN snippet', 'AFE-02'),
        ('PT-08', 'Coaching brief', 'Flex [[TBV]]', 'RM’s team metrics (CI-02, CI-04, CI-05), opportunities, activity counts', 'AFM-04'),
    ]))
    o.append(code('Prompt template', 'PT-01 text · illustrative — validate in org', '''You are preparing a relationship summary for an AEF relationship manager.
AEF is an independent donor-advised fund sponsor. Financial advisors are AEF's partners.

Use ONLY the data below. If a field is empty, say "not recorded". Never estimate numbers.
Do not give investment, tax or legal advice. Do not recommend charities.
Do not name donors unless they appear in the data below.

Advisor: {!$Input:Contact.Name}, {!$Input:Contact.Title}, {!$Input:Contact.Account.Name}
Priority score: {!$Input:Contact.Priority_Score} (as of {!$Input:Contact.Priority_Score_Date})
Top reasons: {!$Input:Contact.Priority_Reasons}
Applications, funds and cases (from Data 360): {!$Flow:Get_Advisor_Grounding.Prompt}

Write: 1) a two-sentence relationship summary; 2) open items, each with its source;
3) one suggested next step for the RM. End with "Sources:" and list the records used.

-- Merge field names are placeholders; replace with AEF's API names. Field names are To Be Validated.'''))

    o.append('<h3 id="a4-actions">a4.6 Actions: Flow pattern (example AFA-07 Log call)</h3>')
    o.append('<p>Most actions are autolaunched Flows registered as agent actions. Each Flow has typed inputs and outputs with clear descriptions (the agent reads them to decide what to pass), a fault path that returns a plain message, and no hard-coded Ids. [[REC]]</p>')
    o.append('<div class="card"><h4>Flow “Agent – Log Advisor Call” (AFA-07) [[CFG]]</h4><ol class="steps">'
             '<li><b>Type and context.</b> Autolaunched Flow, no trigger. Runs in user context so the task is created as the RM and sharing applies. [[TBV]] confirm the run-as behaviour for agent-invoked Flows in the org.</li>'
             '<li><b>Inputs.</b> <code>contactId</code> (Text, required: “Salesforce Id of the advisor Contact the call was with”), <code>callSummary</code> (Text, required), <code>callDate</code> (Date, optional, default today), <code>nextStep</code> (Text, optional).</li>'
             '<li><b>Get Records.</b> Contact where Id = contactId. Decision: if not found, set <code>resultMessage</code> = “I couldn’t find that advisor, or you don’t have access.” and end.</li>'
             '<li><b>Create Records.</b> Task: Subject “Call: ” + first 60 characters of summary; Description = callSummary; WhoId = contactId; WhatId = Contact.AccountId; TaskSubtype = Call; Status = Completed; ActivityDate = callDate; OwnerId = running user.</li>'
             '<li><b>Optional.</b> If nextStep is filled, create a second open Task due in 7 days (AFA-08 logic reused as a subflow).</li>'
             '<li><b>Outputs.</b> <code>taskId</code>, <code>resultMessage</code> (“Logged the call with Sarah Chen on 16 Dec.”).</li>'
             '<li><b>Fault path.</b> Any DML error: <code>resultMessage</code> = “The call wasn’t saved: ” + fault message; nothing partial is left.</li>'
             '<li><b>Agent action settings.</b> Action description “Logs a completed call with an advisor as an activity”; require user confirmation before running [[TBV]]; show <code>resultMessage</code> in the conversation.</li></ol></div>')

    o.append('<h3 id="a4-apex">a4.7 Actions: Apex pattern (example AFS-02 Get my application status)</h3>')
    o.append('<p>AG-02 runs as an agent user, not as the advisor. <code>UserInfo</code> therefore returns the agent user, so the advisor’s identity must come from the verified messaging session, never from text the advisor types. The class resolves the session to the advisor’s Contact, then returns only applications where that Contact is the advisor of record. <code>with sharing</code> and <code>WITH USER_MODE</code> enforce the agent user’s own (minimal) access; the ownership filter is the control that separates advisors. (AD-14, SEC-04, SEC-11) [[REC]]</p>')
    o.append(code('Apex', 'GetMyApplicationStatus.cls · illustrative — validate in org', '''/**
 * AFS-02 Get my application status (AG-02 Partner Gateway Advisor Service Agent).
 * Object/field API names are PLACEHOLDERS: Donor_Application__c, Advisor__c,
 * Status__c, Missing_Documents__c, Last_Status_Change__c. Replace with AEF's names (TBV).
 */
public with sharing class GetMyApplicationStatus {

    public class Request {
        @InvocableVariable(label='Messaging Session Id' description='Id of the current messaging session. Supplied from agent context, never from user text.' required=true)
        public Id messagingSessionId;
        @InvocableVariable(label='Application number' description='Optional application number the advisor asked about, e.g. DAP-2026-04471.')
        public String applicationNumber;
    }

    public class Result {
        @InvocableVariable(label='Found') public Boolean found;
        @InvocableVariable(label='Status summary' description='Plain-language status lines for the advisor.') public String summary;
        @InvocableVariable(label='Application Ids') public List<Id> applicationIds;
    }

    @InvocableMethod(label='Get My Application Status'
                     description='Returns status of donor-advised fund applications that belong to the verified advisor in this conversation only.')
    public static List<Result> run(List<Request> requests) {
        List<Result> results = new List<Result>();
        for (Request req : requests) {               // bulk-safe; agents send one request
            results.add(handle(req));
        }
        return results;
    }

    private static Result handle(Request req) {
        Result r = new Result();
        r.found = false;
        r.applicationIds = new List<Id>();
        Id advisorContactId = AdvisorIdentity.contactForSession(req.messagingSessionId);
        if (advisorContactId == null) {
            r.summary = 'I could not verify your advisor account in this chat, so I cannot show application details.';
            return r;
        }
        String appNo = String.isBlank(req.applicationNumber) ? null : req.applicationNumber.trim();
        List<Donor_Application__c> apps = (appNo == null)
            ? [SELECT Id, Name, Status__c, Missing_Documents__c, Last_Status_Change__c
               FROM Donor_Application__c
               WHERE Advisor__c = :advisorContactId         // ownership filter: the real control
               WITH USER_MODE                               // agent user's CRUD/FLS enforced
               ORDER BY Last_Status_Change__c DESC LIMIT 10]
            : [SELECT Id, Name, Status__c, Missing_Documents__c, Last_Status_Change__c
               FROM Donor_Application__c
               WHERE Advisor__c = :advisorContactId AND Name = :appNo
               WITH USER_MODE
               LIMIT 1];
        if (apps.isEmpty()) {
            r.summary = appNo == null ? 'You have no open applications.' : 'I could not find ' + appNo + ' under your account.';
            return r;
        }
        List<String> lines = new List<String>();
        for (Donor_Application__c a : apps) {
            String line = a.Name + ': ' + a.Status__c;
            if (String.isNotBlank(a.Missing_Documents__c)) line += ' · waiting for: ' + a.Missing_Documents__c;
            lines.add(line);
            r.applicationIds.add(a.Id);
        }
        r.found = true;
        r.summary = String.join(lines, '\\n');
        return r;
    }
}

/** Resolves a messaging session to the verified advisor Contact. Kept separate so tests can stub it. */
public with sharing class AdvisorIdentity {
    @TestVisible private static Id stubContactId;

    public static Id contactForSession(Id messagingSessionId) {
        if (Test.isRunningTest() && stubContactId != null) return stubContactId;
        if (messagingSessionId == null) return null;
        // Verified (authenticated) sessions link the end user to a Contact. Field path is To Be Validated.
        // The agent user needs read access to MessagingSession and MessagingEndUser.
        List<MessagingSession> s = [
            SELECT MessagingEndUser.ContactId
            FROM MessagingSession WHERE Id = :messagingSessionId WITH USER_MODE LIMIT 1
        ];
        if (s.isEmpty() || s[0].MessagingEndUser == null) return null;
        return s[0].MessagingEndUser.ContactId;
    }
}
// Note: how AEF's deployment marks a session as verified (and links it to the Contact)
// depends on the messaging user-verification setup (TBV). Add that check here.'''))
    o.append(code('Apex', 'GetMyApplicationStatusTest.cls outline · illustrative — validate in org', '''@IsTest
private class GetMyApplicationStatusTest {
    @TestSetup static void data() {
        Account firm  = new Account(Name = 'Lakeside Wealth Partners');
        Account other = new Account(Name = 'Harbor Trust');
        insert new List<Account>{ firm, other };
        Contact sarah = new Contact(LastName = 'Chen',  FirstName = 'Sarah', AccountId = firm.Id);
        Contact kevin = new Contact(LastName = 'Doyle', FirstName = 'Kevin', AccountId = other.Id);
        insert new List<Contact>{ sarah, kevin };
        insert new List<Donor_Application__c>{
            new Donor_Application__c(Name = 'DAP-2026-04471', Advisor__c = sarah.Id, Status__c = 'In Progress'),
            new Donor_Application__c(Name = 'DAP-2026-04463', Advisor__c = kevin.Id, Status__c = 'In Progress')
        };
    }
    // 1. returns only the verified advisor's applications (never DAP-2026-04463)
    // 2. applicationNumber filter finds DAP-2026-04471; unknown number returns "could not find"
    // 3. unverified session (stub null) returns the refusal message and found = false
    // 4. agent user without read access: System.runAs(agentUser) -> QueryException handled? decide and assert
    // 5. bulk: 200 requests in one call stay within limits
    // Use AdvisorIdentity.stubContactId to simulate the session. Target >= 90% coverage
    // (Salesforce requires >= 75% org-wide Apex coverage to deploy to production).
}'''))
    o.append('<p class="small">The 75% production coverage rule: <a href="https://developer.salesforce.com/docs/atlas.en-us.apexcode.meta/apexcode/apex_code_coverage_intro.htm">Apex code coverage</a>. Messaging object fields used for verification are To Be Validated for AEF’s deployment. [[TBV]]</p>')

    o.append('<h3 id="a4-script">a4.8 Agent Script for deterministic steps</h3>')
    o.append('<p>Three behaviours must not vary between runs, so we keep them out of free reasoning (AD-18): [[REC]]</p>' + ul([
        '<b>AG-02 identity gate:</b> before any Application Status or Requests topic action, run AFS-01; if it returns no Contact, only TP-06 (program questions) is allowed.',
        '<b>AG-02 hand-off:</b> hand off when the advisor asks for a person, when two answers in a row have no knowledge match, or when the topic is out of scope (grant approval, complaints).',
        '<b>AG-04 approval:</b> every AFE-02 draft goes to the approval queue; nothing reaches the email send step without an RM approval record.']))
    o.append('<p>Agent Script syntax and availability in AEF’s org are To Be Validated [[TBV]] (<a href="' + SCRIPT + '">Agent Script</a>). If it is not available at build time, the same rules are enforced inside the actions (AFS-01 returns a blocking flag; the approval object’s validation rule blocks send) and covered by Testing Center cases.</p>')

    o.append('<h3 id="a4-testing">a4.9 Testing Center, analytics and audit</h3>')
    o.append(ul([
        'Each agent has a batch test set (a7 lists at least six cases per agent; the full set grows to 30–50 per agent from UAT transcripts). Builder can “generate reusable test cases from real interactions, run batch tests directly in the builder, and track results over time” [[KC]].',
        'Each case records utterance → expected topic → expected action → expected outcome. Release gate AD-19: ≥90% pass on topic and action, 100% on guardrail cases.',
        'Test definitions are stored as metadata so they deploy with the agent (AiEvaluationDefinition per Agentforce DX docs) [[TBV]].',
        'Production monitoring: agent analytics (sessions, topics, escalation rate, action errors) and Trust Layer audit and feedback data, reviewed weekly by the AEF agent owner (SEC-13) [[TBV]].']))

    o.append('<h3 id="a4-service">a4.10 Service Cloud</h3>')
    o.append('<p>AG-02 escalations arrive in the Service Console as messaging sessions through an Omni-Channel queue “Advisor Service”, with the conversation transcript and a PT-04 summary attached; AFS-05 creates a Case linked to the advisor Contact and the application. Entitlements and SLAs reuse AEF’s service setup if Service Cloud is live (AD-11) [[TBV]]. Build types: Omni-Channel routing [[CFG]], queue [[CFG]], case page [[CFG]].</p>')
    o.append('<h3 id="a4-exp">a4.11 Experience Cloud: Partner Gateway (AD-04 fork)</h3>')
    o.append('<div class="fork"><div class="card"><h4>Path A · Gateway is an Experience Cloud site on the AEF org</h4><p>Add an embedded messaging deployment to the site for logged-in advisors; pass verified identity to the session; route to AG-02 [[CFG]]. Applications are already Salesforce records, so AFS-02 reads them directly [[CUS]]. Guest users never see the chat (SEC-09). Recommended if confirmed. [[REC]]</p></div>'
             '<div class="card"><h4>Path B · Gateway is a separate application</h4><p>Embed the messaging web snippet in the gateway with user verification (signed token from the gateway) [[CUS]] [[TBV]]. Application status must already be in Salesforce (INT-03) for AG-02 to answer; if INT-03 is batch, the agent states the as-of time. Adds a gateway release dependency. [[AS]]</p></div></div>')
    o.append('<h3 id="a4-sales">a4.12 Sales Cloud</h3><p>Advisors (Contact), firms (Account), opportunities, the existing application, fund and investment account objects, tasks and events are the records agents read and write. New: the “Outreach Draft” object for AG-04 approvals and the “Agent Action Log” object (a6). Existing Contact and Opportunity Next Best Action stays; AG-01 explains CI-05 reasons alongside it, and conflicts are resolved in the Data 360 set (R-12). [[REC]]</p>')
    o.append('<h3 id="a4-slack">a4.13 Slack</h3><p>AG-01, AG-03 and AG-05 are deployed to Slack for users with connected Salesforce accounts [[TBV]]. AFO-06 posts swarm requests to #aef-advisor-signals with the application number and issue type only (UCA3-BR-03, SEC-10). Slack retention and channel membership are set by AEF’s Slack admin. [[CFG]]</p>')
    o.append('<h3 id="a4-mc">a4.14 Marketing Cloud Next</h3><p>AG-04 never runs in parallel with a journey: AFE-03 checks the advisor’s current journey (INT-10 status on the Contact) and consent; if a journey is active the draft is suppressed (UCA4-BR-02). Campaign Agent for Marketing Cloud Next is an optional later Recommendation, only if AEF licenses it (R-06). [[REC]]</p>')
    o.append('<h3 id="a4-tab">a4.15 Tableau Next</h3><p>AG-05 explains metrics defined in the Tableau Next semantic model from the Data 360 set (AD-10). AFM-03 reads metric definitions and current values; the exact integration of Tableau Next metrics into an agent action is To Be Validated [[TBV]]. Fallback: AFM-03 reads the same CI values through a Flow. [[REC]]</p>')
    return ''.join(o)


def a5():
    rows = [(i['ref'], '<b>%s</b>' % i['name'], i['dir'], i['pat'], i['ag'], i['auth'], i['err'], i['st']) for i in INTS]
    tbl = '<div class="tbl"><table class="stack"><thead><tr><th>Ref</th><th>Integration / channel</th><th>Direction</th><th>Pattern</th><th>Agents</th><th>Auth / identity</th><th>Error handling</th><th>Build type</th></tr></thead><tbody>'
    tbl += ''.join('<tr id="row-%s"><td class="id">%s</td>%s</tr>' % (i['id'], r[0], ''.join('<td>%s</td>' % c for c in r[1:])) for i, r in zip(INTS, rows))
    tbl += '</tbody></table></div>'
    return ('<div class="dgm"><p class="cap">Channels, agent runtime and the services agents call. Select a box for details.</p><svg id="intmap" role="group" aria-label="Agent integration map"></svg></div>'
            '<div class="detail" id="intdet" aria-live="polite"></div>' + tbl +
            '<p>No new system integrations are needed beyond the Data 360 set; the agents add channels (chat, Slack, panel) and runtime calls inside Salesforce. Partner Gateway (INT-03) is the only dependency outside Salesforce, and only for Path B. [[REC]]</p>')


def a6():
    return ('<p>Reuse first: Contact, Account, Opportunity, Task, Case, Knowledge, MessagingSession and AEF’s existing application, fund and investment account objects [[KC]] (their API names are To Be Validated). Three new objects and a few fields are Proposed; names are descriptive. [[PR]]</p>' +
            table(['Object / field', 'Purpose', 'Key fields (descriptive)', 'Used by', 'Build type'], [
                ('“Outreach Draft” (new object)', 'Holds every AG-04 draft until an RM approves, edits or rejects it', 'Advisor (Contact), segment, draft subject and body, status (Pending, Approved, Rejected, Sent, Suppressed), reviewer, decision reason, consent checked at', 'AG-04, SCR-A07', '[[CFG]]'),
                ('“Agent Action Log” (new object)', 'Business audit of agent writes: who, which agent, which action, which record, result', 'Agent, action Id (AFA-07 …), user, record, outcome, conversation reference', 'All agents, SEC-13', '[[CFG]]'),
                ('“Coaching Note” (new object, private)', 'Stores AG-05 coaching briefs privately for manager and RM', 'Manager, RM, period, brief text, shared with RM (yes/no)', 'AG-05, UCA5-BR-02', '[[CFG]]'),
                ('Contact: priority score, reasons, score date', 'Copy-field enrichment from CI-05 (Data 360 set)', '—', 'AG-01, AG-04, AG-05', '[[CFG]]'),
                ('Contact: segment flags SEG-01, SEG-03; journey status', 'Copy-field / INT-10', '—', 'AG-04', '[[CFG]]'),
                ('Application: stalled flag, days stalled, missing documents', 'Set by DA-01 / daily Flow (Data 360 set)', '—', 'AG-02, AG-03', '[[CFG]]'),
                ('Knowledge: “Agent: Advisor” channel flag, effective date', 'Controls what AG-02 may retrieve', '—', 'AG-02, AG-04', '[[CFG]]'),
            ], idcol=False) +
            '<p class="small">Org-wide default for Outreach Draft and Coaching Note: Private; access by owner, role hierarchy and sharing rules (SEC-01). [[PR]]</p>')


def html():
    parts = [HERO]
    parts.append(sec('a1', 'a1', 'Document information', 'This is the buildable Agentforce design for AEF’s five agents; it is a draft that rests on {{TBV_COUNT}} To Be Validated items.', A1))
    adr = table(['ID', 'Decision', 'Why', 'Alternative', 'Validation', 'Label'], ADS)
    reused = '<details><summary><b>AD-01 to AD-12 from the Data 360 set, and what each means for the agents</b></summary>' + table(['ID', 'Decision (Data 360 set)', 'Effect on the agents'], ADS_REUSED) + '</details>'
    parts.append(sec('a2', 'a2', 'Architecture decisions', 'Eight new decisions (AD-13 to AD-20) sit on the twelve from the Data 360 set; two wait on AEF (AD-17 autonomy, AD-20 consumption model) and one on discovery (AD-04 gateway).', adr + reused))
    a3 = '''<div class="grid3">
<div class="card"><h4>1 · Users and channels</h4><p>RMs, managers and operations in the Lightning panel, Slack and mobile; advisors in Partner Gateway chat; service specialists in the console. [[KC]] for the user groups, [[TBV]] for channel availability.</p></div>
<div class="card"><h4>2 · Five agents</h4><p>AG-01 to AG-05, one purpose each, 13 topics, 34 actions (AD-13). [[REC]]</p></div>
<div class="card"><h4>3 · Agentforce platform</h4><p>Atlas reasoning picks topics and actions; the Einstein Trust Layer sits between agents and the model; Agent Script fixes deterministic steps; Testing Center gates release. [[KC]] [[TBV]]</p></div>
<div class="card"><h4>4 · System of action</h4><p>Flows and two Apex classes do all reads and writes with access re-checked; Knowledge holds program facts; Omni-Channel routes hand-offs. [[CFG]] [[CUS]]</p></div>
<div class="card"><h4>5 · Data 360 foundation</h4><p>Unified advisor and firm, insights, segments, data graph, DA-01 and the retriever, all from the Data 360 set. No agent queries a source system directly. [[REC]]</p></div>
<div class="card"><h4>Reference pattern</h4><p>Agent names, thresholds and wording live in custom metadata and prompt templates, so another financial-services client can reuse the agents with new values. [[REC]]</p></div>
</div>'''
    parts.append(sec('a3', 'a3', 'Overall architecture', 'Five layers, one direction of trust: people reach agents through channels, agents reason in the Agentforce platform, act only through secured Flows and Apex, and read data the Data 360 foundation has already unified. The diagram at the top of the page is clickable.', a3))
    parts.append(sec('a4', 'a4', 'Feature architectures', 'Agentforce is the core; Data 360 supplies grounding; Service, Experience, Sales Cloud, Slack, Marketing Cloud Next and Tableau Next supply channels and records.', a4()))
    parts.append(sec('a5', 'a5', 'Integration architecture', 'The agents add channels and runtime calls inside Salesforce; the only external dependency is the gateway path for AG-02.', a5()))
    parts.append(sec('a6', 'a6', 'Data model', 'Reuse the existing model; add three small objects for approvals, action audit and private coaching notes.', a6()))
    return ''.join(parts)
