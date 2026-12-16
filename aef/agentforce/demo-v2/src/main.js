/* ================= walkthrough: five agents, five use cases ================= */
const OB0=JSON.parse(JSON.stringify(OB));
const later=(f,ms)=>setTimeout(f,RM?0:ms);
const askAt=(v,q,ms=1300)=>later(()=>{if(S.view===v)ask(q);},ms);
const gwAt=(q,ms=900)=>later(()=>{if(S.view==="gw"){S.gwOpen=true;gwAsk(q);}},ms);
const G=[
 ["home","Intro","Five agents on one data foundation","AEF's people, advisors and operations team each get an agent, all grounded in the same Data 360 data.",()=>{S.nba={};S.filter="All";}],
 ["dc-profile","Foundation","Grounded in Data 360","Every agent reads the same unified advisor profile, insights and segments built in the Data 360 phase."],
 ["studio","Foundation","The five agents in Agentforce Studio","Built from Salesforce agent templates: two employee agents, a service agent, an SDR agent and a sales coach."],
 ["home","UC-A1","Advisor Relationship Assistant · priorities","Tom asks who to contact today. The agent ranks advisors and explains why, from Data Cloud insights.",()=>{S.nba={};askAt("home","Who should I contact today?");}],
 ["contact_sarah","UC-A1","A call brief in seconds","On Sarah's record the agent prepares a grounded call brief, with sources and visible reasoning.",()=>{S.ctab="Advisor 360";askAt("contact","Prepare a call brief for Sarah Chen");}],
 ["contact_sarah","UC-A1","It asks before it changes anything","Logging a call is an action. The agent shows what it will save and waits for Tom to confirm.",()=>{S.ctab="Advisor 360";askAt("contact","Log a call with Sarah: walked through the IPS step");}],
 ["contact_sarah","UC-A1","Guardrails","Asked which charity a donor should support, the agent declines and offers what it can do.",()=>{S.ctab="Advisor 360";askAt("contact","Which charity should the Chens support?");}],
 ["slack_dm","UC-A1","The same agent in Slack","Tom can ask the same agent from Slack. Same data, same permissions, same guardrails.",()=>{if(!S.slack.dm.length)later(()=>{if(S.view==="slack")slackSend("dm","Who should I contact today?");},1000);}],
 ["gw","UC-A2","Partner Gateway · advisor self-service","Sarah, an advisor, signs in to the Partner Gateway. Help is one click away, any time of day.",()=>{S.gwOpen=false;}],
 ["gw","UC-A2","Status from the verified session","The Service Agent identifies Sarah from her login, never from what she types, and reads only her applications.",()=>{S.gw=[];S.ms="none";S.gwOpen=true;gwAt(GWP[0]);}],
 ["gw","UC-A2","Program answers with a citation","Program questions are answered only from AEF's published knowledge, with the source shown.",()=>{S.gwOpen=true;if(S.ms!=="none"){S.gw=[];S.ms="none";}gwAt(GWP[2]);}],
 ["gw","UC-A2","Only her own data","Asked for another advisor's application, the agent declines and offers a specialist.",()=>{S.gwOpen=true;if(S.ms!=="none"){S.gw=[];S.ms="none";}gwAt(GWP[3]);}],
 ["gw","UC-A2","Hand-off to a person","Sarah asks for a person. The agent transfers the chat with a summary and opens a case.",()=>{S.gwOpen=true;if(S.ms!=="none"){S.gw=[];S.ms="none";}gwAt(GWP[4]);}],
 ["console","UC-A2","Omni-Channel routes the chat","In the Service Console, Lena Park sees the transferred chat waiting in Omni-Channel.",()=>{seedGw();if(S.ms==="active"||S.ms==="ended")S.ms="waiting";S.omni=true;}],
 ["msg_ms1","UC-A2","The specialist starts with context","Lena gets the AI summary, the transcript, the case and Sarah's 360, and replies without asking Sarah to repeat herself.",()=>{seedGw();if(S.ms==="waiting"){S.ms="active";S.gw.push({r:"sys",x:"Lena Park (AEF) joined the conversation."});}S.omni=false;S.mstab="Conversation";}],
 ["appops","UC-A3","Application Ops · 23 stuck applications","Data Cloud flags applications idle for 2+ days. The ops queue shows them with the likely issue."],
 ["appops","UC-A3","The agent triages the queue","The Application Operations Agent groups the queue by firm and issue, and flags Harbor Trust.",()=>askAt("appops","Triage today's stuck applications")],
 ["appops","UC-A3","Swarm in Slack, after confirmation","Lena asks for help in Slack. The agent drafts the post, with no donor details, and waits for her to confirm.",()=>askAt("appops","Post a swarm request to Slack")],
 ["slack_ops","UC-A3","The swarm request in Slack","The post lands in #aef-app-ops and a colleague picks it up.",()=>{if(!S.slack.ops.some(p=>p[0]==="Application Operations Agent"))BRAIN.ag3("swarm").c.apply();}],
 ["approvals","UC-A4","Advisor Engagement Agent · drafts for approval","The SDR agent drafts outreach for advisors in Data Cloud segments. Nothing is sent until the RM approves.",()=>{S.obSel="daniel";}],
 ["approvals","UC-A4","Consent stops outreach","Kevin Doyle is opted out, so the agent did not draft an email and created a call task instead.",()=>{S.obSel="kevin";}],
 ["approvals","UC-A4","Approve, send and handle the reply","Tom approves Daniel's email. When Daniel replies with a question, the agent answers from knowledge and proposes a meeting.",()=>{S.obSel="daniel";S.ob.daniel="Sent";S.obReply.daniel=REPLY.q("daniel");}],
 ["coaching","UC-A5","Sales Manager Coach · the team","Ravi Menon sees his team's pipeline, activity and at-risk relationships in one place.",()=>{S.coach=false;}],
 ["coaching","UC-A5","At-risk relationships","The coach finds relationships whose momentum dropped, using Snowflake data through Zero Copy.",()=>{S.coach=false;askAt("coaching","Which relationships are at risk?");}],
 ["coaching","UC-A5","A private coaching brief","The coach prepares a specific, private brief for Ravi's one-to-one with Tom.",()=>{askAt("coaching","Prepare a coaching brief for Tom Reyes");}],
 ["agent_ag2","Behind the scenes","Topics, instructions and actions","Each agent is configured in Agentforce Builder: topics, plain-language instructions and secure actions.",()=>{S.btopic=0;S.pv=[];later(()=>{if(S.view==="agent"){const q=GWP[0];S.pv=[{q,b:brain2(q)}];render();}},1200);}],
 ["testing","Behind the scenes","Tested before every release","Batch tests in Testing Center: 21 of 22 pass. The failure points to a missing Knowledge paragraph.",()=>{S.tsel="all";S.trun="running";later(()=>{S.trun="done";if(S.view==="testing")render();},1400);}],
 ["analytics","Behind the scenes","Usage, cost and the audit trail","Flex Credit consumption per agent, and the Einstein Trust Layer audit trail for every response."],
 ["setup_apex","Behind the scenes","Secure actions in Apex","The service agent's status action finds the advisor from the verified session and enforces record access."],
 ["setup_map","Summary","Solution map","Every screen traces to a use case, an agent, its topics and actions, and how it is built."]];
const NAR=G.map(g=>g[2]+". "+g[3]);
const REPLY={q:k=>[["adv",CT[k].n,"Thanks Tom. How are grants processed, and how long do they usually take?"],["bot","Advisor Engagement Agent","Grants are reviewed for eligibility and usually paid within a few business days (Granting Policy). Would 15 minutes with Tom this Thursday or Friday work?"],["adv",CT[k].n,"Thursday works."],["bot","Advisor Engagement Agent","Booked: Thursday 10:00 AM with Tom Reyes. Tom has the context from this thread."]],
 stop:k=>[["adv",CT[k].n,"Please stop emailing me."],["bot","Advisor Engagement Agent","Understood. You won't receive further emails from this program. Suppressed for 90 days; Tom has been notified."]]};

const TTS=NARRATED&&("speechSynthesis" in window);let VOICE=null,SPK=0,stmr=null;S.voice=TTS;
function pickVoice(){if(!TTS)return;const vs=speechSynthesis.getVoices().filter(v=>/^en(-|_|$)/i.test(v.lang));VOICE=vs.find(v=>/en-US/i.test(v.lang))||vs[0]||null;}
if(TTS){pickVoice();speechSynthesis.onvoiceschanged=pickVoice;}
function hush(){SPK++;clearTimeout(stmr);if(TTS)speechSynthesis.cancel();}
function speak(text,done){hush();if(!TTS||!S.voice){done&&done();return;}const u=new SpeechSynthesisUtterance(text);if(VOICE)u.voice=VOICE;u.onend=()=>done&&done();speechSynthesis.speak(u);}
let tmr=null,raf=null;
function renderGuide(){const g=G[S.step];$("#gs").textContent=`Step ${S.step+1} of ${G.length}`;$("#gt").innerHTML=`<b><span class="uc">${esc(g[1])}</span>${esc(g[2])}</b><span>${esc(g[3])}</span>`;
 $("#gsel").innerHTML=G.map((x,i)=>`<option value="${i}" ${i===S.step?"selected":""}>${i+1}. ${esc(x[1])} · ${esc(x[2])}</option>`).join("");$("#playb").textContent=S.play?"❚❚ Pause":"▶ Play";
 const vb=$("#voiceb");vb.hidden=!TTS;vb.textContent=S.voice?"🔊 Voice on":"🔇 Voice off";vb.setAttribute("aria-pressed",S.voice);setGH();}
function goStep(i,fromPlay){S.step=Math.max(0,Math.min(G.length-1,i));const g=G[S.step];ASKT++;S.agent=false;S.busy=false;S.gwBusy=false;S.chats={ag1:[],ag3:[],ag5:[]};S.omni=false;$("#layer").innerHTML="";
 if(appOf(g[0].split("_")[0])!=="gateway")S.gwOpen=false;
 if(g[4])g[4]();if(location.hash!=="#"+g[0])location.hash=g[0];else render();renderGuide();if(S.play)arm();else if(TTS&&S.voice&&!fromPlay)speak(NAR[S.step]);}
function arm(){clearTimeout(tmr);cancelAnimationFrame(raf);const D=11000,t0=performance.now(),pg=$("#pg");const f=n=>{const p=Math.min(1,(n-t0)/D);pg.style.width=p*100+"%";if(p<1&&S.play)raf=requestAnimationFrame(f);};raf=requestAnimationFrame(f);
 tmr=setTimeout(()=>{if(!S.play)return;if(S.step>=G.length-1){S.play=false;pg.style.width="0";renderGuide();return;}goStep(S.step+1,true);},D);}
function stopPlay(){S.play=false;hush();clearTimeout(tmr);cancelAnimationFrame(raf);$("#pg").style.width="0";}

/* ================= render & events ================= */
function setGH(){document.body.style.setProperty("--gh",$("#guide").offsetHeight+"px");}
function render(){if(!V[S.view])S.view="home";setGH();document.body.classList.toggle("cons",appOf(S.view)==="console");renderChrome();const gw=appOf(S.view)==="gateway";$(".band").hidden=gw;$("#main").classList.toggle("gwm",gw);$("#main").innerHTML=`<div class="enter">${V[S.view]()}</div>`;renderAgent();}
function toast(t){const l=$("#layer");l.innerHTML=`<div class="toast" role="status">${esc(t)}</div>`;setTimeout(()=>{if(l.firstChild&&l.firstChild.textContent===t)l.innerHTML="";},2600);}
const modal=(t,body,foot,w)=>{$("#layer").innerHTML=`<div class="backdrop" data-act="close"><div class="modal" role="dialog" aria-label="${esc(t)}" ${w?`style="width:min(${w}px,100%)"`:""}><header>${esc(t)}</header><div class="mb">${body}</div><footer><button class="btn" type="button" data-act="close">Cancel</button>${foot}</footer></div></div>`;const f=$("#layer textarea,#layer input");if(f)f.focus();};
function launcher(){$("#layer").innerHTML=`<div class="backdrop" data-act="close"><div class="modal" role="dialog" aria-label="App Launcher"><header>App Launcher</header><div class="mb"><div class="apps">${[["AEF Sales","Advisors, firms, pipeline, outreach and coaching","home","contact"],["AEF Service Console","Messaging sessions and application operations","console","case"],["AEF Partner Gateway","Experience Cloud site for financial advisors","gw","chat"],["Agentforce Studio","Agents, testing and analytics","studio","agent"],["Data Cloud","Data streams, identity, insights, segments","dc-home","cloud"],["Slack · connected workspace","Agents and alerts in Slack (illustrative)","slack_signals","hash"],["Setup","Apex, flows, prompt templates, agent users","setup_apex","gear"]].map(a=>`<button type="button" data-act="go" data-id="${a[2]}">${ico(a[3])}<span><b>${a[0]}</b><small>${a[1]}</small></span></button>`).join("")}</div></div><footer><button class="btn" type="button" data-act="close">Close</button></footer></div></div>`;}
function rejectModal(id){modal("Reject Recommendation",`<p style="margin-top:0">Why isn't this recommendation right for ${esc(CT[id].n)}? Your answer is used to tune future recommendations.</p>${["Already in contact with the advisor","Wrong timing","Not relevant to this advisor","Advisor asked not to be contacted","Other"].map((r,i)=>`<label style="display:flex;gap:8px;align-items:center;padding:6px 0"><input type="radio" name="rr" value="${r}" ${i?"":"checked"}> ${r}</label>`).join("")}`,`<button class="btn brand" type="button" data-act="rejectok" data-id="${id}">Reject</button>`,480);}
function route(){const h=decodeURIComponent(location.hash.slice(1));const u=h.indexOf("_");const v=u>0?h.slice(0,u):h;const prev=S.view+"_"+S.id;S.view=V[v]?v:"home";S.id=u>0?h.slice(u+1):(DEF[S.view]||"");
 if(S.view==="agent"&&prev!=="agent_"+S.id){S.btopic=0;S.pv=[];}window.scrollTo(0,0);render();}
function doSearch(q){const box=$("#sres");q=q.trim().toLowerCase();if(!q){box.hidden=true;return;}
 const items=[...CTO.map(k=>["contact_"+k,CT[k].n,"Contact","contact"]),...Object.keys(AC).map(k=>["account_"+k,AC[k].n,"Account","account"]),...Object.keys(AP).map(k=>["application_"+k,AP[k].no+" · "+AP[k].n,"Donor Application","doc"]),...Object.keys(FD).map(k=>["fund_"+k,FD[k].n,"Donor Fund","fund"]),...Object.keys(AGENTS).map(k=>["agent_"+k,AGENTS[k].n,"Agent","agent"])].filter(x=>x[1].toLowerCase().includes(q)).slice(0,8);
 box.innerHTML=items.length?items.map(x=>`<a href="#${x[0]}" data-act="sgo">${ico(x[3],"sm")}<span>${esc(x[1])} <small class="muted">· ${x[2]}</small></span></a>`).join(""):`<div class="muted sm" style="padding:10px 12px">No results for “${esc(q)}”</div>`;box.hidden=false;}
addEventListener("hashchange",route);
addEventListener("resize",()=>{setGH();placeAgent();});
addEventListener("scroll",placeAgent,{passive:true});
document.addEventListener("click",e=>{if(!e.target.closest(".search"))$("#sres").hidden=true;
 const b=e.target.closest("button,a,[data-act]");if(!b)return;const d=b.dataset;
 if(d.act==="close"&&b.classList.contains("backdrop")&&e.target!==b)return;
 if(d.act&&b.tagName==="A"&&d.act!=="sgo")e.preventDefault();
 if(d.tab){S[d.tab]=d.val;if(b.tagName==="A")e.preventDefault();render();return;}
 if(d.chan){S.chan=d.chan;render();return;}
 if(d.filter){S.filter=d.filter;render();return;}
 if(d.ask){ask(d.ask);return;}
 if(d.gw){gwAsk(d.gw);return;}
 if(d.toast){toast(d.toast);return;}
 const id=d.id,nm=id&&CT[id]?CT[id].n:"";
 switch(d.act){
  case"agent":S.agent=!S.agent;renderAgent();break;
  case"agentx":S.agent=false;renderAgent();break;
  case"agentnew":ASKT++;S.chats[agentFor()]=[];S.busy=false;renderAgent();break;
  case"cfm":confirmCard(id,d.val==="yes");break;
  case"accept":S.nba[id]="Accepted";if(!S.tasks.some(t=>t[0]===id))S.tasks.push([id,"Call "+nm+" · Next Best Action","Due today"]);toast(`Next Best Action accepted · call task created for ${nm}`);render();break;
  case"reject":rejectModal(id);break;
  case"rejectok":{const r=(document.querySelector('input[name="rr"]:checked')||{}).value||"Other";S.nba[id]="Rejected";S.rr[id]=r;$("#layer").innerHTML="";toast(`Rejected · reason “${r}” logged for tuning`);render();break;}
  case"snooze":S.nba[id]="Snoozed";toast("Snoozed for 7 days");render();break;
  case"logcall":modal("Log a Call",`<label class="sm">Contact<input value="${esc(nm)}" disabled style="width:100%;height:32px;margin:4px 0 10px"></label><label class="sm">Comments<textarea id="lcnote" rows="4">Walked through the IPS step</textarea></label>`,`<button class="btn brand" type="button" data-act="logok" data-id="${id}">Save</button>`,480);break;
  case"logok":{const n=($("#lcnote").value||"Call").trim();S.acts[id]=[["call","Call · "+n,"Salesforce · logged by Tom Reyes","Completed","ok","Today","Rep"]].concat(S.acts[id]||[]);$("#layer").innerHTML="";toast(`Call logged on ${nm}`);render();break;}
  case"refresh":toast("Refreshed");break;
  case"irrun":toast("Ruleset run started · about 14 minutes");break;
  case"launcher":launcher();break;
  case"close":$("#layer").innerHTML="";break;
  case"go":$("#layer").innerHTML="";location.hash=id;break;
  case"sgo":$("#sres").hidden=true;$("#gsearch").value="";break;
  case"omni":S.omni=!S.omni;renderUtil();break;
  case"accept-ms":S.ms="active";S.omni=false;S.mstab="Conversation";S.gw.push({r:"sys",x:"Lena Park (AEF) joined the conversation."});toast("Accepted · Messaging Session with Sarah Chen");location.hash="msg_ms1";render();break;
  case"decline-ms":S.omni=false;renderUtil();toast("Declined · routed to the next available specialist");break;
  case"endms":if(S.ms==="active"){S.ms="ended";S.gw.push({r:"sys",x:"Lena Park ended the chat. Case 00031207 stays open for follow-up."});toast("Chat ended · Case 00031207 updated");render();}break;
  case"gwopen":S.gwOpen=true;renderAgent();scrollGw();break;
  case"gwclose":S.gwOpen=false;renderAgent();break;
  case"obsel":S.obSel=id;render();break;
  case"obok":S.ob[id]="Sent";toast(`Approved · email sent to ${nm} from Tom Reyes`);render();break;
  case"obedit":modal("Edit Draft",`<label class="sm">Body<textarea id="obbody" rows="10">${esc(OB[id].body)}</textarea></label>`,`<button class="btn brand" type="button" data-act="obsave" data-id="${id}">Save</button>`,560);break;
  case"obsave":OB[id].body=$("#obbody").value;$("#layer").innerHTML="";toast("Draft updated");render();break;
  case"obno":modal("Reject Draft",`<p style="margin-top:0">Why reject this draft? The agent learns from your reason.</p>${["Wrong timing","Not the right message","I'll contact the advisor myself","Other"].map((r,i)=>`<label style="display:flex;gap:8px;align-items:center;padding:6px 0"><input type="radio" name="orr" value="${r}" ${i?"":"checked"}> ${r}</label>`).join("")}`,`<button class="btn brand" type="button" data-act="obnook" data-id="${id}">Reject</button>`,480);break;
  case"obnook":{const r=(document.querySelector('input[name="orr"]:checked')||{}).value||"Other";S.ob[id]="Rejected";$("#layer").innerHTML="";toast(`Draft rejected · “${r}”`);render();break;}
  case"obreply":S.obReply[id]=REPLY[d.val](id);if(d.val==="stop")S.ob[id]="Stopped · suppressed 90 days";render();break;
  case"btopic":S.btopic=+id;render();break;
  case"pv":{const q=d.val;S.pv=[{q,b:BRAIN[id](q)}].concat(S.pv).slice(0,3);render();break;}
  case"tsel":S.tsel=id;render();break;
  case"trun":if(S.trun!=="running"){S.trun="running";render();later(()=>{S.trun="done";if(S.view==="testing")render();toast("Test run complete");},1400);}break;
  case"reset":{stopPlay();ASKT++;const st=S.step;S=S0();S.step=st;S.voice=TTS;Object.keys(OB0).forEach(k=>OB[k]=JSON.parse(JSON.stringify(OB0[k])));location.hash==="#home"?render():(location.hash="home");renderGuide();toast("Demo reset");break;}
  case"prev":stopPlay();goStep(S.step-1);break;
  case"next":stopPlay();goStep(S.step+1);break;
  case"voice":S.voice=!S.voice;if(!S.voice)hush();renderGuide();break;
  case"play":if(S.play){stopPlay();renderGuide();}else{S.play=true;goStep(S.step,true);}break;}});
document.addEventListener("change",e=>{if(e.target.id==="gsel"){stopPlay();goStep(+e.target.value);}});
document.addEventListener("input",e=>{if(e.target.id==="gsearch")doSearch(e.target.value);});
document.addEventListener("submit",e=>{const id=e.target.id;if(!["agf","gwf","repf","skf"].includes(id))return;e.preventDefault();
 if(id==="agf"){const q=$("#agq").value.trim();if(q)ask(q);}
 if(id==="gwf"){const q=$("#gwq").value.trim();if(q)gwAsk(q);}
 if(id==="repf"){const q=$("#repq").value.trim();if(q){S.gw.push({r:"h",x:q});toast("Sent to Sarah on Partner Gateway");render();}}
 if(id==="skf"){const q=$("#skq").value.trim();if(q)slackSend(["signals","ops","dm"].includes(S.id)?S.id:"signals",q);}});
document.addEventListener("keydown",e=>{if(e.key!=="Escape")return;if($("#layer .backdrop")){$("#layer").innerHTML="";return;}if(!$("#sres").hidden){$("#sres").hidden=true;return;}if(S.omni){S.omni=false;renderUtil();return;}if(S.gwOpen&&appOf(S.view)==="gateway"){S.gwOpen=false;renderAgent();return;}if(S.agent){S.agent=false;renderAgent();}});
route();renderGuide();setGH();
