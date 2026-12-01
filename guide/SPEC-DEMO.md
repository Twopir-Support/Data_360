# Addendum: visual walkthroughs, diagrams and fast-track content

Read SPEC.md first; everything there still applies (canonical data, verified facts, honesty rules).

## Why recreations, not screenshots
We have no Data 360 org to capture from, can't reuse Salesforce's copyrighted screenshots, and the page can't load external images. So every "screen" is a **schematic recreation** built from the UI kit below, in the guide's own palette, with **no Salesforce logos, brand colours or product chrome**. Each walkthrough must:
- carry `<span class="tag illus">Schematic recreation · labels vary by release</span>` in its head;
- end with `<p class="demo-src">Real screens: <a href="OFFICIAL_URL">official doc / Trailhead page title</a>. Verify field labels in your org.</p>` using a URL from SPEC §2;
- use field labels as they appear in current docs where known; when unsure use a descriptive label and keep it generic (never invent precise-sounding options);
- show John Smith / AM360 values from SPEC §3 so the learner sees the *expected* state, including success toasts, record counts and result rows.

## Walkthrough markup (JS builds chrome, captions, controls automatically)
```html
<div class="demo" id="demo-bq-connection">
  <div class="demo-head"><b>Walkthrough · Create the Google BigQuery connection</b><span class="tag illus">Schematic recreation · labels vary by release</span></div>
  <div class="demo-step" data-path="Data Cloud Setup › Configuration › Other Connectors" data-caption="<b>Open the connectors list.</b> In Data Cloud Setup, open <i>Other Connectors</i> and click <b>New</b>. Connections live in Setup, not in the Data Cloud app.">
    <div class="ui">
      <div class="ui-side"><div class="grp">Configuration</div><span>Salesforce CRM</span><span>Marketing Cloud</span><span class="on">Other Connectors</span><span>Ingestion API</span><div class="grp">Data Management</div><span>Data Spaces</span></div>
      <div class="ui-main">
        <div class="ui-h">Other Connectors <span class="ui-btn primary hl" data-n="1">New</span></div>
        <table class="ui-table"><thead><tr><th>Connection name</th><th>Type</th><th>Status</th></tr></thead>
        <tbody><tr><td>S3 Landing (Finance)</td><td>Amazon S3</td><td><span class="ui-pill ok">Active</span></td></tr></tbody></table>
      </div>
    </div>
  </div>
  <div class="demo-step" data-path="Data Cloud Setup › Other Connectors › New" data-caption="<b>Choose Google BigQuery.</b> The same connection type serves ingestion data streams and, where licensed, zero-copy query federation.">
    <div class="ui full"><div class="ui-main">
      <div class="ui-h">Select a connector</div>
      <div class="ui-tiles"><div class="ui-tile">Amazon S3<small>File storage</small></div><div class="ui-tile on hl" data-n="2">Google BigQuery<small>Database</small></div><div class="ui-tile">Snowflake<small>Zero copy</small></div><div class="ui-tile">Databricks<small>Zero copy</small></div></div>
      <div class="ui-btns"><span class="ui-btn">Cancel</span><span class="ui-btn primary">Next</span></div>
    </div></div>
  </div>
  <div class="demo-step" data-path="Data Cloud Setup › Other Connectors › New › Google BigQuery" data-caption="<b>Enter connection details.</b> Use the service account created in GCP (step 2 of Level 3) and upload its JSON private key, or choose the Salesforce IDP / Workload Identity Federation option to avoid long-lived keys.">
    <div class="ui full"><div class="ui-main"><div class="ui-modal">
      <div class="ui-h">New Google BigQuery connection</div>
      <div class="ui-grid2">
        <div class="ui-field"><label>Connection name <span class="req">*</span></label><div class="ui-input">AM360 BigQuery EU</div></div>
        <div class="ui-field"><label>Connection API name</label><div class="ui-input">AM360_BigQuery_EU</div></div>
        <div class="ui-field"><label>Authentication method</label><div class="ui-select hl" data-n="3">JSON private key</div></div>
        <div class="ui-field"><label>Project ID <span class="req">*</span></label><div class="ui-input">am360-demo</div></div>
        <div class="ui-field"><label>Service account email <span class="req">*</span></label><div class="ui-input">dc360-reader@am360-demo.iam.gserviceaccount.com</div></div>
        <div class="ui-field"><label>Private key file</label><div class="ui-input">am360-dc360-reader.json ✓</div></div>
      </div>
      <div class="ui-btns"><span class="ui-btn hl" data-n="4">Test Connection</span><span class="ui-btn primary">Save</span></div>
    </div></div></div>
  </div>
  <div class="demo-step" data-path="Data Cloud Setup › Other Connectors › AM360 BigQuery EU" data-caption="<b>Test, then save.</b> A failed test is almost always a missing IAM role (Metadata Viewer, Job User, Data Viewer, Read Session User) or the wrong project ID.">
    <div class="ui full"><div class="ui-main">
      <div class="ui-toast">Connection successful · dataset am360_raw visible (8 tables, 2 views)</div>
      <div class="ui-card"><b>AM360 BigQuery EU</b>Type Google BigQuery · Project am360-demo · <span class="ui-pill ok">Active</span></div>
    </div></div>
  </div>
  <p class="demo-src">Real screens: <a href="https://developer.salesforce.com/docs/data/data-cloud-int/guide/c360-a-set-up-bigquery-connection.html">Set up a Google BigQuery connection (Salesforce Developers)</a>. Verify field labels in your org.</p>
</div>
```
Rules: 3–8 steps per walkthrough; every step has `data-path` + `data-caption` (HTML allowed, escape double quotes as `&quot;`); highlight 1–3 elements per step with `class="hl" data-n="N"` (numbers continue across the walkthrough or restart per step, your choice, but explain each numbered item in the caption). Escape `<`/`>`/`&` in text. Keep each screen compact (it scrolls horizontally on phones; `.ui` min-width 660px).

### UI kit classes (all in template.html)
Layout: `.ui` (two-column: `.ui-side` + `.ui-main`), `.ui.full` (no side nav), `.ui-h` (screen title, put a `.ui-btn` inside to right-align), `.ui-sub`, `.ui-tabs > span(.on)`, `.ui-wizard > span(.done|.on)` (multi-step wizard header), `.ui-row`, `.ui-grid2`, `.ui-card`, `.ui-modal`, `.ui-btns` (footer buttons).
Inputs: `.ui-field > label + .ui-input|.ui-select` (`.ui-input.ph` = placeholder), `<span class="req">*</span>`, `.ui-check(.on)`, `.ui-radio(.on)`, `.ui-btn(.primary)`.
Data: `.ui-table` (`tr.on` highlighted row, `td.num`), `.ui-tiles > .ui-tile(.on)`, `.ui-pill(.ok|.warn|.bad|.info)`, `.ui-toast(.err)`, `.ui-code` (SQL/JSON editor box, plain text, keep lines short), `.ui-kpis > .ui-kpi > small + b`.
Special: `.ui-map` mapping canvas: grid rows of `<div class="l">source_field</div><div class="a">→</div><div class="r">ssot__Field__c</div>` (`.r.none` = unmapped; first row can use `.hd` headers); `.ui-chat > .msg.user|.msg.bot` (+ `<small>` for citations/sources); `.ui-flowcanvas > .fn.start|.fn.dec|.fn.act|.fn` joined by `<div class="fl"></div>` (Flow Builder canvas).
Highlight: `class="hl" data-n="1"`.

## SVG diagrams
Wrap in `<figure class="svgfig"><svg viewBox="0 0 960 H" role="img" aria-labelledby="t1"><title id="t1">…</title>…</svg><figcaption>…</figcaption></figure>`.
- Colours ONLY via CSS variables in attributes, e.g. `fill="var(--surface)" stroke="var(--line)"`, text `fill="var(--ink)"` / `fill="var(--muted)"`; category accents `var(--violet)` source, `var(--accent)` Data 360, `var(--teal)` CRM, `var(--amber)` Marketing, `var(--rose)` Agentforce, `var(--ok)`/`var(--bad)`. Soft fills `var(--accent-soft)` etc. Every shape gets an explicit fill (use `fill="none"` for lines).
- Arrowheads: define once per SVG `<defs><marker id="aX" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="var(--muted)"/></marker></defs>` — marker ids must be unique across the WHOLE page (prefix with your chapter id, e.g. `d0a1`).
- Text 12–14px, `font-family` inherited. Keep labels inside boxes (estimate ~7px per character at 12px). Leave 20px margins inside the viewBox. Hand-place coordinates on one grid; no overlapping lines over text.
- Unique `id`s across the page (prefix with chapter id).

## Chapter ids for new content
| file | id | group | num | title |
|---|---|---|---|---|
| 00a-sprint | sprint | Start | S1 | 2–3 Day Interview Sprint |
| 00b-cheat | cheat | Start | S2 | Cheat Sheet |
| 15-d0 | d0 | Live Demo | D0 | Architecture & Data-Flow Diagrams |
| 15-d1 | d1 | Live Demo | D1 | Demo: Connect & Ingest |
| 15-d2 | d2 | Live Demo | D2 | Demo: Model & Unify |
| 15-d3 | d3 | Live Demo | D3 | Demo: Insights & Segments |
| 15-d4 | d4 | Live Demo | D4 | Demo: Activate & Act |
| 15-d5 | d5 | Live Demo | D5 | Demo: CRM, Agentforce & LWC |
(Use files `15a-d0.html` … `15f-d5.html` so they sort after Level 12 and before practice.)

Each demo chapter: short intro ("what you'll watch", prerequisites, which Level teaches the theory with links), then its walkthroughs, each followed by a compact "What to say in the interview" callout (2–4 sentences in first person, lab-honest) and a "If it fails" mini-table (symptom → fix). End with revision notes + references.
