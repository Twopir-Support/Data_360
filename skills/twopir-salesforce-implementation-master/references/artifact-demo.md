# Artifact: Demo (clickable sample org) + presentation guide

Titles: `<Client> – Salesforce Demo` and `<Client> demo · learning and presentation guide`. The demo makes a client picture the configured solution. It is always labelled "Demo · sample data, not <Client>'s live Salesforce" on every screen.

## Inputs
Requirements and Architecture (or the foundation), object model, user roles, personas (primary user, manager, one "hero" record that shows every use case), sources to show.

## Contents (all must work)
1. Chrome: banner, global header (search, app launcher, assistant button if Agentforce is selected), app navigation tabs for the selected products.
2. Home: the user's work list (priorities / Next Best Actions / cases), recent records.
3. A record page for every record (hash route per record, e.g. `#account_lakeside`): highlights, path, tabs, the custom components from the architecture in the main column, related lists in the rail.
4. List views with filters, sorting and clickable rows; reports and one manager dashboard.
5. Feature screens for each selected feature:
   - **Data 360 app**: streams, mapping, identity resolution, insights, segments, activations
   - **Agentforce**: docked assistant with topics, grounded answers citing sources, actions with confirmation, out-of-scope refusal
   - **Service console**: cases, routing, knowledge
   - **Slack**: channel view with alerts and actions
   - **Marketing**: journey and segment views
   - **Tableau Next / dashboards**: analytics views
   - **Experience Cloud**: portal pages
6. Guided walkthrough: a presenter bar with each use case as 4–8 steps (navigate, highlight, one-to-two-sentence narration, Prev/Next/exit).
7. Optional behind-the-scenes view: the metadata the architecture lists (classes, LWCs, Flows, prompt templates, agent config).

## Sample data
- Fictional, consistent and coherent (`.example` emails, 555 phones).
- Dashboard totals reconcile with the records.
- Dates are relative to the demo's "today".
- State changes (accept, log, close) update related screens.

## Look
Lightning-inspired styling (white cards, brand blue #0176d3, Agentforce indigo-violet). No Salesforce or client logos or proprietary icon files. Sticky header; main column plus rail; stacks under 1000px.

## Presentation guide
- what the demo is and isn't
- a screen tour
- a talk track per use case
- likely client questions with answers
- a glossary
- a mapping of screens to Requirements and Architecture

## Report
Link(s), walkthrough outline, hero record route, what is sample data versus what comes from the documents.
