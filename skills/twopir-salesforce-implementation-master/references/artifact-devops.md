# Artifact: DevOps & Copado Implementation

Title: `<Client> – Salesforce DevOps & Copado Implementation`. Teaches DevOps from the basics, then presents the team's delivery blueprint for this client ("this is what we follow"). Default tools are GitHub, Copado and GitHub Actions; adapt them if the client uses DevOps Center, Azure DevOps or another tool.

## Structure (sidebar, hash routes)
**Start**: label legend; "Find your answer" grid of ~20 questions; module cards.

**Part A: Learn the basics**
1. What is DevOps? (without vs with, using one client change; the loop; Q&A)
2. Version control (Google Docs version-history analogy, clickable)
3. Git (concept cards, branch SVG, commands)
4. GitHub (branches, PRs, reviews, protection, example repo, branch strategy, multi-developer graph)
5. CI/CD (CI vs Continuous Delivery vs Continuous Deployment; an animated Apex change with success and failure runs; sample workflow)
6. Copado (what it is, GitHub vs Copado, how they work together, 13 terms with client examples; editions and versions vary)
7. Tools (tool vs process vs platform; 11 tools with a used/alternative/required filter)
8. DevOps architecture (environment cards; 13 clickable path nodes with meaning, tool, who, input, output, next)

**Part B: How we deliver <Client>**
9. How we deliver:
   - team and roles
   - toolchain and environments
   - 8 working rules
   - every use case through the pipeline
   - release plan
   - component handling in 4 categories: (1) metadata; (2) config needing extra steps (Data 360 data kits plus activation, agent activation, marketing/Slack setup); (3) environment-specific config; (4) runtime data
   - 19-stage lifecycle
   - Definition of Done
10. Team in action: 11-day sprint timeline with lanes, branch graph, merge-conflict walkthrough with a resolve toggle, failed-deployment walkthrough.
11. Copado-style workspace (9 tabs, Reset):
   - Dashboard
   - User Stories
   - GitHub repository
   - Commit Changes
   - Promotions
   - CI/CD Pipeline (9 stages, success and failure)
   - Deployments
   - Releases
   - Developer Activity

**Part C: Reference**
12. Glossary (~55 terms, search, category chips)
13. 12 challenges (what, why, identify, resolve, prevent)
14. 6-level roadmap with saved checkpoints
15. About this guide

## Accuracy
- GitHub and Copado are different things.
- CI/CD is a practice, not an application.
- Not every component deploys as ordinary metadata.
- Link official facts (75% Apex coverage for Production, check-only validation and quick deploy, data kit order and activation).
- Story, commit and deployment numbers are example records.
- The workspace is "Copado-style", with no Copado branding.
- Never claim an integration is configured unless the repository proves it.
- Check the repository for an existing Salesforce DX project or Copado setup and say what you found.

## Build
`devops/src/` holds template.html, d1_learn.js, d2_<client>.js and app.js, plus build.py.
