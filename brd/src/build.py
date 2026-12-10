#!/usr/bin/env python3
"""Builds brd/AEF-Data360-Agentforce-BRD.html from the content modules in this folder."""
import re, html, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from p1_intro import *
from p2_usecases import *
from p3_data import *
from p4_close import *
from p5_ui import *

TAGS = {k: (k, n) for k, n, _ in LABELS}

def t(s):
    s = re.sub(r"\[(K|A|R|V|C)\]", lambda m: f'<span class="tag t-{m.group(1)}">{TAGS[m.group(1)][1]}</span>', s)
    return re.sub(r"^([A-Z]+\d?-(?:[A-Z]+-)?\d+) ", r'<b class="rid">\1</b> ', s)

def ul(items, ordered=False):
    tag = "ol" if ordered else "ul"
    return f"<{tag}>" + "".join(f"<li>{t(i)}</li>" for i in items) + f"</{tag}>"

def table(cols, rows, cls="stack", numeric=()):
    head = "".join(f'<th{" class=num" if i in numeric else ""}>{c}</th>' for i, c in enumerate(cols))
    body = "".join("<tr>" + "".join(f'<td{" class=num" if i in numeric else ""}>{t(str(c))}</td>' for i, c in enumerate(r)) + "</tr>" for r in rows)
    return f'<table class="{cls}"><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table>'

MERMAID = {}
def mm(key, src, caption):
    MERMAID[key] = src
    return (f'<figure class="mm"><div class="mmbox"><pre class="mermaid" id="mm-{key}"></pre></div>'
            f'<figcaption>{t(caption)} <button class="copy" data-src="{key}">Copy Mermaid source</button></figcaption></figure>')

REL = """flowchart LR
  AEF["AEF internal sales representatives<br/>and relationship managers"] -- "develop relationship with" --> ADV
  subgraph FIRM["Financial firm (Salesforce Account)"]
    ADV["Financial advisor<br/>(Salesforce Contact)"]
  end
  ADV -- "distributes AEF products to" --> INV["Advisor's own clients<br/>(outside primary scope)"]
  ADV -- "logs in, views products,<br/>submits applications" --> GW["Advisor Gateway"]
  AEF -- "manage advisors and pipeline in" --> SF["AEF Salesforce"]
  GW -. "some activity synced<br/>(to be validated)" .-> SF"""

LIFE = """flowchart LR
  A["Financial firm<br/>Account"] --> B["Advisor<br/>Contact"]
  B --> C["Opportunity"]
  C -- "won<br/>(rule to be validated)" --> D["Donor Application Fund"]
  D --> E["Donor Fund"]
  E -- "successful / won" --> F["Investment Account"]
  G["Advisor Gateway"] -. "application created or submitted<br/>(mechanism to be validated)" .-> D"""

FUTURE = """flowchart LR
  subgraph SRC["Candidate sources"]
    S1["Salesforce CRM<br/>known"]
    S2["Advisor Gateway<br/>to be validated"]
    S3["ExactTarget / Marketing Cloud / Pardot<br/>to be validated"]
    S4["Snowflake warehouse<br/>to be validated"]
    S5["Other operational systems<br/>to be confirmed"]
  end
  subgraph D3["Data 360 (conceptual)"]
    I["Bring together<br/>and harmonise"] --> R["Advisor identity<br/>resolution"] --> P["Unified advisor<br/>profile"] --> CI["Calculated insights<br/>and segments"]
  end
  S1 --> I
  S2 --> I
  S3 --> I
  S4 --> I
  S5 --> I
  CI --> UX["Salesforce experience<br/>Advisor 360, dashboards, NBA"]
  CI --> AG["Agentforce<br/>answers, call briefs, drafts"]
  UX --> REP["AEF sales representative"]
  AG --> REP
  REP -- "approved action" --> FL["Existing Flows and tasks"]
  CI -. "later phase" .-> MCN["Marketing Cloud Next activation"]"""

def hero():
    srcs = [("Salesforce CRM", 60, "blue", False, 118), ("Advisor Gateway", 110, "amber", True, 136),
            ("Marketing platforms", 160, "green", True, 154), ("Snowflake warehouse", 210, "ink", True, 172)]
    g = []
    for name, y, col, dash, ty in srcs:
        bx = 470 - abs(ty - y)
        d = ' stroke-dasharray="16 9"' if dash else ""
        g.append(f'<path class="ln s-{col}" d="M190 {y} H{bx} L470 {ty} H530"{d}/>'
                 f'<circle class="term s-{col}" cx="190" cy="{y}" r="7"/>'
                 f'<text x="174" y="{y+5}" text-anchor="end" class="lbl">{name}</text>')
    stations = [("Financial firm", ""), ("Advisor", "(Contact)"), ("Opportunity", ""), ("Donor Application", "Fund"), ("Donor Fund", ""), ("Investment", "Account")]
    st = []
    for i, (a, b) in enumerate(stations):
        x = 70 + i * 172
        st.append(f'<circle class="stn" cx="{x}" cy="320" r="11"/><text x="{x}" y="352" text-anchor="middle" class="lbl">{a}</text>'
                  + (f'<text x="{x}" y="369" text-anchor="middle" class="sm">{b}</text>' if b else ""))
    return f'''<figure class="hero"><div class="scroll"><svg viewBox="0 0 1000 390" role="img" aria-label="Four candidate data sources converge into a Data 360 unified advisor profile, which feeds Agentforce for AEF sales representatives and explains each stage of the known advisor lifecycle from financial firm to Investment Account.">
<path class="ln dash" d="M500 194 V306" stroke-dasharray="5 6"/>
<text x="512" y="258" class="sm">explains every stage</text>
{"".join(g)}
<rect class="hub" x="470" y="96" width="180" height="98" rx="49"/>
<text x="560" y="138" text-anchor="middle" class="big">Data 360</text>
<text x="560" y="160" text-anchor="middle" class="sm">unified advisor</text>
<text x="560" y="176" text-anchor="middle" class="sm">profile and insights</text>
<path class="ln s-ink" d="M650 145 H720"/>
<rect class="agent" x="720" y="96" width="262" height="98" rx="49"/>
<text x="851" y="136" text-anchor="middle" class="big inv">Agentforce</text>
<text x="851" y="158" text-anchor="middle" class="sm inv">answers and call briefs</text>
<text x="851" y="175" text-anchor="middle" class="sm inv">for AEF sales reps</text>
<text x="70" y="292" class="lbl">Known advisor lifecycle in Salesforce</text>
<path class="ln s-red" d="M70 320 H930"/>
{"".join(st)}
</svg></div><figcaption>Where advisor data comes from and what it explains. Solid line: data known to be in Salesforce. Dashed: source or integration still to be validated. A conceptual picture, not a production architecture.</figcaption></figure>'''

def section(n, sid, title, lead, body):
    return f'<section class="band" id="{sid}"><h2><span class="no">{n}</span>{title}</h2><p class="pt">{lead}</p>{body}</section>'

def uc_block(u):
    rows = []
    rows.append(f'<div class="f"><dt>Use case ID</dt><dd>{u["id"]}</dd></div><div class="f"><dt>Use case name</dt><dd>{u["name"]}</dd></div>')
    for k, label in FIELDS:
        v = UX_OVERRIDE[u["id"]] if k == "ux" else u[k]
        dd = ul(v, k == "workflow") if isinstance(v, list) else f"<p>{t(v)}</p>"
        rows.append(f'<div class="f"><dt>{label}</dt><dd>{dd}</dd></div>')
    extra = mm("uc4", UC4_FLOW, "UC-04 decision flow. Field names and actions are [K] from the existing project and [V] for current build status.") if u["id"] == "UC-04" else ""
    return (f'<article class="uc" id="{u["id"].lower()}"><h3><span class="chip">{u["id"]}</span>{u["name"]}</h3>'
            f'<dl class="ucgrid">{"".join(rows)}</dl>{extra}<div class="scen"><h4>End-to-end scenario</h4><p>{u["scenario"]}</p></div></article>')

def build():
    S = []
    S.append(section(1, "s1", "Document information", "What this document is, who it is for and how to read its labels.",
        table(["Item", "Detail"], DOC_INFO, "kv") +
        '<h3>Evidence labels used throughout</h3><div class="legend">' +
        "".join(f'<div><span class="tag t-{k}">{n}</span><p>{d}</p></div>' for k, n, d in LABELS) + "</div>"))
    S.append(section(2, "s2", "Executive summary", "AEF grows through advisors; representatives need one explainable view of each advisor to grow it faster.", EXEC_SUMMARY))
    S.append(section(3, "s3", "Business background", "AEF sells through firms and advisors; its own representatives are the users.", BACKGROUND +
        mm("rel", REL, "AEF business relationship. The advisor is AEF's distribution partner; the advisor's clients are outside primary scope.")))
    S.append(section(4, "s4", "Current-state process", "The lifecycle is known in outline; its technical rules are not yet verified.", CURRENT_STATE +
        mm("life", LIFE, "Known advisor lifecycle [K]. Creation rules, statuses and automation [V].")))
    S.append(section(5, "s5", "Current business challenges", "Eight proposed challenges, each a hypothesis to confirm with AEF.",
        '<p><span class="tag t-A">Assumption</span> None of these is a validated AEF problem. Each carries the question that would confirm it.</p>' +
        table(["Proposed challenge", "Likely cause", "Effect on representatives", "Validation question"], CHALLENGES)))
    S.append(section(6, "s6", "Future-state business vision", "One current, sourced advisor view, with an explainable next step, inside the tools representatives already use.",
        FUTURE_STATE + mm("future", FUTURE, "Conceptual future-state information flow. Not a confirmed production architecture.")))
    ucnav = '<nav class="ucnav">' + "".join(f'<a href="#{u["id"].lower()}">{u["id"]} {u["short"]}</a>' for u in USE_CASES) + "</nav>"
    S.append(section(7, "s7", "Detailed business use cases", "Five candidate use cases, each with workflow, data, rules, contributions, metrics, risks, questions and a scenario.",
        ucnav + "".join(uc_block(u) for u in USE_CASES)))
    S.append(section("7A", "s7a", "UI and user experience requirements", "Adopt the Salesforce Data 360 demo's layout patterns, filled with AEF advisor content and kept explainable, sourced and permission-aware.",
        ui_section_body(t, ul, table)))
    S.append(section(8, "s8", "Data requirements", "Sixteen data domains; most outside Salesforce are still to be validated. No field names are invented.",
        '<div class="scroll wide">' + table(DATA_COLS, DATA_MATRIX, "stack dm") + "</div>"))
    srcs = "".join(f'<div class="card src"><h4>{s["name"]}</h4><p class="st">{t(s["status"])}</p><dl>' +
                   "".join(f"<dt>{lab}</dt><dd>{t(s[k])}</dd>" for k, lab in SRC_FIELDS) + "</dl></div>" for s in SOURCES)
    S.append(section(9, "s9", "Source system assessment", "Only Salesforce is confirmed; the value of the solution depends on confirming the other four.", f'<div class="grid2">{srcs}</div>'))
    S.append(section(10, "s10", "Agentforce business requirements", "An employee assistant for representatives and managers, grounded in authorised data, that never advises investors or transacts.",
        '<p>[C] Agentforce here means an AI assistant inside Salesforce that understands a question, retrieves the relevant authorised data, and answers or prepares an action for the representative to confirm. It is a productivity tool for AEF staff, not a chatbot for advisors or investors.</p>'
        + table(AF_COLS, AGENTFORCE) + "<h3>Guardrails</h3>" + ul(AF_GUARDS)))
    S.append(section(11, "s11", "Data 360 business requirements", "Nine business capabilities, each tied to the value it delivers and the caveat that applies.",
        D360_INTRO + table(["ID", "Capability", "What it does in business terms", "Business value", "Caveat"], [[f"{r[0]} [R]"] + r[1:] for r in D360_CAPS])))
    S.append(section(12, "s12", "Existing Salesforce capability reuse", "Enhance what exists; replace nothing without evidence.",
        table(["Existing capability", "Recommendation", "Rationale", "Validate first"], [[a, f"[C] {b}", c, d] for a, b, c, d in REUSE])))
    S.append(section(13, "s13", "Business metrics and KPIs", "Twelve measures with definitions; baselines must be measured before any target is set.",
        '<p>[C] No current baselines or improvement targets are stated. Each KPI needs a measured baseline from AEF data before targets are agreed.</p>' +
        table(["KPI", "Meaning", "Possible calculation approach", "Use case"], KPIS)))
    S.append(section(14, "s14", "Security, privacy and governance requirements", "Salesforce security alone does not cover Data 360 or the agent; controls must be designed across all of them.",
        ul(SECURITY) + "<h3>Questions for AEF security and compliance</h3>" + ul(SEC_QUESTIONS, True)))
    lists = "".join(f'<div class="card"><h4>{k}</h4>{ul(v)}</div>' for k, v in LISTS.items())
    S.append(section(15, "s15", "Assumptions, dependencies, risks and constraints", "What is known, what is assumed, and what could stop the work.", f'<div class="grid2">{lists}</div>'))
    qs = "".join(f'<div class="card"><h4>{k}</h4>{ul(v, True)}</div>' for k, v in QUESTIONS.items())
    S.append(section(16, "s16", "Stakeholder questions", "Questions grouped by who can answer them.", f'<div class="grid2">{qs}</div>'))
    ranked = []
    for u in USE_CASES:
        sc, why = SCORES[u["id"]]
        tot = sum(s * w for s, (_, w) in zip(sc, WEIGHTS))
        ranked.append((tot, u, sc, why))
    ranked.sort(key=lambda r: -r[0])
    prow = [[i + 1, f'{u["id"]} {u["name"]}'] + sc + [f"{tot:.2f}", why] for i, (tot, u, sc, why) in enumerate(ranked)]
    pcols = ["Rank", "Use case"] + [f"{n} ({int(w*100)}%)" for n, w in WEIGHTS] + ["Weighted score", "Rationale"]
    S.append(section(17, "s17", "Prioritisation", "UC-01 first, delivered as a thin slice with UC-03 and UC-04; UC-02 waits for warehouse confirmation.",
        '<p>[C] Scores are Twopir judgement on a 1–5 scale (5 is best; for ease, 5 means lowest complexity) and should be re-scored with Gopal and Ganesh.</p><div class="scroll">' +
        table(pcols, prow, "prio", numeric=(0, 2, 3, 4, 5, 6, 7)) + "</div>" +
        '<p>[C] <strong>Delivery sequence differs from rank:</strong> UC-04 scores second but depends on UC-01 and UC-03 data, so the recommended order is UC-01 → UC-03 → UC-04 → UC-05 → UC-02.</p>' + DEMO))
    S.append(section(18, "s18", "Scope and out of scope", "Requirements now; configuration and build in later stages.",
        f'<div class="grid2"><div class="card"><h4>In scope (this BRD)</h4>{ul(IN_SCOPE)}</div><div class="card"><h4>Out of scope (later stages)</h4>{ul(OUT_SCOPE)}</div></div>'))
    S.append(section(19, "s19", "Recommended next steps", "Validate, then architect, then build.", ul(NEXT_STEPS, True)))
    prio = "<ol>" + "".join(f'<li><strong>{u["id"]} {u["name"]}</strong> – score {tot:.2f}</li>' for tot, u, _, _ in ranked) + "</ol>"
    stat = {"Done": "ok", "Open": "open", "Proposed": "prop"}
    check = table(["Readiness item", "Status", "Note"], [[a, f'<span class="pill {stat[b]}">{b}</span>', c] for a, b, c in CHECKLIST])
    S.append(section("✓", "summary", "Summary for review", "Ready for review with Gopal and Ganesh; not yet ready for architecture design.",
        f'<div class="grid2"><div class="card"><h4>1. Five prioritised use cases</h4>{prio}</div>'
        f'<div class="card"><h4>3. Information needed from Ganesh</h4>{ul(GANESH_INFO, True)}</div></div>'
        f'<h3>2. Ten most important questions for Gopal and AEF</h3>{ul(TOP10, True)}'
        f'<h3>4. Recommended first demonstration</h3>{DEMO}'
        f'<h3>5. Architecture readiness checklist</h3>{check}'
        '<p class="verdict">[C] <strong>Verdict:</strong> the BRD is ready for internal review and stakeholder validation. It is <strong>not yet ready for architecture design</strong>: the data model, source systems, identifiers and business definitions marked Open must be confirmed first. Stage 1 stops here pending review and approval.</p>'))

    nav = '<nav class="toc scroll" aria-label="Sections">' + "".join(
        f'<a href="#{sid}">{lab}</a>' for sid, lab in [("s1", "1 Info"), ("s2", "2 Summary"), ("s3", "3 Background"), ("s4", "4 Current state"), ("s5", "5 Challenges"), ("s6", "6 Vision"), ("s7", "7 Use cases"), ("s7a", "7A UI"), ("s8", "8 Data"), ("s9", "9 Sources"), ("s10", "10 Agentforce"), ("s11", "11 Data 360"), ("s12", "12 Reuse"), ("s13", "13 KPIs"), ("s14", "14 Security"), ("s15", "15 Assumptions"), ("s16", "16 Questions"), ("s17", "17 Priority"), ("s18", "18 Scope"), ("s19", "19 Next steps"), ("summary", "Review summary")]) + "</nav>"
    srcs_js = "".join(f'<script type="text/plain" id="src-{k}">{v}</script>' for k, v in MERMAID.items())
    tpl = (pathlib.Path(__file__).parent / "template.html").read_text()
    out = (tpl.replace("{{EXEC}}", t(EXEC_STATEMENT)).replace("{{HERO}}", hero()).replace("{{NAV}}", nav)
              .replace("{{BODY}}", t("".join(S))).replace("{{MSRC}}", srcs_js))
    dest = pathlib.Path(__file__).parent.parent / "AEF-Data360-Agentforce-BRD.html"
    dest.write_text(out)
    print(dest, len(out))

build()
