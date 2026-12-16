#!/usr/bin/env python3
"""One-off text adaptation of the copied Start, Part A, Part C, style and build files for the Agentforce guide."""
import os, sys
H = os.path.dirname(os.path.abspath(__file__))
def patch(f, pairs):
    p = os.path.join(H, f); s = open(p, encoding='utf-8').read()
    for a, b in pairs:
        if a not in s: sys.exit(f'{f}: missing {a[:70]!r}')
        s = s.replace(a, b)
    open(p, 'w', encoding='utf-8').write(s)

REL_NEW = '''<div class="rel">
<a href="https://claude.ai/artifact/3Jww41CEBuN5SNf4DgnAFk">A · Agentforce Requirements</a>
<a href="https://claude.ai/artifact/Xfcj1uWhwbFTfXPV2Ab25B">B · Agentforce Architecture</a>
<a href="https://claude.ai/artifact/9iL2UYPFcJH4tJLbaRVDnn">C · Agentforce Demo</a>
<a href="https://claude.ai/artifact/S6eZ5zdr52M71nZNq7mcDr">C · Demo guide</a>
<a href="https://claude.ai/artifact/Wh3vrraChTc9tQsxWoBLvV">D · Agentforce Potential Issues</a>
</div>
<p>Foundation, the Data 360 Advisor 360 set: <a href="https://claude.ai/artifact/PGYaTzisXyGaXKQjp9A2jL">Data 360 DevOps &amp; Copado guide</a> · <a href="https://claude.ai/artifact/9eC81v6fAGgyxw1yJCMjdk">Data 360 Architecture</a> · <a href="https://claude.ai/artifact/GLAafQE5jh4kQxWJ3uQXGi">Data 360 Requirements</a></p>'''
REL_OLD = '''<div class="rel">
<a href="https://claude.ai/artifact/GLAafQE5jh4kQxWJ3uQXGi">A · Business Requirements</a>
<a href="https://claude.ai/artifact/9eC81v6fAGgyxw1yJCMjdk">B · Solution Architecture</a>
<a href="https://claude.ai/artifact/YMqQ7HoFNbgNxmhVhh5rKs">C · Salesforce Demo</a>
<a href="https://claude.ai/artifact/FP6DrWPrsYBpSThEu3wEkF">C · Demo guide</a>
<a href="https://claude.ai/artifact/Pkk65Q8zUCE1doC9QUSnSV">D · Potential Issues</a>
</div>'''

patch('src/10-start.html', [
 ('<p class="kick">AEF Advisor 360 Intelligence · Delivery guide · v1.0 · 16 Dec 2026</p>', '<p class="kick">AEF Agentforce on Advisor 360 · Delivery guide · v1.0 · 16 Dec 2026</p>'),
 ("<h1>How AEF's Salesforce changes travel safely from a developer's sandbox to production</h1>", "<h1>How AEF's five agents travel safely from a developer's sandbox to production</h1>"),
 ("<p class=\"lead\">Every change for Advisor 360 (Data 360, Agentforce, Sales, Service and Experience Cloud, Marketing Cloud Next, Slack, Tableau Next) moves through one pipeline: DEV → INT → QA → UAT → PROD, tracked in Git, reviewed in GitHub and promoted with Copado. Some parts are not ordinary metadata and need their own steps.</p>",
  "<p class=\"lead\">Every change to AEF's agents (AG-01 Advisor Relationship Assistant, AG-02 Partner Gateway Advisor Service Agent, AG-03 Application Operations Agent, AG-04 Advisor Engagement Agent, AG-05 Sales Manager Coach) moves through one pipeline: DEV → INT → QA → UAT → PROD. It is tracked in Git, reviewed in GitHub, tested in Testing Center and promoted with Copado. Agents are built on the Data 360 Advisor 360 foundation, and activation, agent users, channels and grounding need their own steps.</p>"),
 ("AEF approves this pipeline, the three delivery roles and the release plan in Phase 0, before any Data 360 or Agentforce build starts.", "AEF approves this pipeline, the three delivery roles, the agent test gate (AD-19) and the release plan in Phase 0, before Slice A1 starts."),
 ('<text x="62" y="94" text-anchor="middle" fill="var(--ink)">DEV · Apex</text>', '<text x="62" y="94" text-anchor="middle" fill="var(--ink)">DEV · Agent</text>'),
 ('<text x="272" y="94" text-anchor="middle" fill="var(--bg)">QA</text>', '<text x="272" y="94" text-anchor="middle" fill="var(--bg)">QA</text><text x="272" y="124" text-anchor="middle" font-size="11" fill="var(--acc)">test gate</text>'),
 ('<tspan font-weight="700">Copado</tspan> · user stories, promotions, quality gates, releases', '<tspan font-weight="700">Copado</tspan> · stories, promotions, agent test gate, releases'),
 ('Pipeline diagram: developer sandboxes merge into INT, then QA, UAT and production, with GitHub and Copado alongside', 'Pipeline diagram: developer sandboxes merge into INT, then QA with the agent test gate, UAT and production, with GitHub and Copado alongside'),
 ("<p><span class=\"t tbv\">To Be Validated</span> Does AEF already have a source repository, a DevOps tool (Copado, DevOps Center, Azure DevOps, Gearset) or a sandbox strategy for its existing Sales Cloud, Partner Gateway and Agentforce work? If it does, we adapt this guide to that setup instead of replacing it.</p>",
  "<p><span class=\"t kc\">Known Context</span> AEF already uses Agentforce and prompt templates (client brief). <span class=\"t tbv\">To Be Validated</span> Where do the existing agents and prompt templates live today, and were they built directly in production? Does AEF already have a source repository, a DevOps tool (Copado, DevOps Center, Azure DevOps, Gearset) or a sandbox strategy? If it does, we adapt this guide to that setup instead of replacing it, and bring the existing agent metadata into Git first.</p>"),
 ('<p><b>Part A</b> teaches DevOps from the basics. <b>Part B</b> is the AEF delivery blueprint: this is what we follow. <b>Part C</b> is reference.</p>', '<p><b>Part A</b> teaches DevOps from the basics, with agent examples. <b>Part B</b> is the AEF Agentforce delivery blueprint: this is what we follow. <b>Part C</b> is reference.</p>'),
 (REL_OLD, REL_NEW),
])

patch('src/20-partA.html', [
 ('<li>An admin edits the Advisor page layout directly in production. Nobody knows who changed it or why.</li>', "<li>Someone edits an active agent's instructions directly in production. Nobody knows who changed it or why it now refuses valid questions.</li>"),
 ('<li>A developer copies a Flow between sandboxes by hand, and the two versions slowly differ.</li>', '<li>A developer rebuilds a topic by hand in each sandbox, and the versions slowly differ.</li>'),
 ('<li>The release is a long checklist run late at night. A missed step breaks the Partner Gateway.</li>', "<li>The release is a long checklist run late at night. A missed agent-user step breaks the Partner Gateway agent.</li>"),
 ('<li>Each change starts as a user story, such as <code>US-103</code> Advisor 360 summary header.</li>', '<li>Each change starts as a user story, such as <code>US-A202</code> AG-02 application status action with ownership check.</li>'),
 ('<li>The change is saved in Git, reviewed in a GitHub pull request and tested automatically.</li>', '<li>The change is saved in Git, reviewed in a GitHub pull request, unit-tested and agent-tested automatically.</li>'),
 ("<details class=\"qa\"><summary>Why does AEF need this now?</summary><div><p>Advisor 360 adds Data 360, Agentforce and Marketing Cloud Next to an org that already runs Sales Cloud, the Partner Gateway and Agentforce prompt templates <span class=\"t kc\">Known Context</span>. Several teams will change the same org at once; without a pipeline, their changes collide. <span class=\"t rec\">Recommendation</span></p></div></details>",
  "<details class=\"qa\"><summary>Why does AEF need this now?</summary><div><p>AEF already uses Agentforce and prompt templates on an org that runs Sales Cloud and the Partner Gateway <span class=\"t kc\">Known Context</span>. Five agents, one of them advisor-facing, will change that org at once. An untested instruction change can expose data or give advice the agent must not give, so every change needs a trail and a test gate. <span class=\"t rec\">Recommendation</span></p></div></details>"),
 ('For AEF, the Salesforce metadata (Flows, Apex, Lightning pages, permission sets, prompt templates and Data 360 data kit definitions) lives in Git.', "For AEF, the Salesforce metadata (agent definitions, topics, actions, prompt templates, Flows, Apex, Lightning pages, permission sets and Data 360 data kit definitions) lives in Git, with each agent's spec file beside it."),
 ('such as "US-102 add ADV1 match rule MR-2"', 'such as "US-A104 add confirmation to AFA-07 Log call"'),
 ('<code>feature/US-103-advisor-header</code> does not affect', '<code>feature/US-A202-gateway-status</code> does not affect'),
 ('a feature branch for US-103 with three commits', 'a feature branch for US-A202 with three commits'),
 ('font-weight="700">feature/US-103-advisor-header</text>', 'font-weight="700">feature/US-A202-gateway-status</text>'),
 ('git switch -c feature/US-103-advisor-header               # new branch for the story', 'git switch -c feature/US-A202-gateway-status             # new branch for the story'),
 ('git add force-app/ &amp;&amp; git commit -m "US-103 advisor 360 header skeleton"', 'git add force-app/ specs/ &amp;&amp; git commit -m "US-A202 ownership check in status action"'),
 ('git push -u origin feature/US-103-advisor-header          # then open a pull request', 'git push -u origin feature/US-A202-gateway-status        # then open a pull request'),
 ('''│  ├─ flows/                              # AF-03, AF-05, AF-06, AF-07, DA-01 handler
│  ├─ classes/                            # Apex with tests, WITH USER_MODE
│  ├─ lwc/advisor360Header/               # UI-01
│  ├─ flexipages/                         # SCR-01, SCR-02, SCR-03
│  ├─ permissionsets/                     # SEC-01 roles
│  ├─ genAiPromptTemplates/               # AF-01, AF-04, AF-08 (type names vary by API version)
│  └─ ...                                 # agent metadata, data kit definitions''',
  '''│  ├─ bots/                               # AG-01..AG-05 (Bot, BotVersion; TBV)
│  ├─ genAiPlannerBundles/                # one planner per agent (TBV)
│  ├─ genAiPlugins/                       # topics TP-01..TP-13 (TBV)
│  ├─ genAiFunctions/                     # actions AFA, AFS, AFO, AFE, AFM (TBV)
│  ├─ genAiPromptTemplates/               # PT-01..PT-08 (TBV)
│  ├─ aiEvaluationDefinitions/            # Testing Center suites TS-01..TS-05 (TBV)
│  ├─ flows/                              # Flow actions, user context
│  ├─ classes/                            # @InvocableMethod actions + tests, WITH USER_MODE
│  ├─ permissionsets/                     # SEC-01 roles, AG-02 agent user (SEC-11)
│  └─ ...                                 # LWC, flexipages, data kit definitions
├─ specs/                                 # agent spec YAML per agent'''),
 ('<text x="160" y="28" fill="var(--acc)">Data 360 developer · US-102 ADV1 ruleset</text>', '<text x="160" y="28" fill="var(--acc)">Data 360 developer · US-A103 data graph</text>'),
 ('<text x="205" y="80" fill="var(--blu)">Apex/Flow developer · US-302 stalled-app Flow</text>', '<text x="205" y="80" fill="var(--blu)">Agent developer · US-A104 TP-03 actions</text>'),
 ('<text x="330" y="222" fill="var(--ok)">Reviewer · US-103 LWC</text>', '<text x="330" y="222" fill="var(--ok)">Reviewer · US-A105 TS-01 suite</text>'),
 ('A regulated, advisor-facing org needs a human approval before production, and Data 360 and agent changes need post-deployment steps.', 'A regulated, advisor-facing org needs a human approval before production, agent changes need a test gate and Compliance review, and activation needs post-deployment steps.'),
 ('<h2>Watch one Apex change go through the pipeline</h2>', '<h2>Watch one Apex agent action go through the pipeline</h2>'),
 ('<p>The change: <code>AdvisorPriorityService.cls</code> adds the third "reason" to the priority score (UC2-BR-02). Choose an outcome, then run it.</p>', '<p>The change: <code>GatewayApplicationStatusAction.cls</code>, the <code>@InvocableMethod</code> behind AFS-02, adds an ownership check so an advisor only sees their own applications (UCA2-BR-01). Choose an outcome, then run it.</p>'),
 ('''        run: sf project deploy validate --source-dir force-app --target-org int --test-level RunLocalTests</code></pre>''', '''        run: sf project deploy validate --source-dir force-app --target-org int --test-level RunLocalTests
      - name: Agent test suite (command To Be Validated)
        run: sf agent test run --api-name TS_02_Gateway_Service --target-org int --wait 15</code></pre>'''),
 ('<span class="nd">Copado user story US-203</span>', '<span class="nd">Copado user story US-A202</span>'),
 ('<span class="nd">PR + GitHub Actions checks</span>', '<span class="nd">PR + checks + agent tests</span>'),
])

patch('src/40-partC.html', [
 ('<p><span class="t as">Assumption</span> These are common in Salesforce programmes of this shape; the AEF-specific implementation issues are in <a href="https://claude.ai/artifact/Pkk65Q8zUCE1doC9QUSnSV">D · Potential Issues</a>.</p>', '<p><span class="t as">Assumption</span> These are common in Agentforce programmes of this shape. The AEF-specific implementation issues are in <a href="https://claude.ai/artifact/Wh3vrraChTc9tQsxWoBLvV">D · Agentforce Potential Issues</a>.</p>'),
 ('<h1>Six levels from first commit to release owner</h1>', '<h1>Six levels from first commit to agent release owner</h1>'),
 ('<dt>Title</dt><dd>AEF – Salesforce DevOps &amp; Copado Implementation</dd>', '<dt>Title</dt><dd>AEF Agentforce – Salesforce DevOps &amp; Copado Implementation</dd>'),
 ('<dt>Modes</dt><dd>Client-specific (brief and aefonline.org) · Feature-specific (Sales, Service and Experience Cloud, Agentforce, Data 360, Marketing Cloud Next, Slack, Tableau Next) · Financial Services industry playbook for gaps, labelled Assumption.</dd>', '<dt>Modes</dt><dd>Client-specific (brief and aefonline.org) · Feature-specific (Agentforce, grounded on Data 360; Sales, Service and Experience Cloud, Slack, Marketing Cloud Next and Tableau Next supporting) · builds on the Data 360 Advisor 360 foundation · Financial Services industry playbook for gaps, labelled Assumption.</dd>'),
 ('<dt>Inputs</dt><dd>Client brief (16 Dec 2026); <a href="https://www.aefonline.org/">aefonline.org</a>; the shared AEF foundation (use cases UC-01..UC-05, IDs, phases); repository inspection.</dd>', '<dt>Inputs</dt><dd>Client brief (16 Dec 2026); <a href="https://www.aefonline.org/">aefonline.org</a>; the shared AEF foundation and the Agentforce foundation (agents AG-01..AG-05, use cases UC-A1..UC-A5, topics, actions, IDs, slices); official Agentforce pages read 16 Dec 2026; repository inspection.</dd>'),
 ('<dt>Team</dt><dd>Roles only: Data 360 / data developer, Salesforce Apex/Flow developer, developer / reviewer / release owner. No names were supplied.</dd>', '<dt>Team</dt><dd>Roles only: Data 360 / data developer, Salesforce Apex/Flow and agent developer, developer / reviewer / release owner. No names were supplied.</dd>'),
 ('<dt>What this is not</dt><dd>Not a statement of work, estimate or licence quote. Licence names and sizing are To Be Validated with Salesforce and Copado.</dd>', '<dt>What this is not</dt><dd>Not a statement of work, estimate or licence quote. Licence names, Flex Credit sizing and agent metadata support are To Be Validated with Salesforce and Copado.</dd>'),
 ('<li><a href="https://help.salesforce.com/s/articleView?id=data.c360_a_data_kits.htm&amp;language=en_US&amp;type=5">Data 360 data kits</a></li>\n<li><a href="https://help.salesforce.com/s/articleView?id=ai.testing_center_overview.htm&amp;language=en_US&amp;type=5">Agentforce Testing Center</a></li>',
  '<li><a href="https://www.salesforce.com/agentforce/agent-builder/">Agentforce Builder (templates, testing)</a></li>\n<li><a href="https://www.salesforce.com/agentforce/script/">Agent Script</a></li>\n<li><a href="https://www.salesforce.com/agentforce/pricing/">Agentforce pricing and Flex Credits</a></li>\n<li><a href="https://developer.salesforce.com/docs/einstein/genai/guide/">Agentforce Developer Guide (Agentforce DX)</a></li>\n<li><a href="https://help.salesforce.com/s/articleView?id=data.c360_a_data_kits.htm&amp;language=en_US&amp;type=5">Data 360 data kits</a> (deep link to be confirmed)</li>'),
 (REL_OLD, REL_NEW),
])

patch('src/style.css', [
 ('--bg:light-dark(#e7e4df,#171513);--pan:light-dark(#fff,#211e1b);--pan2:light-dark(#f4f2ee,#2a2622)', '--bg:light-dark(#e7e4df,#15131c);--pan:light-dark(#fff,#1f1c28);--pan2:light-dark(#f4f2ee,#292535)'),
 ('--acc:light-dark(#c8371e,#ef6a4f);--accbg:light-dark(#fbe9e5,#3a1f19)', '--acc:light-dark(#6d3fd6,#b39cff);--accbg:light-dark(#efe9fd,#2b2145)'),
])

patch('build.py', [
 ('<title>AEF – Salesforce DevOps &amp; Copado Implementation</title>', '<title>AEF Agentforce – Salesforce DevOps &amp; Copado Implementation</title>'),
 ('content="A learning guide and delivery blueprint for releasing Salesforce changes for an advisor 360 programme. Readers move through modules on DevOps, Git, GitHub, CI/CD and Copado, then a team plan with a sprint timeline, merge conflict and failed deployment walkthroughs, and a clickable Copado-style release simulation. Stone and brick colours with a sidebar of modules; also called a DevOps handbook or release management playbook."',
  'content="A learning guide and delivery blueprint for releasing Salesforce AI agents built on Agentforce. Readers learn DevOps, Git, GitHub, CI/CD and Copado, then follow an agent team plan with Agentforce DX, an agent test gate, a sprint timeline, topic merge conflict and failed deployment walkthroughs, and a clickable Copado-style release simulation. Stone and violet colours with a sidebar of modules; also called an agent release playbook or DevOps handbook."'),
 ('<b>AEF · Salesforce DevOps &amp; Copado</b>', '<b>AEF · Agentforce DevOps &amp; Copado</b>'),
])
print('ok')
