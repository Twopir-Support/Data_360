# Sections 1-6 of the AEF BRD. Tokens [K] [A] [R] [V] [C] become evidence labels at build time.

DOC_INFO = [
    ("Document title", "AEF – Unified Financial Advisor Intelligence using Salesforce Data 360 and Agentforce: Business Requirements Document (BRD)"),
    ("Version", "0.2 (draft with UI requirements)"),
    ("Date", "10 December 2026"),
    ("Change in 0.2", "Added Section 7A, UI and user experience requirements, with illustrative mockups inspired by the Salesforce Data 360 demonstration Gopal referenced; updated each use case's expected user experience, scope, questions, risks, next steps and readiness checklist."),
    ("UI reference", "Salesforce Data 360 marketing page (salesforce.com/in/marketing/data) and six screenshots from the Data 360 demo video supplied by the Twopir team."),
    ("Prepared by", "Twopir Consulting"),
    ("Business context", "AEF – investment product distribution through financial firms and financial advisors"),
    ("Document status", "Draft for review. Not approved. Not a specification for build."),
    ("Intended reviewers", "Gopal Maheshwari (business direction and solution validation); Ganesh (technical review and architecture input); relevant AEF business stakeholders and IT leadership (requirements validation)"),
    ("Project stage", "Stage 1 of the AEF Data 360 and Agentforce initiative: business requirements only. Architecture, configuration and build follow approval."),
    ("Inputs used", "Twopir's existing knowledge of AEF's Salesforce implementation and business processes, as summarised in the project brief. No AEF-specific source documents (object model exports, integration specifications, Snowflake catalogues, Gateway event lists) were available for this draft; the Twopir Data_360 repository holds only a generic Data 360 learning guide. Existing AEF project documentation should be supplied and reconciled in version 0.2."),
    ("Primary users of the proposed solution", "AEF's internal sales representatives and relationship managers, and their sales managers. External financial advisors are the subject of the intelligence, not its users. Retail investors are out of primary scope."),
]

LABELS = [
    ("K", "Known Context", "Information supplied in the project brief from existing AEF project knowledge."),
    ("A", "Assumption", "A reasonable working assumption that has not been confirmed."),
    ("R", "Proposed Requirement", "A business capability Twopir recommends AEF should require."),
    ("V", "To Be Validated", "Information that must be confirmed by AEF before it is relied upon."),
    ("C", "Recommendation", "Twopir's professional proposal or judgement."),
]

EXEC_STATEMENT = """
<p class="lede">We propose to give every AEF sales representative one current, explainable view of each financial advisor they manage – combining Salesforce relationship and pipeline data with Advisor Gateway activity, marketing engagement and warehouse performance history in Salesforce Data 360 – and to make that view usable through Agentforce, so representatives know whom to contact, why, and what to discuss, without checking several systems.</p>
<p>The solution is built around AEF's existing distribution lifecycle (financial firm → advisor → opportunity → Donor Application Fund → Donor Fund → Investment Account) and is designed to strengthen, not replace, the segmentation, scoring and Next Best Action capabilities AEF already has in Salesforce.</p>
"""

EXEC_SUMMARY = """
<h3>AEF's business model</h3>
<p>[K] AEF distributes investment products, including mutual fund products, through financial firms and their individual financial advisors. AEF does not primarily sell to end investors: its internal sales representatives build relationships with advisors, introduce products, support the application process and monitor the business advisors generate. The business flow is <strong>AEF → financial firm → financial advisor → the advisor's own clients</strong>.</p>

<h3>Why advisor intelligence matters</h3>
<p>For a distribution business, the advisor is the unit of growth. Revenue depends on how many advisors are active, how much business each generates and how quickly interest turns into submitted applications and funded accounts. A representative who knows that an advisor viewed a product three times this week, started an application and did not finish it, and has declining business compared with last quarter, will make a better call than one who sees only the last logged activity.</p>

<h3>Current challenges (proposed, to confirm)</h3>
<p>[A] Information about each advisor is likely spread across Salesforce, the Advisor Gateway, one or more marketing platforms and a data warehouse. Representatives may need to consult several systems, and signals such as an abandoned application may not reach them in time. These challenges are reasonable hypotheses from the known context and are listed for confirmation in Section 5; none is yet a validated AEF problem.</p>

<h3>Proposed vision</h3>
<p>[C] Use <strong>Salesforce Data 360</strong> (formerly Salesforce Data Cloud) to bring advisor-related data from each source together, match records that belong to the same advisor only where the match is verifiable, and calculate business insights such as engagement trends, performance changes and stalled applications. Surface those insights inside the Salesforce experiences representatives already use, and through <strong>Agentforce</strong>, an AI assistant that answers natural-language questions, prepares call briefs and drafts follow-ups grounded in data the user is authorised to see.</p>

<h3>Expected business outcomes</h3>
<ul>
<li>Faster, better-prepared advisor conversations, because the full relationship context is in one place.</li>
<li>Earlier follow-up on applications that start but do not complete.</li>
<li>Clearer prioritisation of high-potential, newly engaged and declining advisors.</li>
<li>Better pipeline visibility from opportunity through to Investment Account.</li>
<li>Next Best Actions that are explainable because each one names the data behind it.</li>
</ul>
<p>[C] No improvement percentages are promised in this draft. Baselines must be measured before targets are set (Section 13).</p>

<h3>Scope of this BRD</h3>
<p>This document defines business requirements, five candidate use cases, data needs, source system assumptions, Agentforce and Data 360 business capabilities, reuse of existing Salesforce work, governance needs and validation questions. It does not define technical architecture, configuration or code (Section 18). Marketing Cloud Next is treated as a later, complementary activation capability.</p>
"""

BACKGROUND = """
<p>[K] AEF operates in the asset management distribution ecosystem. An asset manager's product – for example, a mid-cap mutual fund – reaches investors through banks, wealth management companies and independent financial advisors. AEF's role is to enable and grow that distribution network.</p>
<div class="grid2">
<div class="card"><h4>Financial firms</h4><p>[K] Banks, wealth managers and advisory firms that employ or affiliate financial advisors. Represented in Salesforce as <strong>Accounts</strong>.</p></div>
<div class="card"><h4>Financial advisors</h4><p>[K] Individuals at those firms who recommend and place products with their own clients. Represented as <strong>Contacts</strong> under the firm's Account. They are AEF's external distribution partners, not AEF employees and not users of this solution's internal views.</p></div>
<div class="card"><h4>AEF sales representatives</h4><p>[K] AEF's internal sales and relationship managers. They develop advisor relationships, introduce products, track engagement, create opportunities, support applications and monitor performance. <strong>They are the primary users of the proposed solution.</strong></p></div>
<div class="card"><h4>Advisor Gateway</h4><p>[K] AEF's external advisor website. Advisors log in, access product information and create or submit Donor Fund Applications. [V] Some gateway activity may be synchronised to Salesforce against the advisor's Contact; the events, mechanism and frequency must be confirmed.</p></div>
</div>
<h4>The role of Salesforce</h4>
<p>[K] Salesforce is AEF's system for managing advisor relationships and the business pipeline: firms and advisors, opportunities, the Donor Application Fund, Donor Fund and Investment Account lifecycle, sales activities, segmentation and scoring, Next Best Action, dashboards and automation. [C] Salesforce remains the system of engagement for representatives in the proposed solution; Data 360 enriches it with cross-system data.</p>
"""

CURRENT_STATE = """
<h3>4.1 Account and Contact relationship</h3>
<p>[K] A financial firm is an Account; each advisor is a Contact under that Account; an AEF representative owns the relationship. [V] Whether advisors can be related to more than one firm (for example through Contact-to-multiple-Accounts), how firm moves are recorded, and how ownership is assigned (territory, segment or named owner) must be confirmed.</p>

<h3>4.2 Opportunity creation and management</h3>
<p>[K] Representatives create and manage opportunities against advisor relationships; these represent potential distribution business. [V] Opportunity record types, stages, the meaning of "amount" (if used), whether opportunities attach to the Contact, the Account or both, and the product relationship are not yet confirmed.</p>

<h3>4.3 Donor Application Fund, Donor Fund and Investment Account</h3>
<p>[K] When an opportunity is won, a Donor Application Fund process may begin. A Donor Fund is created from the application, and a successful or won Donor Fund results in an Investment Account. Advisors can also create or submit Donor Fund Applications through the Advisor Gateway.</p>
<p>[V] The exact creation rules, object API names, lookup relationships, status values, automation (Flow, Apex, DLRS roll-ups) and conversion logic are not confirmed and are deliberately not described here. They are listed as questions in Section 16C.</p>

<h3>4.4 Advisor Gateway interactions</h3>
<p>[K] Candidate events: login, product views, product information access, application initiation, submission, progress and abandonment. [V] Which of these are captured, which reach Salesforce today, at what frequency and with which advisor identifier.</p>

<h3>4.5 Existing sales enablement capabilities</h3>
<p>[K] Prospecting pipeline; opportunity pipeline; advisor segmentation and scoring; Pardot / digital engagement; activity and relationship visibility; Contact-level and Opportunity-level Next Best Action; Agentforce-related prompt templates; Salesforce Flows and Apex; DLRS roll-ups; dashboards and reports.</p>
<p>[K] Next Best Action fields discussed in the project: <em>Why Now Headline, Why Now Summary, Urgency Label, Recommended Action, Call Objective, Email Subject, Talk Track Line 1</em>. Interface actions discussed: <em>Accept, Reject, Pause/Snooze</em>, with an intended limit of one Next Best Action per advisor per day. [V] These are project-context details, not a confirmed specification; their current build status, data inputs and adoption must be reviewed before any are treated as requirements.</p>
"""

CHALLENGES = [
    ("Fragmented advisor information", "Advisor facts sit in Salesforce, the Gateway, marketing tools and the warehouse.", "Representatives assemble a picture manually or go into calls with part of it.", "Which systems do representatives open before an advisor call today?"),
    ("Limited cross-system visibility", "Gateway and marketing activity may not reach Salesforce, or may arrive late or incomplete.", "Interest signals are missed or acted on days later.", "Which Gateway and marketing events reach Salesforce today, and how quickly?"),
    ("Hard to read advisor engagement", "Engagement is visible as individual events, not as a trend or a score.", "A newly interested advisor looks the same as a dormant one.", "Is there an existing engagement score, and do representatives trust it?"),
    ("Hard to identify high-potential advisors", "Potential depends on performance history held outside Salesforce.", "Effort goes to familiar advisors rather than to the best opportunities.", "How does AEF define a high-potential advisor today?"),
    ("Manual prioritisation", "Representatives decide whom to call from memory, lists and reports.", "Inconsistent coverage; urgent follow-ups slip.", "How do representatives build their call list each day or week?"),
    ("Limited view of performance trends", "Trend data lives in the warehouse and is not visible at advisor level in Salesforce.", "Declining advisors are noticed late.", "Is advisor-level business performance available, and to whom?"),
    ("Delayed follow-up on applications", "Started-but-incomplete applications may not trigger a representative action.", "Lost or delayed business at the point of highest intent.", "How are incomplete Gateway applications noticed and followed up today?"),
    ("Incomplete relationship history", "Opportunity, application, fund and account outcomes are spread across related objects.", "The end-to-end story of an advisor is hard to tell quickly.", "Can a representative see an advisor's full lifecycle history on one page today?"),
]

FUTURE_STATE = """
<p>[C] In the future state, a representative opening an advisor's record – or asking Agentforce about that advisor – sees one current, sourced view that combines relationship history, pipeline and lifecycle status, Gateway activity, marketing engagement and performance trend, together with a single explainable recommendation for what to do next.</p>
<div class="grid3">
<div class="card"><h4>Unified advisor intelligence</h4><p>One profile per advisor, anchored to the Salesforce Contact, enriched with verified matches from external systems.</p></div>
<div class="card"><h4>Cross-system data availability</h4><p>Gateway, marketing and warehouse data made available to Salesforce users without manual lookups or spreadsheets.</p></div>
<div class="card"><h4>Performance visibility</h4><p>Advisor and firm-level contribution, trends and conversion visible to representatives and managers.</p></div>
<div class="card"><h4>Engagement intelligence</h4><p>Engagement trends, dormancy, rising product interest and abandoned applications calculated consistently.</p></div>
<div class="card"><h4>Sales prioritisation and explainable Next Best Action</h4><p>A daily, ranked view of advisors needing attention; each recommendation states the signals behind it.</p></div>
<div class="card"><h4>Natural-language access</h4><p>Agentforce answers questions, prepares call briefs and drafts follow-ups using only data the user may see.</p></div>
</div>
<p>[C] The diagram below is a conceptual business information flow. It is not a confirmed production architecture; integration methods, data volumes and refresh frequencies are decided in the architecture stage.</p>
"""
