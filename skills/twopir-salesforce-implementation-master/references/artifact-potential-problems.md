# Artifact: Potential Problems (implementation issues register)

Title: `<Client> · Potential Implementation Issues & Challenges`. Names the issues most likely to hurt this implementation, in plain language, grounded in the documents and official Salesforce documentation. Never invents defects.

## Choosing issues (default 15)
- Cover every use case and every stage of the solution flow. Default stages: Source data → Connect/integrate → Unify → Insights/logic → Act/automate → People (UI, agent, dashboards, Slack) → Across everything (security, licences, deployment). Adjust stages to the selected features.
- Distinct issues only: merge overlaps and record the merges.
- Type: Potential issue or Design finding. "Occurred" is 0 unless there is evidence.
- Validate each platform claim against official docs and link it.
- List items deliberately left out and why.
- Read-only: never modify Requirements, Architecture or Demo.

## Fields per issue
id (PI-nn) · title · plain one-sentence summary · use cases · area · stage · severity · likelihood · category (Discovery/Build/Go-live/Run) · type · refs (UC-, AD-, INT-, R-, BR-) · where the demo shows or assumes it · what happens · why[] · impact[] · how to spot it[] · how to fix it[] (including the architecture's fallback) · how to verify[] · docs[].

## Page
1. KPIs (total, High severity, design findings, occurred = 0), summary, legend.
2. Where the risk is: severity × likelihood map, stage strip with counts, use-case cards.
3. Issue cards with filters (use case, stage, severity, category, type) and search. Each card opens a drawer (What → Why → Impact → Spot → Fix → Verify, plus refs, evidence, docs), deep-linkable (#PI-05), closed with Escape.
4. The technology in plain words: glossary linked to issues.
5. What is real today and what isn't: evidence, open client questions linked to issues, merge table, items left out.
6. Next steps and version note.

## Report
Link, issue list (ID, title, severity), counts by use case and stage, open questions, a short shareable summary.
