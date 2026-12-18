/* ================= Setup (behind the scenes) ================= */
const AP01=`public with sharing class GatewayApplicationController {

    public class ApplicationView {
        @AuraEnabled public Id id;
        @AuraEnabled public String applicationNumber;
        @AuraEnabled public String fundName;
        @AuraEnabled public String status;
        @AuraEnabled public Integer gatewayStep;
        @AuraEnabled public String missingItem;
        @AuraEnabled public Datetime lastActivity;
    }

    // Partner Gateway: My Applications. Sharing sets decide which rows
    // the signed-in advisor (or firm admin) can see; USER_MODE enforces FLS.
    @AuraEnabled(cacheable=true)
    public static List<ApplicationView> getMyApplications() {
        List<ApplicationView> result = new List<ApplicationView>();
        for (Donor_Application__c app : [
                SELECT Id, Name, Donor_Fund_Name__c, Status__c, Gateway_Step__c,
                       Missing_Item__c, Last_Gateway_Activity__c
                FROM Donor_Application__c
                WHERE Status__c != 'Donor Fund Created'
                WITH USER_MODE
                ORDER BY Last_Gateway_Activity__c DESC
                LIMIT 200]) {
            result.add(toView(app));
        }
        return result;
    }

    // Partner Gateway: Application Detail. No record is returned unless
    // it is already shared with the running user.
    @AuraEnabled(cacheable=true)
    public static ApplicationView getApplicationDetail(Id applicationId) {
        List<Donor_Application__c> apps = [
            SELECT Id, Name, Donor_Fund_Name__c, Status__c, Gateway_Step__c,
                   Missing_Item__c, Last_Gateway_Activity__c
            FROM Donor_Application__c
            WHERE Id = :applicationId
            WITH USER_MODE
            LIMIT 1];
        if (apps.isEmpty()) {
            throw new AuraHandledException('This application is not available to you.');
        }
        return toView(apps[0]);
    }

    private static ApplicationView toView(Donor_Application__c app) {
        ApplicationView v = new ApplicationView();
        v.id = app.Id;
        v.applicationNumber = app.Name;
        v.fundName = app.Donor_Fund_Name__c;
        v.status = app.Status__c;
        v.gatewayStep = app.Gateway_Step__c == null ? 1 : Integer.valueOf(app.Gateway_Step__c);
        v.missingItem = app.Missing_Item__c;
        v.lastActivity = app.Last_Gateway_Activity__c;
        return v;
    }
}`;
const AP02=`public with sharing class ApplicationExceptionService {

    public class Request {
        @InvocableVariable(label='Stalled Donor Application Id' required=true)
        public Id applicationId;
    }

    // Called by the Donor Application – Daily Stuck Check flow with every
    // stalled application in one bulk call.
    @InvocableMethod(label='Create Application Exception Cases'
        description='One open exception case per stalled application; a firm parent case when 5+ share a firm and issue')
    public static void createExceptionCases(List<Request> requests) {
        Set<Id> appIds = new Set<Id>();
        for (Request r : requests) { appIds.add(r.applicationId); }
        Id rtId = Schema.SObjectType.Case.getRecordTypeInfosByDeveloperName()
            .get('Application_Exception').getRecordTypeId();

        // De-duplicate: never open a second exception while one is open
        Set<Id> hasOpen = new Set<Id>();
        for (Case c : [SELECT Donor_Application__c FROM Case
                       WHERE Donor_Application__c IN :appIds AND IsClosed = false
                       AND RecordTypeId = :rtId WITH USER_MODE]) {
            hasOpen.add(c.Donor_Application__c);
        }

        Map<String, List<Donor_Application__c>> byFirmIssue = new Map<String, List<Donor_Application__c>>();
        for (Donor_Application__c app : [SELECT Id, Name, Firm__c, Advisor__c, Issue_Category__c, Missing_Item__c
                                         FROM Donor_Application__c
                                         WHERE Id IN :appIds WITH USER_MODE]) {
            if (hasOpen.contains(app.Id)) { continue; }
            String key = app.Firm__c + '|' + app.Issue_Category__c;
            if (!byFirmIssue.containsKey(key)) { byFirmIssue.put(key, new List<Donor_Application__c>()); }
            byFirmIssue.get(key).add(app);
        }

        // Parent case per firm + issue when 5 or more applications share it
        Map<String, Case> parents = new Map<String, Case>();
        for (String key : byFirmIssue.keySet()) {
            List<Donor_Application__c> apps = byFirmIssue.get(key);
            if (apps.size() >= 5) {
                parents.put(key, new Case(RecordTypeId = rtId, AccountId = apps[0].Firm__c,
                    Subject = apps.size() + ' applications · ' + apps[0].Issue_Category__c,
                    Origin = 'Automated', Request_Type__c = 'Application Paperwork'));
            }
        }
        Database.insert(parents.values(), AccessLevel.USER_MODE);

        List<Case> children = new List<Case>();
        for (String key : byFirmIssue.keySet()) {
            for (Donor_Application__c app : byFirmIssue.get(key)) {
                children.add(new Case(RecordTypeId = rtId, AccountId = app.Firm__c,
                    ContactId = app.Advisor__c, Donor_Application__c = app.Id,
                    ParentId = parents.containsKey(key) ? parents.get(key).Id : null,
                    Subject = 'Exception · ' + app.Name + ' ' + app.Missing_Item__c,
                    Origin = 'Automated', Request_Type__c = 'Application Paperwork'));
            }
        }
        Database.insert(children, AccessLevel.USER_MODE);
    }
}`;
const AP03=`// Interface and method signature: To Be Validated for the chosen site template.
public with sharing class AdvisorSelfRegistrationHandler implements Auth.ConfigurableSelfRegHandler {

    public Id createUser(Id accountId, Id profileId,
                         Map<SObjectField, String> registrationAttributes, String password) {
        String email = registrationAttributes.get(User.Email);
        String crd   = registrationAttributes.get(User.CRD_Number__c); // custom User field on the Request Access page

        // Guests have no record access, so matching runs in a narrow helper
        // that returns only the matched Contact Id (security review required).
        Contact advisor = AdvisorMatcher.findAdvisor(crd, email);
        if (advisor == null) {
            AdvisorMatcher.queueForReview(crd, email, registrationAttributes);
            return null; // AEF Advisor Service reviews non-matches
        }

        User u = new User(
            ContactId = advisor.Id,
            ProfileId = profileId,               // Gateway Advisor
            Email = email,
            Username = email,
            FirstName = registrationAttributes.get(User.FirstName),
            LastName = registrationAttributes.get(User.LastName),
            Alias = email.left(8),
            EmailEncodingKey = 'UTF-8', LanguageLocaleKey = 'en_US',
            LocaleSidKey = 'en_US', TimeZoneSidKey = 'America/New_York',
            IsActive = false                      // stays inactive until approved
        );
        insert u;
        // Gateway Access Status = Pending approval → Gateway – Access Request Review flow
        update new Contact(Id = advisor.Id, Gateway_Access_Status__c = 'Pending approval');
        return u.Id;
    }
}

// AdvisorMatcher.cls · system context by design (guests have no record access);
// exact CRD + email match only; reviewed in the security review.
public without sharing class AdvisorMatcher {
    public static Contact findAdvisor(String crd, String email) {
        List<Contact> m = [SELECT Id FROM Contact
                           WHERE CRD_Number__c = :crd AND Email = :email LIMIT 2];
        return m.size() == 1 ? m[0] : null;
    }
    public static void queueForReview(String crd, String email, Map<SObjectField, String> attrs) {
        insert new Case(Subject = 'Partner Gateway access request to review',
                        Request_Type__c = 'Access', Origin = 'Partner Gateway',
                        Description = 'CRD ' + crd + ' · ' + email);
    }
}`;
const LWC01=`<!-- gatewayApplicationTracker.html -->
<template>
    <template for:each={applications} for:item="app">
        <article key={app.id} class="slds-card">
            <h2 class="slds-card__header-title">{app.fundName} · {app.applicationNumber}</h2>
            <ol class="tracker">
                <template for:each={app.stepItems} for:item="s">
                    <li key={s.key} class={s.cssClass}>{s.label}</li>
                </template>
            </ol>
            <template lwc:if={app.missingItem}>
                <p>Still needed: {app.missingItem}</p>
                <lightning-button label="Upload document" data-id={app.id}
                                  onclick={handleUpload}></lightning-button>
            </template>
        </article>
    </template>
    <template lwc:if={showFlow}>
        <lightning-flow flow-api-name="Gateway_Upload_Application_Document"
                        flow-input-variables={flowInputs}
                        onstatuschange={handleFlowStatus}></lightning-flow>
    </template>
</template>

// gatewayApplicationTracker.js
import { LightningElement, wire } from 'lwc';
import { refreshApex } from '@salesforce/apex';
import getMyApplications from '@salesforce/apex/GatewayApplicationController.getMyApplications';

const STEPS = ['Donor and fund details', 'Investment Policy Statement',
               'Successors and grant preferences', 'Review and submit'];

export default class GatewayApplicationTracker extends LightningElement {
    applications = [];
    showFlow = false;
    selectedId;
    wiredResult;

    @wire(getMyApplications)
    wired(result) {
        this.wiredResult = result;
        if (result.data) {
            this.applications = result.data.map(a => ({
                ...a,
                stepItems: STEPS.map((label, i) => ({
                    key: label, label,
                    cssClass: i + 1 < a.gatewayStep ? 'done' : i + 1 === a.gatewayStep ? 'current' : 'todo'
                }))
            }));
        }
    }
    handleUpload(event) {
        this.selectedId = event.target.dataset.id;
        this.showFlow = true;
    }
    get flowInputs() {
        return [{ name: 'recordId', type: 'String', value: this.selectedId }];
    }
    handleFlowStatus(event) {
        if (event.detail.status === 'FINISHED') {
            this.showFlow = false;
            refreshApex(this.wiredResult);
        }
    }
}

<!-- gatewayApplicationTracker.js-meta.xml: isExposed true;
     targets lightningCommunity__Page, lightningCommunity__Default -->`;
const FLOWS=[["Donor Application – Link to Opportunity","Donor_Application_Link_Opportunity","Record-Triggered Flow","Donor Application · after save · created"],["Donor Application – Daily Stuck Check","Donor_Application_Daily_Stuck_Check","Schedule-Triggered Flow","Daily 6:00 AM ET · calls ApplicationExceptionService"],["Advisor – Firm Change Handler","Advisor_Firm_Change_Handler","Record-Triggered Flow","Contact · after save · Account changed"],["Opportunity – Closed Won Gate","Opportunity_Closed_Won_Gate","Record-Triggered Flow","Opportunity · before save · custom error"],["Weekly Pipeline Digest to Slack","Weekly_Pipeline_Digest_Slack","Schedule-Triggered Flow","Mondays 7:30 AM ET · Send Slack Message"],["Case – Omni-Channel Routing","Case_Omni_Channel_Routing","Omni-Channel Flow","Route Work with skill requirements"],["Case – Assign Entitlement","Case_Assign_Entitlement","Record-Triggered Flow","Case · before save · created"],["Resolve Document Issue","Resolve_Document_Issue","Screen Flow","Case page · Actions & Recommendations"],["Case – Post Swarm Request to Slack","Case_Post_Swarm_Slack","Autolaunched Flow","Quick action on Application Exception parent case"],["Milestone – Warning and Violation Actions","Milestone_Warning_Actions","Autolaunched Flow","Called from milestone warning and violation actions"],["Gateway – Upload Application Document","Gateway_Upload_Application_Document","Screen Flow","Partner Gateway · File Upload component"],["Gateway – Contact AEF","Gateway_Contact_AEF","Screen Flow","Partner Gateway · Contact AEF page"],["Gateway – Access Request Review","Gateway_Access_Request_Review","Record-Triggered Flow","Contact · after save · Gateway Access Status = Pending approval"]];
const SETUP={
 flows:["Flows",()=>tbl(["Flow Label","API Name","Type","Trigger / where it runs","Status"],FLOWS.map(f=>[esc(f[0]),`<code>${f[1]}</code>`,f[2],esc(f[3]),bdg("Active","ok")]))+`<p class="muted sm">API names are proposed. Send Slack Message needs Salesforce for Slack integrations and a connected workspace.</p>`],
 apex:["Apex Classes",()=>{const k=S.apx||"AP01";const L={AP01:["GatewayApplicationController",AP01],AP02:["ApplicationExceptionService",AP02],AP03:["AdvisorSelfRegistrationHandler",AP03]};
  return tbl(["Name","Used by","Test class","API Version","Status"],[["GatewayApplicationController","gatewayApplicationTracker (Partner Gateway)","GatewayApplicationControllerTest · 93%","64.0","Active"],["ApplicationExceptionService","Donor Application – Daily Stuck Check","ApplicationExceptionServiceTest · 91%","64.0","Active"],["AdvisorSelfRegistrationHandler","Partner Gateway self-registration","AdvisorSelfRegistrationHandlerTest · 90%","64.0","Active"]])
  +`<div class="chips mt">${Object.keys(L).map(x=>`<button type="button" class="chip ${x===k?"on":""}" data-act="apx" data-id="${x}">${L[x][0]}.cls</button>`).join("")}</div><pre class="code mt">${esc(L[k][1])}</pre><p class="muted sm">Illustrative code. Object and field API names are the proposed AEF data model; confirm against the org. Coverage target 90% per class (75% org minimum).</p>`;}],
 lwc:["Lightning Components",()=>tbl(["Component","Type","Used on","Apex","Targets"],[["gatewayApplicationTracker","Lightning Web Component","Partner Gateway · My Applications, Application Detail","GatewayApplicationController","lightningCommunity__Page, lightningCommunity__Default"]])+`<pre class="code mt">${esc(LWC01)}</pre><p class="muted sm">Why custom: standard list and record components cannot show the 4-step tracker with missing items and an upload action for external users in one view.</p>`],
 omni:["Omni-Channel Settings",()=>sec("Settings")+kv([["Omni-Channel","Enhanced Omni-Channel · enabled"],["Skills-Based and Direct-to-Agent Routing","Enabled"],["Service Channel","Case"]])
  +sec("Queues")+tbl(["Queue","Objects","Members"],[["Advisor Service","Case","Advisor Service team"],["Application Operations","Case","Advisor Service team"],["Fund Servicing","Case","Advisor Service team"]])
  +sec("Skills")+tbl(["Skill","Assigned to"],[["Investment Policy","Lena Park"],["Application Paperwork","Lena Park"],["Fund Servicing","—"],["Grants","—"],["Firm Escalation","Lena Park"]])
  +sec("Routing and presence")+tbl(["Setting","Value"],[["Routing Configuration","AEF Skills – Cases · skills-based · most available"],["Presence Statuses","Available – Cases, Busy, Away"],["Presence Configuration","Capacity 6 cases per rep (proposed)"],["Omni-Channel Flow","Case – Omni-Channel Routing · Route Work with skill from Request Type"],["Supervisor","Command Center for Service on the console"]])],
 entitlements:["Entitlement Management",()=>sec("Business Hours")+kv([["AEF Business Hours (ET)","Mon–Fri 8:30 AM–5:30 PM ET (To Be Validated)"]])
  +sec("Entitlement Processes")+tbl(["Process","Milestone","Target","Warning / violation actions"],[["Advisor Service Standard","First Response","4 business hours","Warning at 75%: notify owner"],["Advisor Service Standard","Resolution","2 business days","Violation: notify Advisor Service lead"],["Application Exception","First Response","Same business day (8 hours)","Warning: Milestone – Warning and Violation Actions"],["Application Exception","Resolution","3 business days","Paperwork pending 14+ days: escalate to the RM's manager"]])
  +sec("Entitlements")+tbl(["Entitlement","Template","Process"],[["Advisor Service – Standard","AEF Advisor Service (per firm account)","Advisor Service Standard"],["Application Exception","AEF Advisor Service (per firm account)","Application Exception"]])+`<p class="muted sm">Milestones cannot be added or removed after a process is activated; create a new version. Help also describes a newer Simplified SLA Setup (To Be Validated for the org).</p>`],
 knowledge:["Knowledge, Macros and Email-to-Case",()=>sec("Lightning Knowledge")+kv([["Record Type","Advisor FAQ"],["Data Categories","Applications, Investment Policy, Successors, Securities Transfers, Grants"],["Channels","Internal app, Partner (Gateway)"],["Review cycle","12 months; every article has an owner"]])
  +tbl(["Article","Category","Channels","Status"],Object.keys(KA).map(k=>[kaL(k),KA[k].cat,KA[k].ch,bdg("Published","ok")]))
  +sec("Macros and Quick Text")+tbl(["Name","What it does","For"],MAC.map(m=>[m[0],esc(m[1]),m[2]]).concat([["IPS next steps (quick text)",esc(QT),"Advisor Service"]]))
  +sec("Email-to-Case")+kv([["Routing address","advisorservice@aef.example (placeholder)"],["Case record type","Advisor Service"],["Mode","On-Demand Email-to-Case"]])],
 site:["Digital Experiences · Partner Gateway",()=>sec("Site")+kv([["Template","Customer Service (Aura) · alternative Build Your Own (LWR)"],["Licence","Partner Community (Login) · alternative Customer Community Plus"],["Status",bdg("Published","ok")],["External profiles","Gateway Advisor, Gateway Firm Admin"]])
  +sec("Pages")+tbl(["Page","URL","Audience","Main components"],[["Home","/","Advisors","Application summary, notifications, knowledge search"],["My Applications","/applications","Advisors","gatewayApplicationTracker"],["Application Detail","/application/:id","Advisors","gatewayApplicationTracker, Gateway – Upload Application Document"],["Help Center","/help","Advisors","Knowledge search, topics from data categories"],["Article","/article/:urlName","Advisors","Article Detail"],["Contact AEF","/contact","Advisors","Gateway – Contact AEF (screen flow)"],["My Cases","/cases","Advisors","Case list, Case Detail"],["Firm Workspace","/firm","Firm Admins","Firm applications list view, report chart My Firm's Applications"],["Manage Advisors","/advisors","Firm Admins","Account Management (delegated admin)"],["Request Access","/request-access","Guest","Self-registration with AdvisorSelfRegistrationHandler"]])
  +sec("Guest user and audiences")+tbl(["Setting","Value"],[["Guest access","Login, Request Access and public pages only · no object read"],["Secure guest user record access","On (always on)"],["Audience: Firm Admins","Profile = Gateway Firm Admin · shows Firm Workspace and Manage Advisors"],["Dynamic Forms","Not used on site pages (not supported in Experience Cloud)"]])+`<p class="muted sm">Publishing, guest settings and audiences are partly manual steps in each environment.</p>`],
 sharing:["Sharing Settings · External",()=>sec("External Organization-Wide Defaults")+tbl(["Object","Internal","External"],[["Donor Application","Private","Private"],["Donor Fund","Private","Private"],["Case","Private","Private"]])
  +sec("Sharing Sets")+tbl(["Sharing Set","Profile","Access mappings","Access"],[["Gateway Advisors – Own Records","Gateway Advisor","Donor Application.Advisor = User.Contact · Donor Fund.Advisor = User.Contact · Case.Contact = User.Contact","Read; Case Read/Write"],["Gateway Firm Admins – Firm Records","Gateway Firm Admin","Donor Application.Firm = User.Account · Case.Account = User.Account","Read"]])
  +sec("External roles and delegated administration")+tbl(["Setting","Value"],[["Roles per firm account","Executive (firm admin), User (advisor)"],["Delegated External User Administration","Gateway Firm Admin profile · can manage Gateway Advisor users of their own firm"],["Firm-admin rights","Granted by AEF only"]])+`<p class="muted sm">Sharing set access does not roll up the role hierarchy. One sharing set per profile.</p>`],
 perms:["Permission Sets",()=>tbl(["Permission Set","Assigned to","Key access"],[["AEF Sales – Relationship Manager","Tom Reyes, Ana Patel","Advisors, firms, opportunities, donor applications"],["AEF Sales – Sales Leadership","Ravi Menon","Forecasts, Pipeline Inspection, dashboards"],["AEF Service – Advisor Service Agent","Lena Park","Service Console, Omni-Channel, cases, knowledge read"],["AEF Service – Knowledge Author","AEF knowledge authors","Create and publish articles"],["Partner Gateway – Advisor","Gateway advisors (external)","Donor Application read, Case create/read/edit, Knowledge read"],["Partner Gateway – Firm Admin","Gateway firm admins (external)","Advisor access + firm reports + delegated admin"]])
  +sec("Permission Set Groups")+tbl(["Group","Includes"],[["AEF Relationship Manager","AEF Sales – Relationship Manager (+ Data 360 / Agentforce sets when live)"],["AEF Advisor Service","AEF Service – Advisor Service Agent (+ Knowledge Author as needed)"]])],
 map:["Solution map",()=>tbl(["Screen","Route","Use case","Screen ID","Components","Build type"],[
  ["RM Home","#home","UC-S2","SCR-C01","LP-05, FL-S02, RPT-S02","Configuration"],["Advisor record","#contact_sarah","UC-S1","SCR-C02","LP-01, Account Contact Relationships, FL-S03, CI-05 (Data 360, when live)","Configuration"],["Firm record","#account_lakeside, #account_harbor","UC-S1, UC-S2","SCR-C03","LP-02, FL-S02","Configuration"],["Opportunity with Path","#opportunity_o1","UC-S2","SCR-C04","LP-03, FL-S01, FL-S04","Configuration"],["Donor Application","#application_a1","UC-S2","SCR-C05","LP-04, FL-S02","Configuration"],["Pipeline Inspection","#pipeline","UC-S3","SCR-C06","APP-01, PS-02","Out of the box + Configuration"],["Forecasts","#forecasts","UC-S3","SCR-C07","APP-01, RPT-S03","Configuration"],["Sales Leadership home and dashboard","#leadership, #dashboard","UC-S3","SCR-C08","LP-06, DB-S01","Configuration"],
  ["Service Console with Omni-Channel","#console, #cases","UC-V1","SCR-C09","APP-02, FL-V01, FL-V02","Configuration"],["Case 00031207 workspace","#case_c1","UC-V1, UC-V3","SCR-C10","LP-07, FL-V02, FL-V03, MAC-01, QT-01","Configuration"],["Parent case 00031215","#case_c2, #case_c3","UC-V2","SCR-C11","AP-02, FL-V04, FL-V05, MAC-02","Custom development + Configuration"],["Command Center for Service","#supervisor","UC-V2","SCR-C12","Command Center for Service","Out of the box"],["Knowledge + Resolve Document Issue","#knowledge, #article_k1","UC-V3","SCR-C13","KA-01…KA-04, FL-V03","Configuration"],["Service dashboard","#service-dash","UC-V3","SCR-C14","DB-V01","Configuration"],
  ["Gateway Home","#gw","UC-X1","SCR-C15","APP-03, SP-01","Configuration"],["My Applications + Application Detail","#gw-apps, #gw-app_a1","UC-X1","SCR-C16","SP-02, SP-03, LWC-01, AP-01, FL-X01","Custom development + Configuration"],["Help Center + article","#gw-help, #gw-article_k1","UC-X2","SCR-C17","SP-04, SP-05","Configuration"],["Contact AEF","#gw-contact","UC-X2","SCR-C18","SP-06, FL-X02, FL-V01","Configuration"],["My Cases","#gw-cases, #gw-case_c1","UC-X2","SCR-C19","SP-07, SS-01","Configuration"],["Firm Workspace","#gw-firm","UC-X3","SCR-C20","SP-08, SS-02, RPT-X01","Configuration"],["Manage Advisors","#gw-users","UC-X3","SCR-C21","SP-09, PS-06, delegated external user administration","Configuration"],["Request Access","#gw-register","UC-X3","SCR-C22","SP-10, AP-03, FL-X03","Custom development + Configuration"],
  ["Slack channels (illustrative)","#slack_ops, #slack_sales","UC-V2, UC-S3","SCR-C23","FL-V04, FL-S05, INT-08","Configuration"],["Setup","#setup_flows … #setup_map","All","SCR-C24","Component catalogue","—"]].map(r=>[r[0],r[1].split(", ").map(h=>h.startsWith("#")&&!h.includes("…")?`<a href="${h}">${h}</a>`:esc(h)).join(", "),r[2],r[3],esc(r[4]),r[5]]))+`<p class="muted sm">IDs match the AEF Core CRM requirements and solution architecture. Data 360 and Agentforce items are enhancements when live; every use case works on core CRM alone. Reference design, not a production implementation.</p>`]};
const STREE=[["Process Automation",["flows"]],["Custom Code",["apex","lwc"]],["Service",["omni","entitlements","knowledge"]],["Digital Experiences",["site"]],["Security",["sharing","perms"]],["Solution",["map"]]];
V.setup=()=>{const k=SETUP[S.id]?S.id:"flows";const d=SETUP[k];return `<section class="card"><div class="lvh">${ico("gear")}<div class="t1"><small>Setup</small><h1>${d[0]}</h1></div></div></section>
<div class="setup"><section class="card"><div class="tree" style="padding:6px">${STREE.map(g=>`<b>${g[0]}</b>`+g[1].map(x=>`<a href="#setup_${x}" class="${x===k?"on":""}">${SETUP[x][0]}</a>`).join("")).join("")}</div></section>
<div><section class="card"><div class="cb">${d[1]()}</div></section></div></div>`;};
