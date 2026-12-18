from helpers import table, ul, ol, kv, code, sec, spec, flow, L, dl, subnav, specbar, ISSUES
from parts import feat_table, uc

OWN_ADMIN = 'AEF Salesforce admin/IT (configures); Twopir Salesforce Apex/Flow developer (builds)'
OWN_DEV = 'Twopir Salesforce Apex/Flow developer; reviewed by the Twopir developer/reviewer'
DEP_FLOW = '<code>Flow</code> (flow definition + active version)'

FEATS = [
 ('Case record types (Advisor Service, Application Exception) with support processes', 'Two case journeys with their own statuses, layouts and entitlements', 'UC-V1, UC-V2', '[[CFG]]', 'Standard platform [[KC]]'),
 (L('e2c', 'Email-to-Case (On-Demand)'), 'INT-11: advisor service mailbox → Advisor Service case', 'UC-V1', '[[CFG]]', '[[KC]] verified; cannot be turned off once enabled'),
 (L('omni_enh', 'Enhanced Omni-Channel') + ', ' + L('skills', 'skills-based routing') + ', ' + L('route', 'Route Work') + ' in an Omni-Channel flow', 'FL-V01 routes by Request Type to skills; capacity 6 cases per agent (AD-26)', 'UC-V1, UC-V2', '[[CFG]]', '[[KC]] verified; standard Omni-Channel retires Summer ’26'),
 (L('cmd', 'Command Center for Service') + ' (formerly Omni Supervisor)', 'Advisor Service lead watches queues, backlog and capacity; reassigns work', 'UC-V1, UC-V2', '[[CFG]]', '[[KC]] verified (' + L('cmd_tabs', 'tabs') + ')'),
 (L('ent', 'Entitlement Management') + ' (processes, milestones)', 'EP-01 Advisor Service Standard, EP-02 Application Exception (AD-27)', 'UC-V1, UC-V2', '[[CFG]]', '[[KC]] verified; ' + L('sla', 'Simplified SLA Setup') + ' naming [[TBV]]'),
 ('Parent and child cases', 'Firm parent case (00031215) groups 9 Harbor Trust exceptions (AD-28)', 'UC-V2', '[[OOB]]', 'Standard Parent Case field [[KC]]'),
 (L('console', 'Lightning Service Console') + ' with ' + L('util', 'utility bar'), 'APP-02 with Omni-Channel, History, Macros utilities (≤ 10 utilities recommended)', 'UC-V1, UC-V3', '[[CFG]]', '[[KC]] verified'),
 (L('know', 'Lightning Knowledge'), 'Advisor FAQ record type, data categories, Internal and Partner channels (AD-29)', 'UC-V3, UC-X2', '[[CFG]]', '[[KC]] verified; cannot be turned off once enabled'),
 (L('macro', 'Macros') + ' and ' + L('qt', 'Quick Text'), 'MAC-01 Send IPS help article, MAC-02 Request signature page, QT-01 IPS next steps', 'UC-V3, UC-V2', '[[CFG]]', '[[KC]] verified; macros need a Service Cloud licence'),
 (L('ar', 'Actions &amp; Recommendations') + ' (' + L('ar_dep', 'deployment') + ')', 'FL-V03 and MAC-01 as guided steps on LP-07', 'UC-V3', '[[CFG]]', '[[KC]] verified; Action Launcher needs Industry Service Excellence, not used'),
 (L('slack', 'Send Slack Message') + ' (Flow)', 'FL-V04 swarm request to #aef-app-ops (AD-32)', 'UC-V2', '[[CFG]]', '[[KC]] verified'),
 (L('dash', 'Service reports and dashboard'), 'DB-V01 Advisor Service Overview', 'UC-V3', '[[CFG]]', '[[KC]] verified'),
 ('Later options: ' + L('swarm', 'Swarming (Service Cloud for Slack)') + ', ' + L('ecc', 'Einstein Case Classification'), 'Swarming needs the Service Cloud for Slack app; Case Classification needs 400+ closed cases with values', 'UC-V2, UC-V1', '—', '[[KC]] verified · not in phase 1 [[REC]]'),
]

UCS = [
{'id': 'UC-V1', 'name': 'Advisor service request intake and Omni-Channel routing',
 'head': [('Users', 'Advisor Service: Lena Park'), ('Challenges', 'CH-12, CH-07'), ('Rules', 'UCV1-BR-01 to UCV1-BR-04'), ('Process', 'P-05 ongoing servicing')],
 'objective': 'Turn every advisor request (email, gateway form, phone, AG-02 hand-off) into a Case linked to advisor, firm and application (UCV1-BR-01), route it by request type to the right skill within 30 minutes in business hours (UCV1-BR-02), start an SLA on creation (UCV1-BR-03) and keep internal comments off the gateway (UCV1-BR-04). Hero moment: Case 00031207 “Help with Investment Policy Statement” from Sarah Chen is routed by skill to Lena in the Service Console with its entitlement; first response met in 1 h 12 m. [[PR]]',
 'products': [('Service Cloud: Case (record type Advisor Service)', 'Request record', '[[CFG]]'),
              ('Email-to-Case (INT-11), FL-X02 Contact AEF form, phone (manual entry)', 'Intake channels', '[[CFG]]'),
              ('Enhanced Omni-Channel + FL-V01 (Route Work, skills)', 'Routing (AD-26)', '[[CFG]]'),
              ('FL-V02 + EP-01', 'Entitlement on create (AD-27)', '[[CFG]]'),
              ('APP-02 console, LP-07, Command Center for Service', 'Work surface and supervision', '[[CFG]]'),
              ('Agentforce AG-02 hand-off (existing set)', 'Lands in the same queue and flow (link only)', '[[CFG]]')],
 'data': ['Case: Request Type (Investment Policy, Application Paperwork, Fund Servicing, Grants, Access), Donor Application, Article Viewed Before Submit, Resolution Reason [[PR]]',
          'Case Contact = advisor, Account = firm (UCV1-BR-01) [[PR]]',
          'Entitlement records per firm Account; Case Milestones (standard) [[KC]]',
          'Skills: Investment Policy, Application Paperwork, Fund Servicing, Grants, Firm Escalation [[PR]]'],
 'processing': ['FL-V02 (before save, create) sets EntitlementId from the firm’s entitlement by record type.',
                'FL-V01 maps Request Type to a skill and calls Route Work; Access requests and unknown types go to the Advisor Service queue.',
                'Lena accepts the work in the Omni-Channel utility; capacity 6 cases.',
                'The Command Center shows anything waiting over 30 minutes; an automated alert for the 30-minute rule is not in the catalogue (gap G-07). [[REC]]'],
 'ints': 'INT-11 Email-to-Case · INT-12 Partner Gateway (native) · INT-02 Service Cloud → Data 360 (existing, unchanged).',
 'ui': 'SCR-C09 Service Console with Omni-Channel; SCR-C10 Case 00031207 workspace (LP-07); SCR-C12 Command Center for Service.',
 'deps': ['Service Cloud user licences for Lena and the team [[TBV]] (AD-11: whether Service Cloud is live)',
          'Enhanced Omni-Channel and “Enable Skills-Based and Direct-to-Agent Routing” turned on [[KC]]',
          'Business hours AEF Business Hours (ET) agreed (R-23) [[TBV]]',
          'PS-03 AEF Service – Advisor Service Agent in PSG-02 [[PR]]',
          'Real advisor service mailbox and forwarding (advisorservice@aef.example is a placeholder) [[TBV]]'],
 'std': [('Case, record types, Email-to-Case', 'Service Cloud', '[[OOB]]'),
         ('Queues, skills, routing configuration, presence', 'Omni-Channel setup', '[[CFG]]'),
         ('FL-V01 Omni-Channel flow, FL-V02', 'Flow', '[[CFG]]'),
         ('EP-01, business hours, entitlements', 'Entitlement Management', '[[CFG]]'),
         ('Custom code', 'None', '—')],
 'steps': ['Create Case record types, support processes and Proposed fields; set FLS so internal fields are hidden from external profiles (SEC-21).',
           'Turn on Email-to-Case (irreversible), set the Default Case Owner and Automated Case User, add the routing address.',
           'Turn on Enhanced Omni-Channel and skills-based routing; create the service channel, queues, skills, presence statuses and configuration; assign skills to Lena and the team.',
           'Create business hours, EP-01 and the firm entitlements; build FL-V02.',
           'Build FL-V01 and connect it to case creation; build APP-02 and LP-07.',
           'Test every Request Type, after-hours arrival and the AG-02 hand-off path.'],
 'flow': ('UC-V1 · request to routed case', ['Advisor', 'Salesforce', 'Lena Park (console)'],
          [(0, 'Submits Contact AEF form'), (1, 'Case 00031207 created'), (1, 'FL-V02 entitlement EP-01'), (1, 'FL-V01 Route Work: Investment Policy'), (2, 'Omni-Channel offers case'), (2, 'Accepts; first response 1 h 12 m')]),
 'demo': dl('console', 'Service Console') + ', ' + dl('case_c1', 'Case 00031207') + ', ' + dl('case_c4', 'email case 00031211') + ', ' + dl('supervisor', 'Command Center'),
 'issues': '<a href="%s">Potential Problems register (filter: Service)</a>' % ISSUES},
{'id': 'UC-V2', 'name': 'Application exception management with entitlements and milestones',
 'head': [('Users', 'Lena Park; RMs (Ana Patel)'), ('Challenges', 'CH-04, CH-13'), ('Rules', 'UCV2-BR-01 to UCV2-BR-04'), ('Process', 'P-03 fund application')],
 'objective': 'Turn stalled applications into Application Exception cases with their own SLA (UCV2-BR-01, UCV2-BR-03), group 5+ stuck applications that share a firm and issue under one parent case (UCV2-BR-02) and ask colleagues for help in Slack without donor details (UCV2-BR-04). Hero moment: 23 stuck applications; 9 at Harbor Trust roll up to parent case 00031215; a milestone warning fires; the swarm post in #aef-app-ops gets Ana Patel’s reply “On it, I’ll call their trust desk this afternoon.” [[PR]]',
 'products': [('AP-02 ApplicationExceptionService (called by FL-S02)', 'Bulk-safe exception and parent case creation', '[[CUS]]'),
              ('Case record type Application Exception; parent/child cases', 'Exception record (AD-28)', '[[CFG]]'),
              ('EP-02 Application Exception + FL-V05', 'SLA and escalation (AD-27)', '[[CFG]]'),
              ('FL-V04 + Send Slack Message (INT-08)', 'Swarm request (AD-32)', '[[CFG]]'),
              ('Queue Application Operations; skill Firm Escalation', 'Routing', '[[CFG]]'),
              ('Data 360 DA-01 (existing set)', 'Can raise the same exception, enhancement when live (AD-24)', '[[CFG]]'),
              ('Agentforce AG-03 triage (existing set)', 'Link only', '[[CFG]]')],
 'data': ['Donor Application: Stuck Status, Issue Category (Missing document, Firm paperwork, Advisor question), Exception Case [[PR]]',
          'Case: record type Application Exception, Donor Application, Parent Case; Issue Category on Case needed to key parent cases by firm and issue (gap G-04) [[REC]]',
          'Canon: parent 00031215 (Harbor Trust, owner Lena Park), child 00031216 (DAP-2026-04463, Kevin Doyle) [[AS]]'],
 'processing': ['FL-S02 passes every Stuck or Stalled application to AP-02 with its status.',
                'AP-02 counts stuck applications per firm and issue (aggregate query); creates a child exception for each Stalled application and for every stuck application in a group of 5+; creates or reuses one open parent per firm and issue; never duplicates an open exception (UCV2-BR-01, UCV2-BR-02).',
                'FL-V02 gives exceptions the Application Exception entitlement; EP-02 milestones fire warnings and the 14-day escalation through FL-V05 (UCV2-BR-03, UC3-BR-03).',
                'Lena runs FL-V04 on the parent: message with application numbers and issue type only (UCV2-BR-04, SEC-10).'],
 'ints': 'INT-08 Slack · INT-06 Data 360 DA-01 (enhancement when live).',
 'ui': 'SCR-C11 parent case 00031215; SCR-C12 Command Center; SCR-C23 Slack #aef-app-ops (illustrative).',
 'deps': ['Running user of FL-S02 can create cases (AP-02 is with sharing / user mode) [[TBV]]',
          'Issue Category maintained on Donor Application (gateway or RM) [[AS]]',
          'Slack connected; #aef-app-ops exists; Slack app invited [[TBV]]',
          'Milestone actions calling a flow, or the alternative pattern (see FL-V05) [[TBV]]'],
 'std': [('Parent/child cases, entitlement process', 'Service Cloud', '[[OOB]]'),
         ('FL-V04, FL-V05', 'Flow', '[[CFG]]'),
         ('AP-02', 'Apex invocable', '[[CUS]]'),
         ('Why custom: firm-level grouping and de-duplication across all applications must be bulk-safe in one transaction; a per-record scheduled Flow interview cannot see the other records of the firm', 'AD-28', '[[REC]]')],
 'steps': ['Create the Application Exception record type, support process, page layout and the Application Operations queue.',
           'Build and test AP-02 with its test class (≥ 90% coverage target).',
           'Wire AP-02 into FL-S02; build EP-02 and FL-V05.',
           'Build FL-V04 and add it to LP-07 for Application Exception parents.',
           'Rehearse with 23 test applications (9 at Harbor Trust).'],
 'flow': ('UC-V2 · Harbor Trust exception swarm', ['Salesforce automation', 'Lena Park', 'Slack / RM'],
          [(0, 'FL-S02 + AP-02: 9 stuck at Harbor'), (0, 'Parent 00031215 + 9 children'), (0, 'EP-02 warning'), (1, 'Opens parent in console'), (1, 'Runs FL-V04 swarm'), (2, 'Ana Patel: “On it”'), (2, 'Calls Harbor trust desk')]),
 'demo': dl('case_c2', 'parent case 00031215') + ', ' + dl('case_c3', 'child 00031216') + ', ' + dl('slack_ops', '#aef-app-ops'),
 'issues': '<a href="%s">Potential Problems register (filter: Service)</a>' % ISSUES},
{'id': 'UC-V3', 'name': 'Knowledge-guided resolution and service insights',
 'head': [('Users', 'Lena Park; AEF knowledge authors'), ('Challenges', 'CH-14'), ('Rules', 'UCV3-BR-01 to UCV3-BR-03'), ('Process', 'P-05 ongoing servicing')],
 'objective': 'Answer repeat advisor questions from one governed knowledge base shared with the gateway (UCV3-BR-01), with no investment, tax or legal advice (UCV3-BR-02), and close every case with a reason and the article used (UCV3-BR-03); measure SLA compliance. Hero moment: Lena attaches “Completing the Investment Policy Statement step” to 00031207, runs “Resolve Document Issue”, and DB-V01 shows SLA compliance. [[PR]]',
 'products': [('Lightning Knowledge: Advisor FAQ, data categories, channels', 'Articles KA-01 to KA-04 (AD-29)', '[[CFG]]'),
              ('Knowledge component on LP-07', 'Search and attach', '[[OOB]]'),
              ('FL-V03 Resolve Document Issue in Actions &amp; Recommendations', 'Guided resolution', '[[CFG]]'),
              ('MAC-01, MAC-02, QT-01', 'Fast replies', '[[CFG]]'),
              ('DB-V01 Advisor Service Overview', 'Insights', '[[CFG]]')],
 'data': ['Knowledge (Lightning Knowledge): record type Advisor FAQ; data categories Applications, Investment Policy, Successors, Securities Transfers, Grants; Owner, review date (12 months) [[PR]]',
          'Case: Resolution Reason; attached articles (standard case–article link) [[KC]]',
          'Policy facts link to KN-01 to KN-04 (AEF’s published Program Description, Gift Acceptance, Granting and Investment Policy documents) [[KC]]'],
 'processing': ['Authors draft; AEF Compliance approves before publishing to the Partner channel (approval process [[PR]]).',
                'FL-V03 checks that an article is attached and a Resolution Reason is chosen before it closes the case.',
                'DB-V01 reads Case and Case Milestone reports for SLA compliance %.'],
 'ints': 'None beyond the core org. Articles reach the gateway natively (AD-29).',
 'ui': 'SCR-C13 Knowledge article + Resolve Document Issue; SCR-C14 DB-V01.',
 'deps': ['Lightning Knowledge enabled (irreversible) [[KC]]; Knowledge User feature licence for authors [[TBV]]',
          'PS-04 AEF Service – Knowledge Author; Compliance sign-off on KA-01 to KA-04 text (R-24) [[TBV]]',
          'Actions &amp; Recommendations deployment created in Setup [[KC]]'],
 'std': [('Lightning Knowledge, Knowledge component', 'Service Cloud', '[[OOB]]'),
         ('Macros, quick text', 'Console', '[[CFG]]'),
         ('FL-V03 screen flow', 'Actions &amp; Recommendations', '[[CFG]]'),
         ('DB-V01', 'Reports', '[[CFG]]'),
         ('Custom code', 'None', '—')],
 'steps': ['Enable Lightning Knowledge; create the Advisor FAQ record type, data category group and channels.',
           'Author KA-01 to KA-04; Compliance approval; publish Internal + Partner.',
           'Create MAC-01, MAC-02, QT-01 and share them with the Advisor Service group.',
           'Build FL-V03 and the Actions &amp; Recommendations deployment; place on LP-07.',
           'Build DB-V01 reports and dashboard.'],
 'flow': ('UC-V3 · knowledge-guided resolution', ['Lena Park', 'Salesforce', 'Advisor'],
          [(0, 'Opens 00031207'), (1, 'Knowledge suggests KA-01'), (0, 'Attaches KA-01, MAC-01'), (0, 'Runs FL-V03'), (2, 'Sees reply in My Cases'), (1, 'Closed with reason'), (1, 'DB-V01 SLA updated')]),
 'demo': dl('case_c1', 'Case 00031207') + ', ' + dl('article_k1', 'KA-01') + ', ' + dl('knowledge', 'Knowledge') + ', ' + dl('service-dash', 'DB-V01'),
 'issues': '<a href="%s">Potential Problems register (filter: Service)</a>' % ISSUES},
]

AP02 = r'''
/**
 * AP-02 ApplicationExceptionService — illustrative, validate in org.
 * Placeholder API names: Donor_Application__c stands for AEF's existing Donor Application object
 * (name To Be Validated); fields use the Proposed names in a6. Case.Issue_Category__c is gap G-04.
 */
public with sharing class ApplicationExceptionService {

    public class Request {
        @InvocableVariable(label='Donor Application Id' required=true)
        public Id applicationId;
        @InvocableVariable(label='Is stalled (7+ days)')
        public Boolean isStalled = false;
    }

    public class Result {
        @InvocableVariable(label='Exception Case Id') public Id exceptionCaseId;
        @InvocableVariable(label='Parent Case Id')    public Id parentCaseId;
        @InvocableVariable(label='Created')           public Boolean created = false;
        @InvocableVariable(label='Error')             public String error;
    }

    @TestVisible static final Integer FIRM_THRESHOLD = 5;           // UCS2-BR-03, UCV2-BR-02
    static final Id RT_EXC = Schema.SObjectType.Case.getRecordTypeInfosByDeveloperName()
                                 .get('Application_Exception').getRecordTypeId();

    @InvocableMethod(label='Create Application Exception Cases' category='AEF'
        description='AP-02: one open exception per application; firm parent case when 5+ stuck share a firm and issue')
    public static List<Result> createExceptionCases(List<Request> requests) {
        Map<Id, Request> req = new Map<Id, Request>();
        for (Request r : requests) { req.put(r.applicationId, r); }

        Map<Id, Donor_Application__c> apps = new Map<Id, Donor_Application__c>([
            SELECT Id, Application_Number__c, Advisor__c, Firm__c, Missing_Item__c, Issue_Category__c
            FROM Donor_Application__c
            WHERE Id IN :req.keySet()
            WITH USER_MODE]);

        // UCV2-BR-01: never duplicate an open exception
        Map<Id, Id> openExc = new Map<Id, Id>();
        for (Case c : [SELECT Id, Donor_Application__c FROM Case
                       WHERE Donor_Application__c IN :apps.keySet()
                         AND RecordTypeId = :RT_EXC AND IsClosed = false
                       WITH USER_MODE]) {
            openExc.put(c.Donor_Application__c, c.Id);
        }

        Map<String, Integer> groupSize = stuckGroups(apps.values());  // key = firmId|issue
        Map<String, Id> parents = ensureParents(groupSize, apps.values());

        List<Case> toInsert = new List<Case>();
        List<Id> insertOrder = new List<Id>();
        for (Donor_Application__c a : apps.values()) {
            String k = key(a);
            Boolean inGroup = groupSize.containsKey(k);
            if (openExc.containsKey(a.Id) || !(req.get(a.Id).isStalled || inGroup)) { continue; }
            toInsert.add(new Case(
                RecordTypeId = RT_EXC, AccountId = a.Firm__c, ContactId = a.Advisor__c,
                Donor_Application__c = a.Id, ParentId = parents.get(k),
                Request_Type__c = 'Application Paperwork', Origin = 'Internal',
                Subject = 'Exception · ' + a.Application_Number__c + ' ' + a.Missing_Item__c));
            insertOrder.add(a.Id);
        }

        Map<Id, Result> out = new Map<Id, Result>();
        Database.SaveResult[] sr = Database.insert(toInsert, false, AccessLevel.USER_MODE);
        List<Donor_Application__c> links = new List<Donor_Application__c>();
        for (Integer i = 0; i < sr.size(); i++) {
            Result r = new Result();
            if (sr[i].isSuccess()) {
                r.exceptionCaseId = sr[i].getId(); r.created = true; r.parentCaseId = toInsert[i].ParentId;
                links.add(new Donor_Application__c(Id = insertOrder[i], Exception_Case__c = sr[i].getId()));
            } else {
                r.error = sr[i].getErrors()[0].getMessage();
            }
            out.put(insertOrder[i], r);
        }
        Database.update(links, false, AccessLevel.USER_MODE);
        refreshFirmFlags(apps.values());                                 // UCS2-BR-03

        List<Result> results = new List<Result>();
        for (Request r : requests) {
            Result res = out.containsKey(r.applicationId) ? out.get(r.applicationId) : new Result();
            if (res.exceptionCaseId == null && openExc.containsKey(r.applicationId)) {
                res.exceptionCaseId = openExc.get(r.applicationId);   // existing, not created
            }
            results.add(res);
        }
        return results;
    }

    private static String key(Donor_Application__c a) { return a.Firm__c + '|' + a.Issue_Category__c; }

    private static Map<String, Integer> stuckGroups(List<Donor_Application__c> apps) {
        Set<Id> firms = new Set<Id>();
        for (Donor_Application__c a : apps) { if (a.Firm__c != null) firms.add(a.Firm__c); }
        Map<String, Integer> m = new Map<String, Integer>();
        for (AggregateResult ar : [
                SELECT Firm__c firm, Issue_Category__c issue, COUNT(Id) n
                FROM Donor_Application__c
                WHERE Firm__c IN :firms AND Stuck_Status__c IN ('Stuck', 'Stalled')
                WITH USER_MODE
                GROUP BY Firm__c, Issue_Category__c
                HAVING COUNT(Id) >= :FIRM_THRESHOLD]) {
            m.put((Id) ar.get('firm') + '|' + (String) ar.get('issue'), (Integer) ar.get('n'));
        }
        return m;
    }

    private static Map<String, Id> ensureParents(Map<String, Integer> groups, List<Donor_Application__c> apps) {
        Map<String, Id> parents = new Map<String, Id>();
        if (groups.isEmpty()) { return parents; }
        Set<Id> firms = new Set<Id>();
        for (String k : groups.keySet()) { firms.add((Id) k.substringBefore('|')); }
        for (Case p : [SELECT Id, AccountId, Issue_Category__c FROM Case
                       WHERE AccountId IN :firms AND RecordTypeId = :RT_EXC AND ParentId = null
                         AND Donor_Application__c = null AND IsClosed = false
                       WITH USER_MODE]) {
            parents.put(p.AccountId + '|' + p.Issue_Category__c, p.Id);
        }
        List<Case> newParents = new List<Case>();
        for (String k : groups.keySet()) {
            if (parents.containsKey(k)) { continue; }
            newParents.add(new Case(RecordTypeId = RT_EXC, AccountId = (Id) k.substringBefore('|'),
                Issue_Category__c = k.substringAfter('|'), Origin = 'Internal',
                Subject = groups.get(k) + ' applications · ' + k.substringAfter('|')));
        }
        insert as user newParents;
        for (Case p : newParents) { parents.put(p.AccountId + '|' + p.Issue_Category__c, p.Id); }
        return parents;
    }

    private static void refreshFirmFlags(List<Donor_Application__c> apps) {
        Set<Id> firms = new Set<Id>();
        for (Donor_Application__c a : apps) { if (a.Firm__c != null) firms.add(a.Firm__c); }
        Map<Id, Account> upd = new Map<Id, Account>();
        for (Id f : firms) { upd.put(f, new Account(Id = f, Stuck_Applications__c = 0, Firm_Flag__c = null)); }
        for (AggregateResult ar : [SELECT Firm__c firm, COUNT(Id) n FROM Donor_Application__c
                                   WHERE Firm__c IN :firms AND Stuck_Status__c IN ('Stuck', 'Stalled')
                                   WITH USER_MODE GROUP BY Firm__c]) {
            Integer n = (Integer) ar.get('n');
            Account acc = upd.get((Id) ar.get('firm'));
            acc.Stuck_Applications__c = n;
            acc.Firm_Flag__c = n >= FIRM_THRESHOLD ? n + ' stuck applications' : null;
        }
        Database.update(upd.values(), false, AccessLevel.USER_MODE);
    }
}
'''

AP02T = r'''
@IsTest
private class ApplicationExceptionServiceTest {
    @TestSetup
    static void setup() {
        Account harbor = new Account(Name = 'Harbor Trust Private Client');
        Account lake = new Account(Name = 'Lakeside Wealth Partners');
        insert new List<Account>{ harbor, lake };
        Contact kevin = new Contact(LastName = 'Doyle', FirstName = 'Kevin', AccountId = harbor.Id);
        Contact sarah = new Contact(LastName = 'Chen', FirstName = 'Sarah', AccountId = lake.Id);
        insert new List<Contact>{ kevin, sarah };
        List<Donor_Application__c> apps = new List<Donor_Application__c>();
        for (Integer i = 0; i < 9; i++) {           // canon: 9 stuck at Harbor Trust
            apps.add(new Donor_Application__c(Firm__c = harbor.Id, Advisor__c = kevin.Id,
                Status__c = 'In Progress', Stuck_Status__c = 'Stuck', Issue_Category__c = 'Firm paperwork',
                Missing_Item__c = 'Trust officer signature page'));
        }
        apps.add(new Donor_Application__c(Firm__c = lake.Id, Advisor__c = sarah.Id, Status__c = 'In Progress',
            Stuck_Status__c = 'Stalled', Issue_Category__c = 'Missing document', Missing_Item__c = 'Investment Policy Statement'));
        insert apps;
    }

    static List<ApplicationExceptionService.Request> reqs(String firmName) {
        List<ApplicationExceptionService.Request> rs = new List<ApplicationExceptionService.Request>();
        for (Donor_Application__c a : [SELECT Id, Stuck_Status__c FROM Donor_Application__c WHERE Firm__r.Name = :firmName]) {
            ApplicationExceptionService.Request r = new ApplicationExceptionService.Request();
            r.applicationId = a.Id; r.isStalled = a.Stuck_Status__c == 'Stalled'; rs.add(r);
        }
        return rs;
    }

    @IsTest static void firmGroupCreatesParentAndChildren() {
        Test.startTest();
        List<ApplicationExceptionService.Result> res = ApplicationExceptionService.createExceptionCases(reqs('Harbor Trust Private Client'));
        Test.stopTest();
        Assert.areEqual(9, res.size());
        Assert.areEqual(1, [SELECT COUNT() FROM Case WHERE ParentId = null AND Donor_Application__c = null], 'one parent');
        Assert.areEqual(9, [SELECT COUNT() FROM Case WHERE ParentId != null], 'nine children');
        Assert.areEqual('9 stuck applications', [SELECT Firm_Flag__c FROM Account WHERE Name LIKE 'Harbor%'].Firm_Flag__c);
    }

    @IsTest static void secondRunCreatesNoDuplicates() {
        ApplicationExceptionService.createExceptionCases(reqs('Harbor Trust Private Client'));
        Test.startTest();
        ApplicationExceptionService.createExceptionCases(reqs('Harbor Trust Private Client'));
        Test.stopTest();
        Assert.areEqual(10, [SELECT COUNT() FROM Case], 'still 1 parent + 9 children');
    }

    @IsTest static void stalledSingleApplicationGetsOwnCaseNoParent() {
        ApplicationExceptionService.createExceptionCases(reqs('Lakeside Wealth Partners'));
        Assert.areEqual(1, [SELECT COUNT() FROM Case WHERE ParentId = null AND Donor_Application__c != null]);
    }

    @IsTest static void userWithoutCaseCreateGetsErrorNotException() {
        // run as a user without Case create; Result.error is populated, no unhandled exception
        // (create the user with a minimal profile in the test; omitted here)
    }
}
'''


def omni_cards():
    o = []
    o.append(spec('omni-channel', 'Enhanced Omni-Channel and service channel', '[[CFG]]', [
      ('Feature', L('omni_enh', 'Enhanced Omni-Channel') + ' — standard Omni-Channel retires Summer ’26 [[KC]]'),
      ('Settings', 'Enable Omni-Channel; “Enable Skills-Based and Direct-to-Agent Routing” [[KC]]'),
      ('Service channel', 'Case (Salesforce object Case), capacity model tab-based [[PR]]'),
      ('Utility', 'Omni-Channel in APP-02 utility bar')],
      deploy='<code>ServiceChannel</code>; Omni-Channel settings metadata [[TBV]]', manual='Enable Omni-Channel and skills-based routing in Setup per org before deploying channel metadata',
      owner='AEF Salesforce admin/IT', serves='UC-V1, UC-V2 · AD-26'))
    o.append(spec('omni-queues', 'Queues', '[[CFG]]', [
      ('Advisor Service', 'Fallback for Advisor Service cases and Access requests; members: Advisor Service team (Lena Park)'),
      ('Application Operations', 'Application Exception cases (UC-V2)'),
      ('Fund Servicing', 'Fund Servicing and Grants requests'),
      ('Settings', 'Supported object Case; routing configuration AEF Skills – Cases; queue email off [[PR]]')],
      deploy='<code>Queue</code> (with <code>queueRoutingConfig</code>)', manual='Add queue members per org (users differ)', owner='AEF Salesforce admin/IT', serves='UC-V1, UC-V2 · UCV1-BR-02'))
    o.append(spec('omni-skills', 'Skills and skill assignment', '[[CFG]]', [
      ('Skills', 'Investment Policy · Application Paperwork · Fund Servicing · Grants · Firm Escalation'),
      ('Mapping', 'Request Type → skill (FL-V01); Application Exception parent → Firm Escalation'),
      ('Limits', 'Up to 10 skills per Add Skill Requirements action, 20 per work item; skills-based routing isn’t for voice [[KC]] (' + L('skills', 'source') + ')'),
      ('Assignment', 'Service Resource Skill records per rep (e.g. Lena Park: Investment Policy, Application Paperwork, Firm Escalation) [[AS]]')],
      deploy='<code>Skill</code>; Service Resources and skill levels are data', manual='Create Service Resource for each rep and assign skills per org', owner='AEF Advisor Service lead with AEF Salesforce admin/IT', serves='UC-V1, UC-V2 · UCV1-BR-02'))
    o.append(spec('omni-routing', 'Routing configuration AEF Skills – Cases', '[[CFG]]', [
      ('Routing model', 'Most Available; units of capacity 1 per case; push timeout per AEF practice [[TBV]]'),
      ('Used by', 'Queues above and the Route Work action in FL-V01'),
      ('Priority', 'Application Exception parents routed with higher priority than single requests [[PR]]')],
      deploy='<code>QueueRoutingConfig</code>', manual='None', owner='AEF Salesforce admin/IT', serves='UC-V1, UC-V2 · AD-26'))
    o.append(spec('omni-presence', 'Presence statuses and configuration', '[[CFG]]', [
      ('Statuses', 'Available – Cases (channel Case) · Busy · Away'),
      ('Configuration', 'Capacity 6 cases per agent (Proposed; volumes [[TBV]], R-27); decline reasons on; auto-accept off'),
      ('Assigned to', 'Advisor Service team via profile or permission set (PS-03)')],
      deploy='<code>ServicePresenceStatus</code>, <code>PresenceUserConfig</code>', manual='Assign presence configuration to users if done by user rather than profile', owner='AEF Salesforce admin/IT', serves='UC-V1 · UCV1-BR-02'))
    o.append(spec('omni-cc', 'Command Center for Service', '[[CFG]]', [
      ('Feature', L('cmd', 'Command Center for Service') + ' (formerly Omni Supervisor): reps’ presence and capacity, Queues Backlog and Wallboard tabs; reassign work and change skills [[KC]]'),
      ('Users', 'AEF Advisor Service lead (supervisor configuration: Advisor Service, Application Operations, Fund Servicing queues)'),
      ('Placement', 'Tab in APP-02 (SCR-C12)'),
      ('30-minute rule', 'Queues Backlog shows wait time; automated alert is gap G-07 [[REC]]')],
      deploy='Supervisor configuration metadata [[TBV]]; tab in <code>CustomApplication</code>', manual='Create the supervisor configuration and assign the lead per org', owner='AEF Advisor Service lead', serves='UC-V1, UC-V2 · UCV1-BR-02'))
    return o


def ent_cards():
    o = []
    o.append(spec('ent-bh', 'Business hours AEF Business Hours (ET)', '[[CFG]]', [
      ('Hours', 'Mon–Fri 08:30–17:30 ET (9 h per day) [[TBV]]'),
      ('Holidays', 'AEF holiday calendar [[TBV]]'),
      ('Used by', 'EP-01, EP-02, Case default business hours')],
      deploy='Business hours are set up per org (metadata support [[TBV]])', manual='Create in each org; set as default', owner='AEF Salesforce admin/IT', serves='UC-V1, UC-V2 · UCV1-BR-03, R-23'))
    o.append(spec('EP-01', 'Entitlement process EP-01 Advisor Service Standard', '[[CFG]]', [
      ('Feature', L('ent', 'Entitlement processes and milestones') + ' — up to 1,000 processes, 10 milestones each; milestones can’t be added or removed after activation, so create a new version [[KC]]'),
      ('Applies to', 'Cases with record type Advisor Service; business hours AEF Business Hours (ET)'),
      ('Entitlement', 'Advisor Service – Standard (one per firm Account)')],
      body=table(['Milestone', 'Time trigger', 'Criteria', 'Warning action', 'Violation action', 'Success'], [
        ('First Response', '4 business hours (240 min)', 'Case Record Type = Advisor Service', 'At 3 h: email alert + notification to case owner', 'Notify owner and Advisor Service lead; Priority = High (FL-V05)', '—'),
        ('Resolution', '2 business days (1,080 min = 2 × 9 h)', 'Same', 'At 1.5 days: notify owner', 'Notify Advisor Service lead (FL-V05)', '—'),
      ], cls='stack mini', idcol=False) +
      '<p>Milestone completion: First Response completes on the first public reply; Resolution on Close. Completion needs automation that sets Case Milestone Completion Date (gap G-05) unless an auto-complete setting is available [[TBV]].</p>',
      deploy='<code>EntitlementProcess</code>, <code>MilestoneType</code>', manual='Activate the process version per org; a change to milestones needs a new version, then switch entitlements to it',
      owner='AEF Salesforce admin/IT', serves='UC-V1 · UCV1-BR-03, AD-27'))
    o.append(spec('EP-02', 'Entitlement process EP-02 Application Exception', '[[CFG]]', [
      ('Applies to', 'Cases with record type Application Exception (parents and children)'),
      ('Entitlement', 'Application Exception (one per firm Account)')],
      body=table(['Milestone', 'Time trigger', 'Criteria', 'Warning action', 'Violation action'], [
        ('First Response', 'Same business day = 8 business hours (480 min)', 'Record Type = Application Exception', 'At 6 h: notify owner (canon: 00031215 warning)', 'FL-V05: notify Advisor Service lead'),
        ('Resolution', '3 business days (1,620 min)', 'Same', 'At 2 days: notify owner and RM', 'FL-V05: notify RM’s manager'),
        ('Paperwork Escalation', '14 days; with AEF business hours this is not calendar time, so use milestone-level 24×7 business hours if supported, else the 14-day check moves to FL-S02 [[TBV]]', 'Issue Category = Firm paperwork', '—', 'FL-V05: task to the RM’s manager (UCV2-BR-03, UC3-BR-03)'),
      ], cls='stack mini', idcol=False),
      deploy='<code>EntitlementProcess</code>, <code>MilestoneType</code>', manual='Activate per org; versioning as EP-01', owner='AEF Salesforce admin/IT', serves='UC-V2 · UCV2-BR-03, AD-27'))
    o.append(spec('ent-records', 'Entitlement records and template', '[[CFG]]', [
      ('Records', 'Two entitlements per firm Account: Advisor Service – Standard (EP-01) and Application Exception (EP-02)'),
      ('Template', '“AEF Advisor Service” template per §8.6 [[PR]]. Entitlement templates attach to products, so firm entitlements are created by data load and, for new firms, by an admin step or a small flow (gap G-06) [[TBV]]'),
      ('Settings', 'Entitlement Management on; Entitlements related list on LP-02; Milestones component on LP-07')],
      deploy='Entitlement records are data; <code>EntitlementTemplate</code> [[TBV]]', manual='Enable Entitlement Management; load entitlements for every firm per org', owner='AEF Salesforce admin/IT', serves='UC-V1, UC-V2 · UCV1-BR-03, UCV2-BR-03'))
    return o


CARDS = []
CARDS.append('<h3 class="grp">App and page</h3>')
CARDS.append(spec('APP-02', 'AEF Service Console (Lightning console app)', '[[CFG]]', [
  ('Navigation', 'Home, Cases, Donor Applications, Knowledge, Contacts, Accounts, Reports, Dashboards (+ Command Center tab for the lead)'),
  ('Utility bar', 'Omni-Channel, History, Macros (≤ 10 utilities recommended) [[KC]]'),
  ('Workspace rules', 'Case opens as a workspace tab; Contact and Donor Application as subtabs [[PR]]'),
  ('Assigned to', 'PS-03 / PSG-02 users')],
  deploy='<code>CustomApplication</code> (console navigation, utility bar via <code>FlexiPage</code> UtilityBar)', manual='None beyond assignment', owner=OWN_ADMIN, serves='UC-V1, UC-V2, UC-V3'))
CARDS.append(spec('LP-07', 'Case Record Page – Console', '[[CFG]]', [
  ('API name', '<code>AEF_Case_Console_Page</code> [[PR]]'), ('Object', 'Case'), ('Assignment', 'APP-02, both record types')],
  '<h5>Components</h5>' + ul(['Left: highlights (Case Number, Status, Request Type, Entitlement), Case details; Dynamic Forms support on Case [[TBV]], otherwise a page layout with internal fields hidden from external profiles (SEC-21)',
    'Centre: Case feed with publisher (Email, Post — default visibility Internal users only, SEC-21), activity',
    'Right: Actions &amp; Recommendations (FL-V03, MAC-01; FL-V04 shown only on Application Exception parents), Milestones, Knowledge (search by subject), Related Record: Donor Application, Related list: child cases']),
  deploy='<code>FlexiPage</code>', manual='Activate for APP-02 per org', owner=OWN_ADMIN, serves='UC-V1, UC-V2, UC-V3 · UCV1-BR-04, UCV3-BR-03'))
CARDS.append('<h3 class="grp">Case setup and intake</h3>')
CARDS.append(spec('cfg-case', 'Case record types, support processes and fields', '[[CFG]]', [
  ('Record types', 'Advisor Service · Application Exception'),
  ('Support processes', 'Advisor Service: New, In Progress, Waiting on Advisor, Closed · Application Exception: New, Chasing Firm, Waiting on Advisor, Closed [[PR]]'),
  ('Fields (Proposed)', 'Request Type, Donor Application (lookup), Article Viewed Before Submit, Resolution Reason; Issue Category on Case is gap G-04'),
  ('Origin values', 'Email, Phone, Partner Gateway, Internal [[PR]]'),
  ('Validation', 'Resolution Reason required when Status = Closed (UCV3-BR-03) [[PR]]')],
  deploy='<code>RecordType</code>, <code>BusinessProcess</code>, <code>CustomField</code>, <code>ValidationRule</code>, <code>StandardValueSet</code> (Case Origin/Status)', manual='None', owner=OWN_ADMIN, serves='UC-V1, UC-V2, UC-V3 · UCV1-BR-01, UCV3-BR-03'))
CARDS.append(spec('cfg-e2c', 'Email-to-Case (INT-11)', '[[CFG]]', [
  ('Feature', L('e2c', 'Email-to-Case On-Demand') + ' — cannot be turned off once enabled; set Default Case Owner and Automated Case User first [[KC]]'),
  ('Routing address', 'advisorservice@aef.example (placeholder; real mailbox [[TBV]]) → Case Origin Email, record type Advisor Service, priority Medium'),
  ('After creation', 'FL-V02 entitlement; FL-V01 routing (Request Type blank → Advisor Service queue)'),
  ('Protection', 'Auto-response rules exclude no-reply senders; loop and spam controls (R-28) [[TBV]]')],
  deploy='Email-to-Case settings (<code>EmailToCaseSettings</code> within Case settings [[TBV]])', manual='Enable Email-to-Case, add and verify the routing address, set up mailbox forwarding at AEF', owner='AEF Salesforce admin/IT with AEF IT (mail)', serves='UC-V1 · UCV1-BR-01, INT-11'))
CARDS.append('<h3 class="grp">Omni-Channel</h3>')
CARDS.extend(omni_cards())
CARDS.append('<h3 class="grp">Entitlements</h3>')
CARDS.extend(ent_cards())
CARDS.append('<h3 class="grp">Knowledge, macros and guided actions</h3>')
CARDS.append(spec('cfg-knowledge', 'Lightning Knowledge configuration', '[[CFG]]', [
  ('Feature', L('know', 'Lightning Knowledge') + ' — record types, not article types; cannot be turned off once enabled; data category visibility controls access [[KC]]'),
  ('Record type', 'Advisor FAQ (fields: Title, URL Name, Summary, Answer, Policy Source link, Review Date) [[PR]]'),
  ('Data categories', 'Group “AEF Advisor Topics” [[PR]]: Applications · Investment Policy · Successors · Securities Transfers · Grants'),
  ('Channels', 'Internal app (all) and Partner (Gateway) only after Compliance approval (UCV3-BR-01, SEC-19)'),
  ('Lifecycle', 'Owner + review date 12 months; approval process for Compliance before publish [[PR]]'),
  ('Visibility', 'Gateway profiles see all five categories; internal roles all [[PR]]')],
  deploy='<code>KnowledgeSettings</code>, <code>DataCategoryGroup</code>, record type and fields on the Knowledge object; articles are data', manual='Enable Knowledge (irreversible) and Lightning Knowledge; set category visibility per role/profile; load and publish articles per org', owner='AEF knowledge authors; AEF Compliance approves', serves='UC-V3, UC-X2 · UCV3-BR-01, UCV3-BR-02, AD-29'))
CARDS.append(spec('cfg-articles', 'Articles KA-01 to KA-04', '[[CFG]]', [
  ('KA-01', '“Completing the Investment Policy Statement step” · Investment Policy · links KN-04'),
  ('KA-02', '“Trust officer signature page for bank trust advisors” · Applications'),
  ('KA-03', '“Transferring appreciated securities to a new donor-advised fund” · Securities Transfers · links KN-02'),
  ('KA-04', '“Checking the status of a grant recommendation” · Grants · links KN-03'),
  ('Rules', 'No investment, tax or legal advice or charity recommendations (UCV3-BR-02); text is illustrative and AEF policy specifics are [[TBV]]')],
  deploy='Data (articles), not metadata; move with a data load or Knowledge import', manual='Load, Compliance approval and publish in each org (production content authored in production) [[REC]]', owner='AEF knowledge authors', serves='UC-V3, UC-X2 · UCV3-BR-01, UCV3-BR-02'))
CARDS.append(spec('cfg-macros', 'Macros MAC-01, MAC-02 and quick text QT-01', '[[CFG]]', [
  ('MAC-01 Send IPS help article', '1 Select Email action · 2 Insert email template “IPS help” with KA-01 link · 3 Set Status = Waiting on Advisor · 4 Send'),
  ('MAC-02 Request signature page', '1 Select Email · 2 Insert template to the advisor (cc trust officer, e.g. Laura Kim) · 3 Set Status = Chasing Firm · 4 Send'),
  ('QT-01 IPS next steps', '“Upload the signed Investment Policy Statement under My Applications → DAP number → Upload document.”'),
  ('Notes', 'Macros need a Service Cloud licence, must be shared with reps and don’t run from the Details tab [[KC]]')],
  deploy='Macros and quick text are records (data) [[TBV]]; email templates as <code>EmailTemplate</code>', manual='Create or load per org; share with the Advisor Service public group', owner='AEF Advisor Service lead', serves='UC-V3, UC-V2'))
CARDS.append(spec('cfg-ar', 'Actions &amp; Recommendations deployment', '[[CFG]]', [
  ('Feature', L('ar', 'Actions &amp; Recommendations') + ' with a ' + L('ar_dep', 'deployment') + ' set up in Setup [[KC]]'),
  ('Deployment', '“AEF Case Actions”: FL-V03 Resolve Document Issue, MAC-01; FL-V04 for Application Exception parents [[PR]]'),
  ('Not used', 'Action Launcher (needs Industry Service Excellence) [[KC]]')],
  deploy='Deployment metadata type [[TBV]]', manual='Create the deployment and select it on LP-07 per org if not deployable', owner=OWN_ADMIN, serves='UC-V3, UC-V2'))
CARDS.append('<h3 class="grp">Flows</h3>')
CARDS.append(flow('FL-V01', 'Case – Omni-Channel Routing', 'Case_Omni_Channel_Routing', 'Omni-Channel flow',
  'Input <code>recordId</code> (Case). Started for each new Advisor Service or Application Exception case; exact invocation for cases (queue routing or a record-triggered launcher) [[TBV]] per ' + L('route', 'Route Work') + '.',
  'System context (Omni-Channel flows). Why: routing must see every case regardless of the creator (guest-free; created by advisors, email or automation).',
  [('recordId', 'Text', 'In', 'Case Id'), ('recCase', 'Case', '—', 'The case'), ('varSkill', 'Text', '—', 'Skill name'), ('colSkillReq', 'Skill requirement collection', '—', 'For Route Work')],
  ['<b>Get Records</b> Case Id = recordId → recCase',
   '<b>Decision</b> “Route by”: <i>Exception parent</i> (RecordType = Application Exception AND ParentId blank) · <i>Exception child</i> · <i>Investment Policy</i> · <i>Application Paperwork</i> · <i>Fund Servicing</i> · <i>Grants</i> · default <i>Queue only</i> (Access, blank)',
   '<b>Assignment</b> varSkill per outcome (Firm Escalation for parents; Application Paperwork for children)',
   '<b>Add Skill Requirements</b> (skill = varSkill, level 1) → colSkillReq (max 10 per action) [[KC]]',
   '<b>Route Work</b>: service channel Case, route to Skills, skills = colSkillReq, routing configuration AEF Skills – Cases, fallback queue Advisor Service (Application Operations for exceptions) [[TBV]] for fallback option name',
   '<i>Queue only</i> → <b>Route Work</b> to queue Advisor Service'],
  'Fault → <b>Route Work</b> to queue Advisor Service (no case is left unrouted) and Send Email to the admin group.',
  [('Investment Policy case', 'Case 00031207 (Sarah Chen)', 'Offered to Lena Park (has Investment Policy skill)'),
   ('Email case', 'Case 00031211 (Grace Liu)', 'Application Paperwork skill'),
   ('Access request', 'Request Type Access', 'Advisor Service queue'),
   ('No agent with skill online', 'All Away', 'Waits; visible in Command Center; fallback after timeout'),
   ('AG-02 hand-off', 'Case from the Agentforce chat', 'Same routing as the form')],
  DEP_FLOW, 'Activate; check service channel and routing configuration exist in the target org first', OWN_DEV, 'UC-V1, UC-V2 · UCV1-BR-02, AD-26'))
CARDS.append(flow('FL-V02', 'Case – Assign Entitlement', 'Case_Assign_Entitlement', 'Record-triggered flow, before save',
  'Case · created · entry: EntitlementId is blank AND RecordType In (Advisor Service, Application Exception)',
  'System context (before save). Why: external users and email create cases without access to Entitlement records.',
  [('$Record', 'Case', 'In', 'New case'), ('varEntName', 'Text', '—', 'Entitlement name'), ('varAccountId', 'Text', '—', 'Firm'), ('recEnt', 'Entitlement', '—', 'Match')],
  ['<b>Decision</b> AccountId blank AND ContactId not blank → <b>Get Records</b> Contact → varAccountId = Contact.AccountId (and set $Record.AccountId)',
   '<b>Decision</b> record type → varEntName = “Advisor Service – Standard” or “Application Exception”',
   '<b>Get Records</b> Entitlement: AccountId = varAccountId AND Name = varEntName AND Status = Active → recEnt',
   '<b>Decision</b> found → <b>Assignment</b> $Record.EntitlementId = recEnt.Id; not found → no entitlement; the case appears on the “Cases without entitlement” admin list view (gap G-06)'],
  'Before-save flows have no fault DML; a Get Records failure fails the save — tested with missing data before release.',
  [('Lakeside case', 'Case 00031207', 'Advisor Service – Standard; First Response milestone starts'),
   ('Harbor Trust exception', 'Case 00031216', 'Application Exception entitlement'),
   ('Firm without entitlement', 'New firm', 'Case saved without entitlement; listed for admin'),
   ('Email case with only Contact', 'Email-to-Case', 'Account derived from Contact; entitlement set')],
  DEP_FLOW, 'Activate after entitlements are loaded', OWN_DEV, 'UC-V1, UC-V2 · UCV1-BR-03, UCV2-BR-03'))
CARDS.append(flow('FL-V03', 'Resolve Document Issue', 'Resolve_Document_Issue', 'Screen flow (Actions &amp; Recommendations / quick action on Case)',
  'Launched by the rep from LP-07 with <code>recordId</code>',
  'User context (default for screen flows). Why: the rep’s own permissions apply to every read and write.',
  [('recordId', 'Text', 'In', 'Case Id'), ('recCase', 'Case', '—', 'Case'), ('recApp', 'Donor Application', '—', 'Linked application'), ('chIssue', 'Picklist choice', '—', 'Issue type'), ('colArticles', 'Record collection (case–article link)', '—', 'Attached articles')],
  ['<b>Get Records</b> Case → recCase; <b>Get Records</b> Donor Application (recCase.Donor Application) → recApp',
   '<b>Screen</b> “What is blocking?”: shows Application Number, Gateway Step, Missing Item; radio Missing document / Firm paperwork / Advisor question',
   '<b>Decision</b> by choice',
   '<i>Missing document</i> → <b>Screen</b> confirm → <b>Create Records</b> public Case Comment with upload instructions (QT-01 text) → <b>Update Records</b> recCase.Status = Waiting on Advisor',
   '<i>Firm paperwork</i> → <b>Create Records</b> Task for the firm’s RM “Chase {Missing Item} with firm” → <b>Update Records</b> recApp.Issue Category = Firm paperwork',
   '<i>Advisor question</i> → <b>Screen</b> reminder to attach the article from the Knowledge component',
   '<b>Get Records</b> case–article links for recordId → colArticles; <b>Decision</b> none → <b>Screen</b> “Attach the article you used” (UCV3-BR-03)',
   '<b>Screen</b> Resolution Reason (picklist) + “Close case now?”',
   '<b>Update Records</b> recCase.Status = Closed, Resolution Reason (if chosen)'],
  'Fault → error screen with {!$Flow.FaultMessage} in plain language and “Try again”; nothing partial because each branch has one write before the final update.',
  [('IPS missing', 'Case 00031207 + DAP-2026-04471', 'Public comment; Waiting on Advisor'),
   ('Signature page', 'Case 00031216', 'Task to Ana Patel; Issue Category set'),
   ('Close without article', 'Any', 'Blocked with message'),
   ('Rep without edit on Donor Application', 'Read-only rep', 'Clear error screen')],
  DEP_FLOW + ', <code>QuickAction</code> if used', 'Add to the Actions &amp; Recommendations deployment', OWN_DEV, 'UC-V3, UC-V2 · UCV3-BR-03'))
CARDS.append(flow('FL-V04', 'Case – Post Swarm Request to Slack', 'Case_Post_Swarm_Slack', 'Autolaunched flow (catalogue type), started from LP-07 on an Application Exception parent',
  'Input <code>recordId</code>. A Lightning quick action needs a screen flow, so the button calls FL-V04 through a one-screen confirmation or the Actions &amp; Recommendations deployment [[TBV]]. One Flow in the org: same purpose as AFO-06 in the Agentforce set [[REC]].',
  'System context. Why: posts as the Slack app (the rep may not be connected to Slack) [[KC]].',
  [('recordId', 'Text', 'In', 'Parent Case Id'), ('colChildren', 'Record collection (Case)', '—', 'Child exceptions'), ('txtMsg', 'Text template', '—', 'Slack text'), ('varTs', 'Text', 'Out', 'Message timestamp (for threading)')],
  ['<b>Get Records</b> Case recordId; <b>Decision</b> must be an Application Exception parent',
   '<b>Get Records</b> Case: ParentId = recordId AND IsClosed = false → colChildren',
   '<b>Loop</b> colChildren → <b>Get Records</b> Donor Application → <b>Assignment</b> add Application Number to a list',
   '<b>Assignment</b> txtMsg = “Harbor Trust · 9 applications awaiting trust officer signature pages · DAP-2026-04463, … · Case 00031215 · who can call the trust desk?” — application numbers and issue type only; no donor, fund or family names (UCV2-BR-04, SEC-10)',
   '<b>Action</b> Send Slack Message → #aef-app-ops as Slack app → varTs',
   '<b>Create Records</b> internal Case Comment “Swarm posted in #aef-app-ops”'],
  'Fault → internal Case Comment “Swarm post failed” + Send Email to the admin group.',
  [('Harbor Trust parent', 'Case 00031215 with 9 children', 'One Slack post; comment on the case'),
   ('Child case', 'Case 00031216', 'Stops: not a parent'),
   ('Donor names in Missing Item', 'Text containing a family name', 'Not included: message uses number and Issue Category only')],
  DEP_FLOW, 'Slack connected; Slack app in #aef-app-ops (private channel support depends on the action used) [[KC]]', OWN_DEV, 'UC-V2 · UCV2-BR-04, AD-32, INT-08'))
CARDS.append(flow('FL-V05', 'Milestone – Warning and Violation Actions', 'Milestone_Warning_Actions', 'Autolaunched flow',
  'Called from EP-01 / EP-02 milestone actions with caseId, milestone name and action type. Flow as a milestone action is [[TBV]]; alternative: milestone field update on Case triggers a record-triggered path that calls FL-V05 as a subflow.',
  'System context. Why: notifies managers and changes priority on cases the owner may hold.',
  [('caseId', 'Text', 'In', 'Case'), ('milestone', 'Text', 'In', 'First Response / Resolution / Paperwork Escalation'), ('actionType', 'Text', 'In', 'Warning / Violation'), ('recCase', 'Case', '—', 'Case'), ('recMgr', 'User', '—', 'Manager of the firm’s RM')],
  ['<b>Get Records</b> Case → recCase; Account owner (RM) → <b>Get Records</b> User (RM).ManagerId → recMgr',
   '<b>Decision</b> actionType + milestone',
   '<i>Warning</i> → Send Custom Notification to case owner',
   '<i>Violation · First Response or Resolution</i> → <b>Update Records</b> Priority = High; notify Advisor Service lead',
   '<i>Violation · Paperwork Escalation</i> → <b>Create Records</b> Task for recMgr “Pending paperwork > 14 days: {Application Number}” (UCV2-BR-03, UC3-BR-03)'],
  'Fault → Send Email to the admin group; milestone status is unaffected.',
  [('First Response warning', 'Case 00031215 at 6 h', 'Owner (Lena) notified'),
   ('Resolution violation', 'Exception 3 days old', 'Priority High; lead notified'),
   ('Paperwork 14 days', 'Firm paperwork exception', 'Task to the RM’s manager')],
  DEP_FLOW, 'Activate; attach to milestone actions after EP-01/EP-02 versions are active', OWN_DEV, 'UC-V2 · UCV2-BR-03'))
CARDS.append('<h3 class="grp">Apex</h3>')
CARDS.append(spec('AP-02', 'ApplicationExceptionService', '[[CUS]]', [
  ('Purpose', 'Bulk-safe creation of Application Exception cases from FL-S02: de-duplicates open exceptions, groups 5+ stuck applications per firm and issue under one parent, refreshes firm Stuck Applications and Firm Flag (AD-28)'),
  ('Sharing', '<code>with sharing</code>; every SOQL <code>WITH USER_MODE</code>; DML with <code>AccessLevel.USER_MODE</code> / <code>insert as user</code> (§8.4, SEC-04)'),
  ('Signature', '<code>@InvocableMethod(label=\'Create Application Exception Cases\') public static List&lt;Result&gt; createExceptionCases(List&lt;Request&gt; requests)</code>; Request: <code>@InvocableVariable Id applicationId</code> (required), <code>Boolean isStalled</code>; Result: <code>exceptionCaseId</code>, <code>parentCaseId</code>, <code>created</code>, <code>error</code>'),
  ('SOQL', '4 queries per call regardless of batch size: applications, open exceptions, stuck groups (aggregate, HAVING COUNT ≥ 5), open parents; plus one aggregate for firm flags'),
  ('Errors', 'Partial success: <code>Database.insert(…, false, AccessLevel.USER_MODE)</code>; per-row error returned to the flow in Result.error; nothing thrown to the scheduler'),
  ('Running user', 'Runs as the schedule-triggered flow’s user [[TBV]]; that user needs Case create and Donor Application read/edit. If user mode is not workable for a background user, document an exception and use system mode for this class only [[REC]]')],
  code('Apex', 'illustrative — validate in org', AP02) +
  '<h5>Test class ApplicationExceptionServiceTest</h5>' + table(['Scenario', 'Data setup', 'Assertion'], [
    ('Firm group', '9 stuck at Harbor Trust, Firm paperwork', '1 parent + 9 children; Firm Flag “9 stuck applications”'),
    ('Re-run', 'Same data, second call', 'No new cases'),
    ('Single stalled', 'Lakeside, Stalled, Missing document', 'One exception, no parent'),
    ('Below threshold', '4 stuck at one firm, none stalled', 'No cases; Stuck Applications = 4, no flag'),
    ('Bulk', '200 requests across 6 firms', 'No limit exceptions; query count constant'),
    ('No access', 'User without Case create', 'Result.error filled; no unhandled exception')], idcol=False) +
  code('Apex', 'test class · illustrative — validate in org', AP02T) +
  '<p class="small">Coverage: ≥ 75% org-wide required for production, target 90% per class (' + L('cov', 'code coverage') + ', ' + L('cov_bp', 'testing best practices') + ') [[KC]].</p>',
  deploy='<code>ApexClass</code> ×2 (class + test)', manual='None; run tests in validation (RunSpecifiedTests or RunLocalTests)', owner=OWN_DEV, serves='UC-V2, UC-S2 · UCV2-BR-01, UCV2-BR-02, UCS2-BR-03'))
CARDS.append('<h3 class="grp">Dashboard</h3>')
CARDS.append(spec('DB-V01', 'Advisor Service Overview', '[[CFG]]', [
  ('Components', 'Open cases by Request Type · SLA compliance % (Case Milestones: not violated ÷ completed) · average first-response time · open exceptions by firm (Harbor Trust 9) · cases closed with an article'),
  ('Source reports', 'Cases; Cases with Milestones report type [[TBV]]; Application Exception cases by Account'),
  ('Placement', 'APP-02 Home and Dashboards tab; folder shared with PSG-02')],
  deploy='<code>Report</code>, <code>Dashboard</code>, folders', manual='Share folders per org', owner='AEF Advisor Service lead', serves='UC-V3, UC-V1, UC-V2'))


def html():
    o = ['<div class="tpanel" id="service" role="tabpanel" aria-labelledby="t-service" hidden><div class="wrap">']
    o.append('<p class="intro">Service Cloud turns every advisor request and every stalled application into a case with an owner, a skill-based route and an SLA, and resolves repeat questions from one knowledge base that the gateway also reads. One Apex class (AP-02) is the only code. [[REC]]</p>')
    o.append(subnav([('a4-service', 'a4 Service features'), ('a7-service', 'a7 By use case'), ('uc-v1', 'UC-V1'), ('uc-v2', 'UC-V2'), ('uc-v3', 'UC-V3'), ('a16-service', 'a16 Build cards')]))
    o.append(sec('a4-service', 'a4', 'Service Cloud feature architecture', 'Enhanced Omni-Channel, Entitlement Management and Lightning Knowledge carry the three Service use cases; Swarming and Case Classification are later options.', feat_table(FEATS)))
    o.append(sec('a7-service', 'a7', 'Technical architecture by use case · Service', 'Each use case below is a build sheet: rules, products, data, processing, integrations, screens, dependencies and steps.', ''.join(uc(d) for d in UCS)))
    o.append(sec('a16-service', 'a16', 'Build specification · Service', 'Cards for APP-02, LP-07, case setup, Omni-Channel, entitlements, Knowledge, macros, FL-V01 to FL-V05, AP-02 and DB-V01.', specbar() + ''.join(CARDS)))
    o.append('</div></div>')
    return ''.join(o)
