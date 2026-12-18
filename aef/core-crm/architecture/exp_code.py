AP01 = r'''
/**
 * AP-01 GatewayApplicationController — illustrative, validate in org.
 * Placeholder API names: Donor_Application__c (existing object, name TBV); fields per a6.
 * Custom permission Gateway_Firm_Admin is gap G-03 (add to PS-06).
 */
public with sharing class GatewayApplicationController {

    public class ApplicationDTO {
        @AuraEnabled public Id id;
        @AuraEnabled public String applicationNumber;
        @AuraEnabled public String name;            // e.g. Chen Family Foundation
        @AuraEnabled public String status;          // plain-language label (UCX1-BR-03)
        @AuraEnabled public Integer step;           // 1-4
        @AuraEnabled public String stepLabel;
        @AuraEnabled public String missingItem;
        @AuraEnabled public Datetime lastActivity;
        @AuraEnabled public String advisorName;     // shown to firm admins only
        @AuraEnabled public List<FileDTO> files = new List<FileDTO>();
    }
    public class FileDTO {
        @AuraEnabled public String title;
        @AuraEnabled public Datetime uploaded;
    }

    static final List<String> STEPS = new List<String>{
        'Donor and fund details', 'Investment Policy Statement',
        'Successors and grant preferences', 'Review and submit' };

    @AuraEnabled(cacheable=true)
    public static List<ApplicationDTO> getMyApplications() {
        User u = currentUser();
        Boolean firmAdmin = FeatureManagement.checkPermission('Gateway_Firm_Admin');
        Set<Id> firmScope = firmAdmin && u.AccountId != null ? new Set<Id>{ u.AccountId } : new Set<Id>();
        List<ApplicationDTO> out = new List<ApplicationDTO>();
        // Sharing sets SS-01/SS-02 already limit rows; the WHERE clause is defence in depth (SEC-20)
        for (Donor_Application__c a : [
                SELECT Id, Name, Application_Number__c, Status__c, Gateway_Step__c,
                       Missing_Item__c, Last_Gateway_Activity__c, Advisor__r.Name
                FROM Donor_Application__c
                WHERE (Advisor__c = :u.ContactId OR Firm__c IN :firmScope)
                WITH USER_MODE
                ORDER BY Last_Gateway_Activity__c DESC NULLS LAST
                LIMIT 200]) {
            out.add(toDto(a, firmAdmin));
        }
        return out;
    }

    @AuraEnabled(cacheable=true)
    public static ApplicationDTO getApplicationDetail(Id applicationId) {
        if (applicationId == null || applicationId.getSObjectType() != Donor_Application__c.SObjectType) {
            throw new AuraHandledException('Application not found.');
        }
        User u = currentUser();
        Boolean firmAdmin = FeatureManagement.checkPermission('Gateway_Firm_Admin');
        Set<Id> firmScope = firmAdmin && u.AccountId != null ? new Set<Id>{ u.AccountId } : new Set<Id>();
        List<Donor_Application__c> rows = [
            SELECT Id, Name, Application_Number__c, Status__c, Gateway_Step__c,
                   Missing_Item__c, Last_Gateway_Activity__c, Advisor__r.Name
            FROM Donor_Application__c
            WHERE Id = :applicationId
              AND (Advisor__c = :u.ContactId OR Firm__c IN :firmScope)
            WITH USER_MODE LIMIT 1];
        if (rows.isEmpty()) {
            // same message whether it does not exist or is not shared: no record enumeration
            throw new AuraHandledException('Application not found.');
        }
        ApplicationDTO dto = toDto(rows[0], firmAdmin);
        for (ContentDocumentLink l : [
                SELECT ContentDocument.Title, ContentDocument.CreatedDate
                FROM ContentDocumentLink WHERE LinkedEntityId = :applicationId
                WITH USER_MODE ORDER BY ContentDocument.CreatedDate DESC LIMIT 50]) {
            FileDTO f = new FileDTO();
            f.title = l.ContentDocument.Title; f.uploaded = l.ContentDocument.CreatedDate;
            dto.files.add(f);
        }
        return dto;
    }

    private static User currentUser() {
        return [SELECT Id, ContactId, AccountId FROM User WHERE Id = :UserInfo.getUserId() WITH USER_MODE];
    }

    private static ApplicationDTO toDto(Donor_Application__c a, Boolean firmAdmin) {
        ApplicationDTO d = new ApplicationDTO();
        d.id = a.Id; d.applicationNumber = a.Application_Number__c; d.name = a.Name;
        d.status = a.Status__c; d.missingItem = a.Missing_Item__c; d.lastActivity = a.Last_Gateway_Activity__c;
        d.step = a.Gateway_Step__c == null ? 1 : Integer.valueOf(a.Gateway_Step__c.left(1));
        d.stepLabel = STEPS[Math.max(0, Math.min(3, d.step - 1))];
        d.advisorName = firmAdmin ? a.Advisor__r.Name : null;
        return d;
    }
}
'''

AP01T = r'''
@IsTest
private class GatewayApplicationControllerTest {
    // Setup: two Partner Community users (Sarah at Lakeside, Kevin at Harbor Trust) with the
    // Gateway Advisor profile + PS-05; Mark at Lakeside with Gateway Firm Admin + PS-06.
    // Applications: DAP-2026-04471 (Sarah), DAP-2026-04463 (Kevin). Portal users need a role-owning
    // internal account owner — create the owner with a role in @TestSetup.

    @IsTest static void advisorSeesOnlyOwnApplications() {
        // System.runAs(sarah): getMyApplications() returns 1 row, DAP-2026-04471, advisorName null
    }
    @IsTest static void advisorCannotOpenAnotherAdvisorsApplication() {
        // System.runAs(sarah): getApplicationDetail(kevinAppId) throws AuraHandledException 'Application not found.'
    }
    @IsTest static void firmAdminSeesFirmApplicationsReadOnly() {
        // System.runAs(mark): Lakeside rows only, advisorName populated; Harbor rows absent
    }
    @IsTest static void wrongObjectIdRejected() {
        // getApplicationDetail(accountId) throws AuraHandledException
    }
    @IsTest static void detailReturnsFiles() {
        // insert ContentVersion + ContentDocumentLink to DAP-2026-04471; detail.files.size() == 1
    }
}
'''

AP03 = r'''
/**
 * AP-03 AdvisorSelfRegistrationHandler — illustrative, validate in org.
 * The handler is "with sharing". Guest users have no record access (SEC-16), so the exact CRD + email
 * match runs in a small "without sharing" inner helper, AdvisorMatcher, that returns only Id/AccountId/names.
 * Flagged for security review. CRD capture needs a User field (gap G-08); Contact fields per a6 (Proposed).
 */
global with sharing class AdvisorSelfRegistrationHandler implements Auth.ConfigurableSelfRegHandler {

    global Id createUser(Id accountId, Id profileId, Map<SObjectField, String> registrationAttributes, String password) {
        String email = registrationAttributes.get(User.Email);
        String crd   = registrationAttributes.get(User.CRD_Number__c);            // gap G-08
        if (String.isBlank(email) || String.isBlank(crd)) {
            throw new SelfRegException('Enter your work email and CRD number.');
        }
        List<Contact> matches = new AdvisorMatcher().match(email, crd);
        if (matches.size() != 1) {
            // UCX3-BR-03: non-match goes to AEF Advisor Service for review.
            // No exception after this insert: an exception would roll the case back. Returning null shows
            // the page's generic message [TBV]; if a message must be thrown, raise the review case through a
            // Publish Immediately platform event instead (gap G-09).
            new AdvisorMatcher().openReviewCase(email, crd);
            return null;
        }
        Contact c = matches[0];
        User u = new User(
            ContactId = c.Id, ProfileId = profileId,                // site default profile: Gateway Advisor
            Email = email, Username = email + '.gateway',           // username convention [TBV]
            FirstName = c.FirstName, LastName = c.LastName,
            Alias = (c.FirstName.left(1) + c.LastName).left(8),
            TimeZoneSidKey = 'America/New_York', LocaleSidKey = 'en_US',
            LanguageLocaleKey = 'en_US', EmailEncodingKey = 'UTF-8',
            IsActive = false);                                      // pending approval [TBV behaviour]
        insert u;
        markPending(c.Id);                                          // async: avoid mixed DML (User + Contact)
        return u.Id;
    }

    @future
    private static void markPending(Id contactId) {
        update new Contact(Id = contactId, Gateway_Access_Status__c = 'Pending approval');  // starts FL-X03
    }

    public class SelfRegException extends Exception {}

    /** Minimal-privilege helper: exact match only, no data returned to the page. Security review. */
    private without sharing class AdvisorMatcher {
        List<Contact> match(String email, String crd) {
            return [SELECT Id, AccountId, FirstName, LastName FROM Contact
                    WHERE Email = :email AND CRD_Number__c = :crd
                      AND Account.Partner_Gateway_Enabled__c = true
                    WITH SYSTEM_MODE LIMIT 2];
        }
        void openReviewCase(String email, String crd) {
            insert new Case(Subject = 'Partner Gateway access review', Request_Type__c = 'Access',
                            Origin = 'Partner Gateway', SuppliedEmail = email,
                            Description = 'Self-registration did not match exactly one advisor (CRD ' + crd + ').');
        }
    }
}
'''

LWCJS = r'''
// gatewayApplicationTracker.js — LWC-01 · illustrative, validate in org
import { LightningElement, api, wire } from 'lwc';
import { refreshApex } from '@salesforce/apex';
import getMyApplications from '@salesforce/apex/GatewayApplicationController.getMyApplications';
import getApplicationDetail from '@salesforce/apex/GatewayApplicationController.getApplicationDetail';

const STEPS = ['Donor and fund details', 'Investment Policy Statement', 'Successors and grant preferences', 'Review and submit'];

export default class GatewayApplicationTracker extends LightningElement {
    @api mode = 'list';            // 'list' on SP-02, 'detail' on SP-03 (Experience Builder property)
    @api recordId;                 // set by the record/detail page route on SP-03
    apps; app; error; wiredList; wiredDetail; showUpload = false;

    @wire(getMyApplications)
    list(result) {
        this.wiredList = result;
        if (this.mode !== 'list') return;
        if (result.data) {
            // SP-03 route for the record detail page [TBV for the chosen template]
            this.apps = result.data.map(a => ({ ...a, url: `/s/application-detail?recordId=${a.id}` }));
            this.error = undefined;
        }
        else if (result.error) { this.error = result.error; this.apps = undefined; }
    }

    @wire(getApplicationDetail, { applicationId: '$recordId' })
    detail(result) {
        this.wiredDetail = result;
        if (this.mode !== 'detail') return;
        if (result.data) { this.app = result.data; this.error = undefined; }
        else if (result.error) { this.error = result.error; this.app = undefined; }
    }

    get isList() { return this.mode === 'list'; }
    get loading() { return this.isList ? !this.apps && !this.error : !this.app && !this.error; }
    get isEmpty() { return this.isList && this.apps && this.apps.length === 0; }
    get errorText() { return 'We could not load your applications. Try again, or use Contact AEF.'; }
    get steps() {
        const n = this.app ? this.app.step : 0;
        return STEPS.map((label, i) => ({
            label, key: label,
            state: i + 1 < n ? 'done' : i + 1 === n ? 'current' : 'todo',
            ariaCurrent: i + 1 === n ? 'step' : null
        }));
    }
    get flowInputs() { return [{ name: 'recordId', type: 'String', value: this.recordId }]; }

    openUpload() { this.showUpload = true; }
    async handleFlowStatus(e) {
        if (e.detail.status === 'FINISHED') {
            this.showUpload = false;
            await refreshApex(this.wiredDetail);          // status and missing item update (UCX1-BR-02)
        }
    }
}
'''

LWCHTML = r'''
<!-- gatewayApplicationTracker.html — LWC-01 · illustrative -->
<template>
  <template lwc:if={loading}><lightning-spinner alternative-text="Loading applications"></lightning-spinner></template>
  <template lwc:if={error}><p role="alert" class="slds-text-color_error">{errorText}</p></template>
  <template lwc:if={isEmpty}><p>You have no applications yet. <a href="/s/">Start a fund application</a></p></template>

  <template lwc:if={isList}>
    <ul class="apps">
      <template for:each={apps} for:item="a">
        <li key={a.id}><a href={a.url}>{a.applicationNumber} · {a.name}</a>
          <span>Step {a.step} of 4 · {a.stepLabel}</span><span>{a.status}</span>
          <template lwc:if={a.missingItem}><span class="missing">Missing: {a.missingItem}</span></template>
        </li>
      </template>
    </ul>
  </template>

  <template lwc:if={app}>
    <h2>{app.applicationNumber} · {app.name}</h2>
    <ol class="tracker" aria-label="Application progress">
      <template for:each={steps} for:item="s">
        <li key={s.key} class={s.state} aria-current={s.ariaCurrent}>{s.label}</li>
      </template>
    </ol>
    <template lwc:if={app.missingItem}>
      <p>Missing: {app.missingItem}</p>
      <lightning-button label="Upload document" variant="brand" onclick={openUpload}></lightning-button>
    </template>
    <template lwc:if={showUpload}>
      <lightning-flow flow-api-name="Gateway_Upload_Application_Document"
                      flow-input-variables={flowInputs} onstatuschange={handleFlowStatus}></lightning-flow>
    </template>
  </template>
</template>
'''

LWCMETA = r'''
<?xml version="1.0" encoding="UTF-8"?>
<LightningComponentBundle xmlns="http://soap.sforce.com/2006/04/metadata">
    <apiVersion>62.0</apiVersion>
    <isExposed>true</isExposed>
    <masterLabel>Gateway Application Tracker</masterLabel>
    <targets>
        <target>lightningCommunity__Page</target>
        <target>lightningCommunity__Default</target>
    </targets>
    <targetConfigs>
        <targetConfig targets="lightningCommunity__Default">
            <property name="mode" type="String" default="list" datasource="list,detail"/>
            <property name="recordId" type="String" default="{!recordId}"/>
        </targetConfig>
    </targetConfigs>
</LightningComponentBundle>
'''
