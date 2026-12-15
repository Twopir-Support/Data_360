/* ===== Part 2: AEF project content (delivery blueprint + example records) ===== */
/* Architecture: id, kind (env|tool|proc), name, short, meaning, tool, who, what happens, input, output, next */
const ARCH=[
["dev","proc","Developer","Starts the work","A team member picks up an approved story.","Copado (story assignment)","Ananya, Rahul or Kavya","Reads the requirement (e.g. UC-04) and acceptance criteria.","Approved User Story","Plan of change","Developer Sandbox"],
["dsb","env","Developer Sandbox","Builds the change","A private Salesforce org for one developer.","Salesforce Setup, VS Code + sf CLI","Developer","Builds Flows, Apex, LWC, fields or Data 360 config.","Story requirements","Changed metadata in the sandbox","Feature branch"],
["fb","tool","Feature branch","Isolates the work","A Git branch for this one story.","Git / GitHub (created by Copado or the developer)","Developer","Created from the INT branch, named <code>feature/US-xxx</code>.","Latest INT branch","Empty branch ready for commits","Copado User Story"],
["us","proc","Copado User Story","Tracks the change","The record that links requirement, developer, components and status.","Copado","Developer, release manager","Status moves Draft → In progress → Ready → Promoted.","Requirement","Trackable work item","Commit"],
["cm","proc","Commit","Saves the change","Selected components are committed to the feature branch.","Copado Commit Changes (or git commit)","Developer","Metadata retrieved from the sandbox and written to Git.","Changed metadata","Commit with message “US-xxx …”","GitHub"],
["gh","tool","GitHub repository","Stores history","The shared, versioned source of truth.","GitHub","Everyone (read); developers (write)","Holds branches, commits and pull requests.","Commits","Versioned source","Code review"],
["rv","proc","Code review","Checks quality","A teammate reviews the pull request.","GitHub pull request","Kavya (reviewer)","Reads the diff, checks standards, security and tests; approves or requests changes.","Pull request","Approved change","Validation"],
["va","proc","Validation","Proves it deploys","A check-only deployment against the target org.","Copado validation or <code>sf project deploy validate</code>","Pipeline (automatic)","Checks metadata and dependencies; nothing is saved.","Approved branch","Validation result (pass/fail)","Testing"],
["ts","proc","Testing","Proves it works","Automated tests plus static code analysis.","Apex tests, Salesforce Code Analyzer","Pipeline + developer","Runs Apex tests, coverage and code scans as quality gates.","Validated package","Test report, coverage %","Promotion"],
["pr","proc","Promotion","Moves the change","Stories are promoted to the next environment.","Copado promotion","Developer or release manager","Merges the story branch into the target environment branch and deploys.","Passed stories","Deployment to INT","INT / QA"],
["int","env","INT / QA","Integration and testing","Shared sandboxes where all stories meet (INT) and testers test (QA).","Salesforce sandboxes","Developers (INT), QA testers (QA)","Integration testing, regression testing, Data 360 activation steps.","Promoted stories","Tested stories ready for UAT","UAT"],
["uat","env","UAT","Business sign-off","User Acceptance Testing sandbox with realistic data.","Salesforce Full or Partial Copy sandbox","AEF business users (e.g. Tom Reyes, Ravi Menon)","Business tests scenarios like “Advisor 360 shows why-now insight”.","Release candidate","Business approval","Production"],
["prd","env","Production","Live system","The live AEF Salesforce org.","Salesforce Production, Copado release","Release manager","Approved release deployed (ideally quick deploy of a validated package); smoke tests run.","Approved release","Live features for AEF users","Monitoring & back promotion"]];

/* Environments: name, type, purpose, who, colour */
const ENVS=[["Developer Sandbox","Developer / Developer Pro","Each developer builds and unit-tests their own changes.","Each developer","#8a63d2"],["Dev Integration (INT)","Developer Pro","All stories are combined and checked together.","Developers, reviewer","#0176d3"],["QA","Partial Copy","Functional and regression testing with sample data.","QA testers","#0b827c"],["UAT","Full or Partial Copy","AEF business users approve the release.","AEF business users","#a35b00"],["Production","Production","Live system for AEF users.","Release manager (deploys); everyone (uses)","#2e844a"]];

/* Component categories */
const CATS=[
["1","Version-controlled and deployable through supported mechanisms","t-ver","Standard Salesforce metadata, deployed with Copado or the Salesforce CLI (Metadata API).",
[["Apex classes and tests","AdvisorInsightService, NbaResponseController, AdvisorBriefAction, AdvisorInsightServiceTest"],["Lightning Web Components","advisorWhyNow, advisorEngagementTimeline, advisorTiles, firm360, nbaPriorityList"],["Flows","Application Abandoned Alert, NBA Accept Creates Task, Stalled Opportunity Escalation"],["Objects, fields, platform event","Donor Fund, Investment Account, AEF_ copy fields, Application_Abandoned__e"],["Lightning pages, layouts, reports, dashboards","Contact Advisor 360 page, funnel and performance dashboards"],["Permission sets, custom permission","AEF_Advisor_Insights, AEF_View_Performance"],["Prompt templates and agent metadata","Advisor_Call_Brief, Advisor_Follow_Up_Email, Recommendation_Explainer; AEF Advisor Assistant topics and actions (check metadata support for the API version used)"]]],
["2","Version-controlled but needs extra deployment or setup steps","t-prop","Data 360 configuration travels in data kits (which can be kept in Git); it needs ordered deployment, activation and runs in the target org.",
[["Data streams and mappings","9 streams such as Salesforce_Contact, PartnerGateway_WebEvents, DAF_Platform_Grants: deploy via data kit, then activate"],["Identity resolution ruleset","AEF Advisor Match: deploy, then run identity resolution in the target org"],["Calculated and streaming insights","Engagement Score and others: deploy after DMOs, before segments that use them"],["Segments and activations","Segments published every 4 hours: deploy after insights; re-check publish schedules"],["Copy Field Enrichment","AEF_ copy fields: field metadata deploys normally; enrichment configured and checked in each org"],["Agent activation","Agent deploys inactive or needs activation and testing in Testing Center"]]],
["3","Environment-specific configuration","t-env","Different in every org and never copied blindly. Kept as a documented checklist, not deployed.",
[["Snowflake Zero Copy connection","Different Snowflake account/database per environment"],["Ingestion API connector and connected app","Partner Gateway endpoints and certificates per environment"],["Marketing Cloud connectors","MCE / Account Engagement business units"],["Named credentials and secrets","Stored securely, never in Git"],["Data spaces","Data kits deploy into the same data space"],["Copado / CI org credentials","One per environment; re-authorise after sandbox refresh"]]],
["4","Runtime data (not deployed)","t-concept","Records created by people or processes. Not part of a deployment; seeded only as test data where needed.",
[["Engagement events","Gateway web events, email engagement"],["Unified profiles","18,906 unified advisor profiles (demo figure)"],["Insight and segment results","Calculated values, segment members"],["NBA and CRM records","Recommendations, Tasks, Opportunities, Donor Funds"],["Permission set assignments","User-to-permission set links are data"]]]];

/* 19-stage lifecycle: title, what we do, why, tools, outcome */
const LIFE=[
["Requirement intake","Take the BRD requirement (e.g. UC-04 Next Best Action) into the backlog.","Every change starts from an agreed need.","BRD, backlog","Requirement linked to a use case"],
["User Story creation","Create a Copado User Story with acceptance criteria.","Tracks the change end to end.","Copado","US-xxx record"],
["Sprint planning & assignment","Assign stories to Ananya, Rahul or Kavya; flag shared components.","Avoids two people editing the same file blindly.","Copado, team board","Owner and sprint set"],
["Sandbox preparation","Refresh or prepare the developer sandbox; sync with INT.","Build on the latest version.","Salesforce Setup, Copado back promotion","Up-to-date sandbox"],
["Feature branch","Create <code>feature/US-xxx</code> from the INT branch.","Isolates the work.","Copado / Git","Branch ready"],
["Build","Build metadata or Data 360 config in the sandbox.","Deliver the requirement.","Setup, VS Code, sf CLI","Working change in DEV"],
["Unit tests","Write and run Apex tests (85% target on new classes).","Proves logic; Production needs 75% org-wide.","Apex tests, VS Code","Passing tests"],
["Commit","Select components and commit with “US-xxx …” message.","Traceable change in Git.","Copado Commit Changes","Commit on feature branch"],
["Pull request & review","Open a PR to INT; reviewer checks the diff.","Second pair of eyes.","GitHub","Approved PR"],
["Static analysis","Scan Apex and LWC for issues.","Find security and quality problems early.","Salesforce Code Analyzer","No high-severity findings"],
["Validation against INT","Check-only deployment with tests.","Proves it deploys.","Copado validation / sf CLI","Green validation"],
["Promote to INT","Merge and deploy to INT.","Combine with other stories.","Copado promotion","Story in INT"],
["Data 360 post-deployment steps","Activate streams, run identity resolution, refresh insights as listed in story tasks.","Data 360 config needs activation in each org.","Data 360 Setup, story tasks","Data flowing in INT"],
["Promote to QA & test","Promote; testers run functional and regression tests.","Independent testing.","Copado, test scripts","QA sign-off"],
["Release creation","Group QA-passed stories into a release (e.g. R1.0).","Business sees what goes live together.","Copado Release","Release record"],
["Promote to UAT & business test","Promote the release; AEF users test scenarios.","Business acceptance.","Copado, UAT scripts","UAT approval"],
["Production validation","Validate the release against Production in advance.","No surprises on release day.","Copado / sf CLI","Validated package"],
["Production deployment","Deploy (quick deploy if available) in the agreed window; run post-deployment steps.","Deliver to users safely.","Copado","Live release"],
["Verify, back-promote, close","Smoke test, monitor, back-promote to lower orgs, close stories.","Keep orgs in sync; confirm success.","Copado, monitoring","Stories Done; environments aligned"]];

/* Developers */
const DEVS=[
["ananya","Ananya Rao","Data 360 Developer","AR","#8a63d2","Data streams, mappings, identity resolution, calculated insights, data kits."],
["rahul","Rahul Mehta","Salesforce Developer (Apex & Flow)","RM","#0176d3","Apex services, Flows, platform events, tests."],
["kavya","Kavya Iyer","Salesforce Developer & Reviewer","KI","#0b827c","Dashboards, Lightning pages, PR reviews, dependencies, releases."]];

/* 11-day timeline: day, label, [ananya, rahul, kavya] activities {t:text, b:branch}, event */
const DAYS=[
["1","Assign",[["Assigned US-001 Data 360 ingestion and US-003 Calculated insight.",""],["Assigned US-002 Advisor account integration and US-004 Renewal Risk Flow.",""],["Assigned US-005 Advisor dashboard; reviewer for the sprint.",""]],"Sprint planning: 5 stories in Release R1.0. Shared files flagged: permission set AEF_Advisor_Insights."],
["2","Branch",[["Creates feature branch; refreshes DEV1 from INT.","feature/US-001-data360-ingestion"],["Creates feature branch; starts Apex service.","feature/US-002-advisor-account-integration"],["Creates feature branch; drafts dashboard.","feature/US-005-advisor-dashboard"]],"Three feature branches exist off <code>int</code>."],
["3","Build",[["Configures data streams and mappings in DEV1; commits data kit.","feature/US-001-data360-ingestion"],["Writes AdvisorInsightService change + tests; commits.","feature/US-002-advisor-account-integration"],["Builds Advisor dashboard and report types; commits.","feature/US-005-advisor-dashboard"]],"First commits pushed. CI runs on each push."],
["4","Review",[["Opens PR #9 (US-001).","feature/US-001-data360-ingestion"],["Opens PR #10 (US-002); CI: tests pass, coverage 88%.","feature/US-002-advisor-account-integration"],["Reviews PR #9 and #10: requests a user-access check in US-002.",""]],"Review comments: “Check AEF_View_Performance before returning performance data.”"],
["5","Merge",[["PR #9 approved and merged; promoted to INT; activates streams in INT.","int"],["Adds access check; PR #10 approved, merged, promoted.","int"],["Starts US-004 review prep.",""]],"US-001 and US-002 in INT. Post-deployment task done: data streams activated in INT."],
["6","Conflict",[["Builds US-003 calculated insight; commits.","feature/US-003-engagement-score-ci"],["Builds US-004 Renewal Risk Flow; adds field permissions to the shared permission set.","feature/US-004-renewal-risk-flow"],["Adds dashboard field permissions to the same permission set → merge conflict on PR #12.","feature/US-005-advisor-dashboard"]],"⚠️ Merge conflict in <code>AEF_Advisor_Insights.permissionset-meta.xml</code>. See the walkthrough below."],
["7","Resolve",[["PR #11 (US-003) merged and promoted to INT.","int"],["PR #13 (US-004) merged first.","int"],["Pulls int, keeps both permissions, revalidates; PR #12 merged.","int"]],"Conflict resolved; all five stories in INT."],
["8","QA fail",[["Supports QA: runs identity resolution in QA.",""],["Promotion P-0007 to QA fails: missing field <code>AEF_Engagement_Tier__c</code>.",""],["Investigates deployment log with Rahul.",""]],"❌ Deployment D-0012 to QA failed. See the walkthrough below."],
["9","Fix",[["Confirms insight values in QA.",""],["Adds missing field to US-004, recommits, revalidates; D-0013 succeeds.","feature/US-004-renewal-risk-flow"],["Checks release readiness: 5/5 stories in QA.",""]],"✅ Deployment D-0013 to QA succeeded; QA testing complete."],
["10","UAT",[["Supports UAT data checks.",""],["Fixes a UAT comment (label text).",""],["Creates and promotes Release R1.0 to UAT; validates against Production.",""]],"AEF business users test in UAT and approve R1.0."],
["11","Release",[["Runs Data 360 post-deployment steps in Production.",""],["Smoke tests the Flows and Apex in Production.",""],["Deploys R1.0 to Production; back-promotes; tags v1.0.","main"]],"🚀 Release R1.0 live. Stories closed."]];

const CONFLICT={file:"force-app/main/default/permissionsets/AEF_Advisor_Insights.permissionset-meta.xml",
lines:[["h","@@ fieldPermissions @@"],["x","<<<<<<< feature/US-005-advisor-dashboard (Kavya)"],["a","    <fieldPermissions><field>Contact.AEF_Dashboard_Segment__c</field><readable>true</readable></fieldPermissions>"],["x","======="],["a","    <fieldPermissions><field>Contact.AEF_Renewal_Risk__c</field><readable>true</readable></fieldPermissions>"],["x",">>>>>>> int (contains US-004, Rahul)"]],
fixed:[["h","@@ fieldPermissions (resolved) @@"],["a","    <fieldPermissions><field>Contact.AEF_Dashboard_Segment__c</field><readable>true</readable></fieldPermissions>"],["a","    <fieldPermissions><field>Contact.AEF_Renewal_Risk__c</field><readable>true</readable></fieldPermissions>"]],
steps:["GitHub shows PR #12 “This branch has conflicts that must be resolved”.","Kavya pulls the latest <code>int</code> into her feature branch: <code>git pull origin int</code>.","Git marks the clashing lines in the permission set file.","She keeps <b>both</b> field permissions (both are needed) and removes the markers.","She commits “US-005 Resolve permission set conflict with US-004” and pushes.","CI revalidates against INT; Rahul confirms his permission is still there; PR merged."]};

const FAILED={id:"D-0012",log:`Promotion P-0007  INT → QA   (US-001, US-003, US-004)
Deploying 23 components…
<span class="r">ERROR  Flow AEF_Renewal_Risk: Field AEF_Engagement_Tier__c does not exist on Contact</span>
<span class="r">ERROR  FlexiPage Contact_Advisor_360: Component reference invalid (depends on failed Flow)</span>
Tests not run: deployment failed before test execution
<span class="r">Status: FAILED  (2 errors, 0 components deployed: all-or-nothing)</span>`,
steps:[["Investigate","Rahul opens D-0012; the first error is the root cause; the second is a knock-on error."],["Find the cause","The field was created in DEV2 but not selected when committing US-004. It worked in INT because Ananya had already created the same field there manually while testing."],["Fix","Rahul retrieves the field, commits it to US-004 (“US-004 Add missing AEF_Engagement_Tier__c”), and revalidates."],["Redeploy","P-0008 promotes again: D-0013 succeeds, 46 tests pass, coverage 88%."],["Prevent","Team rule: no manual changes in INT; enable dependency checks; validate each PR against INT and QA."]]};

/* ================= Copado-style simulator sample data ================= */
const S_STORIES=[
["US-001","Configure Data 360 Ingestion","Set up data streams and mappings for Salesforce Contact, Partner Gateway web events and DAF Platform grants so advisor activity lands in Data 360.","ananya","Completed","feature/US-001-data360-ingestion",["DataStream: Salesforce_Contact","DataStream: PartnerGateway_WebEvents","DataStream: DAF_Platform_Grants","DataKit: AEF_Advisor360_Kit"],"DEV1","UAT","Committed","Promoted to UAT","UC-01","R1.0"],
["US-002","Implement Advisor Account Integration","Update AdvisorInsightService to read the advisor's unified insights and enforce user access (AEF_View_Performance) before returning performance data.","rahul","Completed","feature/US-002-advisor-account-integration",["ApexClass: AdvisorInsightService","ApexClass: AdvisorInsightServiceTest","CustomPermission: AEF_View_Performance"],"DEV2","UAT","Committed","Promoted to UAT","UC-01 / UC-02","R1.0"],
["US-003","Develop Calculated Insight","Create the Advisor Engagement Score calculated insight used by Advisor 360 and Next Best Action.","ananya","Completed","feature/US-003-engagement-score-ci",["CalculatedInsight: Advisor_Engagement_Score","DataKit: AEF_Advisor360_Kit"],"DEV1","UAT","Committed","Promoted to UAT","UC-03","R1.0"],
["US-004","Implement Renewal Risk Flow","Flag advisors whose giving activity is declining (UC-02/UC-04) and create a follow-up Task for the relationship manager. Named “Renewal Risk” in the story list; it is AEF’s declining-advisor risk check.","rahul","In Progress","feature/US-004-renewal-risk-flow",["Flow: AEF_Renewal_Risk","CustomField: Contact.AEF_Renewal_Risk__c","CustomField: Contact.AEF_Engagement_Tier__c","PermissionSet: AEF_Advisor_Insights"],"DEV2","QA","Committed","Failed in QA, fixed, promoted to QA","UC-02 / UC-04","R1.0"],
["US-005","Configure Advisor Dashboard","Build the Advisor Performance dashboard and add it to the Contact Advisor 360 page.","kavya","Ready","feature/US-005-advisor-dashboard",["Dashboard: AEF_Advisor_Performance","Report: Advisors_By_Engagement_Tier","FlexiPage: Contact_Advisor_360","PermissionSet: AEF_Advisor_Insights"],"DEV3","QA","Committed","Promoted to QA","UC-02","R1.0"],
["US-006","Configure Identity Resolution Ruleset","Configure AEF Advisor Match (CRD, Gateway user ID, email + fuzzy last name).","ananya","In Progress","feature/US-006-identity-ruleset",["IdentityResolution: AEF_Advisor_Match"],"DEV1","INT","Committed","Promoted to INT","UC-01","R1.1"],
["US-007","Application Abandoned Alert Flow","Platform-event Flow on Application_Abandoned__e to alert the relationship manager.","rahul","In Progress","feature/US-007-abandoned-alert",["Flow: AEF_Application_Abandoned_Alert","PlatformEvent: Application_Abandoned__e"],"DEV2","INT","Not committed","Not promoted","UC-03","R1.1"],
["US-008","Agent topics for Advisor Assistant","Add the call-brief topic and actions to AEF Advisor Assistant.","kavya","Draft","feature/US-008-agent-topics",["Agent: AEF_Advisor_Assistant","PromptTemplate: Advisor_Call_Brief","ApexClass: AdvisorBriefAction"],"DEV3","INT","Not committed","Not promoted","UC-04","R1.1"],
["US-010","Pipeline Funnel & Stalled Opportunity Escalation","Funnel dashboard for donor applications and the Stalled Opportunity Escalation Flow (UC-05).","kavya","Draft","feature/US-010-pipeline-escalation",["Flow: AEF_Stalled_Opportunity_Escalation","Dashboard: AEF_Advisor_Pipeline_Funnel","LWC: firm360"],"DEV3","INT","Not committed","Not promoted","UC-05","R1.1"],
["US-009","advisorWhyNow LWC refresh","Show the top why-now reason and data freshness on the advisor page.","kavya","Draft","feature/US-009-why-now-lwc",["LWC: advisorWhyNow"],"DEV3","INT","Not committed","Not promoted","UC-01","R1.1"]];

const S_DEV_META={DEV1:["DataStream: Salesforce_Contact","DataStream: PartnerGateway_WebEvents","DataStream: MCE_Email_Engagement","CalculatedInsight: Advisor_Engagement_Score","IdentityResolution: AEF_Advisor_Match","Segment: Declining_Advisors"],
DEV2:["ApexClass: AdvisorInsightService","ApexClass: AdvisorInsightServiceTest","ApexClass: NbaResponseController","Flow: AEF_Renewal_Risk","Flow: AEF_Application_Abandoned_Alert","CustomField: Contact.AEF_Engagement_Tier__c","CustomField: Contact.AEF_Renewal_Risk__c","PermissionSet: AEF_Advisor_Insights"],
DEV3:["Dashboard: AEF_Advisor_Performance","Report: Advisors_By_Engagement_Tier","FlexiPage: Contact_Advisor_360","LWC: advisorWhyNow","PermissionSet: AEF_Advisor_Insights","Agent: AEF_Advisor_Assistant","Flow: AEF_Stalled_Opportunity_Escalation","Dashboard: AEF_Advisor_Pipeline_Funnel","LWC: firm360"]};

/* commits: sha, msg, author, branch, day, files */
const S_COMMITS=[
["a1c3e90","US-001 Add Salesforce_Contact and Gateway data streams","ananya","feature/US-001-data360-ingestion","Day 3",3],
["b7d21f4","US-002 Enforce user access before Data 360 query","rahul","feature/US-002-advisor-account-integration","Day 3",2],
["c55e0aa","US-005 Add Advisor Performance dashboard","kavya","feature/US-005-advisor-dashboard","Day 3",3],
["d0a9b12","US-002 Check AEF_View_Performance (review fix)","rahul","feature/US-002-advisor-account-integration","Day 5",2],
["e44f7c1","Merge PR #9 US-001 into int","kavya","int","Day 5",3],
["f19b3d6","Merge PR #10 US-002 into int","kavya","int","Day 5",3],
["0b8e2f7","US-003 Add Advisor Engagement Score calculated insight","ananya","feature/US-003-engagement-score-ci","Day 6",2],
["1c2d9e8","US-004 Add Renewal Risk Flow and field permissions","rahul","feature/US-004-renewal-risk-flow","Day 6",3],
["2a7f6c3","US-005 Resolve permission set conflict with US-004","kavya","feature/US-005-advisor-dashboard","Day 7",1],
["3f9c2ab","US-004 Add missing AEF_Engagement_Tier__c","rahul","feature/US-004-renewal-risk-flow","Day 9",1],
["4d6a1b0","Release R1.0 to main","kavya","main","Day 11",23]];

/* PRs: num, title, from, to, author, reviewer, status, checks */
const S_PRS=[
[9,"US-001 Configure Data 360 Ingestion","feature/US-001-data360-ingestion","int","ananya","kavya","Merged","Validation ✓"],
[10,"US-002 Advisor Account Integration","feature/US-002-advisor-account-integration","int","rahul","kavya","Merged","Tests 46/46 ✓ · Coverage 88%"],
[11,"US-003 Engagement Score calculated insight","feature/US-003-engagement-score-ci","int","ananya","kavya","Merged","Validation ✓"],
[12,"US-005 Advisor dashboard","feature/US-005-advisor-dashboard","int","kavya","rahul","Merged","Conflict resolved · Validation ✓"],
[13,"US-004 Renewal Risk Flow","feature/US-004-renewal-risk-flow","int","rahul","kavya","Merged","Validation ✓"],
[14,"US-006 Identity resolution ruleset","feature/US-006-identity-ruleset","int","ananya","kavya","Open","Validation running"]];

/* deployments: id, story list, dev, source, target, date, status, error, resolution */
const S_DEPLOYS=[
["D-0008","US-001","ananya","DEV1","INT","Day 5","Success","",""],
["D-0009","US-002","rahul","DEV2","INT","Day 5","Success","",""],
["D-0010","US-003","ananya","DEV1","INT","Day 7","Success","",""],
["D-0011","US-004, US-005","kavya","DEV2/DEV3","INT","Day 7","Success","",""],
["D-0012","US-001, US-003, US-004","rahul","INT","QA","Day 8","Failed","Field AEF_Engagement_Tier__c does not exist on Contact (Flow AEF_Renewal_Risk).","Field added to US-004, recommitted and revalidated; redeployed as D-0013."],
["D-0013","US-001, US-003, US-004","rahul","INT","QA","Day 9","Success","",""],
["D-0014","US-002, US-005","kavya","INT","QA","Day 9","Success","",""],
["D-0015","R1.0 (US-001…US-005)","kavya","QA","UAT","Day 10","Success","",""],
["D-0016","US-006","ananya","DEV1","INT","Day 10","Failed","Apex test AdvisorInsightServiceTest.testRestrictedUser failed after identity rule change: expected 0 rows, got 3.","Test data updated to create its own unified profile; rerun pending."]];

const S_PIPE=[["Source control","GitHub branch updated","🌿"],["Commit verification","Message references a User Story; no secrets","🔏"],["Metadata validation","Check-only deploy; dependencies resolved","🧾"],["Apex testing","RunLocalTests; coverage ≥ 75% org / 85% new","🧪"],["Static code analysis","Code Analyzer: no high-severity findings","🔬"],["Deployment validation","Validate against target org","✅"],["Approval","Reviewer / business owner approves","🖊️"],["Deployment","Deploy to target org","🚀"],["Post-deployment verification","Activation tasks, smoke tests","🩺"]];
const S_PIPE_FAIL={2:"Missing dependency: Field Contact.AEF_Engagement_Tier__c not found (Flow AEF_Renewal_Risk).",3:"AdvisorInsightServiceTest.testRestrictedUser FAILED — expected 0 rows, got 3. Coverage 71% (< 75%).",4:"ApexCRUDViolation (high): NbaResponseController.cls line 42: DML without access check."};

const S_ACTIVITY=[["Day 11","kavya","Deployed R1.0 to PROD"],["Day 10","kavya","Promoted R1.0 to UAT"],["Day 10","ananya","D-0016 failed in INT; investigating test data"],["Day 9","rahul","Fixed missing field on US-004; D-0013 succeeded"],["Day 8","rahul","D-0012 failed in QA (missing field)"],["Day 7","kavya","Resolved permission set conflict on PR #12"],["Day 5","kavya","Merged PR #9 and PR #10"]];

/* ===== AEF delivery blueprint: how our 3-person team delivers all 5 use cases ===== */
const ROLES=[
["ananya","Data 360: data streams, mappings, identity resolution, calculated and streaming insights, segments, data kits; runs Data 360 post-deployment steps in every org.","UC-01, UC-02, UC-03"],
["rahul","Apex services and tests, Flows, platform events, NBA logic, agent actions; reviews Kavya's pull requests.","UC-01, UC-03, UC-04, UC-05"],
["kavya","Lightning pages, LWCs, dashboards, prompt templates and agent setup; reviews every pull request from Ananya and Rahul; owns dependencies, releases and Production deployments.","UC-01, UC-02, UC-04, UC-05"]];
const STACK=[["GitHub","Repository <code>aef-salesforce</code>: one source of truth, pull requests, protected branches","🐙"],["Copado","User Stories, Commit Changes, promotions, releases, approvals, back promotion","⚙️"],["VS Code + Salesforce CLI","Build, retrieve and deploy Apex, LWC and metadata; retrieve data kits","💻"],["GitHub Actions","Runs on every pull request: Code Analyzer + validation against INT with local Apex tests","🔁"],["Apex tests + Code Analyzer","Quality gates: tests pass, 85% coverage on new classes, no high-severity findings","🧪"],["Data kits","Carry Data 360 configuration (streams, mappings, identity rules, insights, segments) between orgs","☁️"],["Agentforce Testing Center","Batch tests of the AEF Advisor Assistant topics and actions in QA and UAT","🤖"]];
const RULES=["Every change starts as a Copado User Story linked to a use case (UC-01 to UC-05).","One feature branch per story: <code>feature/US-xxx-short-name</code>, created from <code>int</code>.","Nobody changes INT, QA, UAT or Production by hand. Changes arrive only by promotion.","Every pull request is reviewed by a second person before merge.","CI validates each pull request against INT: Code Analyzer plus RunLocalTests; new Apex at 85%+ coverage.","Data 360 changes ship in data kits, in dependency order; activation and runs are User Story Tasks.","Credentials and connection settings never go in Git; each org is configured from the environment checklist.","Production releases are validated in advance, deployed in an agreed window, smoke-tested and back-promoted."];
/* use case: id, name, delivers, components, owners, stories, release, extra steps */
const UCS=[
["UC-01","Advisor 360","One unified advisor profile and a “why now” insight on the advisor's Contact page.","9 data streams, AEF Advisor Match identity ruleset, AdvisorInsightService, advisorWhyNow, advisorTiles, Contact Advisor 360 page",["ananya","rahul","kavya"],"US-001, US-002, US-006, US-009","R1.0 → R1.1","Activate data streams; run identity resolution; check unified profile counts"],
["UC-02","Performance","Advisor giving performance from Snowflake, shown only to users with AEF_View_Performance.","Snowflake Zero Copy stream SF_ADVISOR_PERFORMANCE_MONTHLY, AEF_View_Performance, Advisor Performance dashboard, AEF_ copy fields",["ananya","rahul","kavya"],"US-002, US-005","R1.0","Configure the Snowflake connection per org; refresh copy field enrichment"],
["UC-03","Engagement","Engagement score and timeline; alert when an application is abandoned.","Engagement Score calculated insight, MCE and Gateway streams, advisorEngagementTimeline, Application Abandoned Alert Flow, Application_Abandoned__e",["ananya","rahul"],"US-003, US-007","R1.0 → R1.1","Refresh calculated insight; confirm platform-event Flow is active"],
["UC-04","Next Best Action","Prioritised actions for relationship managers, an assistant that drafts call briefs and follow-ups.","AEF_Renewal_Risk Flow, NbaResponseController, nbaPriorityList, NBA Accept Creates Task Flow, AEF Advisor Assistant, 3 prompt templates",["rahul","kavya"],"US-004, US-008","R1.0 → R1.1","Activate the agent; run Testing Center batch; assign permission sets"],
["UC-05","Pipeline","Donor-application funnel and escalation of stalled opportunities.","Stalled Opportunity Escalation Flow, pipeline funnel dashboard, firm360",["rahul","kavya"],"US-010","R1.1","Confirm Flow activation and dashboard running user"]];
const RELPLAN=[["R1.0","Advisor 360 foundation","US-001 to US-005","UC-01, UC-02, UC-03, UC-04 core: data in, unified profile, performance, engagement score, risk flow, dashboard"],["R1.1","Identity, alerts, agent and pipeline","US-006 to US-010","Identity ruleset, abandoned-application alert, AEF Advisor Assistant topics, why-now refresh, UC-05 pipeline"]];
const DOD=["Acceptance criteria met and demoed to the business","All components committed to the story (no missing dependencies)","Pull request reviewed and approved","CI green: Code Analyzer clean, Apex tests pass, 85%+ on new classes","Validated and promoted to INT, then QA, with no manual changes","Data 360 / agent post-deployment tasks done and ticked","QA test cases passed; UAT signed off by the business","Released to Production, smoke-tested and back-promoted"];
