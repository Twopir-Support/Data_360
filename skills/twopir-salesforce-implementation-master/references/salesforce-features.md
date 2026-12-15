# Salesforce feature catalogue

Use this to map use cases to products. It is a starting point, not a source of truth. Product names, packaging, editions, limits and licences change often, so verify each claim you rely on against official Salesforce documentation and link it. Where a capability depends on edition or licence, mark it To Be Validated.

For each product: **Purpose** · **Typical use cases** · **Architecture components** · **Deployment notes** · **Caveats**.

## Sales Cloud
- Purpose: manage accounts, contacts, leads and opportunities; forecast and sell.
- Use cases: lead-to-cash pipeline, account/partner 360 on CRM data, forecasting, territory and team selling, activity capture, guided selling.
- Components: standard objects, record types, paths, Lightning pages, Flows, validation rules, reports and dashboards, forecasting, Einstein features (licence-dependent).
- Deployment: standard metadata (Metadata API, Salesforce CLI, Copado).
- Caveats: CPQ/quoting sits in Revenue Cloud (separate licence).

## Service Cloud
- Purpose: customer service across channels.
- Use cases: case management, omni-channel routing, knowledge, entitlements and SLAs (milestones), service console, self-service with Experience Cloud, contact centre.
- Components: Case, Omni-Channel, Knowledge, Entitlements, Messaging, Service Console, Flows, macros.
- Deployment: mostly metadata. Channel and telephony configuration is often environment-specific.
- Caveats: Field Service and contact-centre telephony are separate products or licences.

## Agentforce
- Purpose: AI agents for employees and customers.
- Use cases: employee assistant (summaries, next steps, drafting), customer self-service agent, service agent deflection, SDR agent, agent in Slack or Teams (verify channel support).
- Components: agents, topics, actions (Flows, Apex invocable actions, prompt templates, standard actions), grounding on CRM and Data 360 data, Einstein Trust Layer, Agentforce Builder, Testing Center.
- Deployment: agent and prompt metadata support varies by API version; plan activation and testing in each org.
- Caveats: consumption-based pricing (credits/conversations; verify). Agent answers must respect user access: design explicit access checks in actions. Test with Testing Center in a sandbox.

## Data 360 (formerly Data Cloud)
- Purpose: unify data from many systems into profiles, insights and segments, and act on them.
- Use cases: customer/partner 360, identity resolution across systems, calculated scores, real-time signals, segmentation and activation, CRM enrichment, grounding for agents, Zero Copy with Snowflake, Databricks or BigQuery (verify supported platforms).
- Components: data streams, DLO and DMO mapping, identity resolution rulesets, calculated and streaming insights, segments, activations, data actions, Copy Field and Related List enrichment, data graphs, data spaces, Ingestion API.
- Deployment: Data 360 configuration moves in **data kits** (in dependency order), then needs activation and runs in the target org (streams activated, identity resolution run).
- Caveats: Apex access to Data 360 data runs in system mode, so record sharing is not applied. Insight types have different rules (verify streaming windows, and that segments can't use streaming insights). Usage is credit-based.

## Marketing Cloud (Next, Engagement, Account Engagement)
- Purpose: marketing journeys, email, SMS and campaigns.
- Use cases: nurture journeys, event and webinar follow-up, segment activation from Data 360, engagement signals back into CRM, B2B lead scoring (Account Engagement).
- Components: depends on the product. Marketing Cloud Next is built on the Salesforce platform and Data 360 (verify current scope); Marketing Cloud Engagement uses Journey Builder and Email Studio; Account Engagement (formerly Pardot) focuses on B2B.
- Deployment: much marketing configuration is not standard metadata. Treat it as environment configuration with documented steps.
- Caveats: confirm which marketing product the client actually has; names and capabilities differ.

## Slack
- Purpose: collaboration where work happens.
- Use cases: deal or case swarming channels, alerts from Flows, approvals, Agentforce in Slack, record previews and actions.
- Components: Salesforce for Slack integration, Slack Workflow Builder, Flow Slack actions, Slack apps, channels.
- Deployment: Slack workspace configuration is outside Salesforce metadata. Document it per environment.
- Caveats: needs workspace admin approval and data governance review.

## Tableau Next and analytics
- Purpose: analytics and dashboards. Tableau Next is Salesforce's agentic analytics built on Data 360 (verify current scope and licensing); CRM Analytics and standard reports/dashboards are alternatives.
- Use cases: management dashboards, performance trends, pipeline funnels, KPI monitoring.
- Components: semantic models, dashboards and visualisations, metrics; or standard reports and dashboards.
- Caveats: start with standard reports where enough. Justify Tableau Next or CRM Analytics by need and licence.

## Experience Cloud
- Partner or customer portals, self-service, communities. Mind sharing sets and guest-user security.

## Industry clouds
- Financial Services Cloud, Health Cloud, Manufacturing Cloud, Nonprofit Cloud, Public Sector, Education Cloud and others. They provide industry data models and features.
- Recommend one only with evidence. Check whether the client already has one; the data model affects every artifact.

## MuleSoft and integration
- API-led integration for complex or many systems. Alternatives: platform events, Change Data Capture, External Services, Named Credentials, Data 360 connectors.

## Platform (always available)
- Flows, Apex, LWC, permission sets and custom permissions, Shield (encryption, event monitoring, field audit trail; licence), sandboxes, DevOps Center, Salesforce CLI.
