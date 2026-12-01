# Authoring spec — Salesforce Data Cloud Expert Guide (Asset Management 360)

Every content writer MUST follow this file. Consistency of numbers, names and claims across chapters is the priority.

## 1. Output format (HTML fragments)

Each chapter is ONE file in `guide/src/NN-name.html` containing ONE `<section>`:

```html
<section class="chapter" id="l3" data-group="Levels" data-num="L3" data-title="Data Streams & Ingestion">
  <header class="chapter-head">
    <div class="eyebrow">Level 3 · Core interview topic</div>
    <h1>Data Streams and Data Ingestion</h1>
    <p class="lead">One-paragraph promise of the chapter.</p>
  </header>
  ... content ...
</section>
```

- No `<html>/<head>/<body>/<style>/<script>`. Only the component classes below. No inline colors.
- `h2` = major sections (appear in the right-hand outline), `h3` subsections, `h4` minor. Ids are auto-generated; you may set explicit ids on h2/h3 when you want to link to them (prefix with chapter id, e.g. `id="l3-bigquery"`).
- Cross-links: `<a href="#l5">Level 5</a>` or `<a href="#l3-bigquery">…</a>`. Chapter ids are listed in §6.
- Escape `<`, `>` and `&` inside code (`&lt;` `&gt;` `&amp;`). Write SQL `>=` as `&gt;=`.
- Use real typographic quotes sparingly; plain ASCII in code.

### Components
- Callouts: `<aside class="callout interview"><p class="callout-t">How to explain this in an interview</p><p>…</p></aside>`. Variants:
  `note` (general), `interview` ("How to explain this in an interview"), `expert` ("What an experienced consultant should know"), `mistake` ("Common mistakes and troubleshooting"), `verify` ("Validate in your org" / licence/region caveat), `revise` ("Quick revision notes" — end of each major topic), `warn`, `example` (Asset Management 360 example).
- Tags (inline badges): `<span class="tag verified">Verified in docs</span>`, `<span class="tag illus">Illustrative</span>`, `<span class="tag org">Validate in org</span>`, `<span class="tag lic">Licence-dependent</span>`, `<span class="tag concept">Conceptual</span>`, `<span class="tag lab">Lab</span>`.
- Tables: always wrap: `<div class="tbl"><table><thead>…</thead><tbody>…</tbody></table></div>`. Numeric cells: `class="num"`.
- Code: `<pre class="code" data-lang="sql" data-note="Data 360 SQL · illustrative — validate in org"><code>…</code></pre>`. `data-lang` values: `sql`, `bigquery sql`, `data 360 sql`, `python`, `bash`, `json`, `apex`, `js`, `html`, `yaml`, `text`. `data-note` is optional but REQUIRED on every Data 360 SQL block (say "illustrative — validate in org" unless it's a trivial pattern).
- Six-part concept card (Level 1 mandatory structure; useful elsewhere):
```html
<article class="concept" id="l1-ingestion"><h3>Data ingestion</h3><div class="six">
 <div class="field"><span class="k">Simple definition</span><p>…</p></div>
 <div class="field"><span class="k">Real-world example</span><p>…</p></div>
 <div class="field"><span class="k">Asset Management 360 example</span><p>…</p></div>
 <div class="field"><span class="k">Why it matters</span><p>…</p></div>
 <div class="field"><span class="k">Where it is configured</span><p>…</p></div>
 <div class="field wide"><span class="k">Interview question</span><p><b>Q:</b> … <br><b>A:</b> …</p></div>
</div></article>
```
- Q&A accordion (inline questions in chapters/labs): `<details class="qa"><summary>Question text</summary><div class="qa-body"><p>Answer…</p></div></details>`.
- Flow diagram: `<div class="diagram"><p class="diagram-t">Title</p><div class="flow"><div class="node src"><b>BigQuery</b><small>am360_raw</small></div><span class="arr">→</span><div class="node dc"><b>Data Stream</b><small>…</small></div>…</div></div>`. Node colours: `src` external source, `dc` Data Cloud, `crm` Sales/Service, `mc` Marketing Cloud, `ai` Agentforce, `ok`, `bad`. Swimlanes: `<div class="lane"><div class="lane-t">BigQuery (GCP)</div><div class="flow">…</div></div>`. Use `.flow.nowrap` for strict left-to-right pipelines (it scrolls horizontally). Add `<div class="legend"><span><i style="background:var(--violet)"></i>External source</span>…</div>` only with var() colors.
- Sequence diagram: `<ol class="seq"><li><span class="from">Data 360</span><span class="via">→</span><span class="to">Platform Event</span><span class="msg">Publishes DataObjectDataChgEvent with payload</span></li>…</ol>`.
- Ordered procedure: `<ol class="steps"><li><b>Step title</b>Details… <span class="path">Data Cloud Setup › …</span></li></ol>`.
- Navigation path pill: `<span class="path">App Launcher › Data Cloud › Data Streams › New</span>`. Always describe menu paths as "typical navigation — labels vary by release; verify in your org" at least once per chapter (a `verify` callout).
- Cards: `<div class="grid2"><div class="card"><h4>…</h4>…</div>…</div>` (also `grid3`). `<ul class="check">` for checklists. `<dl class="kv"><dt>…</dt><dd>…</dd></dl>` for key/value specs.

### Writing style
Plain English, short direct sentences. Explain every acronym on first use in the chapter. No emoji. Use John Smith and the cast in §3 for every example. Interview answers in first person, concise, structured. Avoid repeating content owned by another chapter — link to it instead (§6 ownership). Mark uncertain or org-dependent behaviour with `tag org` / `callout verify`. Never invent Setup paths, APIs or SQL functions; when unsure, say "validate in your org and current docs".

## 2. Verified platform facts (as of Dec 2026) — use these, do not contradict

- Branding: Data Cloud was renamed **Data 360** on 14 Oct 2025 (Dreamforce 2025); features unchanged. Use "Data 360 (formerly Data Cloud)" on first mention per chapter, then either name. Platform/product family: **Agentforce 360**. Many UI labels and docs URLs still say "Data Cloud".
- Certification: **Salesforce Certified Data 360 Consultant** (formerly Data Cloud Consultant). 60 scored + up to 5 unscored questions, 105 min, 70% pass, US$200 (retake US$100). Outline: Solution Positioning 14%, Setup & Administration 13%, Data Source Connection & Ingestion 18%, Harmonization & Unification 17%, Data Enhancements/Sharing/Analysis 18%, Data Activations & Utilization 20%. (Tell readers to re-check the exam guide before booking.)
- Object suffixes: DLO `__dlo`, DMO `__dlm`, Calculated Insight object `__cio`. Standard DMO fields use the `ssot__` prefix (e.g. `ssot__Individual__dlm`, `ssot__Id__c`, `ssot__FirstName__c`, `ssot__EmailAddress__c`, `ssot__PartyId__c`). Custom DMO/fields end `__dlm` / `__c` without `ssot__`.
- Data stream categories: **Profile, Engagement, Other**; category cannot be changed later. **Engagement requires an Event Time field** (immutable event timestamp). Every stream needs a primary key.
- Refresh modes: **Upsert**, **Full Refresh** (replaces all data), **Incremental** (needs a last-modified datetime field), **Partial** (Ingestion API partial updates); availability depends on connector. Schedules hourly/daily/weekly/monthly, UTC.
- CRM connector: incremental about every 10 min (batch mode ~10–15 min); optional **streaming mode** for near real time; periodic full refresh is OFF by default on new streams. **Starter bundles** (Sales, Service) give prebuilt streams + DMO mappings.
- Ingestion API: **Streaming** (JSON micro-batches, ≤200 KB/request, processed async ~every 3 min, partial updates) vs **Bulk** (CSV jobs, files ≤150 MB, ≤100 files/job, full replace). Requires an Ingestion API connector + schema (YAML/OpenAPI) + connected app.
- **BigQuery**: connector supports ingestion data streams AND zero-copy **query federation** (GA, commercial). Auth: service account **JSON private key** or **Workload Identity Federation (Salesforce IDP)**. Least-privilege roles: **BigQuery Metadata Viewer, BigQuery Job User, BigQuery Data Viewer, BigQuery Read Session User**. Stream needs primary key + record-modified datetime for incremental. Federation "Large Result Set" option needs extra perms (create tables/datasets, Storage Object User on a GCS bucket) and a dataset `sf_temp_dataset` in same region. **Acceleration** caches federated results in a DLO. **Data share out** to BigQuery via Data Share Target (Analytics Hub / "BigQuery sharing") — shares DLOs, DMOs, CIs as live views. Some docs disagree on BigQuery batch details → "validate connector options in your org".
- **Snowflake**: connector is zero-copy only — **Query Federation, File Federation (Iceberg via Open Catalog/Polaris; Iceberg V1, no views), Data Share** (Data 360 → Snowflake). No batch ingestion connector. Auth: **key-pair** or **Salesforce IDP/OIDC**; password auth deprecated by Snowflake. Needs USAGE on warehouse/db/schema + SELECT.
- **Databricks**: **Query federation** (SQL warehouse host + HTTP path; service principal client ID/secret, PAT, or Salesforce IDP), **File federation** (Unity Catalog Iceberg REST endpoint; Hive Metastore unsupported), **Data share** to Databricks (UC connection type "Salesforce Data 360 File Sharing"; DBR 16.3+ or Pro/Serverless SQL warehouse).
- Zero Copy Partner Network: announced 25 Apr 2024 (AWS, Databricks, Google Cloud, Snowflake, Microsoft; IBM later). Federation availability depends on licence/edition, region and connector — validate in Setup and with Salesforce account team. Federated queries consume credits and push compute to the source.
- Data spaces: partition data/metadata/processes by brand/region/BU; one **default** data space (renamable, not deletable); count depends on licence (standard includes 1; extra via add-on).
- Data transforms: **Batch** (visual, multi-DLO joins/aggregates/append/filter/formulas, scheduled, writes to DLOs) vs **Streaming** (single SQL statement, continuous, DLO→DLO).
- Identity resolution: match methods **Exact** (case-insensitive), **Exact Normalized** (email/phone/address formatting; first-name case), **Fuzzy** (AI model, High/Medium/Low precision; any text field since 2024 — up to 2 fuzzy fields besides first name per rule, 6 per ruleset; not on Account fields). Real-time matching uses only Exact/Exact Normalized. **Party Identification** match requires Identification Number + Name + Type to match exactly; blanks never match. Reconciliation: **Last Updated** (needs last-modified mapped), **Most Frequent**, **Source Priority** — per object, overridable per field; source data never changed. Limits (Data 360): 10 match rules/ruleset, 5 rulesets per primary DMO per data space (older docs say 2 — validate). Scheduled runs at most once daily; ≤4 runs per 24h incl. manual; Developer orgs manual only. Rulesets for Individual, Account (→ Unified Account), Lead, Household. Ruleset ID ≤4 chars, immutable, embedded in object names. With no ID: `UnifiedIndividual__dlm`, `IndividualIdentityLink__dlm`. With ID, names like `UnifiedssotIndividualAm36__dlm` / `UnifiedLinkssotIndividualAm36__dlm` — **check the Data Model tab**. In this guide we use ruleset ID `AM36` and write objects as `UnifiedssotIndividualAm36__dlm` and `UnifiedLinkssotIndividualAm36__dlm` with a note to confirm.
- Calculated Insights: SQL builder and visual Insight Builder; schedules 1/6/12/24 h or manual; runs >2 h may be terminated; ≤10 dimensions, ≤50 measures; ~300 CIs/org; every measure must be an aggregate and GROUP BY must include all dimensions; subqueries allowed in WHERE/JOIN; currency measures may need `TRY_CONVERT_CURRENCY` in multi-currency orgs. Window-function support is NOT confirmed → do not use window functions in CI SQL; teach them in BigQuery SQL only. Output object `__cio`; dimension/measure aliases end in `__c`.
- **Streaming insights**: engagement data only, `WINDOW` aggregate with `window.start`/`window.end`, window 1 min–24 h, ≤5 measures (COUNT/SUM only), not usable in segmentation/activation — used to trigger Data Actions.
- SQL dialect: "Data 360 SQL" is the **Hyper** engine dialect (shared reference with Tableau Hyper); unquoted identifiers lower-cased; Query API v3 current. NOT Trino, NOT BigQuery Standard SQL.
- Segmentation: types **Standard, Waterfall, Dynamic, Real-time**. Standard publish every 12 or 24 h (≤2 scheduled/day). **Rapid Publish** every 1 or 4 h, last 7 days of engagement only, to MCE and cloud file storage only. Real-time segments: built on real-time data graph, limited features. Segment On = Unified Individual typically, or any profile DMO e.g. Unified Account. **Einstein Segment Creation** = natural-language draft.
- Activation targets: Marketing Cloud Engagement (MCE), Marketing Cloud Personalization, file storage (Amazon S3, SFTP, Google Cloud Storage, Azure Blob), ad platforms (Google Ads, Meta, LinkedIn, Amazon Ads; others via AppExchange), Data 360 / Salesforce org targets. MCE activation lands as a **Shared Data Extension**; recommend one BU per target; **Subscriber Key comes from the Party field of the activated contact point** (contact point selection/sort), BU filtering via Affiliation DMO.
- **Data Actions** targets: **Salesforce Platform Event** (standard event `DataObjectDataChgEvent`, consumed by a platform-event-triggered Flow or Apex), **Webhook** (HMAC secret), **Marketing Cloud Engagement** (Journey Builder API events / transactional sends), **Amazon Kinesis**. Triggered by changes on DMO/DLO records, streaming events or streaming insights, filtered by conditions; payload can be enriched with related attributes. Data actions do NOT write CRM records themselves — Flow/Apex does.
- Enrichments: **Related list enrichments** (DMO records on Account/Contact/Lead pages) and **Copy field enrichments** (Unified Individual/Account fields or single-dimension CI values copied into CRM fields; batch).
- Marketing Cloud **Next** = built natively on Salesforce Platform with Data 360 as data layer + Agentforce; uses Data 360 segments and Flow for orchestration; consent checked per contact point at send. Marketing Cloud **Engagement** = separate platform (Data Extensions, Journey Builder, Automation Studio, Email Studio, SQL Query Activities), connected via Marketing Cloud Connect; activation from Data 360 into Shared DEs. Engagement now sold as Engagement+ (includes Next access). Never treat them as interchangeable.
- Agentforce: Atlas Reasoning Engine; agents built from **topics** (with instructions) and **actions** (Flow, Apex, prompt templates, standard actions); grounding via **Prompt Builder** templates, **Data 360 search index + retriever** (RAG; vector/hybrid; Agentforce Data Library), **data graphs** for structured profile context; **Einstein Trust Layer** (zero data retention with LLM providers, toxicity detection, secure retrieval, dynamic grounding, audit). Agents run with user/agent-user permissions.
- Consent DMOs: Contact Point Consent, Data Use Purpose, Data Use Legal Basis, Engagement Channel Type Consent, Communication Subscription Consent, Privacy Consent Log. Consent is tied to the contact point.
- Limits differ between docs pages → always say "check the current Data 360 Limits and Guidelines page".

### Official reference URLs (use these exact URLs)
- What is Data 360: https://www.salesforce.com/data/guide/
- Exam guide: https://help.salesforce.com/s/articleView?id=005298940&language=en_US&type=1
- Exam trail: https://trailhead.salesforce.com/content/learn/trails/prepare-for-your-salesforce-data-360-consultant-exam
- BigQuery connection setup: https://developer.salesforce.com/docs/data/data-cloud-int/guide/c360-a-set-up-bigquery-connection.html
- BigQuery connector: https://developer.salesforce.com/docs/data/data-cloud-int/guide/c360-a-bigquery-connector.html
- BigQuery data stream: https://developer.salesforce.com/docs/data/data-cloud-int/guide/c360-a-create-bigquery-data-stream.html
- BigQuery data share target: https://help.salesforce.com/s/articleView?id=data.c360_a_create_data_share_target_google_bq.htm&language=en_US&type=5
- Google — Data 360 in BigQuery: https://docs.cloud.google.com/bigquery/docs/salesforce-quickstart
- Snowflake connector: https://developer.salesforce.com/docs/data/data-cloud-int/guide/c360-a-snowflake-connector.html
- Snowflake query federation: https://developer.salesforce.com/docs/data/data-cloud-int/guide/c360-a-set-up-data-federation-snowflake-connection.html
- Snowflake file federation: https://developer.salesforce.com/docs/data/data-cloud-int/guide/c360-a-set-up-snowflake-file-federation-connection.html
- Databricks file federation: https://developer.salesforce.com/docs/data/data-cloud-int/guide/c360-a-set-up-databricks-file-federation-connection.html
- Databricks IDP federation policy: https://developer.salesforce.com/docs/data/data-cloud-int/guide/c360-a-set-up-idp-federation-policy.html
- Databricks data share target: https://help.salesforce.com/s/articleView?id=data.c360_a_create_data_share_target_databricks.htm&language=en_US&type=5
- Databricks docs — Data 360 file sharing: https://docs.databricks.com/aws/en/query-federation/salesforce-data-cloud-file-sharing
- Data stream settings/refresh: https://help.salesforce.com/s/articleView?language=en_US&id=data.c360_a_data_stream_edit_settings.htm&type=5
- Create ingestion data stream (categories): https://developer.salesforce.com/docs/data/data-cloud-int/guide/c360-a-create-ingestion-data-stream.html
- CRM connector streaming: https://help.salesforce.com/s/articleView?id=data.c360_a_crm_connector_streaming.htm&language=en_US&type=5
- Ingestion API bulk: https://developer.salesforce.com/docs/data/data-cloud-int/references/data-cloud-ingestionapi-ref/c360-a-api-bulk-ingestion.html
- Object model (__dlo/__dlm): https://developer.salesforce.com/docs/data/data-cloud-dev/guide/dc-object-model.html
- Limits & guidelines: https://help.salesforce.com/s/articleView?language=en_US&id=sf.c360_a_limits_and_guidelines.htm
- Match methods: https://help.salesforce.com/s/articleView?language=en_US&id=data.c360_a_match_rules_criteria_fuzzy_normalized.htm&type=5
- Reconciliation rules: https://help.salesforce.com/s/articleView?id=sf.c360_a_reconciliation_rules.htm&language=en_US&type=5
- Party Identification IR: https://help.salesforce.com/s/articleView?id=005317085&language=en_US&type=1
- Unified & link objects: https://help.salesforce.com/s/articleView?id=data.c360_a_identity_resolution_data_modeling_unified_and_link_objects.htm&language=en_US&type=5
- Streaming insights SQL: https://help.salesforce.com/s/articleView?id=data.c360_a_create_a_streaming_insight_using_sql.htm&language=en_US
- Data 360 SQL reference: https://developer.salesforce.com/docs/data/data-cloud-query-guide/references/dc-sql-reference/syntax.html
- Batch transforms: https://help.salesforce.com/s/articleView?language=en_US&id=data.c360_a_batch_transform_overview.htm&type=5
- Publish segment: https://help.salesforce.com/s/articleView?id=sf.c360_a_publish_segment.htm&language=en_US
- Activation targets: https://help.salesforce.com/s/articleView?language=en_US&id=data.c360_a_activation_targets.htm&type=5
- MCE activation & Subscriber Key: https://help.salesforce.com/s/articleView?id=000396882&language=en_US&type=1
- Data action targets: https://help.salesforce.com/s/articleView?id=data.c360_a_data_action_target_in_customer_data_platform.htm&language=en_US&type=5
- Enrichments: https://help.salesforce.com/s/articleView?language=en_US&id=data.c360_a_enrich_your_org_with_data_and_insights.htm&type=5
- Contact Point Consent DMO: https://developer.salesforce.com/docs/data/data-cloud-dmo-mapping/guide/c360dm-contact-point-consent-dmo.html
- MC Next vs Engagement (Trailhead): https://trailhead.salesforce.com/content/learn/modules/marketing-cloud-next-for-marketing-cloud-engagement-foundations/get-to-know-marketing-cloud-next-with-marketing-cloud-engagement
- Agentforce + Data 360 (Trailhead): https://trailhead.salesforce.com/content/learn/modules/data-cloud-powered-agentforce/enable-trusted-agents-with-data-cloud
- Zero Copy Partner Network: https://www.salesforce.com/news/press-releases/2024/04/25/zero-copy-partner-network/
- Google BigQuery docs: https://cloud.google.com/bigquery/docs · IAM roles: https://cloud.google.com/bigquery/docs/access-control
- Snowflake docs: https://docs.snowflake.com · Databricks docs: https://docs.databricks.com
- Platform events: https://developer.salesforce.com/docs/atlas.en-us.platform_events.meta/platform_events/platform_events_intro.htm

Put a short "Official references" list (`<ul>` of links) at the end of each chapter, picking relevant URLs above.

## 3. Asset Management 360 — canonical project data (never change these numbers)

As-of date for all calculations: **2026-12-01**. Currency EUR. Company: fictional European asset manager "Meridian Crest Capital" (MCC). Data is synthetic (Python Faker). Emails use `example.com`/`example.eu` domains.

### BigQuery: project `am360-demo`, dataset `am360_raw` (region `EU`)

| # | Table | PK | Key columns |
|---|---|---|---|
| 1 | `investors` | `investor_id` STRING `INV-000123` | investor_type STRING (INDIVIDUAL/INSTITUTIONAL), first_name, last_name, organization_name, legal_entity_identifier (LEI, institutional only), email, phone, country_code (ISO-3166 alpha-2), city, date_of_birth DATE, kyc_status (VERIFIED/PENDING/EXPIRED), risk_profile (CONSERVATIVE/BALANCED/GROWTH), relationship_manager_email, created_at TIMESTAMP, updated_at TIMESTAMP |
| 2 | `funds` | `fund_id` STRING | fund_name, asset_class (PRIVATE_EQUITY/INFRASTRUCTURE/REAL_ESTATE/PRIVATE_CREDIT), currency, vintage_year INT64, inception_date DATE, maturity_date DATE, target_size NUMERIC, fund_status (OPEN/CLOSED/LIQUIDATING), updated_at |
| 3 | `commitments` | `commitment_id` | investor_id FK, fund_id FK, commitment_amount NUMERIC, currency, commitment_date DATE, commitment_status (ACTIVE/FULFILLED/CANCELLED), maturity_date DATE, updated_at |
| 4 | `transactions` | `transaction_id` | commitment_id FK, investor_id FK, fund_id FK, transaction_type (CAPITAL_CALL/SUBSCRIPTION/DISTRIBUTION/REDEMPTION/REVERSAL), amount NUMERIC (always positive), currency, transaction_date DATE, transaction_status (SETTLED/PENDING/FAILED), reverses_transaction_id (nullable), updated_at |
| 5 | `opportunities` | `opportunity_id` | investor_id FK, fund_id FK, opportunity_name, stage (PROSPECTING/DUE_DILIGENCE/PROPOSAL/NEGOTIATION/CLOSED_WON/CLOSED_LOST), amount, currency, close_date, is_closed BOOL, owner_email, updated_at |
| 6 | `campaigns` | `campaign_id` | campaign_name, campaign_type (EMAIL/WEBINAR/EVENT), fund_id FK nullable, start_date, end_date, campaign_status, updated_at |
| 7 | `engagements` | `engagement_id` | investor_id FK, campaign_id FK, engagement_type (EMAIL_SENT/EMAIL_OPEN/EMAIL_CLICK/WEBINAR_REGISTERED/WEBINAR_ATTENDED/UNSUBSCRIBE), engagement_timestamp TIMESTAMP (event time), email_address, channel |
| 8 | `investor_service_history` | `case_id` | investor_id FK, case_number, subject, category (STATEMENT_QUERY/COMPLAINT/KYC_UPDATE/REDEMPTION_REQUEST), priority (LOW/MEDIUM/HIGH/CRITICAL), case_status (NEW/IN_PROGRESS/ESCALATED/CLOSED), opened_at TIMESTAMP, closed_at TIMESTAMP nullable, channel, updated_at |

Relationships: investors 1–N commitments, funds 1–N commitments (commitments = the M:N bridge between investors and funds); commitments 1–N transactions; investors 1–N opportunities/engagements/cases; campaigns 1–N engagements; funds 1–N campaigns (optional).

**Source-of-record decision (important, state it consistently):** In production, Opportunities live in **Sales Cloud**, cases in **Service Cloud**, campaigns/engagement in **Marketing Cloud**, all ingested via their connectors. The BigQuery tables 5–8 are synthetic stand-ins so a learner without Sales/Service/MC orgs can do the full lab ("Option B: BigQuery-only lab"). "Option A: full stack" ingests 5–8 from the Salesforce connectors instead. Never ingest both copies into the same unified profile without deduplicating (double counting risk).

Institutional vs individual: use two BigQuery **views** `v_investor_individuals` and `v_investor_institutions` (filter on investor_type) → two data streams → Individual (+contact points, Party Identification) vs Account DMO (+ Party Identification for LEI). Contacts of institutions (e.g. Anna Weber) are Individuals related to the Account (Account Contact relationship); never match an Individual to an Account; don't use shared mailboxes/switchboard numbers as match keys.

### Data Cloud model (names to use)
Standard: `ssot__Individual__dlm`, `ssot__ContactPointEmail__dlm`, `ssot__ContactPointPhone__dlm`, `ssot__PartyIdentification__dlm`, `ssot__Account__dlm`, `ssot__Opportunity__dlm`, `ssot__Case__dlm`, `ssot__Campaign__dlm`, `ssot__EmailEngagement__dlm` (email sends/opens/clicks from MC). Custom: `Fund__dlm`, `Investment_Commitment__dlm`, `Investment_Transaction__dlm`, `Webinar_Engagement__dlm` (Engagement category, for BigQuery webinar events); in Option B the BigQuery engagements table maps to custom `Investor_Engagement__dlm` (Engagement category). Custom field examples: `Investor_Id__c`, `Fund_Id__c`, `Commitment_Amount__c`, `Transaction_Type__c`, `Amount__c`, `Transaction_Status__c`, `Transaction_Date__c`, `Maturity_Date__c`, `Asset_Class__c`, `Engagement_Type__c`, `Engagement_Timestamp__c`. DLOs: `am360_investors__dlo`, `am360_funds__dlo`, … (pattern; confirm in org). Unified objects: `UnifiedssotIndividualAm36__dlm`, `UnifiedLinkssotIndividualAm36__dlm` (ruleset ID AM36; confirm names in Data Model tab). Link join pattern: `link.SourceRecordId__c = <source party id>` and `link.UnifiedRecordId__c = unified.ssot__Id__c`.

### Cast (as of 2026-12-01)

**John Smith** — individual, Dublin, IE.
- BigQuery: investor_id `INV-000123`, email `John.Smith@Example.com`, phone `+353 1 555 0123`, first_name John.
- Sales Cloud: Contact `003Wx000004JsMiAAK`, Account (Person-style household account "John Smith"), email `john.smith@example.com`, phone `01 555 0123` (local format), FirstName "John". Relationship manager: Priya Nair (`priya.nair@meridiancrest.example`).
- Marketing Cloud Engagement: Subscriber Key `MC-SK-104577` (legacy key — teaching point: best practice is Subscriber Key = CRM Contact ID), email `john.smith@example.com`, first name "Jon" (typo → fuzzy first-name matching demo).
- Commitments (total **€2,000,000**, 3 funds, all ACTIVE):
  - `CMT-0451` → `FND-PE-01` Aurora Private Equity Fund III (PRIVATE_EQUITY, maturity 2031-06-30): €1,000,000
  - `CMT-0452` → `FND-INF-02` Northbridge Infrastructure Fund II (INFRASTRUCTURE, maturity 2033-12-31): €600,000
  - `CMT-0453` → `FND-RE-03` Meridian Real Estate Income Fund (REAL_ESTATE, maturity **2027-03-15**): €400,000
- Transactions:
  | id | type | fund | amount | date | status | note |
  |---|---|---|---|---|---|---|
  | TXN-9001 | CAPITAL_CALL | PE-01 | 400,000 | 2025-02-14 | SETTLED | |
  | TXN-9002 | CAPITAL_CALL | PE-01 | 250,000 | 2025-09-10 | SETTLED | |
  | TXN-9003 | CAPITAL_CALL | INF-02 | 300,000 | 2025-04-02 | SETTLED | |
  | TXN-9004 | SUBSCRIPTION | RE-03 | 400,000 | 2024-11-20 | SETTLED | |
  | TXN-9005 | CAPITAL_CALL | INF-02 | 100,000 | 2026-03-05 | SETTLED | booked in error |
  | TXN-9006 | REVERSAL | INF-02 | 100,000 | 2026-03-09 | SETTLED | reverses TXN-9005 |
  | TXN-9007 | CAPITAL_CALL | PE-01 | 150,000 | 2026-11-25 | PENDING | excluded until settled |
  | TXN-9008 | REDEMPTION | RE-03 | 50,000 | 2026-08-18 | SETTLED | withdrawal |
  | TXN-9009 | DISTRIBUTION | PE-01 | 80,000 | 2026-06-30 | SETTLED | reported separately |
- Metric definitions & John's values:
  - Gross settled contributions (CAPITAL_CALL+SUBSCRIPTION, SETTLED) = **€1,450,000**
  - Paid-in capital = contributions − reversals = **€1,350,000**
  - **Net Invested Amount** = contributions − reversals − redemptions (SETTLED only) = **€1,300,000**
  - Total distributions = **€80,000** (not subtracted from net invested; shown separately). Pending €150,000 excluded.
  - Unfunded commitment = commitment − paid-in per commitment: PE 350,000 + INF 300,000 + RE 0 = **€650,000**
  - Number of funds = **3**; distinct asset classes = **3**
  - Fund Diversification Score = 1 − HHI of commitment shares (0.5, 0.3, 0.2): HHI 0.38 → **0.62**
  - Active opportunity: `OPP-7781` "Aurora PE Fund IV – Top-up", fund FND-PE-04 (planned), stage PROPOSAL, **€500,000**, close 2027-01-31 (plus an old CLOSED_WON opp, excluded). Total Active Opportunity Value = **€500,000**
  - Engagement score (last 90 days, i.e. since 2026-09-02): EMAIL_OPEN 1, EMAIL_CLICK 3, WEBINAR_REGISTERED 5, WEBINAR_ATTENDED 10, UNSUBSCRIBE −10, EMAIL_SENT 0. John: 6 opens + 4 clicks + 1 registered + 1 attended = 6+12+5+10 = **33**. Last engagement 2026-11-27.
  - Open service cases = **1**: `CS-00001234` "Q3 capital account statement discrepancy", STATEMENT_QUERY, priority **HIGH**, status ESCALATED, opened 2026-11-12 (plus one CLOSED case from 2026-02).
  - Investor Risk Indicator (relationship/service risk, NOT investment risk or suitability): +2 open HIGH/CRITICAL case, +2 no engagement 90d, +1 settled redemption in last 180 days, +1 KYC not VERIFIED. Bands 0–1 LOW, 2–3 MEDIUM, ≥4 HIGH. John: 2 + 1 = **3 → MEDIUM**.
  - Upcoming fund maturity: nearest maturity of an ACTIVE commitment = 2027-03-15, **104 days** → within 120 days.
  - Investor Lifetime Value: no fee/revenue data in source → a revenue LTV is NOT defensible. Provide "Lifetime Committed Capital" = **€2,000,000** and an *optional extension* fee-based estimate only if a `management_fee_rate` field is added (illustrative, clearly labelled).

**Other cast** (for segments/actions; values as of 2026-12-01):
| Investor | Type | Country | Total commitment | Funds | Net invested | Active opp | Eng. score (90d) | Last engagement | Open cases | Nearest maturity |
|---|---|---|---|---|---|---|---|---|---|---|
| INV-000123 John Smith | Individual | IE | €2,000,000 | 3 | €1,300,000 | €500,000 (PROPOSAL) | 33 | 2026-11-27 | 1 HIGH | 2027-03-15 (104 d) |
| INV-000207 Maria Rossi | Individual | IT | €750,000 | 1 (INF-02) | €450,000 | none | 0 | 2026-07-14 (140 d ago) | 0 | 2033-12-31 |
| INV-000318 Lukas Becker | Individual | DE | €1,200,000 | 4 (PE-01, INF-02, RE-03, PC-05) | €980,000 | none | 12 | 2026-11-03 | 0 | 2027-03-15 (104 d) |
| INV-000452 Nordlicht Pensionskasse AG | Institutional (LEI 5299000NORDLICHT0042 — synthetic) | DE | €25,000,000 | 3 (PE-01, INF-02, PC-05) | €17,500,000 | none | 18 (via contact Anna Weber, CIO, anna.weber@nordlicht-pk.example) | 2026-11-20 | 1 CRITICAL (`CS-00001302` "Capital call notice not received", ESCALATED) | 2029-09-30 |
| INV-000509 Sophie Martin | Individual | FR | €300,000 | 1 (PC-05) | €300,000 | €900,000 (NEGOTIATION) | 41 | 2026-11-29 | 0 | 2029-09-30 |
Fund `FND-PC-05` Helios Private Credit Fund I, PRIVATE_CREDIT, maturity 2029-09-30.

Segment expected members:
1. High-Value (total commitment ≥ €1M): John, Lukas, Nordlicht (Nordlicht only in an Account-based segment / Unified Account; in an Individual segment it appears via contact Anna Weber only if you model it so — explain).
2. High-Potential (score ≥30 AND active opp): John (33), Sophie (41).
3. Dormant (no engagement in 90 days): Maria.
4. Diversified (≥3 funds): John (3), Lukas (4), Nordlicht (3).
5. Service-Risk (unresolved HIGH/CRITICAL case): John (HIGH), Nordlicht (CRITICAL).
6. Maturity Candidates (maturity within 120 days): John, Lukas.

Data Actions:
1. High-value investor identified → RM follow-up Task (via Platform Event → Flow). Fires for John, Lukas (and Nordlicht via account model).
2. High-value + unresolved CRITICAL case → service escalation. Fires for **Nordlicht** only; John's case is HIGH → does NOT fire (test case: escalate John's case to CRITICAL → fires).
3. Active opportunity ≥ €500,000 → sales follow-up. Fires for John (€500k, inclusive) and Sophie (€900k).

Agent: "Investor Intelligence Agent" for relationship managers (internal, not client-facing). Must refuse investment recommendations / suitability advice and route to a human/compliance.

LWC: `investor360Dashboard` on Contact/Account record page, Apex controller querying Data 360 via `ConnectApi.CdpQuery` (illustrative; validate API in org) or using Copy Field enrichments / related list enrichments as simpler option.

## 4. Honesty rules
- Distinguish **theoretical knowledge, lab experience, production experience**. The BigQuery project is lab work. Snowflake/Databricks are taught conceptually: candidates must say "I understand the integration patterns; my hands-on implementation was with BigQuery."
- Never claim zero copy is available in every org. Never imply Data Actions write arbitrary CRM records. Never conflate MCE with MC Next.
- Label every Data 360 SQL block "illustrative — validate in org"; BigQuery SQL blocks are `data-lang="bigquery sql"`.

## 5. Chapter list & ownership (ids)
| file | id | group | num | title | owns |
|---|---|---|---|---|---|
| 00-home | home | Start | — | Start here | overview, JD map, how to use, John Smith profile card |
| 01-l1 | l1 | Levels | L1 | Fundamentals | beginner concepts |
| 02-l2 | l2 | Levels | L2 | Architecture & Components | master architecture diagram, each component |
| 03-l3 | l3 | Levels | L3 | Data Streams & Ingestion | ingestion, BigQuery connection, zero copy |
| 04-l4 | l4 | Levels | L4 | Data Modelling & Harmonization | 8-table schema, mapping matrix |
| 05-l5 | l5 | Levels | L5 | Identity Resolution | |
| 06-l6 | l6 | Levels | L6 | SQL & Calculated Insights | SQL basics + 10 metrics |
| 07-l7 | l7 | Levels | L7 | Segmentation & Activation | 6 segments, MCE activation |
| 08-l8 | l8 | Levels | L8 | Data Actions & Events | 3 data actions |
| 09-l9 | l9 | Levels | L9 | Salesforce & Platform Integrations | Sales, Service, MC, Agentforce, BigQuery/Snowflake/Databricks comparison |
| 10-l10 | l10 | Levels | L10 | Business Analysis | BRD + TSD |
| 11-l11 | l11 | Levels | L11 | End-to-End Implementation | 22 steps, LWC |
| 12-l12 | l12 | Levels | L12 | Advanced Architecture & Troubleshooting | |
| 20-sql | sqlx | Practice | P1 | SQL Exercises | 30+ exercises |
| 21-labs | labs | Practice | P2 | Hands-on Labs | 15 labs |
| 30-qbank | qbank | Interview | I1 | Question Bank | renders JSON |
| 31-scen | scenarios | Interview | I2 | Scenario Challenges | renders JSON |
| 32-mock | mock | Interview | I3 | Mock Interview | 7 rounds |
| 40-plan | roadmap | Plan | R1 | 8-Week Roadmap | |
| 41-assess | assess | Plan | R2 | Readiness Assessment | final assessment + self-assessment matrix |
| 50-refs | refs | Plan | R3 | References & Glossary | |

## 6. Question bank JSON format (`guide/data/qbank-*.json`)
Array of objects: `{"id":"B01","level":"beginner|intermediate|advanced|expert|troubleshooting","topic":"<one of topics>","q":"…","a":"<HTML allowed: <p>, <ul>, <code>, <b>>","simple":"…","example":"…(AM360)","points":["…"],"followups":["…"]}`.
Topics (use exactly): `Data 360 fundamentals`, `Architecture`, `Data streams & ingestion`, `Zero copy & federation`, `Data modelling & harmonization`, `Identity resolution`, `Calculated insights`, `SQL`, `Segmentation & activation`, `Data actions`, `Sales & Service Cloud`, `Marketing Cloud`, `Agentforce`, `Snowflake, Databricks & BigQuery`, `Business analysis`, `Security & governance`, `Certification & career`, `Other Salesforce tools`.
Scenario JSON (`guide/data/scenarios.json`): `{"title","area","situation","testing","answer"(HTML),"pitfalls":[…],"followups":[…]}`.
