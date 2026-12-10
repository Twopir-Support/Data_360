# Sections 13-19 and closing summary.

KPIS = [
    ["Advisors with a unified profile", "Active advisors whose profile links Salesforce with at least one external source", "Linked active advisors ÷ active advisor Contacts", "UC-01"],
    ["Usable engagement information", "Advisors with recent Gateway or marketing data linked", "Advisors with ≥1 linked engagement event in the look-back window ÷ active advisors", "UC-01, UC-03"],
    ["High-potential advisors identified", "Advisors in the agreed high-potential segment", "Count of segment members per period, with the factors used", "UC-02, UC-04"],
    ["Advisor activation rate", "Advisors who moved from no business to first business", "Newly active advisors in period ÷ inactive advisors at period start (definition to agree)", "UC-02"],
    ["Advisor engagement rate", "Share of advisors engaging with AEF", "Advisors with qualifying engagement in period ÷ active advisors", "UC-03"],
    ["Opportunity conversion rate", "Opportunities that reach Investment Account", "Opportunities with a linked Investment Account ÷ opportunities created in cohort", "UC-05"],
    ["Application completion rate", "Started applications that are submitted", "Submitted applications ÷ started applications in cohort", "UC-03, UC-05"],
    ["Time to follow up applications", "Speed of response to incomplete applications", "Median hours from incomplete flag to logged representative contact", "UC-03, UC-04"],
    ["Business from prioritised advisors", "Contribution of advisors who received recommended actions", "Contribution of contacted prioritised advisors vs comparable non-prioritised group", "UC-02, UC-04"],
    ["Representative productivity", "Effective advisor coverage", "Meaningful advisor interactions per representative per week; preparation time (survey)", "All"],
    ["Agentforce adoption", "Use and usefulness of the agent", "Weekly active users ÷ licensed users; questions per user; helpful-response rating", "All"],
    ["NBA acceptance", "Quality of recommendations", "Accepted ÷ presented; rejection reasons distribution", "UC-04"],
]

SECURITY = [
    "SEC-01 [R] Salesforce record-level access (ownership, sharing, territories) continues to govern which advisors a user can see.",
    "SEC-02 [R] Field-level security protects sensitive attributes such as commission or contribution.",
    "SEC-03 [R] Data 360 access is restricted through permission sets and, where needed, data spaces; Data 360 data does not automatically inherit CRM record sharing, so equivalent controls must be designed. [V]",
    "SEC-04 [R] Agentforce acts in the signed-in user's context; grounding queries against Data 360 must respect the same visibility as the user's CRM access.",
    "SEC-05 [R] Advisor and firm data is classified (for example contact data, behavioural data, financial performance) with handling rules per class.",
    "SEC-06 [R] Consent and marketing preferences are respected when engagement data drives outreach.",
    "SEC-07 [R] Data retention periods are defined per source and enforced in Data 360.",
    "SEC-08 [R] Data minimisation: only attributes with a stated business purpose are brought in; investor-level personal data is excluded unless separately justified and approved.",
    "SEC-09 [R] Auditability: ingestion, identity merges, insight definitions, agent prompts and responses are logged.",
    "SEC-10 [R] External system authentication uses named service accounts or OAuth with least privilege and secret rotation.",
    "SEC-11 [R] Warehouse access is limited to approved views; no broad schema access.",
    "SEC-12 [R] Internal sales information is kept separate from anything shown to external advisors on the Gateway; no internal insight is exposed externally.",
    "SEC-14 [R] Custom UI components check the user's record access, field-level security and Data 360 permissions before showing any value.",
    "SEC-13 [C] The Einstein Trust Layer settings (data masking, zero data retention with model providers) are reviewed with AEF security before agent use.",
]
SEC_QUESTIONS = [
    "Which AEF policies classify advisor behavioural and performance data?",
    "Does AEF's advisor privacy notice or Gateway terms cover internal use of Gateway activity for sales follow-up?",
    "Are there regulatory or contractual limits on using commission or transaction data in sales tools?",
    "What retention periods apply to marketing and Gateway event data?",
    "What approval is needed before generative AI features process advisor data?",
    "Are there data residency requirements for Data 360 or the warehouse?",
]

LISTS = {
"Confirmed facts (Known Context)": [
    "AEF distributes investment products through financial firms and advisors; internal sales representatives manage advisor relationships.",
    "Firms are Accounts; advisors are Contacts under firm Accounts.",
    "Representatives create opportunities against advisor relationships.",
    "Known lifecycle: firm → advisor → opportunity → Donor Application Fund → Donor Fund → Investment Account.",
    "The Advisor Gateway exists; advisors log in, view products and create or submit Donor Fund Applications.",
    "Existing capabilities include segmentation and scoring, Next Best Action, Pardot engagement, Flows, Apex, DLRS, dashboards and prompt templates.",
    "Gopal named Snowflake as an external source to consider.",
],
"Working assumptions": [
    "Advisor data is spread across several systems.",
    "Some Gateway activity reaches Salesforce; much does not.",
    "Advisor performance history is held in the warehouse, not Salesforce.",
    "At least one marketing platform is active and tracks advisor engagement.",
    "AEF has, or will license, Data 360 and Agentforce in its Salesforce environment.",
],
"Proposed recommendations": [
    "Anchor identity on the Salesforce Contact ID.",
    "Enhance existing Next Best Action rather than build a new one.",
    "Begin with a thin vertical slice: UC-01 profile with Gateway application signals feeding UC-04 and an Agentforce call brief.",
    "Treat Marketing Cloud Next as a later activation phase.",
    "Prefer the warehouse as the single path for operational systems that already feed it.",
],
"Items requiring validation": [
    "Lifecycle object names, relationships, statuses and automation.",
    "Actual warehouse platform (Snowflake), datasets, grain and access.",
    "Active marketing platform(s) and integration with Salesforce.",
    "Gateway event catalogue, identifiers and integration path.",
    "Current Next Best Action implementation and adoption.",
    "Data 360 and Agentforce licensing and org readiness.",
],
"Technical dependencies": [
    "Data 360 provisioning and connector availability.",
    "Network and credential access to the warehouse.",
    "Gateway capability to emit or export events.",
    "Marketing platform connectors and subscriber key mapping.",
    "Sandbox environment for build and demonstration.",
],
"Business dependencies": [
    "Sponsor agreement on priority use cases.",
    "Agreed definitions: contribution, high potential, dormant, stalled, incomplete.",
    "Data owners' approval to use each dataset.",
    "Representative and manager time for discovery and testing.",
],
"Risks": [
    "External data turns out to be unavailable or unidentifiable at advisor level.",
    "Identity resolution produces wrong merges if weak matching is used.",
    "Duplication of or conflict with existing scoring and NBA.",
    "Agent answers exceed user permissions if Data 360 access is not designed carefully.",
    "Low adoption if recommendations are not trusted.",
    "Licence cost or consumption exceeds expectations.",
    "A demo-style custom UI raises build and maintenance effort, and looks better than the underlying data quality supports.",
],
"Constraints": [
    "No AEF production data is used for the demonstration; synthetic data only.",
    "No financial transactions or investment advice by the agent.",
    "Retail investor data out of primary scope.",
    "This stage produces requirements only; no build.",
],
}

QUESTIONS = {
"A. Gopal Maheshwari / business leadership": [
    "Which business outcome matters most in the next 12 months: advisor activation, distribution growth, conversion or representative productivity?",
    "How does AEF define an active, a high-value and a high-potential advisor?",
    "What do representatives find hardest today when managing their advisors?",
    "Which of the five use cases would AEF leadership value first, and why?",
    "What would make a demonstration convincing to AEF leadership?",
    "Which outcomes would justify investment in Data 360 and Agentforce?",
    "Are there firms or advisor segments AEF is deliberately targeting?",
],
"B. Ganesh / technical review": [
    "What is the current Salesforce architecture and org strategy (single org, sandboxes, Data 360 provisioning)?",
    "What is the actual data model for the lifecycle objects and how are they linked?",
    "Which integrations exist today (Gateway, Pardot, warehouse, others), and by what mechanism?",
    "Which Snowflake (or other warehouse) datasets are available, at what grain and refresh?",
    "How does the Gateway capture events and identify advisors?",
    "How is marketing data integrated with Salesforce today?",
    "How is the existing Next Best Action implemented, and what inputs does it use?",
    "What data quality issues are already known (duplicates, missing identifiers)?",
    "Which use cases look feasible for a demonstration with synthetic data, and which need real integrations first?",
    "Can the Section 7A screens be built on standard Lightning pages with custom components, and how should they read Data 360 data quickly and securely?",
],
"C. AEF IT and Salesforce administration": [
    "Object API names and relationships for Account, Contact, Opportunity, Donor Application Fund, Donor Fund and Investment Account.",
    "Status values, record types and automation on these objects.",
    "Field availability for scores, segments and Next Best Action fields.",
    "Data volumes: advisors, firms, opportunities, applications, Gateway events per month.",
    "Integration mechanisms, middleware and API limits.",
    "Data ownership per system and dataset.",
    "Refresh frequency of each feed.",
    "Sharing model, roles, territories and permission sets.",
    "Data 360 and Agentforce licences, editions and credits.",
    "Security, privacy and AI governance approvals required.",
],
"D. AEF sales representatives and managers": [
    "Walk us through a typical day: how do you decide whom to contact?",
    "What do you look at before an advisor call, and where?",
    "What information do you wish you had before a call?",
    "How do you learn that an advisor started an application?",
    "How do you follow up applications and stalled opportunities?",
    "How is your performance measured?",
    "Do you use the current Next Best Action? When do you reject it, and why?",
    "What would you want to ask an AI assistant about your advisors?",
],
}

WEIGHTS = [("Business value", 0.30), ("Data availability", 0.25), ("Ease of implementation", 0.15), ("Business urgency", 0.15), ("Demonstration value", 0.15)]
SCORES = {
    "UC-01": ([5, 4, 3, 4, 4], "Foundation for all others; Salesforce data available now, external sources add value incrementally."),
    "UC-02": ([5, 2, 2, 3, 4], "High value but depends entirely on unconfirmed warehouse data and agreed definitions."),
    "UC-03": ([4, 3, 3, 4, 5], "Strong intent signals; depends on Gateway and marketing data confirmation."),
    "UC-04": ([5, 3, 2, 4, 5], "Highest visible value; builds on existing NBA but needs UC-01 and UC-03 inputs first."),
    "UC-05": ([4, 4, 4, 3, 3], "Mostly Salesforce data; valuable but least dependent on Data 360, so weaker as a Data 360 showcase."),
}

IN_SCOPE = ["AEF advisor-centric business requirements", "Five proposed business use cases", "Source system assessment", "Data requirements", "Data 360 business capabilities", "Agentforce business requirements", "Existing Salesforce capability reuse", "Security and governance requirements", "Business KPIs", "Stakeholder validation questions", "UI and user experience requirements with illustrative mockups"]
OUT_SCOPE = ["Actual Salesforce configuration", "Data 360 ingestion configuration", "Data model object creation", "Identity resolution rule implementation", "Snowflake integration development", "Gateway integration development", "Apex and Flow development", "Agentforce implementation", "Production deployment", "Marketing Cloud Next implementation", "Building Lightning pages, custom components and dashboards", "Retail investor Customer 360"]

NEXT_STEPS = ["Review this document with Gopal.", "Walk Gopal and two or three representatives through the Section 7A mockups and agree the UI direction.", "Review technical assumptions with Ganesh.", "Validate business requirements with AEF stakeholders.", "Obtain the relevant Salesforce data model information.", "Confirm available external systems and datasets.", "Finalise the use cases.", "Proceed to solution architecture.", "Design Data 360 data ingestion and modelling.", "Design Agentforce capabilities.", "Prepare synthetic data and demonstration scenarios.", "Implement and test the solution."]

TOP10 = [
    "Which business outcome should this initiative move first: activation, distribution growth, conversion or representative productivity?",
    "How does AEF define active, high-value, high-potential and declining advisors?",
    "Is Snowflake AEF's warehouse, and does it hold advisor-level performance data?",
    "Which Gateway events are captured today, and do they carry an identifier linkable to the Salesforce Contact?",
    "Which marketing platform(s) are active – ExactTarget / Marketing Cloud Engagement, Pardot, or both – and what syncs to Salesforce?",
    "What are the exact rules from won opportunity to Donor Application Fund, Donor Fund and Investment Account?",
    "How is the current Next Best Action generated, and how do representatives use it?",
    "How do representatives learn about and follow up incomplete Gateway applications today?",
    "Are Data 360 and Agentforce licensed, or planned, for AEF's org?",
    "What security, privacy and AI governance approvals are needed to use advisor data in Data 360 and Agentforce?",
]

GANESH_INFO = [
    "Org strategy and Data 360 provisioning approach (same org or separate).",
    "Lifecycle object model: API names, relationships, statuses, record types, automation.",
    "Existing Next Best Action design: fields, components, generation logic, prompt templates.",
    "Scoring and segmentation logic and DLRS roll-ups that feed them.",
    "Inventory of current integrations: Gateway, Pardot / Marketing Cloud, warehouse, middleware.",
    "Warehouse platform, candidate datasets, grain, refresh and access method.",
    "Gateway technology, event logging and identifier strategy.",
    "Known data quality issues and duplicate rates.",
    "Feasibility view on each use case for a synthetic-data demonstration.",
    "Feasibility and effort of the Section 7A UI: custom Lightning Web Components, Data 360 enrichments, dashboard tooling and the existing NBA component.",
    "Licensing and environment constraints for Data 360 and Agentforce.",
]

DEMO = """<p>[C] <strong>First demonstration: "The stalled application"</strong> – a thin vertical slice through UC-01, UC-03 and UC-04, built on synthetic data.</p>
<ol>
<li>Synthetic Salesforce data: firms, advisors, opportunities and the lifecycle records as validated with Ganesh.</li>
<li>Synthetic Gateway events (logins, product views, application start without submission) and a small synthetic marketing engagement set.</li>
<li>A small synthetic warehouse performance extract to show where UC-02 fits, clearly marked as illustrative.</li>
<li>Data 360 unifies the advisor, calculates engagement and an 'application started, not submitted' insight.</li>
<li>The insight populates the existing Next Best Action fields; the representative sees the advisor at the top of the Today list.</li>
<li>Agentforce answers "Why is this advisor a priority?" and "Prepare a call brief", citing sources.</li>
<li>The representative accepts; an existing Flow creates the call task; Agentforce drafts a follow-up email for review.</li>
</ol>
<p><strong>Why this scenario:</strong> it uses AEF's real lifecycle and Gateway, shows what Data 360 adds beyond Salesforce (cross-system identity and insights), reuses the existing Next Best Action instead of competing with it, shows Agentforce as a working assistant rather than a chatbot, and has a clear business outcome – rescuing applications at the point of highest intent. It also needs the least unconfirmed data: Salesforce plus Gateway events.</p>"""

CHECKLIST = [
    ("Business context and users documented", "Done", "Internal representatives as primary users; advisors as subjects."),
    ("Five use cases documented with scenarios", "Done", "Pending stakeholder prioritisation."),
    ("Business priorities confirmed by Gopal", "Open", "Section 16A."),
    ("Lifecycle data model confirmed", "Open", "Requires AEF admin input."),
    ("Source systems and datasets confirmed", "Open", "Snowflake, Gateway and marketing platform all unconfirmed."),
    ("Identifiers for identity resolution confirmed", "Open", "Critical for UC-01."),
    ("Existing NBA, scoring and prompt templates reviewed", "Open", "Requires Ganesh walkthrough."),
    ("Business definitions agreed (contribution, potential, stalled)", "Open", "Section 16A and D."),
    ("Security and AI governance requirements confirmed", "Open", "Section 14 questions."),
    ("Licensing and environment confirmed", "Open", "Data 360 and Agentforce."),
    ("UI direction agreed (Section 7A mockups)", "Proposed", "Awaiting Gopal and representative feedback."),
    ("UI build approach reviewed (custom components vs standard)", "Open", "Ganesh to assess effort and performance."),
    ("First demonstration scenario agreed", "Proposed", "Awaiting Gopal's approval."),
]
