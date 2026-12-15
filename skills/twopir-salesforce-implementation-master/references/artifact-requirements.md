# Artifact: Requirements Document (BRD)

Title: `<Client> – Business Requirements Document`. Formal consulting tone. Business language only: no Apex or API names unless the client supplied them.

## Sections (ids s1…s19, each opens with a one-line conclusion)
1. **Document information**: purpose, audience, version, reviewers, mode(s) used, sources, labels legend
2. **Executive summary**: business model, problem, proposed direction, decision needed
3. **Business background**: how the client makes money, channels, users of Salesforce
4. **Current-state process**: lifecycle steps; mark unverified rules
5. **Current business challenges**: 6–8, each a hypothesis with evidence and label
6. **Future-state vision**: target experience inside users' existing tools
7. **Detailed use cases**: UC-01…UC-nn (default 5), using the template below
   **7A. UI and user experience requirements**: screens per use case with clickable HTML mockups (record page, work list, manager dashboard; plus portal, service console, Slack message or agent panel when those features are selected), labelled "Illustrative"
8. **Data requirements**: 12–16 data domains: source, owner, refresh, sensitivity, label
9. **Source system assessment**: card per system: purpose, data, access method, confidence, questions
10. **Salesforce capability requirements**: one subsection per *selected* feature (Sales Cloud, Service Cloud, Agentforce, Data 360, Marketing Cloud Next, Slack, Tableau Next, industry cloud…). Each lists business capabilities, users, value and caveats.
11. **Existing Salesforce capability reuse**: enhance before replacing
12. **Use case × feature matrix**: what each selected feature contributes to each use case
13. **Business metrics and KPIs**: 10–12 measures: definition, source, baseline status, owner
14. **Security, privacy and governance**: access, consent, retention, audit, AI review, industry regulation
15. **Assumptions, dependencies, risks and constraints**: A-, D-, R-, C- tables
16. **Stakeholder questions**: grouped by who answers them
17. **Prioritisation**: score value, feasibility, data readiness, dependency; recommend a thin first slice
18. **Scope and out of scope**
19. **Recommended next steps**: validate → architect → build, with owners
Final block: **Summary for review**: readiness verdict and reviewers.

## Use-case template (every field)
ID · Name · Business objective · Business problem · Primary users · Secondary users · Preconditions · Trigger · Workflow (numbered) · Data required (with sources) · Business rules (UCn-BR-nn) · Contribution of each selected Salesforce feature · Expected outcome · Success metrics · Risks · Open questions · Example scenario (named fictional persona).

## Design
- Pick one strong visual idea for the client and carry it through. For example, a transit map: source systems are lines converging on the platform, feeding the experience, above the customer lifecycle.
- Sticky numbered section rail; light and dark modes; colour-coded label tags.
