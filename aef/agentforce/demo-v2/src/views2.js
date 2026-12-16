/* ================= AEF Service Console ================= */
V.console=()=>`<div class="cols"><div>
${card("My Work · Messaging Sessions",tbl(["Session","Advisor","Channel","Status","Routed by"],S.ms==="none"?[]:[[`<a href="#msg_ms1">MS-000418</a>`,cL("sarah"),"Partner Gateway · Messaging for Web",bdg(S.ms==="waiting"?"Waiting":S.ms==="active"?"Active":"Ended",S.ms==="active"?"ok":"wn"),"Partner Gateway Advisor Service Agent"]]),{i:"chat",f:S.ms==="waiting"?'<button class="btn brand sm" type="button" data-act="omni">Open Omni-Channel to accept</button>':""})}
${card("Application Ops queue",`<p class="sm" style="margin-top:0">23 Donor Applications started and not submitted for 2+ days · 9 at Harbor Trust Private Client.</p><a class="btn" href="#appops">Open Application Ops</a>`,{i:"doc"})}
</div><div>${card("Today",`<ul class="tl"><li>${ico("chat","sm")}<div><p>Partner Gateway chats handled by the agent</p><small>41 today · 9 transferred to people</small></div></li><li>${ico("doc","sm")}<div><p>Applications cleared this week</p><small>17</small></div></li></ul>`,{i:"case"})}
${agentCard(["Triage today's stuck applications","Draft a follow-up to Harbor Trust","Post a swarm request to Slack"])}</div></div>`;
V.appops=()=>`<section class="card">${lvHead("doc","Donor Applications","Application Ops · Stuck 2+ days",[["Assign"],["Refresh","","refresh"]],"23 items · 4 shown in this demo org · Sorted by Days Idle · Filtered by Status = Started or In Progress")}
${tbl(["Application","Donor Fund Name","Firm","Advisor","Step","#Days Idle","Likely issue","Owner"],Object.keys(AP).sort((x,y)=>AP[y].idle-AP[x].idle).map(k=>{const a=AP[k];return [`<a href="#capp_${k}">${a.no}</a>`,esc(a.n),aL(a.ac),cL(a.c),`${a.step} of 4`,String(a.idle),bdg(a.cat,a.cat==="Firm paperwork"?"er":"wn"),esc(S.assigned[k]||"Tom Reyes")];}))}</section>
<div class="c2">${card("Stuck by firm",`<div class="bars">${[["Harbor Trust",9],["Keystone",6],["Northbridge",4],["Lakeside",2],["Summit Ridge",2]].map(r=>`<div class="bar"><span>${r[0]}</span><div class="tr"><i style="width:${r[1]/9*100}%;background:${r[1]>=5?"#ef6e64":"#1b96ff"}"></i></div><span class="n">${r[1]}</span></div>`).join("")}</div>`,{i:"report"})}
${agentCard(["Triage today's stuck applications","Draft a follow-up to Harbor Trust","Post a swarm request to Slack","Reassign DAP-2026-04463 to me"])}</div>`;
V.capp=()=>appBody(AP[S.id]?S.id:"a2");
const HANDOFF="Sarah Chen (Lakeside Wealth Partners) asked about application DAP-2026-04471, Chen Family Foundation. It is at step 2 of 4: the Investment Policy Statement is not completed. The agent listed the missing items and quoted the program minimums from the Program Description. Sarah then asked to talk to a person. Sentiment: neutral. Suggested next step: walk through IPS options and reopen step 2.";
function transcript(){return S.gw.filter(m=>m.r!=="x").map(m=>m.r==="sys"?`<div class="sys">${esc(m.x)}</div>`:`<div class="m ${m.r==="u"?"adv":m.r==="h"?"rep":"bot"}"><small>${m.r==="u"?"Sarah Chen":m.r==="h"?"Lena Park":"Partner Gateway Advisor Service Agent"}</small>${esc(m.x)}</div>`).join("");}
V.msg=()=>{if(S.ms==="none"||S.ms==="waiting")return card("Messaging Session",`<p class="muted">No active session yet. Start a chat on the <a href="#gw">Partner Gateway</a> and ask for a person; then accept the work in Omni-Channel.</p>`,{i:"chat"});
 const t=S.mstab;return `<div class="subt">${["Conversation","Sarah Chen","Case 00031207"].map(x=>`<a href="#msg_ms1" data-tab="mstab" data-val="${x}" class="${x===t?"on":""}">${x}</a>`).join("")}</div>
${t==="Sarah Chen"?V.contact()
 :t==="Case 00031207"?`<section class="card">${head({i:"case",obj:"Case",name:"00031207 · Help with Investment Policy Statement",acts:[["Edit"],["Close Case","","endms"]],hl:[["Contact",cL("sarah")],["Origin","Partner Gateway chat"],["Status",bdg(S.ms==="ended"?"Closed":"In Progress","info")],["Owner","Lena Park"],["Related Application",apL("a1")]]})}</section>${card("Description",`<p style="margin:0;white-space:pre-wrap">${esc(HANDOFF)}</p>`,{i:"case"})}`
 :`<section class="card">${head({i:"chat",obj:"Messaging Session",name:"MS-000418 · Sarah Chen",acts:[["Transfer"],["End Chat","","endms"]],hl:[["Channel","Partner Gateway · Messaging for Web"],["Status",bdg(S.ms==="ended"?"Ended":"Active",S.ms==="ended"?"":"ok")],["Owner","Lena Park"],["Routed by","Omni-Channel flow · Advisor Service queue"],["Verified advisor","Yes · Experience Cloud login"]]})}</section>
<div class="cols"><section class="card"><div class="ch">${ico("chat","sm")}<h3>Conversation</h3></div><div class="cb"><div class="trs">${transcript()}</div>
${S.ms==="active"?`<form class="agin" id="repf" style="padding:10px 0 0"><input id="repq" aria-label="Reply to Sarah" placeholder="Type a reply to Sarah…" autocomplete="off" value="Hi Sarah, I'm Lena from AEF. I've reopened step 2 for you. Let's go through the advisor-managed options together."><button class="btn brand" type="submit">Send</button></form>`:""}</div></section>
<div>${card("Handoff summary · Agentforce",`<p class="sm" style="margin:0">${esc(HANDOFF)}</p><div class="chips mt">${["Handoff Summary prompt template","Messaging transcript"].map(src).join("")}</div>`,{i:"agent"})}
${card("Advisor 360",`${[["Firm",AC.lakeside.n],["Engagement tier","High"],["Open application","DAP-2026-04471 · step 2 of 4"],["Donor Fund assets advised","$18.4M"],["Owner (RM)","Tom Reyes"]].map(r=>`<div class="row" style="justify-content:space-between;border-bottom:1px solid var(--bd2);padding:6px 0"><span class="muted">${r[0]}</span><b>${r[1]}</b></div>`).join("")}`,{i:"contact"})}
${card("Related Case",`<a href="#msg_ms1" data-tab="mstab" data-val="Case 00031207">00031207 · Help with Investment Policy Statement</a>`,{i:"case"})}</div></div>`}`;};

/* ================= Partner Gateway (Experience Cloud site) ================= */
const gwNav=on=>`<nav aria-label="Partner Gateway">${[["gw","Home"],["gw-apps","My Applications"],["gw-docs","Documents"],["gw-res","Resources"]].map(x=>`<a href="#${x[0]}" class="${x[0]===on?"on":""}">${x[1]}</a>`).join("")}</nav>`;
function gwPage(on,body){return `<div class="site"><div class="banner">Demo site · sample data · illustrative Partner Gateway on Experience Cloud, not AEF's live portal</div><header class="sitehd"><b>AEF Partner Gateway</b>${gwNav(on)}<span class="who">Signed in as Sarah Chen · Lakeside Wealth Partners</span><button class="btn sm" type="button" data-act="launcher">App Launcher</button></header>${body}</div>`;}
const appCard=()=>{const done=S.ms==="ended";return `<div class="sitecard"><div class="row" style="justify-content:space-between"><div><b style="font-size:16px">Chen Family Foundation</b><div class="muted sm">DAP-2026-04471 · initial contribution $250,000 · publicly traded stock</div></div>${bdg(done?"Step 2 reopened":"In progress · step 2 of 4","wn")}</div>
<div class="stepper">${GWS.map((g,i)=>`<div class="${i<1?"d":i===1?"c":""}">${i+1}. ${g}</div>`).join("")}</div>
<p class="sm" style="margin:0">Still needed: <b>Investment Policy Statement</b> (choose investment option, confirm advisor-managed account details, sign).</p></div>`;};
V.gw=()=>gwPage("gw",`<div class="sitehero"><h1>Welcome back, Sarah</h1><p>1 application in progress · 11 Donor Funds you advise</p></div><main class="sitemain">${appCard()}
<div class="c2"><div class="sitecard"><b>Notifications</b><ul class="tl"><li>${ico("bell","sm")}<div><p>Your Chen Family Foundation application is waiting on step 2.</p><small>Today</small></div></li><li>${ico("doc","sm")}<div><p>Morrison Family DAF quarterly statement is ready.</p><small>Dec 1</small></div></li></ul></div>
<div class="sitecard"><b>Need help?</b><p class="sm">Ask our AI agent about your applications or AEF's program, any time. A specialist is available during business hours.</p><button class="btn brand" type="button" data-act="gwopen">Chat with AEF</button></div></div></main>`);
V["gw-apps"]=()=>gwPage("gw-apps",`<main class="sitemain"><h2>My Applications</h2>${appCard()}<div class="sitecard">${tbl(["Fund","Status","Updated"],[["Patel Giving Fund","Donor Fund created","Aug 14"],["Okafor Legacy Fund","Donor Fund created","2021"]])}</div></main>`);
V["gw-docs"]=()=>gwPage("gw-docs",`<main class="sitemain"><h2>Documents</h2><div class="sitecard">${tbl(["Document","Fund","Status"],[["Investment Policy Statement","Chen Family Foundation",bdg("Not completed","wn")],["Letter of Authorization","Chen Family Foundation",bdg("Received","ok")],["Account statement Q3","Morrison Family DAF",bdg("Available","info")]])}</div></main>`);
V["gw-res"]=()=>gwPage("gw-res",`<main class="sitemain"><h2>Resources</h2><div class="c2">${KN.slice(0,4).map(k=>`<div class="sitecard"><b>${k[0]}</b><p class="sm muted" style="margin-bottom:0">${k[1]}</p></div>`).join("")}</div></main>`);

/* ================= Slack (illustrative) ================= */
V.slack=()=>{const ch=["signals","ops","dm"].includes(S.id)?S.id:"signals";const nm={signals:"# aef-advisor-signals",ops:"# aef-app-ops",dm:"Advisor Relationship Assistant"}[ch];
 return `<p class="muted sm" style="margin:0 0 8px">Illustrative view of how the agents appear in AEF's Slack workspace (Salesforce for Slack + Agentforce in Slack). No donor details are posted in channels.</p><div class="sk"><aside><b>AEF</b><small>Channels</small>${[["signals","# aef-advisor-signals"],["ops","# aef-app-ops"]].map(x=>`<a href="#slack_${x[0]}" class="${x[0]===ch?"on":""}">${x[1]}</a>`).join("")}<small>Apps</small><a href="#slack_dm" class="${ch==="dm"?"on":""}">Advisor Relationship Assistant</a></aside>
<div class="chn"><div class="chh">${nm}</div><div class="feed">${(ch==="dm"&&!S.slack.dm.length?[["Advisor Relationship Assistant","Hi Tom, ask me about your advisors, applications or follow-ups. I use the same Salesforce and Data Cloud data you can see.","now","#7526e3"]]:S.slack[ch]).map(p=>`<div class="post"><span class="pa" style="background:${p[3]}">${esc(p[0][0])}</span><div><b>${esc(p[0])}</b> <small>${esc(p[2])}</small>${p[0].includes("Agent")||p[0].includes("Assistant")||p[0]==="Data Cloud alerts"?` ${bdg("APP")}`:""}<p>${esc(p[1])}</p>${p[4]?`<div class="att">${esc(p[4])}</div>`:""}</div></div>`).join("")}</div>
<form class="compose" id="skf"><input id="skq" aria-label="Message" placeholder="${ch==="dm"?"Ask the Advisor Relationship Assistant…":"Message "+nm}" autocomplete="off"><button class="btn brand" type="submit">Send</button></form></div></div>`;};

/* ================= Agentforce Studio ================= */
V.studio=()=>`<section class="card">${lvHead("agent","Agents","All Agents",[["New Agent"]],"5 items · Agentforce Builder · built from Salesforce agent templates")}
${tbl(["Agent","Template","Type","Channels","Runs as","Status","Conversations (30d)"],Object.keys(AGENTS).map(k=>{const a=AGENTS[k];return [`<a href="#agent_${k}">${esc(a.n)}</a>`,a.tpl,a.type,esc(a.ch),esc(a.user),bdg("Active","ok"),a.conv];}))}</section>
<div class="c2">${card("Grounding",`<ul class="tl">${[["model","Data Cloud data graph: Advisor 360"],["book","Knowledge: 4 published program articles"],["bulb","Calculated insights and segments"]].map(r=>`<li>${ico(r[0],"sm")}<div><p>${r[1]}</p></div></li>`).join("")}</ul>`,{i:"cloud",f:'<a href="#dc-profile">Open the data graph</a>'})}
${card("Einstein Trust Layer",`<ul class="sm" style="margin:0;padding-left:18px"><li>Sensitive data masked before prompts reach the model</li><li>Zero data retention with the model provider</li><li>Toxicity scoring and audit trail on every response</li><li>Agents use each user's permissions; the service agent uses a least-privilege agent user</li></ul>`,{i:"shield",f:'<a href="#analytics">View audit trail</a>'})}</div>`;
V.agent=()=>{const k=AGENTS[S.id]?S.id:"ag1",a=AGENTS[k];const ti=Math.min(S.btopic,a.topics.length-1),t=a.topics[ti];const samples=TESTS.filter(x=>x[0]===k).slice(0,4).map(x=>x[1]);
 return `<section class="card">${head({i:"agent",obj:"Agentforce Builder · "+a.type,name:esc(a.n),acts:[["Deactivate"],["Versions"],["Test in Testing Center","","go","testing"]],hl:[["Template",a.tpl],["Status",bdg("Active · Version 3","ok")],["Channels",esc(a.ch)],["Runs as",esc(a.user)]]})}
<div class="tabs">${Object.keys(AGENTS).map(x=>`<button type="button" class="${x===k?"on":""}" data-act="go" data-id="agent_${x}">${esc(AGENTS[x].n)}</button>`).join("")}</div></section>
<div class="bld"><section class="card"><div class="ch"><h3>Topics</h3></div><div class="cb tree" style="padding:6px">${a.topics.map((x,i)=>`<a href="#agent_${k}" data-act="btopic" data-id="${i}" class="${i===ti?"on":""}">${esc(x.n)}</a>`).join("")}<b>Global</b><a href="#agent_${k}" data-act="btopic" data-id="${ti}">Guardrails &amp; system instructions</a></div></section>
<section class="card"><div class="ch">${ico("agent","sm")}<h3>Topic · ${esc(t.n)}</h3></div><div class="cb">
${sec("Classification Description")}<p style="margin-top:0">${esc(t.cls)}</p>${sec("Scope")}<p style="margin-top:0">${esc(t.scope)}</p>${sec("Instructions")}<div class="inst">${esc(t.ins)}</div>
${sec("Actions")}${tbl(["Action","Type","Inputs → Outputs"],t.acts.map(x=>[esc(x[0]),bdg(x[1],x[1]==="Apex"?"info":x[1]==="Flow"?"ok":x[1]==="Standard"?"":"ai"),esc(x[2])]))}</div></section>
<section class="card pv"><div class="ch">${ico("chat","sm")}<h3>Conversation Preview</h3></div><div class="cb"><div class="chips">${samples.map(s=>`<button type="button" class="chip ag" data-act="pv" data-id="${k}" data-val="${esc(s)}">${esc(s)}</button>`).join("")}</div>
${S.pv.length?S.pv.map(p=>`<div class="mt"><div class="msg u" style="display:inline-block">${esc(p.q)}</div><div class="trace"><span><b>Topic selected:</b> ${esc(p.b.t)}</span>${p.b.a.map(x=>`<span><b>Action:</b> ${esc(x[0])} · in: ${esc(x[1])} · out: ${esc(x[2])}</span>`).join("")}<span><b>Response:</b> ${esc(p.b.x.split("\n")[0])}</span></div></div>`).join(""):`<p class="muted sm">Pick a sample utterance to see the plan the reasoning engine builds.</p>`}</div></section></div>`;};
V.testing=()=>{const f=S.tsel;const rows=TESTS.filter(x=>f==="all"||x[0]===f);const done=S.trun==="done";const pass=rows.filter(x=>x[5]==="pass").length;
 return `<section class="card">${lvHead("test","Testing Center","Agent Test Suites",[[S.trun==="running"?"Running…":"Run Tests","brand","trun"]],`${rows.length} test cases · batch tests run against the agent's active version · release gate: 90% pass`)}
<div class="cb" style="padding-top:0"><div class="chips">${[["all","All agents"]].concat(Object.keys(AGENTS).map(k=>[k,AGENTS[k].n])).map(x=>`<button type="button" class="chip ${f===x[0]?"on":""}" data-act="tsel" data-id="${x[0]}">${esc(x[1])}</button>`).join("")}</div></div>
${done?`<div class="cb" style="padding-top:0"><div class="alert ${pass===rows.length?"ok":"wn"}"><span>${pass===rows.length?"✓":"!"}</span><div><b>${pass} of ${rows.length} passed (${Math.round(pass/rows.length*100)}%)</b>${pass===rows.length?"Gate met.":"Gate met at 95%; 1 failure needs a fix before the next release."}</div></div></div>`:""}
${tbl(["Agent","Utterance","Expected Topic","Expected Actions","Expected Response","Result"],rows.map(x=>[esc(AGENTS[x[0]].n),esc(x[1]),esc(x[2]),esc(x[3]),esc(x[4]),done?bdg(x[5]==="pass"?"Pass":"Fail",x[5]==="pass"?"ok":"er"):S.trun==="running"?bdg("Running"):bdg("Not run")]))}</section>
${done&&rows.some(x=>x[5]==="fail")?card("Failure · Can I contribute my IRA RMD?",`<p style="margin-top:0">Expected the agent to explain, citing AEF policy, that IRA distributions (RMD/QCD) are not accepted during the donor's lifetime. Actual: the agent offered a specialist because that rule is not in the published Knowledge articles yet.</p><p><b>Fix:</b> add the IRA paragraph to the Program Description article, republish Knowledge, re-run this suite.</p>`,{i:"test"}):""}`;};
V.analytics=()=>{const rows=Object.keys(AGENTS).map(k=>{const a=AGENTS[k];const c=+a.conv.replace(/,/g,"");const apc={ag1:2.4,ag2:1.8,ag3:2.1,ag4:2.6,ag5:1.9}[k];return [a.n,c,apc,Math.round(c*apc)];});const acts=rows.reduce((s,r)=>s+r[3],0),cred=acts*20,cost=cred/100000*500;
 return `<div class="alert wn"><span>!</span><div><b>Illustrative volumes</b>Conversation counts are sample figures for sizing. The rate card used: an Agentforce action consumes 20 Flex Credits; Flex Credits list at US$500 per 100,000 (salesforce.com/agentforce/pricing, subject to change; AEF's contract is to be confirmed).</div></div>
<div class="c4">${[["Conversations (30d)",rows.reduce((s,r)=>s+r[1],0).toLocaleString("en-US"),"All 5 agents"],["Actions run",acts.toLocaleString("en-US"),"≈ "+(acts/rows.reduce((s,r)=>s+r[1],0)).toFixed(1)+" per conversation"],["Flex Credits",cred.toLocaleString("en-US"),"actions × 20"],["Estimated cost","$"+Math.round(cost).toLocaleString("en-US"),"credits ÷ 100,000 × $500"]].map(m=>`<div class="card metric"><small>${m[0]}</small><b>${m[1]}</b><span>${m[2]}</span></div>`).join("")}</div>
<div class="cols"><div>${card("By agent",tbl(["Agent","#Conversations","#Actions / conv.","#Actions","#Flex Credits"],rows.map(r=>[esc(r[0]),r[1].toLocaleString("en-US"),r[2].toFixed(1),r[3].toLocaleString("en-US"),(r[3]*20).toLocaleString("en-US")])),{i:"report"})}
${card("Einstein Trust Layer · audit trail",tbl(["Time","Agent","User","Prompt / action","Masking","Toxicity","Feedback"],S.audit.slice(-6).reverse().concat([["7:31 AM","Advisor Relationship Assistant","Tom Reyes","Get Advisor Priorities","2 fields masked","0.01","👍"],["7:12 AM","Partner Gateway Advisor Service Agent","Agent user","Answer Questions with Knowledge","Email masked","0.00","—"],["6:58 AM","Application Operations Agent","Lena Park","Classify Document Issue","1 field masked","0.02","👍"]])),{i:"shield"})}</div>
<div>${card("Partner Gateway Advisor Service Agent",`${[["Resolved without hand-off","78%"],["Transferred to a specialist","22%"],["Average handle time (agent)","1m 40s"],["Refusals (out of scope)","4%"]].map(r=>`<div class="row" style="justify-content:space-between;border-bottom:1px solid var(--bd2);padding:6px 0"><span class="muted">${r[0]}</span><b>${r[1]}</b></div>`).join("")}`,{i:"chat"})}</div></div>`;};

/* ================= Setup ================= */
const APEX=`public with sharing class GetMyApplicationStatus {
    public class Request {
        @InvocableVariable(label='Messaging Session Id' required=true)
        public Id messagingSessionId;
        @InvocableVariable(label='Application Number')
        public String applicationNumber;
    }
    public class Result {
        @InvocableVariable(label='Found') public Boolean found;
        @InvocableVariable(label='Status') public String status;
        @InvocableVariable(label='Current Step') public String currentStep;
        @InvocableVariable(label='Missing Items') public List<String> missingItems;
    }

    @InvocableMethod(label='Get My Application Status'
        description='Status of the verified advisor\\'s own Donor Applications only')
    public static List<Result> run(List<Request> requests) {
        List<Result> results = new List<Result>();
        for (Request r : requests) {
            // Identity comes from the verified messaging session, never from chat text
            MessagingSession ms = [SELECT MessagingEndUser.ContactId
                                   FROM MessagingSession
                                   WHERE Id = :r.messagingSessionId
                                   WITH USER_MODE LIMIT 1];
            Id advisorId = ms.MessagingEndUser.ContactId;
            Result res = new Result();
            res.found = false;
            // Ownership filter: only applications where this advisor is the advisor of record
            for (Donor_Application__c app : [SELECT Status__c, Gateway_Step__c, Missing_Items__c
                                             FROM Donor_Application__c
                                             WHERE Advisor__c = :advisorId
                                             AND Name = :r.applicationNumber
                                             WITH USER_MODE LIMIT 1]) {
                res.found = true;
                res.status = app.Status__c;
                res.currentStep = app.Gateway_Step__c;
                res.missingItems = String.isBlank(app.Missing_Items__c)
                    ? new List<String>() : app.Missing_Items__c.split(';');
            }
            results.add(res);
        }
        return results;
    }
}`;
const SETUP={apex:["Apex Classes",["Name","Used by","API Version","Status"],[["GetMyApplicationStatus","Partner Gateway Advisor Service Agent","64.0","Active"],["GetMyApplicationStatusTest","Test class · 94% coverage","64.0","Active"],["VerifyAdvisorIdentity","Partner Gateway Advisor Service Agent","64.0","Active"],["AdvisorInsightService","Advisor Relationship Assistant","64.0","Active"],["FindStalledApplications","Application Operations Agent","64.0","Active"]]],
 flows:["Flows",["Flow Label","Type","Used by","Status"],[["Log Call","Autolaunched","Advisor Relationship Assistant",bdg("Active","ok")],["Create Follow-up Task","Autolaunched","Advisor Relationship Assistant",bdg("Active","ok")],["Application Abandoned Alert","Platform Event-Triggered","Data Cloud data action",bdg("Active","ok")],["Outreach Approval","Autolaunched","Advisor Engagement Agent",bdg("Active","ok")],["Post Swarm Request to Slack","Autolaunched","Application Operations Agent",bdg("Active","ok")],["Route to Advisor Service","Omni-Channel","Partner Gateway Advisor Service Agent",bdg("Active","ok")]]],
 prompts:["Prompt Templates",["Template","Type","Grounded on","Used by"],[["Advisor Call Brief","Flex","Contact, Data Cloud data graph, Opportunities","Advisor Relationship Assistant"],["Follow-up Email","Sales Email","Contact, Next Best Action","Advisor Relationship Assistant"],["Handoff Summary","Flex","Messaging transcript, Contact","Service Console"],["Outreach Draft","Sales Email","Contact, segment, Knowledge","Advisor Engagement Agent"],["Coaching Brief","Flex","User activity, pipeline, outcomes","Sales Manager Coach"],["Document Issue Classifier","Flex","Donor Application, uploaded document metadata","Application Operations Agent"]]],
 users:["Agent Users",["User","Profile","Permission sets","Agent"],[["Partner Gateway Agent","Einstein Agent User","Partner Gateway Agent Access (read own-advisor applications via Apex, Knowledge read, Case create)","Partner Gateway Advisor Service Agent"],["Advisor Engagement Agent","Einstein Agent User","Engagement Agent Access (read segment fields, create draft emails)","Advisor Engagement Agent"]]],
 messaging:["Messaging Settings",["Channel","Type","Deployment","Routing"],[["Partner Gateway Chat","Messaging for In-App and Web","Embedded Service on AEF Partner Gateway (Experience Cloud)","Omni-Channel flow → Partner Gateway Advisor Service Agent → Advisor Service queue"]]],
 knowledge:["Knowledge",["Article","Covers","Status"],KN.map(k=>[k[0],k[1],bdg(k[2],k[2]==="Published"?"ok":"wn")])],
 map:["Solution map",["Screen","Use case","Agent","Topics and actions","Build type"],[["Home, Contact, Account (docked panel)","UC-A1","AG-01 Advisor Relationship Assistant","Advisor Insights, Follow-up Actions · Get Advisor Priorities, Prepare Call Brief, Log Call","Configuration + Apex + Prompt Templates"],["Slack DM","UC-A1","AG-01","Same topics in Slack","Configuration"],["Partner Gateway chat","UC-A2","AG-02 Partner Gateway Advisor Service Agent","Application Status, Program Questions, Requests & Escalation","Configuration + Apex"],["Service Console · Messaging Session","UC-A2","Omni-Channel hand-off","Handoff Summary prompt template","Configuration"],["Service Console · Application Ops","UC-A3","AG-03 Application Operations Agent","Intake Triage, Queue Management","Configuration + Flow + Prompt Templates"],["Outreach Approvals","UC-A4","AG-04 Advisor Engagement Agent","Outreach, Replies & Meetings","Configuration + Flow"],["Coaching","UC-A5","AG-05 Sales Manager Coach","Team Performance, Coaching","Configuration + Prompt Template"],["Agentforce Studio, Testing Center, Analytics","All","All five","Builder, batch tests, audit","Out of the box"]]]};
V.setup=()=>{const k=SETUP[S.id]?S.id:"apex";const d=SETUP[k];return `<section class="card"><div class="lvh">${ico("gear")}<div class="t1"><small>Setup</small><h1>${d[0]}</h1></div></div></section>
<div class="setup"><section class="card"><div class="tree" style="padding:6px">${["Custom Code","apex","Process Automation","flows","Agentforce","prompts","users","messaging","knowledge","Solution","map"].map(x=>SETUP[x]?`<a href="#setup_${x}" class="${x===k?"on":""}">${SETUP[x][0]}</a>`:`<b>${x}</b>`).join("")}</div></section>
<div><section class="card"><div class="cb">${tbl(d[1],d[2])}</div></section>
${k==="apex"?card("GetMyApplicationStatus.cls",`<pre class="code">${esc(APEX)}</pre><p class="muted sm">Object and field names are the proposed AEF data model; confirm against the org.</p>`,{i:"code"}):""}
${k==="map"?`<p class="muted sm">IDs (UC-A1…A5, AG-01…05) match the AEF Agentforce requirements and architecture documents.</p>`:""}</div></div>`;};
