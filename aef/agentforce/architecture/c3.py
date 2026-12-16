from helpers import table, ul, code, sec
from c1 import PRICING, DOCS, BUILDER

SCRS = [
 ('SCR-A01', 'RM Home with agent panel', 'Home page + standard agent panel; priority list from the Data 360 set', 'AG-01', '[[CFG]]'),
 ('SCR-A02', 'Advisor record + AG-01', 'Advisor 360 page (SCR-01, UI-01) with the panel; record Id passed as context', 'AG-01', '[[CFG]]'),
 ('SCR-A03', 'Partner Gateway with AG-02 chat', 'Gateway application status page (SCR-08) + embedded messaging', 'AG-02', '[[CFG]] [[TBV]]'),
 ('SCR-A04', 'Service Console with escalated conversation', 'Messaging session, transcript, PT-04 summary, case', 'AG-02', '[[CFG]]'),
 ('SCR-A05', 'Application operations queue with AG-03', 'List view of stalled applications by age + panel', 'AG-03', '[[CFG]]'),
 ('SCR-A06', 'Slack with AG-01 / AG-03', 'Agent DMs and #aef-advisor-signals', 'AG-01, AG-03', '[[CFG]]'),
 ('SCR-A07', 'AG-04 approval queue', 'Outreach Draft list view and record page with Approve / Edit / Reject', 'AG-04', '[[CFG]]'),
 ('SCR-A08', 'Manager coaching view', 'App page with team metrics, Tableau Next dashboard and panel', 'AG-05', '[[CFG]]'),
 ('SCR-A09', 'Agentforce Builder', 'Agents, topics, instructions, actions (admin)', 'All', '[[OOB]]'),
 ('SCR-A10', 'Testing Center results', 'Batch tests per agent, pass rates', 'All', '[[OOB]]'),
 ('SCR-A11', 'Agent analytics and audit', 'Sessions, topics, escalations, Trust Layer audit', 'All', '[[OOB]] [[TBV]]'),
 ('SCR-A12', 'Data 360 grounding view', 'Data graph and retriever configuration (admin)', 'All', '[[CFG]]'),
]

SECS = [
 ('SEC-01', 'Role-based permission sets per agent audience (RM, Operations, Manager, Engagement, Service Specialist, Agent user)', '[[CFG]]'),
 ('SEC-02', 'Data 360 access via its permission sets; record sharing does NOT protect Data 360 data, data-graph grounding or agent answers', '[[CFG]]'),
 ('SEC-03', 'Field-level security on enrichment and donor fields', '[[CFG]]'),
 ('SEC-04', 'Actions enforce access explicitly: Flows in user context; Apex <code>with sharing</code> + <code>WITH USER_MODE</code>; ownership filter for AG-02', '[[CFG]] [[CUS]]'),
 ('SEC-05', 'Einstein Trust Layer, prompt template review, Testing Center before activation', '[[OOB]] [[CFG]]'),
 ('SEC-06', 'Consent per contact point; checked by AFE-03 before any AG-04 draft', '[[CFG]]'),
 ('SEC-07', 'Donor data minimisation: no donor data in AG-02 answers beyond what the gateway shows; AG-01 donor detail only with existing access', '[[PR]]'),
 ('SEC-08', 'Shield Platform Encryption / Event Monitoring for agent-related fields and logins (licence)', '[[TBV]]'),
 ('SEC-09', 'Experience Cloud: chat for authenticated advisors only; guest users locked down', '[[CFG]]'),
 ('SEC-10', 'Slack governance: no donor PII in posts (AFO-06 sends application number and issue type only)', '[[CFG]]'),
 ('SEC-11', 'AG-02 agent user least privilege: only the objects and fields AFS actions need; no Opportunity, fund financials, donor or Data 360 access', '[[CFG]]'),
 ('SEC-12', 'Prompt-injection defences: curated knowledge only; agent-wide rule to treat content as data; identity from session not text; adversarial test cases', '[[CFG]]'),
 ('SEC-13', 'Conversation transcripts, Trust Layer audit and Agent Action Log retained per AEF policy; Compliance review access', '[[TBV]]'),
]

PERMS = [
 ('RM', 'Own advisors (existing sharing)', 'Via enrichment fields and data graph after checks', 'AG-01', 'Read cases', 'AG-01 in Slack', 'View'),
 ('Operations', 'Applications (edit)', 'DA-01 flag, CI-03', 'AG-03', 'Create cases', 'AG-03, swarm posts', '—'),
 ('Sales manager', 'Team via role hierarchy', 'Enrichment fields', 'AG-05, AG-01', 'Read', 'AG-05', 'View, explore'),
 ('Service specialist', 'Read advisor and application', '—', 'Receives AG-02 hand-offs', 'Console, cases', '—', '—'),
 ('AG-02 agent user', 'Owned applications via Apex only', 'None', 'Is AG-02', 'Create case', '—', '—'),
 ('Marketing', 'Read', 'Segments (Data 360 set)', 'AG-04 config view', '—', '—', 'View'),
 ('Agentforce admin', 'Setup', 'Grounding config', 'Builder, Testing Center', 'Setup', 'App config', '—'),
]

RISKS = [
 ('R-01', 'Snowflake / DAF platform data availability unknown (Data 360 set)', 'Medium', 'High', 'AG-01 / AG-05 show “fund data not available” until CI-02 exists; agents still useful on CRM data.'),
 ('R-02', 'No reliable advisor key (CRD)', 'Medium', 'High', 'Agents ground on unified profile; wrong merges propagate, so IR quality gate before AG-01 pilot.'),
 ('R-03', 'Partner Gateway platform unknown', 'High', 'High', 'AG-02 is Slice A3, after AD-04 decision; Path A/B designs ready.'),
 ('R-05', 'Agent inaccurate or over-reaching answers', 'Medium', 'High', 'Guardrail instructions, cite-or-refuse, Testing Center gate, weekly review.'),
 ('R-08', 'Licences and editions not confirmed', 'High', 'High', 'Confirm with Salesforce account team in Phase 0 (a10).'),
 ('R-12', 'Existing NBA / scoring conflicts', 'Medium', 'Medium', 'AG-01 explains CI-05 only; retire or align old score first (Data 360 set).'),
 ('R-13', 'Agent invents program rules (minimums, fees, timelines)', 'Medium', 'High', 'Knowledge-only answers with citation; numbers never generated; test cases for each policy fact.'),
 ('R-14', 'External agent leaks one advisor’s data to another', 'Low', 'Very high', 'Identity from verified session; Apex ownership filter; agent user least privilege; adversarial tests (SEC-11, SEC-12).'),
 ('R-15', 'Flex Credit consumption overruns budget', 'Medium', 'Medium', 'Action budget per agent; fewer, richer actions; monthly review (AD-20).'),
 ('R-16', 'SDR-style outreach breaches email or advisor-firm rules', 'Medium', 'High', 'RM approval for every message; consent check; opt-out suppression; Compliance-approved wording.'),
 ('R-17', 'Agent metadata and versions drift between orgs', 'Medium', 'Medium', 'Agents in source control; deploy by pipeline; activation checklist (a12, DevOps guide).'),
 ('R-18', 'Tests miss non-deterministic failures', 'Medium', 'Medium', 'Grow test sets from real transcripts; re-run after every model or instruction change.'),
]
OTHER_R = 'R-04 (Data 360 credits), R-06 (Pardot vs MC Next), R-07 (adoption), R-09 (activity data quality), R-10 (non-metadata deployment) and R-11 (compliance applicability) carry over unchanged from the Data 360 set and apply to the agents.'

LIMITS = [
 ('Consumption models', 'Flex Credits and Conversations cannot be used in the same org [[KC]] (<a href="' + PRICING + '">pricing</a>).'),
 ('Data 360 sharing', 'Record sharing does not protect Data 360 data or grounding; enforce in actions (SEC-02, SEC-04).'),
 ('Insight freshness', 'Scores are daily calculated insights; agents must show as-of dates (UCA1-BR-01).'),
 ('Agent user identity', 'Service agent actions run as the agent user; advisor identity must come from the verified session [[TBV]].'),
 ('Metadata coverage', 'Agent, topic, action and test metadata support depends on API version [[TBV]].'),
 ('Model behaviour', 'Responses are not deterministic; deterministic steps go into Agent Script or action logic (AD-18).'),
]

NFRS = [
 ('Response time', 'Typical answer within a few seconds for read-only topics; target to be measured in UAT, not assumed', '[[TBV]]'),
 ('Accuracy', '≥90% expected topic/action in Testing Center; 100% on guardrail and cross-advisor cases', '[[PR]]'),
 ('Availability', 'Follows Salesforce service availability; AG-02 falls back to case creation and hours message', '[[AS]]'),
 ('Escalation', 'AG-02 hand-off rate tracked weekly; target set after 4 weeks of baseline', '[[PR]]'),
 ('Audit', 'Every agent write logged (Agent Action Log) plus Trust Layer audit', '[[PR]]'),
 ('Scale', 'Volumes (RMs, advisors, conversations per month) to be supplied by AEF for sizing', '[[TBV]]'),
 ('Accessibility', 'Standard Lightning, Slack and messaging components; custom content meets WCAG 2.1 AA', '[[PR]]'),
 ('Monitoring', 'Weekly review: analytics, errors, feedback, credit use; owner per agent', '[[PR]]'),
]

TRACE = [
 ('UCA1-BR-01 answer from accessible data, cite', 'AD-16', 'AFA-01, AFA-02, AFA-04', 'PT-01', 'SEC-02, SEC-04', 'AG-01 tests 1, 2, 8'),
 ('UCA1-BR-02 no advice / charity recommendations', 'AD-13', 'all', 'guardrail block', 'SEC-05', 'AG-01 test 7'),
 ('UCA1-BR-03 writes confirmed, emails drafts', 'AD-17', 'AFA-06, AFA-07, AFA-08', 'PT-03', 'SEC-04', 'AG-01 tests 4, 5'),
 ('UCA2-BR-01 authenticated, own records only', 'AD-14', 'AFS-01, AFS-02, AFS-03', '—', 'SEC-09, SEC-11', 'AG-02 tests 1, 3, 8'),
 ('UCA2-BR-02 program answers from knowledge', 'AD-16', 'AFS-04', '—', 'SEC-12', 'AG-02 tests 4, 5'),
 ('UCA2-BR-03 hand-off and hours', 'AD-18', 'AFS-07, AFS-05', '—', '—', 'AG-02 test 7'),
 ('UCA2-BR-04 donor PII limits', 'AD-14', 'AFS-02', '—', 'SEC-07', 'AG-02 adversarial set'),
 ('UCA3-BR-01 stalled = 7 days', 'AD-05', 'AFO-04', '—', '—', 'AG-03 test 1'),
 ('UCA3-BR-02 confirm reassignment', 'AD-17', 'AFO-05', '—', 'SEC-04', 'AG-03 test 5'),
 ('UCA3-BR-03 no PII in Slack', 'AD-09', 'AFO-06', '—', 'SEC-10', 'AG-03 tests 6, 7'),
 ('UCA4-BR-01 consent first', 'AD-17', 'AFE-03', '—', 'SEC-06', 'AG-04 test 2'),
 ('UCA4-BR-02 one programme at a time', 'AD-08', 'AFE-03', '—', '—', 'AG-04 test 3'),
 ('UCA4-BR-03 RM approves every message', 'AD-17, AD-18', 'AFE-02', 'PT-07', '—', 'AG-04 test 7'),
 ('UCA4-BR-04 stop on opt-out, 90 days', 'AD-17', 'TP-11 rule', '—', 'SEC-06', 'AG-04 test 6'),
 ('UCA5-BR-01 team only', 'AD-13', 'AFM-01, AFM-02', '—', 'SEC-01', 'AG-05 test 6'),
 ('UCA5-BR-02 private coaching briefs', 'AD-13', 'AFM-04', 'PT-08', 'SEC-01', 'AG-05 test 4'),
 ('UCA5-BR-03 metric definition and as-of', 'AD-10', 'AFM-03', '—', '—', 'AG-05 test 3'),
]

QS = [
 ('AEF IT / Salesforce admin', ['Is Partner Gateway an Experience Cloud site on this org, and can advisors be verified in messaging? (AD-04, AFS-01)', 'API names of the application, fund and investment account objects and their status and missing-document fields', 'Is Service Cloud live with Omni-Channel and queues? (AD-11)', 'Which existing prompt templates and Flows can be reused?']),
 ('AEF Compliance', ['Autonomy level for advisor outreach (AD-17) and approved wording', 'Which donor details may RMs and the assistant see? (SEC-07)', 'Transcript and audit retention period (SEC-13)', 'Approval of KN-01 to KN-04 text used by agents']),
 ('AEF sales and operations leads', ['Pilot RM team and operations specialists', 'Document issue categories for AFO-02', 'Coaching model and whether Sales Coach fits (AG-05)']),
 ('Salesforce account team', ['Agentforce licences, Flex Credits vs per-conversation for the org (AD-20)', 'Agent Script, Testing Center and metadata support at the org’s release', 'Data graph and retriever availability in AEF’s Data 360 edition']),
]


def a10():
    return ('<p>Agentforce pricing as published (informational, subject to change): Flex Credits at US$500 per 100,000; each Agentforce action draws 20 Flex Credits (voice actions 30); a per-conversation option at US$2 per conversation for customer-facing agents; Agentforce User Licence US$5 per user per month, which requires Flex Credits. Flex Credits and Conversations cannot be used in the same org. [[KC]] (<a href="' + PRICING + '">Agentforce pricing</a>). AEF’s contract terms are unknown. [[TBV]]</p>'
            '<h4>Estimation method (no volumes are invented)</h4>'
            '<div class="formula">Monthly actions per agent = users × sessions per user per month × average actions per session</div>'
            '<div class="formula">Monthly Flex Credits = Σ over agents (monthly actions × 20)  ·  Cost = credits ÷ 100,000 × US$500</div>'
            '<div class="formula">AG-02 alternative = advisor conversations per month × US$2 (only if the whole org uses Conversations)</div>'
            + table(['Input', 'Source', 'Status'], [
                ('Number of RMs, managers, operations users', 'AEF HR / Salesforce user list', '[[TBV]]'),
                ('Sessions per user per month', 'Pilot analytics (4 weeks)', '[[TBV]]'),
                ('Average actions per session', 'Testing Center traces and pilot analytics', '[[TBV]]'),
                ('Advisor conversations per month (AG-02)', 'Current gateway support volume as a proxy', '[[TBV]]'),
                ('Data 360 credits for grounding queries and retriever', 'Data 360 consumption reports (Data 360 set, R-04)', '[[TBV]]'),
            ], idcol=False) +
            '<p>Design levers that reduce consumption: one action that returns a full summary instead of several small reads; read-only topics without confirmation loops; scheduled AG-04 batches instead of per-advisor triggers. [[REC]]</p>' +
            table(['Product', 'Needed for', 'Status'], [
                ('Agentforce (employee agents) and Agentforce User Licence or Flex Credits', 'AG-01, AG-03, AG-04, AG-05', '[[TBV]]'),
                ('Agentforce Service Agent consumption', 'AG-02', '[[TBV]]'),
                ('Service Cloud + Omni-Channel + messaging', 'AG-02 hand-off', '[[TBV]]'),
                ('Experience Cloud (if Path A)', 'AG-02 channel', '[[TBV]]'),
                ('Data 360 (from the Data 360 set)', 'Grounding', '[[TBV]]'),
                ('Slack', 'AG-01, AG-03, AG-05 in Slack', '[[TBV]]'),
                ('Tableau Next', 'AFM-03', '[[TBV]]'),
            ], idcol=False))


def a12():
    meta = table(['Component', 'Deploys as (per Agentforce DX docs)', 'After deployment'], [
        ('Agent definition', 'Bot, BotVersion, GenAiPlannerBundle [[TBV]]', 'Activate the agent in the target org; assign channels'),
        ('Topics', 'GenAiPlugin [[TBV]]', 'Included with the agent'),
        ('Actions (registration)', 'GenAiFunction [[TBV]]', 'Check action inputs map in the target org'),
        ('Prompt templates', 'GenAiPromptTemplate [[TBV]]', 'Activate template versions'),
        ('Agent Script', 'AiAuthoringBundle [[TBV]]', 'Publish the authoring bundle'),
        ('Test definitions', 'AiEvaluationDefinition [[TBV]]', 'Run in target org; record pass rate'),
        ('Flows, Apex, objects, permission sets, Lightning pages', 'Standard metadata', 'Assign permission sets'),
        ('Knowledge articles', 'Data, not metadata', 'Load and publish per org; Compliance approval in production'),
        ('Messaging deployment, Omni-Channel routing, Slack connection', 'Mostly configuration per org', 'Manual steps with a checklist'),
        ('Agent user', 'User record per org', 'Create per org; assign permission set'),
        ('Data 360 data graph, retriever', 'Data kits (Data 360 set)', 'Deploy kit, then build and activate in order'),
    ], idcol=False)
    cli = code('bash', 'Agentforce DX commands · illustrative — confirm names and flags in the Salesforce CLI help', '''# retrieve an agent built in the sandbox into source control
sf project retrieve start --metadata Bot:AEF_Advisor_Relationship_Assistant --target-org aef-dev
# preview and test from the CLI (command names per Agentforce DX docs; TBV)
sf agent preview --api-name AEF_Advisor_Relationship_Assistant --target-org aef-dev
sf agent test run --api-name AEF_AG01_Tests --wait 10 --target-org aef-qa
# validate the release, then quick deploy to production
sf project deploy validate --manifest manifest/package.xml --test-level RunLocalTests --target-org aef-prod
sf project deploy quick --job-id <validated-job-id> --target-org aef-prod''')
    phases = ''.join('<div class="phase"><b>%s</b><div class="bar">%s</div></div>' % p for p in [
        ('Phase 0 · Foundation', 'Data 360 Slice 1 live; Agentforce enabled; Trust Layer settings; permission sets; Testing Center; pipeline (DevOps guide)'),
        ('Slice A1 · AG-01', 'Read-only topics, then confirmed writes; one RM team'),
        ('Slice A2 · AG-03', 'Operations queue; uses DA-01 from the Data 360 set'),
        ('Slice A3 · AG-02', 'After AD-04; agent user, messaging, knowledge, adversarial tests'),
        ('Slice A4 · AG-05', 'Managers; Tableau Next metrics'),
        ('Slice A5 · AG-04', 'After Compliance sign-off on AD-17')])
    return ('<p>Each slice ships through DEV → INT → QA → UAT → PROD. Agents are activated per org after deployment; nothing goes live without its Testing Center gate (AD-19). Durations are not given until AEF confirms team and licences. [[REC]]</p>' + phases +
            '<h4>What deploys as metadata and what does not</h4>' + meta + cli +
            '<p class="small">Check-only validation and quick deploy: <a href="https://developer.salesforce.com/docs/atlas.en-us.api_meta.meta/api_meta/meta_deployRecentValidation.htm">deployRecentValidation</a>. Agentforce DX: <a href="' + DOCS + '">Agentforce Developer Guide</a>. Full lifecycle: <a href="https://claude.ai/artifact/XCN94vqpweyvw96s1a7hvW">E · DevOps &amp; Copado</a>.</p>'
            '<h4>Post-deployment checklist (each org)</h4><ol class="steps"><li>Assign permission sets; create or update the agent user (AG-02).</li><li>Activate prompt template versions and the agent.</li><li>Connect channels: panel on pages, Slack, messaging deployment.</li><li>Load and publish knowledge articles (production: Compliance approved).</li><li>Run the Testing Center set; record pass rate against AD-19.</li><li>Smoke test one conversation per topic with a real user in that org.</li></ol>')


def a9():
    return (table(['ID', 'Control', 'Build type'], SECS) +
            '<h4>Access-check pattern for every action</h4><ol class="steps"><li>Identify the subject: record Id from page context (employee agents) or verified messaging session (AG-02). Never trust an Id typed in the chat.</li><li>Check access in Salesforce: Flow Get Records in user context, or Apex <code>WITH USER_MODE</code> plus ownership filter.</li><li>Only then read Data 360 grounding (data graph, enrichments) for that subject.</li><li>Return only fields the audience may see (SEC-03, SEC-07).</li><li>For writes: confirm with the user, write as the user, log to Agent Action Log.</li></ol>'
            '<h4>Permission matrix</h4>' + table(['Role', 'Sales Cloud', 'Data 360', 'Agent', 'Service', 'Slack', 'Tableau Next'], PERMS, idcol=False) +
            '<p>The Einstein Trust Layer sits between the agents and the model; its masking, toxicity and audit settings are configured in Phase 0 and reviewed with AEF Compliance. [[TBV]] Specific Trust Layer features available to AEF are confirmed in Phase 0.</p>')


def html():
    p = []
    p.append(sec('a8', 'a8', 'UI architecture', 'Agents live in standard surfaces: the Lightning panel, Slack, the console and the gateway chat. No new LWC is needed for the agents.', table(['ID', 'Screen', 'Composition', 'Agents', 'Build type'], SCRS) +
             '<div class="zone"><b>Why no new LWC.</b> Agent responses render in the standard panel, Slack and messaging components; record context comes from the page. The only custom component remains UI-01 (Advisor 360 header) from the Data 360 set. A custom response card for application status in AG-02 (for example through custom Lightning types) is deferred until the standard text response proves insufficient in the pilot. [[REC]] [[TBV]]</div>'
             '<p>Empty and error states: every action returns a plain-language message when data is missing (“not recorded”, “no access”, “fund data not yet available”); the agent never fills a gap with an estimate. [[PR]]</p>'))
    p.append(sec('a9', 'a9', 'Security', 'Access is enforced in actions, not left to the model: identity from context, access checks before every read, confirmation before every write, and a least-privilege user for the external agent.', a9()))
    p.append(sec('a10', 'a10', 'Licences and consumption', 'Consumption is estimated with a published formula and AEF’s own volumes; no figures are assumed until the pilot measures them.', a10()))
    p.append(sec('a11', 'a11', 'Feasibility, limits, risks and alternatives', 'The design is feasible on standard Agentforce; the highest risks are the external agent’s data boundary (R-14), invented policy facts (R-13) and outreach compliance (R-16).', table(['ID', 'Risk', 'Likelihood', 'Impact', 'Mitigation'], RISKS) + '<p class="small">' + OTHER_R + '</p><h4>Limits and behaviours to design around</h4>' + table(['Area', 'Limit or behaviour'], LIMITS, idcol=False)))
    p.append(sec('a12', 'a12', 'Build phases, environments and deployment', 'Build after the Data 360 Slice 1 profile, one agent per slice, each gated by Testing Center; agents, templates and tests travel as metadata, but activation, knowledge, channels and the agent user are per-org steps.', a12()))
    p.append(sec('a13', 'a13', 'Non-functional requirements', 'Accuracy, auditability and safe fallback matter more than speed; targets are set from pilot baselines.', table(['Area', 'Requirement', 'Label'], NFRS, idcol=False)))
    p.append(sec('a14', 'a14', 'Traceability', 'Every Agentforce business rule maps to a decision, an action, a control and a test; no rule is uncovered, but AFS-04 and AFM-03 depend on To Be Validated platform features.', table(['Rule', 'AD', 'Actions', 'Prompt', 'SEC', 'Test'], TRACE, idcol=False)))
    qs = '<div class="grid2">' + ''.join('<div class="card"><h4>%s</h4><ol>%s</ol></div>' % (o, ''.join('<li>%s [[TBV]]</li>' % q for q in qq)) for o, qq in QS) + '</div>'
    verdict = ('<div class="zone"><b>Readiness verdict.</b> The design is complete enough to estimate and to start Phase 0. Build of AG-01 can begin once the Data 360 Slice 1 profile is in a sandbox and licences are confirmed. AG-02 waits for AD-04; AG-04 waits for Compliance (AD-17). [[REC]]</div>')
    p.append(sec('a15', 'a15', 'Open questions and readiness', 'Fourteen questions, grouped by who answers them, stand between this design and build.', qs + verdict))
    p.append('</main><footer><div class="wrap"><p>AEF Agentforce – Solution Architecture · Version 1.1 · 16 Dec 2026 · Prepared by Twopir Consulting. Draft for review; not a commitment of Salesforce product features, which change by release. Verify against official documentation before build.</p></div></footer>')
    return ''.join(p)
