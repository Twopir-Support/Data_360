{
const $=s=>document.querySelector(s), $$=s=>[...document.querySelectorAll(s)];
const esc=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const T0=new Date();T0.setHours(0,0,0,0);
const day=n=>{const d=new Date(T0);d.setDate(d.getDate()-n);return d};
const fd=n=>day(n).toLocaleDateString('en-US',{month:'short',day:'numeric'});
const ago=n=>n<=0?(n===0?'today':'in '+(-n)+' day'+(n===-1?'':'s')):n===1?'yesterday':n+' days ago';
const due=n=>n<0?'Overdue '+(-n)+'d':n===0?'Due today':'Due '+fd(-n);
const m=v=>v>=1e6?'$'+(v/1e6).toFixed(2).replace(/\.?0+$/,'')+'M':v>=1e3?'$'+Math.round(v/1e3)+'K':'$'+v;
const mf=v=>'$'+v.toLocaleString('en-US');
const nowT=new Date().toLocaleTimeString('en-US',{hour:'numeric',minute:'2-digit'});
const ADV=Object.fromEntries(ADVISORS.map(a=>[a.key,a])), FIRM=Object.fromEntries(FIRMS.map(f=>[f.key,f]));
const SRCC={'Sales Cloud':'var(--brand)','Service Cloud':'#0b827c','Partner Gateway':'var(--ok)','Account Engagement':'var(--warn)','Marketing':'var(--warn)','Snowflake (DAF platform)':'#29b5e8','Data 360':'#7f56d9','Marketing Cloud Next':'#e06d00','Agentforce':'var(--ai)'};
const src=(s,extra)=>`<span class="src"><i style="background:${SRCC[s]||'var(--mute)'}"></i>${esc(s)}${extra?' · '+esc(extra):''}</span>`;
const idt=s=>`<span class="idtag">${s}</span>`;
let S;
function init(){S={apps:APPS.map(a=>({...a,docs:a.docs.map(d=>[...d])})),cases:CASES.map(c=>({...c,feed:[...c.feed]})),tasks:TASKS0.map(t=>({...t})),acts:JSON.parse(JSON.stringify(ACTS)),touch:{},nba:{},excl:{},d360:'streams',rt:{},report:null,dashRM:'all',lf:{owner:'mine',seg:'',q:''},af:{stage:'',stalled:false,owner:'all'},sort:{advisors:['score',-1],applications:['last',-1],firms:['assets',-1]},cc:'00012871',jr:'Stalled application assist',chat:[],pend:{},slack:[],uid:0};
 S.slack=[
 {who:'AEF Signals',bot:1,t:2,body:`<b>Stalled application</b> · Okafor Family Giving Fund (Maya Brennan, Harborline Wealth Partners). No status change or upload for 7 days. Pending: custodian account agreement. Open case 00012871.`,btns:[['Open record','go','application-app-1042'],['Create task','slack-task','app-1042']],id:'sk-alert',tag:'DA-01 · UC3-BR-02'},
 {who:'AEF Signals',bot:1,t:1,body:`<b>Stalled application</b> · Patel Family Foundation Fund (Grace Whitaker, Summit Ridge Financial). Submitted 8 days ago; letter of authorization pending.`,btns:[['Open record','go','application-app-1045']],tag:'DA-01'},
 {who:'AEF Signals',bot:1,t:0,body:'',digest:1,id:'sk-digest',tag:'UC-02 · CI-05 daily digest'},
 {who:'Priya Nair',t:0,body:'Jordan, can we get the Okafor paperwork re-signed this week? That fund is $750K.'},
 {who:'Jordan Ellis',t:0,body:'@Advisor Relationship Assistant summarise Maya Brennan before my call'},
 {who:'Advisor Relationship Assistant',ai:1,t:0,body:'',sum:'maya-brennan',tag:'AF-01 · agent in Slack'}];
}
init();
const advApps=k=>S.apps.filter(a=>a.adv===k), advFunds=k=>FUNDS.filter(f=>f.adv===k), advCases=k=>S.cases.filter(c=>c.adv===k);
const stalled=a=>a.stage!=='Funded'&&a.last>=7;
const score=a=>Math.round(.4*a.bv+.35*a.eng+.25*a.mom);
const touch=a=>S.touch[a.key]??a.touch;
const sum=(arr,f)=>arr.reduce((s,x)=>s+f(x),0);
const assets=k=>sum(advFunds(k),f=>f.assets);
const lastFund=k=>{const fs=advFunds(k);return fs.length?Math.min(...fs.map(f=>f.opened)):null};
const firmAdv=fk=>ADVISORS.filter(a=>a.firm===fk);
const segMembers=id=>ADVISORS.filter(a=>{
 if(id==='SEG-01')return a.reg<=60&&!advFunds(a.key).length;
 if(id==='SEG-02')return a.bv>=80&&a.eng<50;
 if(id==='SEG-03'){const l=lastFund(a.key);return l!==null&&l>365}
 if(id==='SEG-04')return advApps(a.key).some(stalled);});
const segsOf=k=>SEGS.filter(s=>segMembers(s.id).some(a=>a.key===k)).map(s=>s.id);
const journeyOf=a=>{if(!a.consent)return{j:null,why:'No email consent (UC5-BR-01)'};if(S.excl[a.key])return{j:null,why:'Excluded by RM (UC5-BR-03)'};
 const ss=segsOf(a.key);for(const id of ['SEG-04','SEG-01','SEG-03','SEG-02'])if(ss.includes(id))return{j:SEGS.find(s=>s.id===id).journey,seg:id};return{j:null,why:'Not in a journey segment'}};
const fullName=a=>a.first+' '+a.last;
const NBA={'maya-brennan':'Call Maya about the Okafor application: custodian paperwork rejected 5 days ago','nina-alvarez':'Thank Nina for the Abernathy Fund and confirm Sullivan account opening','grace-whitaker':'Follow up on the Patel application (8 days without movement)','hannah-osei':'Send the gift-acceptance policy and confirm the Chen funding date','sofia-marchetti':'Welcome call: registered 20 days ago, draft application idle 12 days','daniel-reyes':'Share the review timeline for the Harlow application','thomas-grant':'Re-engage: $4.25M in funds and no touch in 74 days','robert-kim':'Invite to the year-end giving webinar: no new fund in 30 months'};
const toastEl=$('#toast');let tt;
function toast(t){toastEl.textContent=t;toastEl.hidden=false;clearTimeout(tt);tt=setTimeout(()=>toastEl.hidden=true,3200)}
const go=h=>{if(location.hash.slice(1)===h)render();else location.hash=h};
const alink=(k)=>`<button class="lnk" data-go="contact-${k}">${esc(fullName(ADV[k]))}</button>`;
const flink=(k)=>`<button class="lnk" data-go="account-${k}">${esc(FIRM[k].name)}</button>`;
const applink=a=>`<button class="lnk" data-go="application-${a.id}">${esc(a.name)}</button>`;
const stPill=a=>a.stage==='Funded'?'<span class="pill ok">Funded</span>':stalled(a)?`<span class="pill warn">${esc(a.stage)} · stalled</span>`:`<span class="pill b">${esc(a.stage)}</span>`;
const ringH=(v,big)=>`<div class="ring" style="--v:${v}${big?'':';width:44px;height:44px;font-size:15px'}"><b>${v}</b></div>`;

/* ---------- views ---------- */
function vHome(){
 const mine=ADVISORS.filter(a=>a.owner===ME), myApps=S.apps.filter(a=>ADV[a.adv].owner===ME);
 const st=myApps.filter(stalled), tasks=S.tasks.filter(t=>t.owner===ME&&!t.done);
 const recs=mine.filter(a=>NBA[a.key]).sort((a,b)=>score(b)-score(a)).slice(0,10);
 return `<div class="alert ok" style="align-items:center"><div><b>Good morning, Jordan.</b> ${st.length} stalled applications and ${recs.filter(a=>!S.nba[a.key]).length} recommendations are waiting. Scores refreshed ${fd(0)}, 6:00 AM ${idt('CI-05')}</div></div>
 <div class="g4" style="margin-bottom:14px">${[['My advisors',mine.length],['Open tasks',tasks.length],['Stalled applications',st.length],['Fund assets (my advisors)',m(sum(mine,a=>assets(a.key)))]].map(k=>`<div class="kpi"><span>${k[0]}</span><b>${k[1]}</b></div>`).join('')}</div>
 <div class="rec"><div>
 <section class="card" id="ui05"><h2>Next best actions <span>${idt('UI-05')} ${idt('SCR-03')}</span></h2>
 <p class="sm mute" style="margin:0 0 8px">Ranked by priority score (CI-05). Owned advisors only, max 10 a day (UC2-BR-03). Dismissed items are hidden for 30 days (UC2-BR-04).</p>
 <div class="tw"><table><thead><tr><th>Advisor</th><th>Score</th><th>Recommendation</th><th></th></tr></thead><tbody>
 ${recs.map(a=>{const s=S.nba[a.key];return `<tr><td>${alink(a.key)}<br><span class="sm mute">${esc(FIRM[a.firm].name)}</span></td><td>${ringH(score(a))}</td><td>${esc(NBA[a.key])}<br><span class="sm mute">Why: ${esc(a.reasons[0])}</span></td><td style="white-space:nowrap">${s?`<span class="pill ${s==='accepted'?'ok':''}">${s==='accepted'?'Task created':'Dismissed · back '+fd(-30)}</span>`:`<button class="btn sm p" data-act="nba-ok" data-k="${a.key}">Accept</button> <button class="btn sm" data-act="nba-no" data-k="${a.key}">Dismiss</button>`}</td></tr>`}).join('')}
 </tbody></table></div></section>
 <section class="card" id="stalled-card"><h2>My stalled applications ${idt('UC-03')}</h2>
 ${st.length?`<div class="tw"><table><thead><tr><th>Application</th><th>Advisor</th><th>Stage</th><th class="n">Idle</th></tr></thead><tbody>${st.map(a=>`<tr><td>${applink(a)}</td><td>${alink(a.adv)}</td><td>${stPill(a)}</td><td class="n">${a.last} days</td></tr>`).join('')}</tbody></table></div>`:'<p class="empty">No stalled applications.</p>'}</section>
 </div><div>
 <section class="card"><h2>My tasks</h2><ul class="tl">${tasks.map(t=>`<li><span class="sm">${due(t.due)}</span><span><label style="display:flex;gap:8px;align-items:flex-start"><input type="checkbox" data-act="task-done" data-k="${t.id}" style="min-height:20px;width:20px;height:20px" aria-label="Complete ${esc(t.subj)}"><span>${esc(t.subj)}<small>${t.adv?esc(fullName(ADV[t.adv]))+' · ':''}${esc(t.src)}</small></span></label></span></li>`).join('')||'<li><span></span><span class="mute">All done.</span></li>'}</ul></section>
 <section class="card rl"><h2>Recent records</h2><ul>${['maya-brennan','nina-alvarez','grace-whitaker'].map(k=>`<li>${alink(k)} <span class="mute">· Advisor</span></li>`).join('')}<li>${flink('harborline')} <span class="mute">· Firm</span></li><li>${applink(S.apps[0])} <span class="mute">· Application</span></li></ul></section>
 </div></div>`}

function sortBy(list,key,dir,getters){const g=getters[key];return [...list].sort((a,b)=>{const x=g(a),y=g(b);return (x>y?1:x<y?-1:0)*dir})}
const th=(view,key,label,n)=>{const [k,d]=S.sort[view];return `<th${n?' class="n"':''} aria-sort="${k===key?(d>0?'ascending':'descending'):'none'}"><button data-act="sort" data-v="${view}" data-k="${key}">${label}${k===key?(d>0?' ▲':' ▼'):''}</button></th>`};
function vAdvisors(){
 const f=S.lf;let L=ADVISORS.filter(a=>(f.owner==='all'||a.owner===(f.owner==='mine'?ME:f.owner))&&(!f.seg||segsOf(a.key).includes(f.seg))&&(!f.q||(fullName(a)+' '+FIRM[a.firm].name).toLowerCase().includes(f.q.toLowerCase())));
 const G={name:a=>a.last,firm:a=>FIRM[a.firm].name,owner:a=>a.owner,score:score,assets:a=>assets(a.key),touch:touch};
 L=sortBy(L,...S.sort.advisors,G);
 return `<section class="card"><h2>Advisors <span class="sm mute">${L.length} items · Contact list view</span></h2>
 <div class="filt" id="adv-filter"><label>Owner <select id="f-owner" data-f="owner"><option value="mine">My advisors</option><option value="all">All advisors</option><option value="dana">Dana Whitfield</option></select></label>
 <label>Segment <select id="f-seg" data-f="seg"><option value="">Any</option>${SEGS.map(s=>`<option value="${s.id}">${s.id} ${esc(s.name)}</option>`).join('')}</select></label>
 <label>Search <input id="f-q" data-f="q" placeholder="Name or firm" value="${esc(f.q)}"></label></div>
 <div class="tw"><table><thead><tr>${th('advisors','name','Name')}${th('advisors','firm','Firm')}${th('advisors','owner','Owner')}${th('advisors','score','Priority',1)}${th('advisors','assets','Fund assets',1)}${th('advisors','touch','Last touch',1)}<th>Segments</th></tr></thead><tbody>
 ${L.map(a=>`<tr class="click" data-go="contact-${a.key}" tabindex="0"><td><b>${esc(fullName(a))}</b>${a.cred?' <span class="sm mute">'+a.cred+'</span>':''}</td><td>${esc(FIRM[a.firm].name)}</td><td>${esc(RMS[a.owner].name)}</td><td class="n">${score(a)}</td><td class="n">${m(assets(a.key))}</td><td class="n">${ago(touch(a))}</td><td>${segsOf(a.key).map(s=>`<span class="pill b">${s}</span>`).join(' ')}</td></tr>`).join('')||'<tr><td colspan="7" class="empty">No advisors match these filters.</td></tr>'}
 </tbody></table></div></section>`}
const firmAssets=k=>sum(firmAdv(k),a=>assets(a.key));
function vFirms(){
 const G={name:f=>f.name,type:f=>f.type,owner:f=>f.owner,advisors:f=>firmAdv(f.key).length,assets:f=>firmAssets(f.key),stage:f=>f.stage};
 const L=sortBy(FIRMS,...S.sort.firms,G);
 return `<section class="card"><h2>Firms <span class="sm mute">${L.length} items · Account list view</span></h2><div class="tw"><table><thead><tr>${th('firms','name','Firm')}${th('firms','type','Type')}${th('firms','owner','Owner')}${th('firms','advisors','Advisors',1)}${th('firms','assets','Fund assets',1)}${th('firms','stage','Relationship')}</tr></thead><tbody>
 ${L.map(f=>`<tr class="click" data-go="account-${f.key}" tabindex="0"><td><b>${esc(f.name)}</b><br><span class="sm mute">${esc(f.city)}</span></td><td>${esc(f.type)}</td><td>${esc(RMS[f.owner].name)}</td><td class="n">${firmAdv(f.key).length}</td><td class="n">${m(firmAssets(f.key))}</td><td>${esc(f.stage)}</td></tr>`).join('')}</tbody></table></div></section>`}
function vApps(){
 const f=S.af;let L=S.apps.filter(a=>(!f.stage||a.stage===f.stage)&&(!f.stalled||stalled(a))&&(f.owner==='all'||ADV[a.adv].owner===ME));
 const G={id:a=>a.id,name:a=>a.name,adv:a=>ADV[a.adv].last,stage:a=>STAGES.indexOf(a.stage),amt:a=>a.amt,last:a=>a.stage==='Funded'?-1:a.last};
 L=sortBy(L,...S.sort.applications,G);
 return `<section class="card"><h2>Donor applications <span class="sm mute">${L.length} items · ${idt('SCR-04')}</span></h2>
 <div class="filt" id="app-filter"><label>Stage <select id="a-stage" data-af="stage"><option value="">All stages</option>${STAGES.map(s=>`<option${f.stage===s?' selected':''}>${s}</option>`).join('')}</select></label>
 <label>Owner <select id="a-owner" data-af="owner"><option value="all">All RMs</option><option value="mine"${f.owner==='mine'?' selected':''}>My advisors</option></select></label>
 <label><input type="checkbox" id="a-stalled" data-af="stalled" ${f.stalled?'checked':''} style="width:20px;height:20px;min-height:20px"> Stalled only (7+ days idle, UC3-BR-01)</label></div>
 <div class="tw"><table><thead><tr>${th('applications','id','ID')}${th('applications','name','Fund name')}${th('applications','adv','Advisor')}${th('applications','stage','Stage')}${th('applications','amt','Initial gift',1)}${th('applications','last','Idle',1)}</tr></thead><tbody>
 ${L.map(a=>`<tr class="click" data-go="application-${a.id}" tabindex="0"><td>${a.id.toUpperCase()}</td><td><b>${esc(a.name)}</b></td><td>${esc(fullName(ADV[a.adv]))}<br><span class="sm mute">${esc(FIRM[ADV[a.adv].firm].name)}</span></td><td>${stPill(a)}</td><td class="n">${mf(a.amt)}</td><td class="n">${a.stage==='Funded'?'—':a.last+' d'}</td></tr>`).join('')||'<tr><td colspan="6" class="empty">No applications match.</td></tr>'}
 </tbody></table></div></section>`}

function hl(icoBg,ico,label,title,sub,fields,acts){return `<section class="card"><div class="hlts"><div class="ico" style="background:${icoBg}">${ico}</div><div style="flex:1 1 220px"><div class="sm mute">${label}</div><h1>${title}</h1><div class="sm mute">${sub}</div></div><div class="acts">${acts||''}</div></div><div class="hf">${fields.map(f=>`<div><span>${f[0]}</span>${f[1]}</div>`).join('')}</div>`}
const pathH=(steps,cur)=>{const i=steps.indexOf(cur);return `<div class="path" role="list" aria-label="Path">${steps.map((s,j)=>`<span role="listitem" class="${j<i?'done':j===i?'cur':''}">${j<i?'✓ ':''}${s}</span>`).join('')}</div>`};
const rtabs=(id,tabs)=>{const cur=S.rt[id]||tabs[0];return `<div class="rtabs" role="tablist">${tabs.map(t=>`<button role="tab" aria-selected="${t===cur}" data-act="rtab" data-k="${id}" data-v="${t}">${t}</button>`).join('')}</div>`};
function ui01(k,compact){const a=ADV[k],fs=advFunds(k),ap=advApps(k),cs=advCases(k).filter(c=>c.status==='Open');
 const srcs=SOURCES[k]||[{sys:'Sales Cloud'},{sys:'Partner Gateway'}];
 return `<section class="card" id="ui01"><h2>Advisor 360 summary <span>${idt('UI-01')} <span class="pill">Custom development · LWC</span></span></h2>
 <div class="u360"><div><span>Donor funds</span><b>${fs.length}</b></div><div><span>Fund assets</span><b>${m(sum(fs,f=>f.assets))}</b></div><div><span>Contributions, 12 mo</span><b>${m(sum(fs,f=>f.c12))}</b></div><div><span>Grants, 12 mo</span><b>${m(sum(fs,f=>f.g12))}</b></div>
 ${compact?'':`<div><span>Applications in flight</span><b>${ap.filter(x=>x.stage!=='Funded').length}</b></div><div><span>Stalled</span><b style="color:${ap.some(stalled)?'var(--warn)':'inherit'}">${ap.filter(stalled).length}</b></div><div><span>Open cases</span><b>${cs.length}</b></div><div><span>Last touch</span><b style="font-size:16px">${ago(touch(a))}</b></div>`}</div>
 <p class="sm mute" style="margin:8px 0 0">Fund figures: ${src('Snowflake (DAF platform)','federated, as of '+fd(0)+' 6:00 AM')} Advisor-level aggregates only (UC1-BR-03, UC1-BR-04). ${idt('CI-02')}</p>
 <div id="srcbadges" style="margin-top:8px;display:flex;gap:6px;flex-wrap:wrap;align-items:center"><span class="sm"><b>Unified profile</b> from ${srcs.length} source records:</span>${srcs.map(s=>src(s.sys,s.obj)).join('')} ${idt('ADV1')}</div></section>`}
function ui02(a){const s=score(a);return `<section class="card" id="ui02"><h2>Priority score <span>${idt('UI-02')} ${idt('CI-05')} <span class="pill">Configuration · copy field enrichment</span></span></h2>
 <div class="score">${ringH(s,1)}<div style="flex:1"><b>Top reasons</b><ul class="rs">${a.reasons.map(r=>`<li>${esc(r)}</li>`).join('')}</ul></div></div>
 <div class="bars" style="margin-top:10px">${[['Business value (40%)',a.bv,'CI-02'],['Engagement (35%)',a.eng,'CI-01'],['Momentum (25%)',a.mom,'CI-05']].map(r=>`<div class="row"><span>${r[0]}</span><div class="tr"><i style="width:${r[1]}%"></i></div><span>${r[1]} ${idt(r[2])}</span></div>`).join('')}</div>
 <p class="sm mute" style="margin:6px 0 0">Weights 40/35/25 are a Proposed Requirement pending Head of Sales approval (UC2-BR-01). Reasons in plain language (UC2-BR-02).</p></section>`}
function ui04(k){const ap=advApps(k);return `<section class="card" id="ui04"><h2>Application-to-fund funnel <span>${idt('UI-04')} ${idt('CI-03')}</span></h2>
 <div class="funnel">${STAGES.map(s=>{const n=ap.filter(a=>a.stage===s);return `<div class="${n.some(stalled)?'st':''}"><b>${n.length}</b>${s}${n.some(stalled)?'<br><small>stalled</small>':''}</div>`}).join('')}</div>
 <p class="sm mute" style="margin:8px 0 0">Path: Won Opportunity → Donor Application → Donor Fund → Investment Account.</p></section>`}
function timeline(k,n){const a=ADV[k];let items=(S.acts[k]||[[touch(a),'Email','Opened AEF advisor newsletter','Account Engagement'],[touch(a)+12,'Meeting','Check-in with '+RMS[a.owner].name,'Sales Cloud'],[touch(a)+30,'Gateway','Signed in to Partner Gateway','Partner Gateway']]).slice().sort((x,y)=>x[0]-y[0]);
 if(n)items=items.slice(0,n);
 return `<section class="card" id="ui03"><h2>Engagement timeline <span>${idt('UI-03')} ${idt('CI-01')} <span class="pill">Configuration · related list enrichment</span></span></h2><ul class="tl">${items.map(i=>`<li><span class="sm">${fd(i[0])}<small>${ago(i[0])}</small></span><span><b>${esc(i[1])}</b> · ${esc(i[2])}<br>${src(i[3])}</span></li>`).join('')}</ul></section>`}
function vContact(k){const a=ADV[k];if(!a)return notFound();const ap=advApps(k),fs=advFunds(k),cs=advCases(k),tk=S.tasks.filter(t=>t.adv===k&&!t.done),jo=journeyOf(a);
 const tab=S.rt['c']||'Overview';
 return hl('#7f56d9',a.first[0]+a.last[0],'Advisor (Contact) · '+idt('SCR-01'),esc(fullName(a))+(a.cred?' <span class="mute" style="font-size:16px">'+a.cred+'</span>':''),esc(a.title)+' · '+flink(a.firm),
 [['Owner',esc(RMS[a.owner].name)],['Phone',esc(a.phone)],['Email',esc(a.email)],['Priority',`<span class="pill b">${score(a)} / 100</span>`],['Segments',segsOf(k).map(s=>`<span class="pill b">${s}</span>`).join(' ')||'—']],
 `<button class="btn" data-act="ask" data-q="Log a call with ${esc(fullName(a))}">Log a call</button><button class="btn" data-act="ask" data-q="Create a follow-up task for ${esc(fullName(a))}">New task</button><button class="btn ai" data-act="ask" data-q="Prepare me for my meeting with ${esc(fullName(a))}">Ask assistant</button>`)
 +pathH(['Prospect','Registered','First application','Active','Strategic'],a.rel)+`</section>
 <div class="rec"><div>${rtabs('c',['Overview','Activity','Details'])}
 ${tab==='Overview'?ui01(k)+`<div class="g2">${ui02(a)}${ui04(k)}</div>`+timeline(k,4):tab==='Activity'?timeline(k)+`<section class="card"><h2>Open tasks</h2><ul class="tl">${tk.map(t=>`<li><span class="sm">${due(t.due)}</span><span>${esc(t.subj)}<small>${esc(t.src)}</small></span></li>`).join('')||'<li><span></span><span class="mute">None</span></li>'}</ul></section>`
 :`<section class="card"><h2>Details</h2><div class="hf" style="gap:12px 32px">${[['First name',a.first],['Last name',a.last],['Designation',a.cred||'—'],['Title',a.title],['Firm',FIRM[a.firm].name],['FINRA CRD number','Not captured · To Be Validated (MR-1, R-02)'],['Email consent',a.consent?'Opted in (Contact Point Consent)':'Opted out'],['Partner Gateway registered',fd(a.reg)],['Relationship stage',a.rel]].map(f=>`<div><span>${f[0]}</span>${esc(f[1])}</div>`).join('')}</div></section>
 <section class="card"><h2>Source records ${idt('MR-1..MR-3')}</h2><div class="tw"><table><thead><tr><th>Source</th><th>Record</th><th>Name</th><th>Email</th><th>Phone</th><th>Matched by</th></tr></thead><tbody>${(SOURCES[k]||[{sys:'Sales Cloud',obj:'Contact',id:'003…',name:fullName(a),email:a.email,phone:a.phone},{sys:'Partner Gateway',obj:'Registration',id:'GW-…',name:fullName(a),email:a.email,phone:a.phone,rule:'MR-2'}]).map(s=>`<tr><td>${src(s.sys)}</td><td>${esc(s.obj)} ${esc(s.id)}</td><td>${esc(s.name)}</td><td>${esc(s.email)||'—'}</td><td>${esc(s.phone)||'—'}</td><td class="sm">${esc(s.rule||'Anchor record')}</td></tr>`).join('')}</tbody></table></div></section>`}
 </div><aside>
 <section class="card rl"><h3>Donor applications (${ap.length})</h3><ul>${ap.map(x=>`<li>${applink(x)}<br>${stPill(x)} <span class="mute">${mf(x.amt)}</span></li>`).join('')||'<li class="mute">None</li>'}</ul></section>
 <section class="card rl" id="rl-funds"><h3>Donor funds (${fs.length}) <span class="pill">Federated</span></h3><ul>${fs.map(f=>`<li><button class="lnk" data-go="fund-${f.id}">${esc(f.name)}</button><br><span class="mute">${m(f.assets)} · ${esc(f.cust)} ${f.acct}</span></li>`).join('')||'<li class="mute">No funds yet</li>'}</ul><p class="sm mute" style="margin:6px 0 0">${src('Snowflake (DAF platform)','zero copy · INT-05')}</p></section>
 <section class="card rl" id="rl-cases"><h3>Cases (${cs.length})</h3><ul>${cs.map(c=>`<li><button class="lnk" data-go="case-${c.id}">${c.id}</button> <span class="pill ${c.status==='Open'?'warn':'ok'}">${c.status}</span><br>${esc(c.subj)}</li>`).join('')||'<li class="mute">None</li>'}</ul><p class="sm mute" style="margin:6px 0 0">${src('Service Cloud')} ${idt('AD-11')}</p></section>
 <section class="card rl" id="rl-journey"><h3>Marketing journey ${idt('UC-05')}</h3><ul><li>${jo.j?`<span class="pill ok">Active</span> <b>${esc(jo.j)}</b><br><span class="mute">Entered via ${jo.seg} · ${src('Marketing Cloud Next')}</span><br><button class="btn sm" data-act="excl" data-k="${k}">Exclude from journeys</button>`:`<span class="mute">${esc(jo.why)}</span>${S.excl[k]?`<br><button class="btn sm" data-act="excl" data-k="${k}">Re-include</button>`:''}`}</li></ul></section>
 </aside></div>`}
function vAccount(k){const f=FIRM[k];if(!f)return notFound();const ad=firmAdv(k),ap=S.apps.filter(a=>ADV[a.adv].firm===k),fs=FUNDS.filter(x=>ADV[x.adv].firm===k);
 return hl('#0b827c',f.name.split(' ').map(w=>w[0]).slice(0,2).join(''),'Firm (Account) · '+idt('SCR-02'),esc(f.name),esc(f.type)+' · '+esc(f.city),[['Owner',esc(RMS[f.owner].name)],['Website',esc(f.web)],['Firm ID',esc(f.fid)+' (MR-4)'],['Unified account',idt('FRM1')]])
 +pathH(['Prospect','Onboarding','Active','Strategic'],f.stage)+`</section>
 <div class="rec"><div><section class="card" id="ui06"><h2>Firm roll-up <span>${idt('UI-06')} ${idt('CI-04')} <span class="pill">Configuration · copy field enrichment</span></span></h2>
 <div class="u360"><div><span>Advisors</span><b>${ad.length}</b></div><div><span>Donor funds</span><b>${fs.length}</b></div><div><span>Fund assets</span><b>${m(sum(fs,x=>x.assets))}</b></div><div><span>Contributions, 12 mo</span><b>${m(sum(fs,x=>x.c12))}</b></div><div><span>Grants, 12 mo</span><b>${m(sum(fs,x=>x.g12))}</b></div><div><span>Applications in flight</span><b>${ap.filter(x=>x.stage!=='Funded').length}</b></div><div><span>Stalled</span><b>${ap.filter(stalled).length}</b></div><div><span>Avg priority</span><b>${Math.round(sum(ad,score)/ad.length)}</b></div></div>
 <p class="sm mute" style="margin:8px 0 0">Aggregated to the unified firm (FRM1). ${src('Data 360','CI-04, as of '+fd(0))}</p></section>
 <section class="card"><h2>Advisors at this firm</h2><div class="tw"><table><thead><tr><th>Advisor</th><th>Owner</th><th class="n">Priority</th><th class="n">Fund assets</th></tr></thead><tbody>${ad.map(a=>`<tr class="click" data-go="contact-${a.key}" tabindex="0"><td><b>${esc(fullName(a))}</b></td><td>${esc(RMS[a.owner].name)}</td><td class="n">${score(a)}</td><td class="n">${m(assets(a.key))}</td></tr>`).join('')}</tbody></table></div></section></div>
 <aside><section class="card rl"><h3>Donor applications (${ap.length})</h3><ul>${ap.map(x=>`<li>${applink(x)}<br>${stPill(x)}</li>`).join('')||'<li class="mute">None</li>'}</ul></section>
 <section class="card rl"><h3>Opportunities</h3><ul><li>FY pipeline: ${ap.filter(x=>x.stage!=='Funded').length} open · ${mf(sum(ap.filter(x=>x.stage!=='Funded'),x=>x.amt))}<br><span class="mute">Won Opportunities create Donor Applications (Known Context progression)</span></li></ul></section></aside></div>`}
function vApp(id){const a=S.apps.find(x=>x.id===id);if(!a)return notFound();const adv=ADV[a.adv],tk=S.tasks.filter(t=>t.subj.includes(a.name)),cs=a.case&&S.cases.find(c=>c.id===a.case),fund=a.fund&&FUNDS.find(f=>f.id===a.fund);
 return hl('#e06d00','DA','Donor application · '+a.id.toUpperCase()+' · '+idt('SCR-04'),esc(a.name),'Advisor '+alink(a.adv)+' · '+flink(adv.firm),[['Initial gift',mf(a.amt)],['Custodian',esc(a.cust)],['Last status change or upload',ago(a.last)],['Owner (RM)',esc(RMS[adv.owner].name)]],`<button class="btn" data-go="gateway">View in Partner Gateway</button><button class="btn ai" data-act="ask" data-q="What is the status of ${esc(a.name)}?">Ask assistant</button>`)
 +pathH(STAGES,a.stage)+`</section>
 ${stalled(a)?`<div class="alert warn" id="stall-alert"><div style="flex:1 1 260px"><b>Stalled ${a.last} days.</b> No status change or document upload for 7+ days (UC3-BR-01). Data action ${idt('DA-01')} created one follow-up task for ${esc(RMS[adv.owner].name)} and one Slack alert (UC3-BR-02).${a.last>=14?' Escalated to manager (UC3-BR-03).':''}</div><button class="btn sm" data-go="slack">See Slack alert</button></div>`:a.stage!=='Funded'?'<div class="alert ok" id="stall-alert"><div>Moving: last activity '+ago(a.last)+'.</div></div>':''}
 <div class="rec"><div><section class="card" id="docs"><h2>Required documents</h2>${a.docs.map(d=>`<div class="doc"><span>${esc(d[0])}</span><span class="pill ${/Received/.test(d[1])?'ok':/Rejected/.test(d[1])?'bad':'warn'}">${esc(d[1])}</span></div>`).join('')}<p class="sm mute" style="margin:8px 0 0">Document exchange happens in Partner Gateway (UC3-BR-04). ${src('Partner Gateway','INT-03')}</p></section>
 <section class="card"><h2>Progression</h2><div class="jr">${[['Won Opportunity','Closed Won'],['Donor Application',a.stage],['Donor Fund',fund?fund.name:'Not yet'],['Investment Account',fund?esc(fund.cust)+' '+fund.acct:'Not yet']].map(s=>`<div class="st"><b>${s[0]}</b>${esc(s[1])}</div>`).join('<span aria-hidden="true" style="align-self:center">→</span>')}</div><p class="sm mute" style="margin:8px 0 0">Object names are descriptive; AEF's API names are To Be Validated.</p></section></div>
 <aside><section class="card rl"><h3>Tasks (${tk.length})</h3><ul>${tk.map(t=>`<li>${esc(t.subj)}<br><span class="mute">${t.done?'Completed':due(t.due)} · ${esc(t.src)}</span></li>`).join('')||'<li class="mute">None</li>'}</ul></section>
 <section class="card rl"><h3>Case</h3><ul>${cs?`<li><button class="lnk" data-go="case-${cs.id}">${cs.id}</button> <span class="pill ${cs.status==='Open'?'warn':'ok'}">${cs.status}</span><br>${esc(cs.subj)}</li>`:'<li class="mute">None</li>'}</ul></section></aside></div>`}
function vFund(id){const f=FUNDS.find(x=>x.id===id);if(!f)return notFound();
 return hl('#29b5e8','DF','Donor fund · federated record','<span>'+esc(f.name)+'</span>','Advisor '+alink(f.adv),[['Fund assets',mf(f.assets)],['Contributions, 12 mo',mf(f.c12)],['Grants, 12 mo',mf(f.g12)],['Opened',fd(f.opened)],['Custodian',esc(f.cust)],['Investment account',f.acct]])+`</section>
 <div class="alert ai"><div>Read-only in Salesforce. Queried live from Snowflake through Data 360 zero-copy federation (${idt('AD-03')} ${idt('INT-05')}); the source system is AEF's DAF administration platform (Assumption, To Be Validated). Donor names are not shown (UC1-BR-03).</div></div>`}
function notFound(){return '<section class="card"><h2>Record not found</h2><p>This demo route does not exist. <button class="lnk" data-go="home">Go to Home</button></p></section>'}

/* reports & dashboard */
const REPORTS=[
 {id:'r1',n:'Stalled applications by RM',d:'Applications idle 7+ days (UC3-BR-01)',cols:['Application','Advisor','RM','Stage','Idle'],rows:()=>S.apps.filter(stalled).map(a=>[a.name,fullName(ADV[a.adv]),RMS[ADV[a.adv].owner].name,a.stage,a.last+' d'])},
 {id:'r2',n:'Advisors by priority score',d:'CI-05 score, all RMs',cols:['Advisor','Firm','RM','Score'],rows:()=>[...ADVISORS].sort((a,b)=>score(b)-score(a)).map(a=>[fullName(a),FIRM[a.firm].name,RMS[a.owner].name,score(a)])},
 {id:'r3',n:'Fund assets by firm',d:'Federated from Snowflake (CI-04)',cols:['Firm','Funds','Fund assets'],rows:()=>{const r=FIRMS.map(f=>[f.name,FUNDS.filter(x=>ADV[x.adv].firm===f.key).length,firmAssets(f.key)]);r.push(['Total',FUNDS.length,sum(FUNDS,x=>x.assets)]);return r.map(x=>[x[0],x[1],mf(x[2])])}},
 {id:'r4',n:'Application pipeline by stage',d:'All donor applications',cols:['Stage','Applications','Initial gifts'],rows:()=>STAGES.map(s=>{const L=S.apps.filter(a=>a.stage===s);return [s,L.length,mf(sum(L,a=>a.amt))]})}];
function vReports(){const r=REPORTS.find(x=>x.id===S.report);
 return `<section class="card"><h2>Reports <span class="sm mute">Standard reports for operational lists (AD-10)</span></h2><div class="lgrid">${REPORTS.map(x=>`<button data-act="report" data-k="${x.id}" aria-pressed="${S.report===x.id}"><b>${x.n}</b><small>${x.d}</small></button>`).join('')}</div></section>
 ${r?`<section class="card" id="report-view"><h2>${r.n} <span class="sm mute">${r.rows().length} rows · run ${fd(0)} ${nowT}</span></h2><div class="tw"><table><thead><tr>${r.cols.map(c=>`<th>${c}</th>`).join('')}</tr></thead><tbody>${r.rows().map(row=>`<tr>${row.map(c=>`<td>${esc(c)}</td>`).join('')}</tr>`).join('')}</tbody></table></div></section>`:'<p class="mute">Choose a report to run it.</p>'}`}
function vDash(){const rm=S.dashRM,ad=ADVISORS.filter(a=>rm==='all'||a.owner===rm),ks=new Set(ad.map(a=>a.key)),fs=FUNDS.filter(f=>ks.has(f.adv)),ap=S.apps.filter(a=>ks.has(a.adv));
 const byFirm=FIRMS.map(f=>[f.name,sum(fs.filter(x=>ADV[x.adv].firm===f.key),x=>x.assets)]).filter(x=>x[1]>0).sort((a,b)=>b[1]-a[1]),mx=Math.max(1,...byFirm.map(x=>x[1]));
 const bands=[['80–100',a=>score(a)>=80],['60–79',a=>score(a)>=60&&score(a)<80],['40–59',a=>score(a)>=40&&score(a)<60],['Under 40',a=>score(a)<40]].map(b=>[b[0],ad.filter(b[1]).length]);
 return `<div class="tn"><div class="tnh"><div><div class="sm mute">Tableau Next · illustrative ${idt('SCR-05')} ${idt('AD-10')}</div><h2>Advisor performance and priorities</h2></div>
 <label class="sm">RM <select id="dash-rm" data-act-change="dash"><option value="all"${rm==='all'?' selected':''}>All RMs</option><option value="jordan"${rm==='jordan'?' selected':''}>Jordan Ellis</option><option value="dana"${rm==='dana'?' selected':''}>Dana Whitfield</option></select></label></div>
 <div class="g4" style="margin-bottom:12px">${[['Fund assets',m(sum(fs,f=>f.assets))],['Donor funds',fs.length],['Contributions, 12 mo',m(sum(fs,f=>f.c12))],['Grants, 12 mo',m(sum(fs,f=>f.g12))],['Advisors',ad.length],['Applications in flight',ap.filter(a=>a.stage!=='Funded').length],['Stalled applications',ap.filter(stalled).length],['Avg priority',ad.length?Math.round(sum(ad,score)/ad.length):0]].map(k=>`<div class="kpi"><span>${k[0]}</span><b>${k[1]}</b></div>`).join('')}</div>
 <div class="g2"><div class="chart"><h3>Fund assets by firm</h3><div class="bars">${byFirm.map(x=>`<div class="row"><span>${esc(x[0])}</span><div class="tr"><i style="width:${x[1]/mx*100}%"></i></div><span>${m(x[1])}</span></div>`).join('')}</div></div>
 <div class="chart"><h3>Application funnel</h3><div class="funnel" style="margin-top:8px">${STAGES.map(s=>{const n=ap.filter(a=>a.stage===s);return `<div class="${n.some(stalled)?'st':''}"><b>${n.length}</b>${s}</div>`}).join('')}</div></div>
 <div class="chart" id="dash-prio"><h3>Priority distribution (CI-05)</h3><div class="bars">${bands.map(b=>`<div class="row"><span>${b[0]}</span><div class="tr"><i style="width:${ad.length?b[1]/ad.length*100:0}%"></i></div><span>${b[1]} advisors</span></div>`).join('')}</div></div>
 <div class="chart"><h3>Top priorities</h3><div class="tw"><table><tbody>${[...ad].sort((a,b)=>score(b)-score(a)).slice(0,5).map(a=>`<tr class="click" data-go="contact-${a.key}" tabindex="0"><td>${esc(fullName(a))}</td><td class="n">${score(a)}</td></tr>`).join('')}</tbody></table></div></div></div>
 <p class="sm mute" style="margin:10px 0 0">Totals reconcile with the Funds related lists, Firms list and the "Fund assets by firm" report. Built on a Data 360 semantic model (Recommendation; Tableau Next licence To Be Validated).</p></div>`}

/* Data 360 */
function vD360(){const t=S.d360,tabs=[['streams','Data streams'],['mapping','Data model'],['ir','Identity resolution'],['ci','Calculated insights'],['seg','Segments'],['act','Activations'],['da','Data actions']];
 let b='';
 if(t==='streams'){const R=[['Contact','Sales Cloud','CRM connector (Sales bundle)','Profile','Incremental ~10 min',12,'INT-01'],['Account','Sales Cloud','CRM connector','Profile','Incremental ~10 min',6,'INT-01'],['Donor Application','Sales Cloud','CRM connector (custom object)','Other','Incremental ~10 min',S.apps.length,'INT-01'],['Task and Event','Sales Cloud','CRM connector','Engagement','Incremental ~10 min',86,'INT-01'],['Case','Service Cloud','CRM connector (Service bundle)','Other','Incremental ~10 min',S.cases.length,'INT-02'],['Gateway Registration','Partner Gateway','Ingestion API or CRM connector (AD-04)','Profile','Streaming',11,'INT-03'],['Gateway Event','Partner Gateway','Ingestion API streaming','Engagement','Streaming (~3 min)',214,'INT-03'],['Prospect','Account Engagement','Marketing connector (TBV)','Profile','Daily',6,'INT-04'],['Email Engagement','Account Engagement','Marketing connector (TBV)','Engagement','Daily',1380,'INT-04'],['DAF_FUND_SUMMARY','Snowflake','Zero copy · query federation','Federated','Live query + acceleration',FUNDS.length,'INT-05'],['DAF_CONTRIBUTION','Snowflake','Zero copy · query federation','Federated','Live query',41,'INT-05'],['DAF_GRANT','Snowflake','Zero copy · query federation','Federated','Live query',128,'INT-05']];
  b=`<p class="sm mute">Snowflake has no batch ingestion connector in Data 360; it is reached by zero-copy federation (AD-03). Record counts are demo sample data.</p><div class="tw"><table id="streams-table"><thead><tr><th>Data stream</th><th>Source</th><th>Connector</th><th>Category</th><th>Refresh</th><th class="n">Records</th><th>ID</th></tr></thead><tbody>${R.map(r=>`<tr><td><b>${r[0]}</b></td><td>${src(r[1]==='Snowflake'?'Snowflake (DAF platform)':r[1])}</td><td>${r[2]}</td><td>${r[3]}</td><td>${r[4]}</td><td class="n">${r[5].toLocaleString()}</td><td>${idt(r[6])}</td></tr>`).join('')}</tbody></table></div>`}
 if(t==='mapping'){const R=[['Contact (CRM)','Individual; Contact Point Email; Contact Point Phone; Party Identification','Standard'],['Account (CRM)','Account; Party Identification','Standard'],['Gateway Registration','Individual; Contact Point Email; Contact Point Phone','Standard'],['Gateway Event','Gateway Engagement (custom, engagement)','Proposed'],['Donor Application (CRM)','Donor Application (custom)','Proposed'],['DAF_FUND_SUMMARY (federated)','Donor Fund (custom)','Proposed'],['DAF_CONTRIBUTION / DAF_GRANT','Fund Transaction (custom)','Proposed'],['Case (CRM)','Case','Standard'],['Email Engagement','Email Engagement','Standard'],['Prospect','Individual; Contact Point Email; Contact Point Consent','Standard']];
  b=`<div class="tw"><table><thead><tr><th>Data lake object (DLO)</th><th>→ Data model objects (DMO)</th><th>Type</th></tr></thead><tbody>${R.map(r=>`<tr><td>${r[0]}</td><td>${r[1]}</td><td><span class="pill ${r[2]==='Proposed'?'warn':'b'}">${r[2]}</span></td></tr>`).join('')}</tbody></table></div><p class="sm mute">Custom DMO names are descriptive and Proposed; final API names are set in build.</p>`}
 if(t==='ir'){const s=SOURCES['maya-brennan'];
  b=`<div class="g4" style="margin-bottom:12px">${[['Source profiles',29],['Unified individuals',ADVISORS.length],['Consolidation rate','59%'],['Last run',fd(0)+' 2:00 AM']].map(k=>`<div class="kpi"><span>${k[0]}</span><b>${k[1]}</b></div>`).join('')}</div>
  <section class="card" id="ir-maya"><h3>Maya Brennan: 3 source records → 1 unified individual</h3><div class="ir"><div>${s.map(x=>`<div class="s">${src(x.sys,x.obj)}<br><b>${esc(x.name)}</b><br>${esc(x.email)}${x.phone?'<br>'+esc(x.phone):''}</div>`).join('')}</div><div class="m">MR-2 and MR-3 match<br>→<br>Source Priority reconciliation</div><div class="u"><span class="sm mute">Unified Individual · ADV1</span><br><b>Maya Brennan</b><br>Email: maya.brennan@harborline.example <span class="sm mute">(Last Updated)</span><br>Alt email: mbrennan.home@mailbox.example<br>Phone: (614) 555-0142<br>Firm: Harborline Wealth Partners</div></div>
  <p class="sm mute">CRD number is not captured in any source in this demo, so MR-1 cannot fire (R-02, To Be Validated).</p></section>
  <div class="tw"><table><thead><tr><th>Rule</th><th>Ruleset</th><th>Criteria</th><th class="n">Matches</th></tr></thead><tbody>${[['MR-1','ADV1 Individual','Party Identification: CRD number (exact)',0],['MR-2','ADV1 Individual','Exact Normalized email + Fuzzy (medium) first name + Exact last name',11],['MR-3','ADV1 Individual','Exact Normalized phone + Exact last name + Fuzzy first name',6],['MR-4','FRM1 Account','Firm ID, or Exact name + Exact Normalized website domain',6]].map(r=>`<tr><td>${idt(r[0])}</td><td>${r[1]}</td><td>${r[2]}</td><td class="n">${r[3]}</td></tr>`).join('')}</tbody></table></div><p class="sm mute">Reconciliation: Source Priority (Sales Cloud › Partner Gateway › marketing) for names; Last Updated for contact points. Source records are never overwritten (UC1-BR-01).</p>`}
 if(t==='ci'){const a=ADV['maya-brennan'];const R=[['CI-01','Advisor Engagement Score','90-day weighted email, web, gateway and meetings','Daily',a.eng],['CI-02','Advisor Business Value','Funds, fund assets, 12-month contributions and grants (federated inputs)','Daily',a.bv],['CI-03','Application Funnel Metrics','Started, submitted, approved, funded, average days per stage','Daily','1 stalled'],['CI-04','Firm Roll-up','CI-02 + CI-03 aggregated to the unified firm','Daily','Harborline '+m(firmAssets('harborline'))],['CI-05','Advisor Momentum and Priority','0.40 × CI-02 + 0.35 × CI-01 + 0.25 × momentum; top 3 reasons','Daily',score(a)],['SI-01','Gateway Activity Spike (streaming)','Application started or document events in a 1-hour window','Streaming','6 sessions / 7 days']];
  b=`<div class="tw"><table id="ci-table"><thead><tr><th>ID</th><th>Insight</th><th>Logic</th><th>Schedule</th><th>Maya Brennan</th></tr></thead><tbody>${R.map(r=>`<tr><td>${idt(r[0])}</td><td><b>${r[1]}</b></td><td>${r[2]}</td><td>${r[3]}</td><td>${r[4]}</td></tr>`).join('')}</tbody></table></div><p class="sm mute">Batch calculated insights run daily (AD-05). Streaming insights cannot be used in segments; SI-01 only triggers data actions.</p>`}
 if(t==='seg'){b=`<div class="tw"><table id="seg-table"><thead><tr><th>Segment</th><th>Criteria</th><th class="n">Members</th><th>Members</th><th>Publish</th></tr></thead><tbody>${SEGS.map(s=>{const M=segMembers(s.id);return `<tr><td>${idt(s.id)} <b>${esc(s.name)}</b></td><td>${esc(s.ci)}</td><td class="n">${M.length}</td><td>${M.map(a=>alink(a.key)).join(', ')||'—'}</td><td>Daily (Standard)</td></tr>`}).join('')}</tbody></table></div><p class="sm mute">Segment on Unified Individual (ADV1). Membership updates as records change in this demo.</p>`}
 if(t==='act'){b=`<div class="tw"><table id="act-table"><thead><tr><th>Activation</th><th>Target</th><th class="n">In segment</th><th class="n">Activated</th><th>Excluded</th></tr></thead><tbody>${SEGS.map(s=>{const M=segMembers(s.id),A=M.filter(a=>journeyOf(a).seg===s.id),X=M.filter(a=>!a.consent||S.excl[a.key]);return `<tr><td>${idt(s.id)} → ${esc(s.journey)}</td><td>${src('Marketing Cloud Next','INT-07')}</td><td class="n">${M.length}</td><td class="n">${A.length}</td><td class="sm">${X.map(a=>esc(fullName(a))+': '+esc(journeyOf(a).why)).join('; ')||'—'}${M.length>A.length+X.length?' Others held by a higher-priority journey (UC5-BR-02).':''}</td></tr>`}).join('')}</tbody></table></div><p class="sm mute">Contact point consent checked before activation (UC5-BR-01, SEC-06).</p>`}
 if(t==='da'){b=`<section class="card" id="da01"><h3>${idt('DA-01')} Stalled application follow-up</h3><dl class="hf" style="gap:10px 28px"><div><span>Trigger</span>Donor Application DMO: days since activity ≥ 7, or SI-01 spike</div><div><span>Target</span>Salesforce Platform Event</div><div><span>Consumer</span>Platform-event-triggered Flow: create one task + Slack alert (UC3-BR-02)</div><div><span>Dedupe</span>Skip if an open stall task exists</div></dl></section>
  <div class="tw"><table><thead><tr><th>Fired</th><th>Application</th><th>Result</th></tr></thead><tbody>${[[2,'app-1042','Task + Slack alert'],[1,'app-1045','Task + Slack alert'],[3,'app-1050','Task + Slack alert (Dana)'],[5,'app-1046','Task created']].map(r=>{const a=S.apps.find(x=>x.id===r[1]);return `<tr><td>${fd(r[0])}</td><td>${applink(a)}</td><td>${r[2]}</td></tr>`}).join('')}</tbody></table></div><p class="sm mute">Data actions do not write CRM records themselves; the Flow does (INT-06).</p>`}
 return `<section class="card"><h2>Data 360 <span>${idt('SCR-11')} <span class="sm mute">Data space: default (AD-12)</span></span></h2><div class="sub" role="group" aria-label="Data 360 areas">${tabs.map(x=>`<button data-act="d360" data-k="${x[0]}" aria-pressed="${t===x[0]}">${x[1]}</button>`).join('')}</div>${b}</section>`}

/* console */
function vConsole(){const c=S.cases.find(x=>x.id===S.cc)||S.cases[0],a=ADV[c.adv];
 return `<div class="cons"><div class="clist" role="list"><h2 style="margin-bottom:8px">Cases</h2>${S.cases.map(x=>`<button aria-current="${x.id===c.id}" data-act="case" data-k="${x.id}"><b>${x.id}</b> <span class="pill ${x.status==='Open'?'warn':'ok'}">${x.status}</span><br><span class="sm">${esc(x.subj)}</span></button>`).join('')}</div>
 <section class="card" id="case-detail"><div class="sm mute">Case · ${idt('SCR-09')}</div><h1>${esc(c.subj)}</h1><div class="hf"><div><span>Case</span>${c.id}</div><div><span>Status</span>${c.status}</div><div><span>Priority</span>${c.pri}</div><div><span>Advisor</span>${alink(c.adv)}</div><div><span>Opened</span>${ago(c.age)}</div>${c.app?`<div><span>Application</span>${applink(S.apps.find(x=>x.id===c.app))}</div>`:''}</div>
 <p>${esc(c.desc)}</p><div class="acts" style="margin:0 0 12px"><button class="btn ai" data-act="ask" data-q="Summarise open cases for ${esc(fullName(a))}">Summarise with assistant</button><button class="btn" data-act="case-post" data-k="${c.id}">Post update to advisor</button>${c.status==='Open'?`<button class="btn p" data-act="case-close" data-k="${c.id}">Close case</button>`:''}</div>
 <h3>Feed</h3><ul class="tl">${c.feed.slice().sort((x,y)=>x[0]-y[0]).map(f=>`<li><span class="sm">${fd(f[0])}</span><span>${esc(f[1])}</span></li>`).join('')}</ul></section>
 <div>${ui01(c.adv,1)}<section class="card"><h3>Priority ${score(a)}</h3><p class="sm">${esc(a.reasons[0])}</p><p class="sm mute">Service agents see relationship context; RMs see open cases on the advisor (CH-07).</p></section></div></div>`}

/* slack */
function digest(){const L=ADVISORS.filter(a=>a.owner===ME).sort((a,b)=>score(b)-score(a)).slice(0,5);return `<b>Good morning Jordan, your top 5 priorities</b><ol style="margin:4px 0;padding-left:20px">${L.map(a=>`<li>${alink(a.key)} · ${score(a)} · ${esc(a.reasons[0])}</li>`).join('')}</ol>`}
function shortSum(k){const a=ADV[k],fs=advFunds(k),st=advApps(k).filter(stalled),cs=advCases(k).filter(c=>c.status==='Open');return `<b>${esc(fullName(a))}</b>, ${esc(FIRM[a.firm].name)}: ${fs.length} funds, ${m(sum(fs,f=>f.assets))} in fund assets; priority ${score(a)}. ${st.length?`Stalled: ${st.map(x=>esc(x.name)+' ('+x.last+' days)').join(', ')}. `:''}${cs.length?`Open case: ${cs.map(c=>c.id+' '+esc(c.subj)).join('; ')}.`:''}<div class="cites">${src('Sales Cloud')}${src('Snowflake (DAF platform)','federated')}${src('Service Cloud')}</div>`}
function vSlack(){const col={bot:'#e06d00',ai:'#5a3fd1'};
 return `<div class="sm mute" style="margin-bottom:8px">Slack · illustrative channel view ${idt('SCR-07')} ${idt('AD-09')} · no donor PII in channels (SEC-10)</div><div class="sk"><div class="side"><div style="font-weight:700;margin-bottom:8px">AEF Sales (demo)</div><div class="on"># aef-advisor-signals</div><div># sales-east</div><div># ops-applications</div><div style="margin-top:10px;opacity:.8">Apps</div><div>Salesforce</div><div>Advisor Relationship Assistant</div></div>
 <div class="ch"><div class="chh"># aef-advisor-signals <span class="sm mute" style="font-weight:400">Private · stalled applications and priority digests</span></div><div class="feed" id="sk-feed">
 ${S.slack.map(x=>{const nm=x.who,c=x.bot?col.bot:x.ai?col.ai:nm==='Priya Nair'?'#0b827c':'#0176d3';return `<div class="sm1"${x.id?` id="${x.id}"`:''}><div class="a" style="background:${c}">${nm.split(' ').map(w=>w[0]).slice(0,2).join('')}</div><div><div class="who">${esc(nm)}${x.bot||x.ai?' <span class="pill">APP</span>':''}<small>${x.t?fd(x.t):'Today'}${x.tag?' · '+x.tag:''}</small></div>
 ${x.digest?`<div class="blk">${digest()}</div>`:x.sum?`<div class="blk" style="border-color:var(--ai)">${shortSum(x.sum)}</div>`:x.html?`<div class="blk" style="border-color:var(--ai)">${x.html}</div>`:x.bot?`<div class="blk" style="border-color:#e06d00">${x.body}</div>`:`<div>${esc(x.body)}</div>`}
 ${x.btns?`<div style="display:flex;gap:6px;margin-top:6px;flex-wrap:wrap">${x.btns.map(b=>b[1]==='go'?`<button class="btn sm" data-go="${b[2]}">${b[0]}</button>`:`<button class="btn sm" data-act="${b[1]}" data-k="${b[2]}">${b[0]}</button>`).join('')}<button class="btn sm ai" data-act="ask" data-q="Prepare me for my meeting with Maya Brennan">Ask assistant</button></div>`:''}</div></div>`}).join('')}
 </div><form class="comp" id="sk-form"><label for="sk-in" class="sm mute" style="position:absolute;left:-9999px">Message</label><input id="sk-in" placeholder="Message #aef-advisor-signals (mention @assistant)" autocomplete="off"><button class="btn p">Send</button></form></div></div>`}

/* marketing */
function vMkt(){const j=S.jr,seg=SEGS.find(s=>s.journey===j),M=segMembers(seg.id);
 return `<section class="card"><h2>Marketing Cloud Next <span>${idt('SCR-10')} ${idt('AD-08')}</span></h2><p class="sm mute" style="margin-top:0">Segments come from Data 360 (INT-07). Product ownership (Account Engagement vs Marketing Cloud Next) is To Be Validated (R-06).</p>
 <div class="g4">${SEGS.map(s=>`<button class="kpi" style="text-align:left;color:var(--ink);cursor:pointer${s.journey===j?';border-color:var(--brand);box-shadow:0 0 0 2px var(--brand)':''}" data-act="jr" data-k="${esc(s.journey)}"><span>${s.id} · ${esc(s.journey)}</span><b>${segMembers(s.id).length}</b><span>${esc(s.name)}</span></button>`).join('')}</div></section>
 <section class="card" id="jr-canvas"><h2>Journey: ${esc(j)} <span class="pill ok">Active</span></h2><div class="jr">${JOURNEYS[j].map((s,i)=>`<div class="st"><b>Step ${i+1}</b>${esc(s)}</div>`).join('')}</div><p class="sm mute">One journey per advisor at a time; priority: stalled application › new registrant › re-engagement (UC5-BR-02). Engagement returns to the advisor profile within 24 hours (UC5-BR-04, INT-10).</p></section>
 <section class="card" id="jr-members"><h2>${seg.id} members</h2><div class="tw"><table><thead><tr><th>Advisor</th><th>RM</th><th>Email consent</th><th>Journey placed</th><th>RM control</th></tr></thead><tbody>${M.map(a=>{const jo=journeyOf(a);return `<tr><td>${alink(a.key)}</td><td>${esc(RMS[a.owner].name)}</td><td>${a.consent?'<span class="pill ok">Opted in</span>':'<span class="pill bad">Opted out</span>'}</td><td>${jo.j?esc(jo.j):'<span class="mute">'+esc(jo.why)+'</span>'}</td><td>${a.consent?`<button class="btn sm" data-act="excl" data-k="${a.key}">${S.excl[a.key]?'Re-include':'Exclude'}</button>`:'—'}</td></tr>`}).join('')||'<tr><td colspan="5" class="empty">No members today.</td></tr>'}</tbody></table></div></section>`}

/* gateway */
function vGateway(){const k='maya-brennan',ap=advApps(k),a=S.apps.find(x=>x.id==='app-1042');
 return `<div class="sm mute" style="margin-bottom:8px">Partner Gateway · illustrative advisor portal on Experience Cloud ${idt('SCR-08')} · platform To Be Validated (AD-04)</div><div class="gw"><div class="gwh"><b>Partner Gateway</b><span>Signed in as Maya Brennan · Harborline Wealth Partners</span></div><div class="gwb">
 <div class="g2"><section class="card"><h2>My applications</h2><div class="tw"><table><thead><tr><th>Fund</th><th>Status</th><th>Updated</th></tr></thead><tbody>${ap.map(x=>`<tr><td>${esc(x.name)}</td><td>${x.stage==='Funded'?'<span class="pill ok">Funded</span>':stalled(x)?'<span class="pill warn">Action needed</span>':'<span class="pill b">'+esc(x.stage)+'</span>'}</td><td>${fd(x.last)}</td></tr>`).join('')}</tbody></table></div><p class="sm mute">Advisors see only their own applications (UC3-BR-04, SEC-09).</p></section>
 <section class="card" id="gw-docs"><h2>${esc(a.name)} · documents</h2>${a.docs.map((d,i)=>`<div class="doc"><span>${esc(d[0])}<br><span class="pill ${/Received/.test(d[1])?'ok':/Rejected/.test(d[1])?'bad':'warn'}">${esc(d[1])}</span></span>${/Rejected|Pending/.test(d[1])?`<button class="btn p" data-act="upload" data-k="${i}">Upload corrected document</button>`:''}</div>`).join('')}</section></div>
 <section class="card"><h2>Notifications</h2><ul class="tl">${[[a.last<1?0:5,a.last<1?'Thank you. Your custodian account agreement was received and is under review.':'Custodian account agreement returned: the signature does not match. Please re-sign and upload.'],[9,'Letter of authorization received for Okafor Family Giving Fund.'],[40,'Lindqvist Charitable Fund is funded.']].map(n=>`<li><span class="sm">${fd(n[0])}</span><span>${esc(n[1])}</span></li>`).join('')}</ul></section></div></div>`}

/* metadata */
function vMeta(){const R=[['Home · RM work list','#home','SCR-03','UI-05, CI-05, DA-01 tasks','Configuration','UC-02, UC2-BR-03/04'],['Advisor record','#contact-maya-brennan','SCR-01','UI-01 (LWC), UI-02, UI-03, UI-04, related lists','Custom development (UI-01) + Configuration','UC-01, UC1-BR-01..04'],['Firm record','#account-harborline','SCR-02','UI-06, CI-04','Configuration','UC-01'],['Donor application','#application-app-1042','SCR-04','UI-04, DA-01, docs','Configuration','UC-03, UC3-BR-01..04'],['Manager dashboard','#dashboard','SCR-05','Tableau Next on Data 360 semantic model','Configuration','UC-02, AD-10'],['Assistant panel','header button','SCR-06','AF-01..AF-08, topics, Trust Layer','Configuration + Flow; prompt templates','UC-04, UC4-BR-01..04, SEC-04/05'],['Slack channel','#slack','SCR-07','DA-01 alert, CI-05 digest, agent in Slack','Configuration (Flow Slack actions)','UC-02, UC-03, UC-04, AD-09'],['Partner Gateway','#gateway','SCR-08','Experience Cloud status + document upload','Configuration (if Experience Cloud)','UC-03, AD-04, SEC-09'],['Service console','#console','SCR-09','Case + UI-01 compact, AF-08','Out of the box + Configuration','UC-01, AD-11'],['Marketing','#marketing','SCR-10','SEG-01..04, journeys','Configuration','UC-05, UC5-BR-01..04'],['Data 360 app','#data360','SCR-11','Streams INT-01..05, MR-1..4, CI-01..05, SI-01, SEG, DA-01','Configuration (moves in data kits)','UC-01..05, AD-01..05']];
 return `<section class="card"><h2>Behind the scenes: screens to design IDs</h2><p class="sm mute" style="margin-top:0">IDs match the AEF Solution Architecture and BRD. Build types: Out of the box / Configuration / Custom development.</p><div class="tw"><table><thead><tr><th>Screen</th><th>Route</th><th>Screen ID</th><th>Components</th><th>Build type</th><th>Requirements</th></tr></thead><tbody>${R.map(r=>`<tr><td><b>${r[0]}</b></td><td>${r[1].startsWith('#')?`<button class="lnk" data-go="${r[1].slice(1)}">${r[1]}</button>`:r[1]}</td><td>${idt(r[2])}</td><td>${r[3]}</td><td>${r[4]}</td><td>${r[5]}</td></tr>`).join('')}</tbody></table></div></section>
 <section class="card"><h2>Agent actions</h2><div class="tw"><table><thead><tr><th>ID</th><th>Action</th><th>Type</th><th>Access</th></tr></thead><tbody>${[['AF-01','Summarise advisor relationship','Prompt template, data graph grounded','Read; user permissions'],['AF-02','Explain priority and next best action','Prompt template on CI-05','Read'],['AF-03','Get application and fund status','Flow (user mode)','Read; owner-restricted'],['AF-04','Draft follow-up email','Prompt template','Draft only (UC4-BR-03)'],['AF-05','Log call','Flow','Write after confirmation'],['AF-06','Create follow-up task','Flow','Write after confirmation'],['AF-07','Find my advisors by criteria','Flow','Owner-restricted'],['AF-08','Summarise open service cases','Prompt template / Flow','Read']].map(r=>`<tr><td>${idt(r[0])}</td><td>${r[1]}</td><td>${r[2]}</td><td>${r[3]}</td></tr>`).join('')}</tbody></table></div></section>`}

/* ---------- router ---------- */
const TABMAP={contact:'advisors',account:'firms',application:'applications',fund:'advisors','case':'console'};
function render(){const h=location.hash.slice(1)||'home';let v,tab=h;
 const mm=h.match(/^(contact|account|application|fund|case)-(.+)$/);
 if(mm){tab=TABMAP[mm[1]];v=mm[1]==='contact'?vContact(mm[2]):mm[1]==='account'?vAccount(mm[2]):mm[1]==='application'?vApp(mm[2]):mm[1]==='fund'?vFund(mm[2]):(S.cc=mm[2],vConsole())}
 else v=({home:vHome,advisors:vAdvisors,firms:vFirms,applications:vApps,reports:vReports,dashboard:vDash,data360:vD360,console:vConsole,slack:vSlack,marketing:vMkt,gateway:vGateway,metadata:vMeta}[h]||notFound)();
 const mainEl=$('#main');mainEl.innerHTML=v;
 $$('nav.tabs a').forEach(a=>a.getAttribute('href')==='#'+tab?a.setAttribute('aria-current','page'):a.removeAttribute('aria-current'));
 if(h==='advisors'){$('#f-owner').value=S.lf.owner;$('#f-seg').value=S.lf.seg}
 const f=$('#sk-feed');if(f)f.scrollTop=f.scrollHeight;
 if(WT.on)spot();
}
window.addEventListener('hashchange',()=>{render();if(!WT.on)window.scrollTo(0,0)});

/* ---------- assistant ---------- */
const asst=$('#asst'),msgs=$('#msgs');
function openA(){asst.hidden=false;$('#asst-btn').setAttribute('aria-expanded','true');drawChat()}
function closeA(){asst.hidden=true;$('#asst-btn').setAttribute('aria-expanded','false')}
function drawChat(){msgs.innerHTML=S.chat.length?S.chat.map(c=>`<div class="msg ${c.u?'u':'a'}">${c.u?esc(c.t):c.h}</div>`).join(''):`<div class="msg a">Hi Jordan. I can summarise advisors, explain priorities, check application status, draft follow-ups, and log calls or tasks after you confirm. I answer only from data you can access and I cite sources. ${src('Agentforce','Trust Layer on')}</div>`;msgs.scrollTop=msgs.scrollHeight}
const ctxAdv=()=>{const h=location.hash.slice(1),mm=h.match(/^contact-(.+)$/);if(mm&&ADV[mm[1]])return mm[1];const ma=h.match(/^application-(.+)$/);if(ma){const a=S.apps.find(x=>x.id===ma[1]);if(a)return a.adv}if(h==='console'||h.startsWith('case-')){const c=S.cases.find(x=>x.id===S.cc);if(c)return c.adv}return null};
const cites=(...a)=>`<div class="cites">${a.join('')}</div>`;
function reply(q){const t=q.toLowerCase();
 let k=ADVISORS.find(a=>t.includes(a.first.toLowerCase())||t.includes(a.last.toLowerCase()));k=k?k.key:ctxAdv();
 const who=k||'maya-brennan',a=ADV[who],nm=fullName(a),assumed=!k?`<p class="sm mute">No advisor in context, so I used your top priority, ${esc(nm)}.</p>`:'';
 if(/invest|bond|equit|allocation|portfolio|buy |sell |tax|deduct|legal|which charit|charity should|recommend (a )?charit|best charit/.test(t))
  return `<b>I can't help with that.</b> I don't give investment, tax or legal advice or recommend specific charities. That stays with the advisor and the donor, in line with AEF's independence (UC4-BR-02). I can summarise the relationship, check application status or draft a follow-up instead. ${cites(src('Agentforce','guardrail · topic out of scope'))}`;
 if(owned(who)===false&&/log|task|draft/.test(t))return `${esc(nm)} is owned by ${esc(RMS[a.owner].name)}. I can only act on advisors you own (SEC-04).`;
 if(/log/.test(t)&&/call/.test(t)){const id='p'+(++S.uid);S.pend[id]={type:'log',adv:who,subj:'Call: '+(who==='maya-brennan'?'Okafor custodian paperwork':'relationship check-in'),notes:who==='maya-brennan'?'Discussed re-signing the custodian account agreement; Maya will upload it via Partner Gateway this week.':'Checked in on upcoming giving plans.'};
  return `${idt('AF-05')} Ready to log this call. Please confirm.${confCard(id)}`}
 if(/task|remind|follow-up task|follow up task/.test(t)){const id='p'+(++S.uid);S.pend[id]={type:'task',adv:who,subj:'Follow up with '+a.first+(who==='maya-brennan'?' on re-signed custodian agreement':' on next steps'),due:2};return `${idt('AF-06')} I'll create this task. Please confirm.${confCard(id)}`}
 if(/draft|email|write/.test(t)){const d=who==='maya-brennan'?`Subject: Okafor Family Giving Fund, next step\n\nHi Maya,\n\nThanks for your time this week. Northbridge Custody returned the custodian account agreement because the signature did not match the application. Could you have it re-signed and upload it in Partner Gateway? Once it is received we can complete account opening.\n\nHappy to walk through it on a quick call.\n\nBest,\nJordan`:`Subject: Checking in\n\nHi ${a.first},\n\nI wanted to check in on your clients' giving plans and see whether AEF can help with anything before year end.\n\nBest,\nJordan`;
  return `${idt('AF-04')} Here is a draft. You review and send it; I never send emails (UC4-BR-03).<div class="draft" id="draft-text">${esc(d)}</div><div style="margin-top:6px"><button class="btn sm" data-act="copy">Copy draft</button></div>${cites(src('Sales Cloud','Contact'),src('Service Cloud','Case 00012871'))}`}
 if(/stalled|status|application|where is/.test(t)){const nameApp=S.apps.find(x=>t.includes(x.name.toLowerCase()));
  if(nameApp){const o=ADV[nameApp.adv];return `${idt('AF-03')} <b>${esc(nameApp.name)}</b> is at <b>${esc(nameApp.stage)}</b>${stalled(nameApp)?`, stalled ${nameApp.last} days`:''}. Documents: ${nameApp.docs.map(d=>esc(d[0])+' ('+esc(d[1])+')').join('; ')}.${nameApp.case?` Related case ${nameApp.case}.`:''} Advisor: ${esc(fullName(o))}.${cites(src('Sales Cloud','Donor Application'),src('Partner Gateway','documents'))}`}
  const mine=S.apps.filter(x=>stalled(x)&&ADV[x.adv].owner===ME),other=S.apps.filter(x=>stalled(x)&&ADV[x.adv].owner!==ME).length;
  return `${idt('AF-03')} You have <b>${mine.length} stalled applications</b>:<ul>${mine.map(x=>`<li><button class="lnk" data-go="application-${x.id}">${esc(x.name)}</button>: ${esc(x.stage)}, idle ${x.last} days (${esc(fullName(ADV[x.adv]))})</li>`).join('')}</ul>${other?`<p class="sm mute">${other} stalled application owned by another RM is not shown (UC4-BR-01).</p>`:''}${cites(src('Sales Cloud','Donor Application'),src('Data 360','CI-03'))}`}
 if(/why|priority|next best|nba|score/.test(t))return `${idt('AF-02')} ${esc(nm)}'s priority is <b>${score(a)}/100</b>.<h4>Top reasons</h4><ul>${a.reasons.map(r=>`<li>${esc(r)}</li>`).join('')}</ul><h4>Next best action</h4>${esc(NBA[who]||'Keep in regular contact.')}${assumed}${cites(src('Data 360','CI-05 · '+fd(0)),src('Snowflake (DAF platform)','CI-02 inputs'))}`;
 if(/dormant|find|which advisors|who should|list my|my advisors/.test(t)){const crit=/dormant/.test(t)?'SEG-03':/stalled/.test(t)?'SEG-04':/new|registr/.test(t)?'SEG-01':null;
  const L=(crit?segMembers(crit):ADVISORS.filter(x=>x.eng<50)).filter(x=>x.owner===ME),ex=(crit?segMembers(crit):ADVISORS.filter(x=>x.eng<50)).filter(x=>x.owner!==ME).length;
  return `${idt('AF-07')} ${crit?'Your advisors in '+crit:'Your low-engagement advisors'}: <ul>${L.map(x=>`<li>${alink(x.key)} · priority ${score(x)} · ${esc(x.reasons[0])}</li>`).join('')||'<li>None</li>'}</ul>${ex?`<p class="sm mute">${ex} advisors owned by other RMs were excluded.</p>`:''}${cites(src('Data 360',crit||'CI-01'))}`}
 if(/case|service|issue/.test(t)){const cs=advCases(who).filter(c=>c.status==='Open');return `${idt('AF-08')} ${esc(nm)} has <b>${cs.length} open case${cs.length===1?'':'s'}</b>.${cs.map(c=>`<h4>${c.id} · ${esc(c.pri)} priority</h4>${esc(c.desc)} Latest: ${esc(c.feed[c.feed.length-1][1])}.`).join('')}${assumed}${cites(src('Service Cloud','Case'))}`}
 if(/prepare|meeting|brief|summar|tell me|360|overview/.test(t)||k){const fs=advFunds(who),ap=advApps(who),cs=advCases(who).filter(c=>c.status==='Open'),acts=(S.acts[who]||[]).slice().sort((x,y)=>x[0]-y[0]).slice(0,3);
  return `${idt('AF-01')} <b>Meeting brief: ${esc(nm)}</b>, ${esc(a.title)}, ${esc(FIRM[a.firm].name)}.${assumed}<h4>Relationship</h4>${fs.length} donor funds, ${m(sum(fs,f=>f.assets))} in fund assets; ${m(sum(fs,f=>f.c12))} contributed and ${m(sum(fs,f=>f.g12))} granted in 12 months. Priority ${score(a)}/100.<h4>Open items</h4><ul>${ap.filter(x=>x.stage!=='Funded').map(x=>`<li>${esc(x.name)}: ${esc(x.stage)}${stalled(x)?`, <b>stalled ${x.last} days</b>`:''}</li>`).join('')}${cs.map(c=>`<li>Case ${c.id}: ${esc(c.subj)}</li>`).join('')}</ul>${acts.length?`<h4>Recent engagement</h4><ul>${acts.map(x=>`<li>${fd(x[0])}: ${esc(x[2])}</li>`).join('')}</ul>`:''}<h4>Suggested talking points</h4><ul><li>${esc(NBA[who]||'Check in on upcoming giving plans.')}</li><li>Confirm the best contact for paperwork questions.</li></ul><p class="sm mute">Talking points avoid investment, tax and legal advice (UC4-BR-02).</p>${cites(src('Sales Cloud','Contact'),src('Snowflake (DAF platform)','federated'),src('Service Cloud'),src('Partner Gateway'),src('Data 360','data graph'))}`}
 return `I can help with: <b>Advisor Insights</b> (summaries, priorities), <b>Applications & Funds</b> (status, stalled), <b>Follow-up Actions</b> (draft email, log call, create task) and <b>Service Context</b> (open cases). Try "Prepare me for my meeting with Maya Brennan".`}
const owned=k=>ADV[k].owner===ME;
function confCard(id){const p=S.pend[id],a=ADV[p.adv];return `<div class="conf" id="conf-${id}"><dl><dt>Advisor</dt><dd>${esc(fullName(a))}</dd><dt>${p.type==='log'?'Subject':'Task'}</dt><dd>${esc(p.subj)}</dd>${p.notes?`<dt>Notes</dt><dd>${esc(p.notes)}</dd>`:''}${p.type==='task'?`<dt>Due</dt><dd>${fd(-p.due)}</dd>`:''}</dl><button class="btn sm ai" data-act="conf" data-k="${id}">Confirm</button> <button class="btn sm" data-act="cancel" data-k="${id}">Cancel</button></div>`}
function ask(q,silentOpen){if(!q.trim())return;if(!silentOpen)openA();S.chat.push({u:1,t:q});S.chat.push({h:reply(q)});drawChat()}
$('#asst-form').addEventListener('submit',e=>{e.preventDefault();const i=$('#asst-in');ask(i.value);i.value=''});

/* ---------- walkthrough ---------- */
const WT={on:false,u:0,s:0,list:[
 {uc:'UC-01',t:'Advisor 360 Intelligence profile',steps:[
  {go:'contact-maya-brennan',sel:'#ui01',txt:'Maya Brennan\'s record now opens with one Advisor 360 summary: funds, fund assets, contributions and grants next to pipeline and service.'},
  {go:'contact-maya-brennan',sel:'#srcbadges',txt:'The profile is unified from three source records: Sales Cloud, Partner Gateway and the marketing system. Source records are never overwritten.'},
  {go:'data360',pre:()=>S.d360='ir',sel:'#ir-maya',txt:'Behind the scenes, Data 360 identity resolution matched her gateway registration by phone and her marketing record by normalized email.'},
  {go:'contact-maya-brennan',sel:'#rl-funds',txt:'Fund figures are queried from Snowflake through zero-copy federation, not copied into Salesforce. Each shows its source and as-of time.'},
  {go:'contact-maya-brennan',sel:'#rl-cases',txt:'Open service cases sit in the same view, so the RM knows about the custodian paperwork issue before calling.'},
  {go:'account-harborline',sel:'#ui06',txt:'The firm page rolls everything up to Harborline Wealth Partners: advisors, funds, assets and applications in flight.'}]},
 {uc:'UC-02',t:'Advisor prioritisation and Next Best Action',steps:[
  {go:'home',sel:'#ui05',txt:'Jordan starts the day with a ranked list of next best actions for owned advisors only, at most ten a day.'},
  {go:'contact-maya-brennan',sel:'#ui02',txt:'Every score shows its top three reasons and its three ingredients: business value, engagement and momentum.'},
  {go:'data360',pre:()=>S.d360='ci',sel:'#ci-table',txt:'The score is a set of daily calculated insights in Data 360, with weights the Head of Sales approves.'},
  {go:'dashboard',sel:'#dash-prio',txt:'Priya, the sales manager, sees the same scores across the team in a Tableau Next dashboard whose totals match the records.'},
  {go:'slack',sel:'#sk-digest',txt:'Each morning the top five priorities arrive in Slack, so nobody has to go looking.'}]},
 {uc:'UC-03',t:'Application-to-fund funnel and stalled alerts',steps:[
  {go:'applications',pre:()=>{S.af.stalled=true;S.af.stage='';S.af.owner='all'},sel:'#app-filter',txt:'Applications with no status change or upload for seven days are flagged as stalled. Here are all four.'},
  {go:'application-app-1042',sel:'#stall-alert',txt:'The Okafor Family Giving Fund has been idle nine days, waiting on a corrected custodian agreement.'},
  {go:'data360',pre:()=>S.d360='da',sel:'#da01',txt:'A Data 360 data action fired a platform event; a Flow created one task and one Slack alert, with no duplicates.'},
  {go:'slack',sel:'#sk-alert',txt:'The alert lands in the team channel with buttons to open the record or ask the assistant.'},
  {go:'case-00012871',sel:'#case-detail',txt:'Service sees the matching case with the advisor\'s relationship context alongside.'},
  {go:'gateway',sel:'#gw-docs',txt:'On Partner Gateway, Maya sees "Action needed". Click "Upload corrected document" to watch the stall clear across every screen.'}]},
 {uc:'UC-04',t:'Agentforce relationship assistant',steps:[
  {go:'contact-maya-brennan',sel:'#asst',post:()=>ask('Prepare me for my meeting with Maya Brennan'),txt:'Jordan asks the assistant for a meeting brief. It is grounded in the unified profile and cites every source.'},
  {go:'contact-maya-brennan',sel:'#asst',post:()=>ask('Why is Maya my top priority?'),txt:'It explains the priority score in plain language, using the same reasons the record shows.'},
  {go:'contact-maya-brennan',sel:'#asst',post:()=>ask('Draft a follow-up email to Maya'),txt:'It drafts a follow-up email. Jordan reviews and sends it; the agent never sends on its own.'},
  {go:'contact-maya-brennan',sel:'#asst',post:()=>ask('Log a call with Maya'),txt:'Writes such as logging a call need confirmation. Click Confirm to see the activity appear on the timeline.'},
  {go:'contact-maya-brennan',sel:'#asst',post:()=>ask('Which charity should the Okafor family support?'),txt:'Out-of-scope requests such as charity recommendations or investment advice are refused politely.'},
  {go:'slack',sel:'#sk-feed',txt:'The same assistant works in Slack, so the team can ask questions where they already talk.'}]},
 {uc:'UC-05',t:'Segment-driven onboarding, nurture and re-engagement',steps:[
  {go:'data360',pre:()=>S.d360='seg',sel:'#seg-table',txt:'Data 360 builds four advisor segments from behaviour: new registrants, high value but quiet, dormant, and stalled applications.'},
  {go:'marketing',pre:()=>S.jr='Stalled application assist',sel:'#jr-canvas',txt:'Marketing Cloud Next turns the stalled-application segment into a helpful journey with a consent check first.'},
  {go:'marketing',pre:()=>S.jr='Stalled application assist',sel:'#jr-members',txt:'Grace has opted out of email, so she is excluded. RMs can exclude any of their advisors.'},
  {go:'contact-maya-brennan',sel:'#rl-journey',txt:'The RM sees the journey on the advisor record, and engagement flows back within a day.'},
  {go:'data360',pre:()=>S.d360='act',sel:'#act-table',txt:'Activation counts show who was sent, who was excluded and why. That keeps marketing and RMs aligned.'}]}]};
const pres=$('#pres');
function wtShow(){const u=WT.list[WT.u],st=u.steps[WT.s];$('#p-t').innerHTML=`<b>${u.uc} · ${esc(u.t)} · step ${WT.s+1} of ${u.steps.length}</b>${esc(st.txt)}`;$('#p-prev').disabled=WT.u===0&&WT.s===0;$('#p-next').textContent=WT.s===u.steps.length-1&&WT.u===WT.list.length-1?'Finish':WT.s===u.steps.length-1?'Next use case':'Next';
 if(st.pre)st.pre();if(!st.post&&st.sel!=='#asst')closeA();go(st.go);if(st.post)setTimeout(()=>{S.chat=[];st.post()},30);setTimeout(spot,60)}
function spot(){$$('.spot').forEach(e=>e.classList.remove('spot'));if(!WT.on)return;const st=WT.list[WT.u].steps[WT.s],el=st&&$(st.sel);if(el){el.classList.add('spot');if(st.sel!=='#asst')el.scrollIntoView({block:'center',behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'auto':'smooth'})}}
function wtStart(u){WT.on=true;WT.u=u;WT.s=0;pres.hidden=false;document.body.classList.add('wt');closeModal();document.documentElement.style.setProperty('--pb',pres.offsetHeight+'px');wtShow();$('#p-next').focus()}
function wtEnd(){WT.on=false;pres.hidden=true;document.body.classList.remove('wt');$$('.spot').forEach(e=>e.classList.remove('spot'))}
$('#p-next').onclick=()=>{const u=WT.list[WT.u];if(WT.s<u.steps.length-1)WT.s++;else if(WT.u<WT.list.length-1){WT.u++;WT.s=0}else{wtEnd();toast('Walkthrough complete');return}wtShow()};
$('#p-prev').onclick=()=>{if(WT.s>0)WT.s--;else if(WT.u>0){WT.u--;WT.s=WT.list[WT.u].steps.length-1}wtShow()};
$('#p-exit').onclick=wtEnd;

/* ---------- modals ---------- */
const modal=$('#modal');let lastFocus;
function openModal(html){lastFocus=document.activeElement;$('#mbox').innerHTML=html+'<div style="text-align:right;margin-top:12px"><button class="btn" data-act="close-modal">Close</button></div>';modal.hidden=false;$('#mbox button').focus()}
function closeModal(){if(!modal.hidden){modal.hidden=true;lastFocus&&lastFocus.focus&&lastFocus.focus()}}
const APPSL=[['home','Advisor 360 (Sales)','Home, advisors, firms, applications'],['data360','Data 360','Streams, identity, insights, segments'],['console','Service Console','Cases with advisor context'],['marketing','Marketing Cloud Next','Segments and journeys'],['dashboard','Tableau Next','Manager analytics'],['slack','Slack','#aef-advisor-signals'],['gateway','Partner Gateway','Advisor portal (Experience Cloud)'],['metadata','Behind the scenes','Screens to design IDs']];
const wtPicker=()=>openModal(`<h2>Guided walkthrough</h2><p class="sm mute">Pick a use case. Use Next, Previous, or Escape to exit.</p><div class="wtgrid">${WT.list.map((u,i)=>`<button data-act="wt" data-k="${i}"><b>${u.uc}</b><br>${esc(u.t)}<br><small class="mute">${u.steps.length} steps</small></button>`).join('')}</div>`);

/* ---------- events ---------- */
document.addEventListener('click',e=>{const g=e.target.closest('[data-go]');if(g&&!e.target.closest('input')){e.preventDefault();if(!g.closest('#mbox'))closeModal();go(g.dataset.go);if(innerWidth<700&&g.closest('#asst'))closeA();return}
 const b=e.target.closest('[data-act]');if(!b)return;const k=b.dataset.k,act=b.dataset.act;
 if(act==='task-done')return;
 ({
 'nba-ok':()=>{S.nba[k]='accepted';S.tasks.push({id:'t'+(++S.uid)+'n',subj:'NBA: '+NBA[k],adv:k,due:1,owner:ME,src:'Accepted next best action'});toast('Task created for '+fullName(ADV[k]));render()},
 'nba-no':()=>{openModal(`<h2>Dismiss recommendation</h2><p>${esc(NBA[k])}</p><label for="dis-r">Reason</label><br><select id="dis-r"><option>Already handled</option><option>Not relevant now</option><option>Advisor asked for no contact</option></select><p class="sm mute">It will be hidden for 30 days (UC2-BR-04) and the reason feeds score tuning.</p><button class="btn p" data-act="nba-dis" data-k="${k}">Dismiss</button>`)},
 'nba-dis':()=>{S.nba[k]='dismissed';closeModal();toast('Dismissed for 30 days');render()},
 sort:()=>{const v=b.dataset.v,s=S.sort[v];S.sort[v]=s[0]===k?[k,-s[1]]:[k,k==='name'||k==='firm'||k==='id'||k==='adv'?1:-1];render()},
 rtab:()=>{S.rt[k]=b.dataset.v;render()},
 d360:()=>{S.d360=k;render()},
 report:()=>{S.report=k;render();setTimeout(()=>{const r=$('#report-view');r&&r.scrollIntoView({block:'start'})},30)},
 'case':()=>{S.cc=k;go('case-'+k)},
 'case-close':()=>{const c=S.cases.find(x=>x.id===k);c.status='Closed';c.feed.push([0,'Closed by service agent']);toast('Case '+k+' closed');render()},
 'case-post':()=>{const c=S.cases.find(x=>x.id===k);c.feed.push([0,'Update posted to advisor via Partner Gateway notification']);toast('Update posted');render()},
 jr:()=>{S.jr=k;render()},
 excl:()=>{S.excl[k]=!S.excl[k];toast(S.excl[k]?fullName(ADV[k])+' excluded from journeys':fullName(ADV[k])+' re-included');render()},
 upload:()=>{const a=S.apps.find(x=>x.id==='app-1042');a.docs[+k][1]='Received';a.last=0;const c=S.cases.find(x=>x.id==='00012871');c.feed.push([0,'Corrected agreement uploaded by advisor in Partner Gateway']);(S.acts['maya-brennan']=S.acts['maya-brennan']||[]).push([0,'Gateway','Uploaded corrected custodian account agreement','Partner Gateway']);S.tasks.filter(t=>t.subj.includes('Okafor')&&t.src.startsWith('DA-01')).forEach(t=>t.done=true);S.slack.push({who:'AEF Signals',bot:1,t:0,body:'<b>Stall cleared</b> · Okafor Family Giving Fund: corrected custodian agreement received. Follow-up task closed; Maya leaves SEG-04 at the next publish.',tag:'DA-01'});toast('Document received. Stall cleared everywhere.');render()},
 'slack-task':()=>toast('A stall task is already open for this application (UC3-BR-02).'),
 ask:()=>ask(b.dataset.q),
 conf:()=>{const p=S.pend[k];if(!p)return;delete S.pend[k];if(p.type==='log'){(S.acts[p.adv]=S.acts[p.adv]||[]).push([0,'Call',p.subj+'. '+p.notes,'Sales Cloud']);S.touch[p.adv]=0;S.chat.push({h:`${idt('AF-05')} Call logged on ${esc(fullName(ADV[p.adv]))}'s timeline.${cites(src('Sales Cloud','Task'))}`})}else{S.tasks.push({id:'t'+(++S.uid),subj:p.subj,adv:p.adv,due:p.due,owner:ME,src:'Created by assistant (AF-06)'});S.chat.push({h:`${idt('AF-06')} Task created, due ${fd(-p.due)}.${cites(src('Sales Cloud','Task'))}`})}
  S.chat=S.chat.map(c=>c.h&&c.h.includes('id="conf-'+k+'"')?{h:c.h.split('<div class="conf" id="conf-'+k)[0]+'<p class="sm mute">Confirmed.</p>'}:c);
  drawChat();toast('Saved');render()},
 cancel:()=>{delete S.pend[k];S.chat.push({h:'Cancelled. Nothing was saved.'});S.chat=S.chat.map(c=>c.h&&c.h.includes('id="conf-'+k+'"')?{h:c.h.split('<div class="conf" id="conf-'+k)[0]+'<p class="sm mute">Cancelled.</p>'}:c);drawChat()},
 copy:()=>{const t=$('#draft-text');navigator.clipboard?.writeText(t?t.textContent:'').then(()=>toast('Draft copied'),()=>toast('Copy is blocked here; select the text instead'))},
 wt:()=>wtStart(+k),
 'close-modal':closeModal,
 launcher:()=>openModal(`<h2>App launcher</h2><div class="lgrid">${APPSL.map(x=>`<button data-go="${x[0]}"><b>${x[1]}</b><small>${x[2]}</small></button>`).join('')}<button data-act="wtp"><b>Guided walkthrough</b><small>5 use cases</small></button></div>`),
 wtp:wtPicker,
 reset:()=>{init();S.chat=[];drawChat();wtEnd();toast('Demo data reset');render()},
 'asst-close':closeA
 }[act]||(()=>{}))()});
document.addEventListener('change',e=>{const t=e.target;
 if(t.dataset.act==='task-done'){const x=S.tasks.find(y=>y.id===t.dataset.k);if(x){x.done=true;toast('Task completed');render()}}
 if(t.dataset.f){S.lf[t.dataset.f]=t.value;render();if(t.dataset.f==='q'){const i=$('#f-q');i.focus();i.setSelectionRange(i.value.length,i.value.length)}}
 if(t.dataset.af){S.af[t.dataset.af]=t.type==='checkbox'?t.checked:t.value;render()}
 if(t.id==='dash-rm'){S.dashRM=t.value;render()}});
document.addEventListener('input',e=>{if(e.target.id==='f-q'){S.lf.q=e.target.value;const p=e.target.selectionStart;render();const i=$('#f-q');i.focus();i.setSelectionRange(p,p)}});
document.addEventListener('keydown',e=>{if(e.key==='Enter'&&e.target.matches('tr.click')){go(e.target.dataset.go)}
 if(e.key==='Escape'){if(!$('#sres').hidden){$('#sres').hidden=true;return}if(!modal.hidden){closeModal();return}if(WT.on){wtEnd();return}if(!asst.hidden){closeA();$('#asst-btn').focus()}}});
document.addEventListener('submit',e=>{if(e.target.id==='sk-form'){e.preventDefault();const i=$('#sk-in'),v=i.value.trim();if(!v)return;S.slack.push({who:'Jordan Ellis',t:0,body:v});if(/assistant|@/.test(v.toLowerCase()))S.slack.push({who:'Advisor Relationship Assistant',ai:1,t:0,html:reply(v.replace(/@\S+/g,'')).replace(/<div class="conf"[\s\S]*$/,'<p class="sm">Open the assistant in Salesforce to confirm this action.</p>'),tag:'agent in Slack'});i.value='';render()}});
modal.addEventListener('click',e=>{if(e.target===modal)closeModal()});
/* search */
const sIn=$('#gsearch'),sRes=$('#sres');
const IDX=[...ADVISORS.map(a=>[fullName(a),'Advisor · '+FIRM[a.firm].name,'contact-'+a.key]),...FIRMS.map(f=>[f.name,'Firm · '+f.city,'account-'+f.key]),...S.apps.map(a=>[a.name,'Application · '+a.id.toUpperCase(),'application-'+a.id]),...CASES.map(c=>[c.id+' '+c.subj,'Case','case-'+c.id]),...FUNDS.map(f=>[f.name,'Donor fund','fund-'+f.id])];
sIn.addEventListener('input',()=>{const q=sIn.value.trim().toLowerCase();if(!q){sRes.hidden=true;return}const r=IDX.filter(x=>(x[0]+' '+x[1]).toLowerCase().includes(q)).slice(0,8);sRes.innerHTML=r.map(x=>`<button data-go="${x[2]}" role="option"><span>${esc(x[0])}</span><small>${esc(x[1])}</small></button>`).join('')||'<div class="empty">No results</div>';sRes.hidden=false});
sIn.addEventListener('keydown',e=>{if(e.key==='Enter'){const f=sRes.querySelector('button');if(f){go(f.dataset.go);sRes.hidden=true;sIn.value=''}}if(e.key==='ArrowDown'){const f=sRes.querySelector('button');f&&f.focus();e.preventDefault()}});
sRes.addEventListener('click',()=>{sRes.hidden=true;sIn.value=''});
document.addEventListener('click',e=>{if(!e.target.closest('.srch'))sRes.hidden=true});
$('#asst-btn').onclick=()=>asst.hidden?openA():closeA();
$('#topics').addEventListener('click',e=>{const b=e.target.closest('button');if(b)ask(b.dataset.q)});
$('#sugg').addEventListener('click',e=>{const b=e.target.closest('button');if(b)ask(b.textContent)});
render();drawChat();
}
