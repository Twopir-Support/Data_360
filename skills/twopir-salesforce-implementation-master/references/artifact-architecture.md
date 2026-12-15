# Artifact: Solution Architecture

Title: `<Client> – Solution Architecture`. Turns the Requirements (or the Step 3 foundation) into a buildable design. Every decision names its alternative and what must be confirmed.

## Labels
Evidence labels, plus build type on every component: Out of the box · Configuration · Custom development.

## Sections (ids a1…a15; include feature sections only for selected features)
1. **Document information**: inputs, mode(s), reviewers, both legends
2. **Architecture decisions**: ~10 ADs: ID · Decision · Why · Alternative considered · Validation needed
3. **Overall solution architecture**: layered SVG (sources → data/integration layer → Salesforce system of action → experience: Lightning pages, LWCs, agent, portal, Slack, analytics → users)
4. **Feature architectures**: one subsection per selected feature:
   - *Data 360*: streams, DLO→DMO mapping, identity rules (MR), insights (CI/SI), segments, activations, enrichment, data graph, data actions, data spaces
   - *Agentforce*: agents, channels, topics, actions (AF, reusing secured Flow/Apex), prompt templates, grounding, guardrails, Testing Center, human review
   - *Service Cloud*: case model, routing, knowledge, entitlements, console
   - *Sales Cloud*: objects, paths, forecasting, automation
   - *Marketing Cloud Next / Engagement / Account Engagement*: journeys, segments, consent, engagement data back to CRM
   - *Slack*: channels, alerts, approvals, agent in Slack, governance
   - *Tableau Next / analytics*: semantic model, dashboards, metrics, or standard reports
   - *Industry cloud / Experience Cloud / MuleSoft* when selected
5. **Integration architecture**: INT table: source, direction, pattern, frequency, volume, auth, error handling, owner; clickable diagram
6. **Data model**: reuse first; only proposed new objects and fields with purpose (no invented API names; descriptive names marked Proposed)
7. **Technical architecture by use case**: tabs, using the template below
8. **UI architecture**: SCR/UI catalogue, Lightning pages plus LWCs, data path, empty/error states, performance
9. **Security architecture**: record/field security, Data 360 and agent access-check pattern, permission sets, encryption/Shield, audit, AI trust layer, industry compliance (SEC IDs)
10. **Licences and consumption**: products, editions, credit drivers; names and sizing To Be Validated with Salesforce
11. **Feasibility, limits, risks and alternatives**: R table with likelihood, impact, mitigation
12. **Build phases, environments and deployment**: Phase 0 foundation, then thin slices. Sandbox strategy. What deploys as metadata, what needs data kits or manual configuration, and post-deployment steps.
13. **Non-functional requirements**: performance, scalability, availability, monitoring
14. **Traceability to requirements**: every key requirement/rule → AD, INT, CI, SCR, AF, SEC; flag gaps
15. **Open questions and readiness**: by owner; readiness verdict

## Per-use-case template
Objective and functionality (cite rules) · Products and capabilities with build type · Data sources and model · Ingestion, transformation and processing · Integrations (INT refs, unmatched-record handling) · UI (SCR/UI refs) · Dependencies, permissions, prerequisites · Standard vs custom components (Component · Where · Build type) · Implementation steps · Workflow diagram.

## Rules
Prefer configuration over code and justify each custom component. Link official docs for every limit relied on.
