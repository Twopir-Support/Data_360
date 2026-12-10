#!/usr/bin/env python3
"""Builds architecture/AEF-Solution-Architecture.html from the content modules in this folder."""
import re, html, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from a1_core import *
from a2_usecases import *
from a3_ui import *
from a4_rest import *

LABELS = [("K", "Known Context"), ("A", "Assumption"), ("R", "Proposed Requirement"), ("V", "To Be Validated"), ("C", "Recommendation")]
NAMES = dict(LABELS) | {k: n for k, n, _ in BUILD_LABELS}

def t(s):
    s = re.sub(r"\[(K|A|R|V|C|OOTB|CFG|DEV)\]", lambda m: f'<span class="tag t-{m.group(1)}">{NAMES[m.group(1)]}</span>', s)
    return re.sub(r"^([A-Z]+\d?-(?:[A-Z]+-)?\d+) ", r'<b class="rid">\1</b> ', s)

def kind(s):
    return re.sub(r"\b(OOTB|CFG|DEV)\b", lambda m: f'<span class="tag t-{m.group(1)}">{NAMES[m.group(1)]}</span>', s)

def ul(items, ordered=False):
    tag = "ol" if ordered else "ul"
    return f"<{tag}>" + "".join(f"<li>{t(i)}</li>" for i in items) + f"</{tag}>"

def table(cols, rows, cls="stack", numeric=()):
    head = "".join(f"<th>{c}</th>" for c in cols)
    body = "".join("<tr>" + "".join(f"<td>{t(str(c))}</td>" for c in r) + "</tr>" for r in rows)
    return f'<table class="{cls}"><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table>'

SRC = {}
def mm(key, src, caption):
    SRC[key] = src
    return (f'<figure class="mm"><div class="mmbox"><pre class="mermaid" id="mm-{key}"></pre></div>'
            f'<figcaption>{t(caption)} <button class="copy" data-src="{key}">Copy Mermaid source</button></figcaption></figure>')

def code(key, src, caption):
    SRC[key] = src
    return f'<figure class="mm"><pre class="code">{html.escape(src)}</pre><figcaption>{t(caption)} <button class="copy" data-src="{key}">Copy</button></figcaption></figure>'

def section(n, sid, title, lead, body):
    return f'<section class="band" id="{sid}"><h2><span class="no">{n}</span>{title}</h2><p class="pt">{lead}</p>{body}</section>'

def hero():
    cols = [("Sources", "s-src", ["Salesforce CRM", "Advisor Gateway", "Marketing platform", "Snowflake"]),
            ("Data 360", "s-d3", ["Data streams and DLOs", "DMOs and identity resolution", "Calculated and streaming insights", "Enrichments, triggered Flows, data graph"]),
            ("Sales Cloud", "s-crm", ["Account, Contact, lifecycle objects", "AEF_ insight fields", "NBA engine and Flows", "Apex services, user mode"]),
            ("Experience", "s-ux", ["Advisor 360 page", "Today page", "Firm 360 and dashboard", "Agentforce assistant"])]
    out = []
    for i, (h, c, items) in enumerate(cols):
        out.append(f'<div class="col {c}"><h4>{h}</h4>' + "".join(f"<div>{x}</div>" for x in items) + "</div>")
        if i < 3:
            out.append('<div class="arr" aria-hidden="true">→</div>')
    return f'<figure class="stackfig"><div class="cols">{"".join(out)}</div><figcaption>Target architecture in one line: four sources flow into Data 360 in AEF\'s org, insights land on CRM records, and custom Lightning components and Agentforce present them. Section 3 has the detailed diagram.</figcaption></figure>'

def uc_block(u):
    rows = []
    for k, label in UC_FIELDS:
        v = u[k]
        dd = ul(v) if isinstance(v, list) else f"<p>{t(v)}</p>"
        rows.append(f'<div class="f"><dt>{label}</dt><dd>{dd}</dd></div>')
    comp = '<table class="stack"><thead><tr><th>Component</th><th>Where</th><th>Build type</th></tr></thead><tbody>' + "".join(
        f"<tr><td>{a}</td><td>{b}</td><td>{kind(c)}</td></tr>" for a, b, c in u["components"]) + "</tbody></table>"
    return (f'<article class="uc" id="{u["id"].lower()}"><h3><span class="chip">{u["id"]}</span>{u["name"]}</h3>'
            f'<dl class="ucgrid">{"".join(rows)}</dl>'
            f'<h4>Standard versus custom components</h4>{comp}'
            f'<h4>Implementation approach</h4>{ul(u["steps"], True)}'
            + mm(u["id"].lower(), u["seq"], f'{u["id"]} technical workflow (target design, not built).') + "</article>")

def build():
    S = []
    legend = '<div class="legend">' + "".join(f'<div><span class="tag t-{k}">{n}</span></div>' for k, n in LABELS) + "".join(
        f'<div><span class="tag t-{k}">{n}</span><p>{d}</p></div>' for k, n, d in BUILD_LABELS) + "</div>"
    S.append(section(1, "a1", "Document information", "What this blueprint covers, its inputs and how to read its labels.",
        table(["Item", "Detail"], DOC_INFO, "kv") + "<h3>Labels</h3><p>Evidence labels follow the BRD. Build-type labels show what is standard, configured or custom.</p>" + legend))
    S.append(section(2, "a2", "Architecture decisions", "Ten decisions shape the design; each names its alternative and what must be confirmed.",
        table(["ID", "Decision", "Why", "Alternative considered", "Validation"], DECISIONS)))
    S.append(section(3, "a3", "Overall solution architecture", "Everything runs in AEF's Salesforce org; Data 360 is the data layer, Sales Cloud the system of action, custom LWCs and Agentforce the experience.",
        mm("overall", OVERALL_MM, "Overall solution architecture (target, [C]). External connection methods [V].") +
        "<h3>Layers and responsibilities</h3>" + table(["Layer", "Responsibility", "Build type"], LAYERS)))
    S.append(section(4, "a4", "Data 360 architecture", "Connect, harmonise, unify, analyse and act: the advisor profile and its insights are built here.",
        mm("d360", DATA360_MM, "Data 360 data flow from streams to CRM enrichment.") +
        "<h3>4.1 Data model objects</h3><p>[C] Standard DMOs where they fit; custom DMOs for AEF lifecycle, Gateway and performance data. Field lists are logical; final mappings follow source confirmation.</p>" +
        table(["DMO", "Standard or custom", "Category", "Source", "Purpose and key attributes", "Use cases"], DMOS) +
        "<h3>4.2 Identity resolution</h3><p>[C] One ruleset on Individual producing Unified Individual, which represents the unified advisor. Rules are added one at a time and reviewed with match statistics.</p>" +
        table(["Rule", "Type", "Criteria", "Effect", "Notes"], IDR_RULES) + "<h4>Reconciliation</h4>" + table(["Attribute", "Rule"], RECON) +
        "<h3>4.3 Calculated and streaming insights</h3><p>[DEV] Insight SQL is custom; names and logic are proposals; thresholds come from the BRD's business definitions [V].</p>" +
        table(["ID", "Insight", "Grain", "Measures and logic", "Inputs", "Schedule", "Use cases"], CIS) +
        "<h3>4.4 Enrichment to CRM</h3><p>[C] Copy Field Enrichment writes headline values to proposed AEF_ fields so they load with the record and obey CRM security (AD-05). Related List Enrichment shows Gateway events on Contact as a no-code fallback.</p>" +
        table(["Proposed field", "Object", "From", "Used by"], ENRICH) +
        "<h3>4.5 Data graph, segments and actions</h3>" + ul([
            "[CFG] Data graph 'AEF Advisor Profile': Unified Individual with Party Identification, Contact Points, Account, CI-01 to CI-04 and recent Gateway events; used to ground Agentforce and to feed detail tabs in one request [V] retrieval method.",
            "[CFG] Segments: High potential, Growing, Declining, Dormant, Incomplete application; used for focus lists and, later, Marketing Cloud Next activation.",
            "[CFG] Data 360-triggered Flow 'AEF Urgent Signal' on SI-01 / CI-03 changes to start the NBA urgent path.",
            "[C] Data actions to external targets are not needed in this phase."])))
    S.append(section(5, "a5", "Integration architecture", "Four inbound integrations and one internal write-back; only the Gateway needs new code outside Salesforce.",
        mm("int", INTEGRATION_MM, "Integration architecture.") +
        table(["ID", "Flow", "Mechanism", "Build type", "Frequency", "Authentication", "Owner"], INTEGRATIONS) +
        "<h3>5.1 Proposed Gateway event contract</h3><p>[C] A single event schema for the Ingestion API connector. Field names are proposals for the Gateway team; Data 360 needs a primary key and an event date for Engagement-category data.</p>" +
        code("gw", GATEWAY_EVENT, "Proposed Gateway event payload (illustrative).") +
        ul(["[R] Gateway client retries with back-off and keeps a local queue when the API is unavailable.", "[R] Bulk history load as CSV jobs using the same schema.", "[R] Schema changes are versioned; new fields added, never renamed."])))
    S.append(section(6, "a6", "CRM data model", "Existing objects are reused; only insight fields, rule metadata and a response log are proposed.",
        mm("crm", CRM_MM, "Known CRM lifecycle [K] with proposed additions. API names TBC.") +
        table(["Object", "Represents", "Type", "Status", "Change proposed"], CRM_MODEL) +
        "<h3>Proposed custom metadata</h3>" + ul(["AEF_NBA_Rule__mdt: rule key, signal, condition, urgency, recommended action, suppression days, active flag.", "AEF_Stage_Threshold__mdt: object, stage, stall days.", "AEF_Insight_Threshold__mdt: engagement tier cut-offs, abandonment days, decline periods."])))
    ucnav = '<nav class="ucnav">' + "".join(f'<a href="#{u["id"].lower()}">{u["id"]}</a>' for u in UCS) + "</nav>"
    S.append(section(7, "a7", "Technical architecture by use case", "Each use case: products, components by build type, data, processing, integration, UI, dependencies, steps and a workflow.",
        ucnav + "".join(uc_block(u) for u in UCS)))
    wf = "".join(f'<h4>{k}</h4>{v}<ul class="beh">' + "".join(f"<li>{x}</li>" for x in WF_BEHAVIOUR[k]) + "</ul>" for k, v in WIREFRAMES.items())
    S.append(section(8, "a8", "UI architecture and design", "The reference look is achievable with custom LWCs on standard Lightning pages, fed by copied CRM fields first and Data 360 queries on demand.",
        UI_INTRO + "<h3>8.1 UI technology stack</h3>" + table(["Layer", "Technology", "Build type"], STACK) +
        "<h3>8.2 Component architecture</h3>" + mm("ui", UI_ARCH_MM, "UI component architecture for the Advisor 360 page. Other screens reuse the same services.") +
        "<h3>8.3 Screen blueprints</h3><p>Annotated layouts showing which component sits where and where its data comes from. Visual mockups are in BRD Section 7A.</p>"
        '<p class="wfkey"><i class="d3"></i>Data 360 data (via copied fields or Apex) <i class="crm"></i>CRM data <i class="af"></i>Agentforce <i class="std"></i>Standard component</p>' + wf +
        "<h3>8.4 Component library</h3>" + '<div class="scroll wide">' + table(["Component", "Kind", "Screens", "Data source and access", "Inputs (@api)", "Interactions and behaviour", "BRD UI ref"], COMPONENTS, "stack cl") + "</div>" +
        "<h3>8.5 Events between components</h3>" + table(["Lightning Message Service message", "Published by", "Handled by", "Payload"], LMS) +
        "<h3>8.6 Improvements over the reference design</h3>" + ul(IMPROVEMENTS) +
        "<h3>8.7 Feasibility of reference patterns</h3>" + table(["Pattern", "Feasible in Salesforce?", "Build type", "Note"], FEAS)))
    S.append(section(9, "a9", "Agentforce architecture", "One employee agent, five topics, twelve actions; every action reuses the secured Apex services.",
        AGENT_INTRO + mm("agent", AGENT_MM, "Agentforce architecture.") + "<h3>Topics</h3>" + table(["Topic", "Scope", "Use cases"], TOPICS) +
        "<h3>Actions</h3>" + table(["Action", "Implementation", "Build type", "Topic", "Example question"], ACTIONS) +
        ul(["[R] Guardrails from BRD AF-01 to AF-10 are written into topic instructions and enforced in actions, not only in prompts.", "[R] Record-changing actions (Record NBA Response, create task) ask for confirmation.", "[C] Existing AEF prompt templates are reviewed and reused where they match an action [V]."])))
    S.append(section(10, "a10", "Security architecture", "CRM security covers records and fields; a mandatory access-check pattern covers Data 360 and the agent.",
        table(["Area", "Design", "Build type"], SECURITY) + mm("sec", SECURITY_MM, "Access-check pattern used by every Apex service and agent action.") +
        "<h3>Permission sets</h3>" + table(["Permission set", "Assigned to", "Grants", "Status"], PERMSETS)))
    S.append(section(11, "a11", "Licences", "Sales Cloud plus Data 360 and Agentforce entitlements; exact licence names and credit sizing to confirm with Salesforce.",
        '<p>[V] Licence names, bundles and consumption rates change between Salesforce releases and contracts. This table lists capabilities needed, not SKUs.</p>' +
        table(["Licence or entitlement", "Who", "Notes", "Need"], LICENCES)))
    S.append(section(12, "a12", "Feasibility, limitations, risks and alternatives", "Feasible on the Salesforce platform; the main risks are source data availability and the Data 360 sharing gap.",
        "<h3>Platform limitations and how the design handles them</h3>" + table(["Limitation", "Impact", "Design response"], LIMITS) +
        "<h3>Technical risks</h3>" + table(["ID", "Risk", "Severity", "Impact", "Mitigation or alternative"], RISKS)))
    S.append(section(13, "a13", "Build phases, environments and deployment", "Foundation first, then the stalled-application slice, then NBA, pipeline and performance.",
        table(["Phase", "Scope", "Use cases"], PHASES) + "<h3>Environments and deployment</h3>" + ul(ENVIRONMENTS)))
    S.append(section(14, "a14", "Traceability to the BRD", "Every key BRD rule maps to a design element.", table(["BRD requirement", "Architecture element"], TRACE)))
    stat = {"Done": "ok", "Open": "open", "Proposed": "prop"}
    S.append(section(15, "a15", "Open questions and readiness", "Ready for Ganesh's review; build starts after the open items are closed.",
        "<h3>Questions for Ganesh and AEF IT</h3>" + ul(QUESTIONS, True) + "<h3>Build readiness</h3>" +
        table(["Item", "Status"], [[a, f'<span class="pill {stat[b]}">{b}</span>'] for a, b in READY]) +
        '<p class="verdict">[C] <strong>Verdict:</strong> the architecture is feasible on the Salesforce platform and consistent with BRD v0.2. Development can start on Phase 0 and the Phase 1 demo with synthetic data now; production build waits for the open items above. Nothing in this document has been built or tested.</p>'))

    nav_items = [("a1", "1 Info"), ("a2", "2 Decisions"), ("a3", "3 Overall"), ("a4", "4 Data 360"), ("a5", "5 Integration"), ("a6", "6 CRM model"), ("a7", "7 Use cases"), ("a8", "8 UI"), ("a9", "9 Agentforce"), ("a10", "10 Security"), ("a11", "11 Licences"), ("a12", "12 Risks"), ("a13", "13 Phases"), ("a14", "14 Traceability"), ("a15", "15 Questions")]
    nav = '<nav class="toc scroll" aria-label="Sections">' + "".join(f'<a href="#{a}">{b}</a>' for a, b in nav_items) + "</nav>"
    srcs = "".join(f'<script type="text/plain" id="src-{k}">{v}</script>' for k, v in SRC.items())
    tpl = (pathlib.Path(__file__).parent / "template.html").read_text()
    out = (tpl.replace("{{EXEC}}", t(STATEMENT)).replace("{{HERO}}", hero()).replace("{{NAV}}", nav)
              .replace("{{BODY}}", t("".join(S))).replace("{{MSRC}}", srcs))
    dest = pathlib.Path(__file__).parent.parent / "AEF-Solution-Architecture.html"
    dest.write_text(out)
    print(dest, len(out))

build()
