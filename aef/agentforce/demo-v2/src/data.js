"use strict";
const NARRATED=false;
const $=s=>document.querySelector(s);
const esc=s=>String(s).replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;").replace(/"/g,"&quot;");
const RM=matchMedia("(prefers-reduced-motion: reduce)").matches;
const P={
account:"M4 21V6l8-4 8 4v15h-6v-5h-4v5zm4-12v2h2V9zm6 0v2h2V9zm-6 4v2h2v-2zm6 0v2h2v-2z",
contact:"M12 12a4.5 4.5 0 1 0 0-9 4.5 4.5 0 0 0 0 9zm-8 9c0-4 3.6-7 8-7s8 3 8 7z",
opp:"M3 8l4.5 4L12 4l4.5 8L21 8l-2 12H5z",
report:"M4 20V11h4v9zm6 0V4h4v16zm6 0v-6h4v6z",
dash:"M12 4a9 9 0 0 0-9 9v3h3v-3a6 6 0 0 1 12 0v3h3v-3a9 9 0 0 0-9-9zm-1 10 5-6-3 7z",
doc:"M6 2h8l5 5v15H6zm8 1v5h5",
fund:"M12 2l9 5v2H3V7zM5 10h3v8H5zm5.5 0h3v8h-3zM16 10h3v8h-3zM3 19h18v3H3z",
task:"M9 16.2 4.8 12l-1.4 1.4L9 19 21 7l-1.4-1.4z",
event:"M7 2v2H4v18h16V4h-3V2h-2v2H9V2zm-1 8h12v10H6z",
call:"M6.6 10.8a15 15 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.2 11 11 0 0 0 3.6.6 1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1 11 11 0 0 0 .6 3.6 1 1 0 0 1-.3 1z",
email:"M3 5h18v14H3zm2 2v.6l7 4.6 7-4.6V7z",
cloud:"M7 19a5 5 0 0 1-.6-10A6.5 6.5 0 0 1 18.5 9 5 5 0 0 1 18 19z",
agent:"M12 2a1.2 1.2 0 0 1 1.2 1.2V4H17a3 3 0 0 1 3 3v7.5a3 3 0 0 1-3 3h-2.6L12 21l-2.4-3.5H7a3 3 0 0 1-3-3V7a3 3 0 0 1 3-3h3.8v-.8A1.2 1.2 0 0 1 12 2zM8.8 9a1.6 1.6 0 1 0 0 3.2 1.6 1.6 0 0 0 0-3.2zm6.4 0a1.6 1.6 0 1 0 0 3.2 1.6 1.6 0 0 0 0-3.2z",
seg:"M11 2v10l7.6 6.4A10 10 0 0 1 11 2zm2 0a10 10 0 0 1 8.6 14.7L13 10z",
ident:"M8 11a3.5 3.5 0 1 0 0-7 3.5 3.5 0 0 0 0 7zm8 0a3.5 3.5 0 1 0 0-7 3.5 3.5 0 0 0 0 7zM1 20c0-3.3 3.1-6 7-6s7 2.7 7 6zm14.5 0c0-2-.8-3.8-2.2-5.1A7 7 0 0 1 23 20z",
bulb:"M9 21h6v-2H9zm3-19a7 7 0 0 0-4 12.7V17h8v-2.3A7 7 0 0 0 12 2z",
stream:"M3 7h13l-3-3 1.4-1.4L20 8l-5.6 5.4L13 12l3-3H3zm18 10H8l3 3-1.4 1.4L4 16l5.6-5.4L11 12l-3 3h13z",
model:"M4 4h6v6H4zm10 0h6v6h-6zM9 14h6v6H9zM7 10v2h10v-2h-2v1H9v-1z",
gear:"M19.4 13a7.5 7.5 0 0 0 0-2l2.1-1.6-2-3.5-2.5 1a7.4 7.4 0 0 0-1.7-1L15 3h-4l-.3 2.9a7.4 7.4 0 0 0-1.7 1l-2.5-1-2 3.5L6.6 11a7.5 7.5 0 0 0 0 2l-2.1 1.6 2 3.5 2.5-1a7.4 7.4 0 0 0 1.7 1L11 21h4l.3-2.9a7.4 7.4 0 0 0 1.7-1l2.5 1 2-3.5zM13 15.5a3.5 3.5 0 1 1 0-7 3.5 3.5 0 0 1 0 7z",
bell:"M12 22a2 2 0 0 0 2-2h-4a2 2 0 0 0 2 2zm7-6V11a7 7 0 0 0-5-6.7V3a2 2 0 0 0-4 0v1.3A7 7 0 0 0 5 11v5l-2 2v1h18v-1z",
help:"M12 2a10 10 0 1 0 0 20 10 10 0 0 0 0-20zm1 17h-2v-2h2zm2.1-7.7-.9.9A3.4 3.4 0 0 0 13 15h-2v-.5a4 4 0 0 1 1.2-2.8l1.2-1.3a2 2 0 1 0-3.4-1.4H8a4 4 0 1 1 7.1 2.3z",
plus:"M11 4h2v7h7v2h-7v7h-2v-7H4v-2h7z",star:"M12 3l2.8 5.9 6.2.7-4.6 4.3 1.2 6.1L12 17l-5.6 3 1.2-6.1L3 9.6l6.2-.7z",
code:"M8.6 16.6 4 12l4.6-4.6L7.2 6 1.2 12l6 6zm6.8 0L20 12l-4.6-4.6L16.8 6l6 6-6 6z",
chat:"M4 4h16v11H8l-4 4zm3 4v2h10V8zm0 3v2h7v-2z",
case:"M9 3h6v2h5v15H4V5h5zm1 2h4V4h-4zm-4 4v2h12V9z",
hash:"M10 3 9.3 7H6v2h3l-.6 4H5v2h3.1L7.4 19h2l.7-4h4l-.7 4h2l.7-4H19v-2h-2.6l.6-4H20V7h-2.7l.7-4h-2l-.7 4h-4l.7-4zm1 6h4l-.6 4h-4z",
test:"M9 2h6v2h-1v5.5l5.6 9.7A2 2 0 0 1 17.9 22H6.1a2 2 0 0 1-1.7-2.8L10 9.5V4H9z",
book:"M5 3h12a2 2 0 0 1 2 2v16H7a2 2 0 0 1-2-2zm2 14v2h10v-2z",
shield:"M12 2 4 5v6c0 5 3.4 9.4 8 11 4.6-1.6 8-6 8-11V5z",
user:"M12 12a4 4 0 1 0 0-8 4 4 0 0 0 0 8zm-7 9c0-3.9 3.1-6 7-6s7 2.1 7 6z"};
const CO={account:"#5867e8",contact:"#a094ed",opp:"#fcb95b",report:"#2ecbbe",dash:"#ef6e64",doc:"#3ba755",fund:"#04844b",task:"#4bc076",event:"#cb65ff",call:"#48c3cc",email:"#939393",cloud:"#00a1e0",agent:"#7526e3",seg:"#d4504c",ident:"#9050e9",bulb:"#e3066a",stream:"#0b5cab",model:"#5867e8",gear:"#706e6b",code:"#032d60",chat:"#0176d3",case:"#f2cf5b",hash:"#3f0f40",test:"#2e844a",book:"#e6717c",shield:"#032d60",user:"#7f8de1"};
const svg=k=>`<svg viewBox="0 0 24 24" aria-hidden="true"><path fill-rule="evenodd" d="${P[k]}"/></svg>`;
const ico=(k,c="")=>`<span class="ico ${c}" style="background:${CO[k]||"#706e6b"}">${svg(k)}</span>`;
const bdg=(t,k="")=>`<span class="bdg ${k}">${esc(t)}</span>`;
const src=t=>`<span class="src">${esc(t)}</span>`;
const card=(t,b,o={})=>`<section class="card">${t?`<div class="ch">${o.i?ico(o.i,"sm"):""}<h3>${t}</h3>${o.a||""}</div>`:""}<div class="cb">${b}</div>${o.f?`<div class="cf">${o.f}</div>`:""}</section>`;
const flds=l=>`<div class="fields">${l.map(f=>`<div class="f"><small>${esc(f[0])}</small><span>${f[1]}</span>${f[2]===0?"":'<span class="pen" aria-hidden="true">✎</span>'}</div>`).join("")}</div>`;
const sec=t=>`<div class="st">▾ ${esc(t)}</div>`;
const tbl=(h,r,o={})=>`<div class="tw"><table class="t"><thead><tr>${h.map(x=>`<th${x[0]==="#"?' class="n"':""}>${esc(x.replace(/^#/,""))}</th>`).join("")}</tr></thead><tbody>${r.length?r.map(row=>row.grp?`<tr class="grp"><td colspan="${h.length}">${row.grp}</td></tr>`:`<tr>${row.map((c,j)=>`<td${h[j]&&h[j][0]==="#"?' class="n"':""}>${c}</td>`).join("")}</tr>`).join(""):`<tr><td colspan="${h.length}" class="muted">No records to display</td></tr>`}</tbody>${o.foot?`<tfoot><tr>${o.foot.map((c,j)=>`<td${h[j]&&h[j][0]==="#"?' class="n"':""}>${c}</td>`).join("")}</tr></tfoot>`:""}</table></div>`;
const btns=l=>`<div class="btns">${l.map(b=>`<button type="button" class="btn ${b[1]||""}" ${b[2]?`data-act="${b[2]}"`:""} ${b[3]?`data-id="${b[3]}"`:""}>${b[0]}</button>`).join("")}</div>`;
const pathBar=(st,cur,btn)=>`<div class="path"><ol>${st.map((s,i)=>`<li class="${i<cur?"done":i===cur?"cur":""}">${esc(s)}</li>`).join("")}</ol>${btn||""}</div>`;
const tabsBar=(l,on,key)=>`<div class="tabs" role="tablist">${l.map(t=>`<button type="button" role="tab" aria-selected="${t===on}" class="${t===on?"on":""}" data-tab="${key}" data-val="${esc(t)}">${esc(t)}</button>`).join("")}</div>`;
const head=o=>`<div class="rh"><div class="rht">${ico(o.i,"lg")}<div class="rhn"><small>${esc(o.obj)}</small><h1>${o.name}</h1></div>${o.acts?btns(o.acts):""}</div>${o.hl?`<div class="hl">${o.hl.map(h=>`<div><small>${esc(h[0])}</small><span>${h[1]}</span></div>`).join("")}</div>`:""}</div>`;
const lvHead=(i,obj,name,acts,meta)=>`<div class="lvh">${ico(i)}<div class="t1"><small>${obj}</small><h1>${name} <span class="muted" style="font-size:12px">▾</span></h1></div>${acts?btns(acts):""}</div><div class="lvm">${meta}</div>`;
const uB=u=>u&&u!=="—"?bdg(u,u==="High"?"er":u==="Medium"?"wn":""):"";
const tB=t=>bdg(t,t==="High"?"ok":t==="Dormant"||t==="Low"?"":"info");

/* ================= sample data (same records as the AEF Data 360 demo) ================= */
const AC={
lakeside:{n:"Lakeside Wealth Partners",type:"RIA",city:"Chicago, IL",adv:14,gw:9,assets:"$212.4M",owner:"Tom Reyes",phone:"(312) 555-0100",web:"lakesidewp.example",trend:"▲ 5%",conv:"41%",qtd:"$12.8M",grants:"1,184",fid:"LWP-0211",others:[["Aisha Khan","Financial Advisor",71],["Mark Hollis","Managing Partner",60]],branch:"Lakeside WP · Akron branch · 4 advisors"},
keystone:{n:"Keystone Financial Group",type:"Broker-Dealer",city:"Hudson, OH",adv:22,gw:15,assets:"$341.0M",owner:"Tom Reyes",phone:"(330) 555-0100",web:"keystonefg.example",trend:"▲ 12%",conv:"47%",qtd:"$19.4M",grants:"2,310",fid:"KFG-0087",others:[["Ben Ortega","Senior Advisor",58],["Dana Whitlock","Financial Advisor",44]],branch:"Keystone · Canton branch · 6 advisors"},
harbor:{n:"Harbor Trust Private Client",type:"Bank Trust",city:"Pittsburgh, PA",adv:31,gw:12,assets:"$188.7M",owner:"Ana Patel",phone:"(412) 555-0100",web:"harbortrust.example",trend:"▼ 9%",conv:"29%",qtd:"$9.1M",grants:"1,402",fid:"HTP-0140",others:[["Laura Kim","Trust Officer",33],["Paul Seward","Senior Trust Advisor",30]],branch:"Harbor Trust · Erie office · 8 advisors"},
northbridge:{n:"Northbridge Wealth",type:"RIA",city:"Cleveland, OH",adv:18,gw:11,assets:"$96.2M",owner:"Tom Reyes",phone:"(216) 555-0100",web:"northbridgewealth.example",trend:"▲ 3%",conv:"38%",qtd:"$7.6M",grants:"640",fid:"NBW-0302",others:[["Sam Patel","Financial Advisor",49]],branch:"Northbridge · Westlake office · 5 advisors"},
summit:{n:"Summit Ridge Advisors",type:"RIA",city:"Columbus, OH",adv:9,gw:6,assets:"$54.9M",owner:"Ana Patel",phone:"(614) 555-0100",web:"summitridge.example",trend:"▲ 2%",conv:"35%",qtd:"$3.2M",grants:"288",fid:"SRA-0419",others:[["Nina Brooks","Associate Advisor",28]],branch:""},
crescent:{n:"Crescent Lake Capital",type:"Family Office",city:"Akron, OH",adv:4,gw:1,assets:"$39.5M",owner:"Tom Reyes",phone:"(330) 555-0177",web:"crescentlake.example",trend:"▼ 4%",conv:"22%",qtd:"$0.9M",grants:"96",fid:"CLC-0511",others:[["Robert Hale","Principal",22],["Mei Tanaka","Advisor",18]],branch:""}};

const CT={
sarah:{n:"Sarah Chen",ac:"lakeside",title:"Senior Wealth Advisor",phone:"(312) 555-0148",email:"s.chen@lakesidewp.example",tier:"High",urg:"High",crd:"5512047",pg:"PG-118204",since:"2019",seg:"Growth",score:72,eng:86,prop:"78%",nfunds:11,
 head:"Donor Fund application started 3 days ago and not submitted",why:"Donor Fund application started 3 days ago, not submitted",
 sig:[["Stopped at step 2 of 4, Investment Policy Statement","Partner Gateway · today 6:00 AM"],["Viewed the Investment Policy Statement guide 4 times in 7 days","Partner Gateway"],["Clicked the Giving Season 2026 email","Marketing Cloud · Dec 2"],["No representative contact for 22 days","Salesforce"]],
 act:"call to help complete the application before December 31.",
 tiles:[["Open opportunities","2","Oldest 34 days"],["Applications in progress","1","Started Dec 7"],["Donor Fund assets advised","$18.4M","▲ 8% vs last quarter"]],
 nba:["Application started 3 days ago, not submitted","Help Sarah finish the Chen Family Foundation application before year end","“I saw you started a Donor Fund application on Partner Gateway. Can I walk you through the Investment Policy Statement step?”","Finishing the Chen Family Foundation DAF application"],
 segs:["Growth","Charitable Planning · warm","Year-end giving 2026"],
 tl:[["doc","Donor Fund application started · Chen Family Foundation","Partner Gateway · stopped at step 2 of 4, Investment Policy Statement","Not submitted","er","Dec 7","Gateway"],["cloud","Viewed Investment Policy Statement guide (×4)","Partner Gateway · Data Cloud engagement","Interest","info","Dec 3–9","Gateway"],["email","Giving Season 2026 · clicked “Open a DAF before Dec 31”","Marketing Cloud Engagement (ExactTarget)","Clicked","ok","Dec 2","Email"],["doc","Downloaded Charitable Planning white paper","Account Engagement form handler","Completed","ok","Nov 27","Email"],["event","Let's Talk DAFs advisor session","Marketing Cloud · event","Registered, did not attend","wn","Nov 20","Email"],["call","Call with Tom Reyes · asked for the DAF Checklist","Logged call","Completed","ok","Nov 18","Rep"],["fund","Client grant · $25,000 to Greater Chicago Food Depository","AEF DAF Platform","Paid","ok","Nov 14","DAF Platform"]]},
daniel:{n:"Daniel Ortiz",ac:"northbridge",title:"Financial Advisor",phone:"(216) 555-0190",email:"d.ortiz@northbridgewealth.example",tier:"High",urg:"High",crd:"6620913",pg:"PG-120577",since:"2021",seg:"Newly engaged",score:64,eng:74,prop:"54%",nfunds:3,
 head:"Researching charitable planning on Partner Gateway, with no recent conversation",why:"5 Partner Gateway logins in 30 days on charitable planning; no contact in 31 days",
 sig:[["5 Partner Gateway logins in 30 days, all on charitable planning","Partner Gateway"],["Downloaded the DAF Checklist","Account Engagement · Dec 4"],["Opened 3 of the last 4 Giving Season emails","Marketing Cloud"],["Last call 31 days ago; only one early-stage opportunity","Salesforce"]],
 act:"call to find out which client he is planning for and offer a year-end DAF walkthrough.",
 tiles:[["Open opportunities","1","Qualification · 5 days"],["Applications in progress","0","—"],["Donor Fund assets advised","$2.1M","▲ 2% vs last quarter"]],
 nba:["5 Gateway logins on charitable planning this month","Find out which client is considering a DAF and book a planning session","“I noticed you've been looking at our charitable planning resources. Is there a client you're thinking about for year-end giving?”","Year-end charitable planning for your clients"],
 segs:["Newly engaged","Charitable Planning · warm"],
 tl:[["cloud","Viewed Charitable Planning hub (5 sessions)","Partner Gateway","Interest","info","Nov 12–Dec 9","Gateway"],["doc","Downloaded DAF Checklist","Account Engagement form handler","Completed","ok","Dec 4","Email"],["email","Giving Season 2026 · opened","Marketing Cloud Engagement (ExactTarget)","Opened","ok","Dec 2","Email"],["call","Intro call with Tom Reyes","Logged call","Completed","ok","Nov 8","Rep"],["fund","Client grant · $5,000 to Cleveland Food Bank","AEF DAF Platform","Paid","ok","Oct 30","DAF Platform"]]},
marcus:{n:"Marcus Bell",ac:"keystone",title:"Managing Director",phone:"(330) 555-0117",email:"m.bell@keystonefg.example",tier:"High",urg:"Medium",crd:"4471820",pg:"PG-109342",since:"2016",seg:"High potential",score:81,eng:79,prop:"61%",nfunds:7,
 head:"Attended the Giving Season webinar and is working a $3.5M liquidity event",why:"Attended the Giving Season webinar; downloaded the DAF Checklist twice",
 sig:[["Attended the Giving Season 2026 webinar for 52 minutes","Marketing Cloud · Dec 3"],["Downloaded the DAF Checklist twice","Account Engagement"],["$3.5M liquidity-event opportunity in Needs Analysis","Salesforce"],["Firm contributions up 12% this quarter","Snowflake · Zero Copy"]],
 act:"follow up on the webinar and agree next steps for the liquidity-event DAF.",
 tiles:[["Open opportunities","1","Needs Analysis · 12 days"],["Applications in progress","0","—"],["Donor Fund assets advised","$9.7M","▲ 6% vs last quarter"]],
 nba:["Webinar attendee with a $3.5M liquidity event in play","Move the liquidity-event DAF to Proposal","“Thanks for joining the Giving Season session. Shall we map out the DAF for your client's liquidity event?”","Next steps for your client's liquidity-event DAF"],
 segs:["High potential","Year-end giving 2026"],
 tl:[["event","Giving Season 2026 advisor webinar · attended","Marketing Cloud · event","Attended","ok","Dec 3","Email"],["doc","Downloaded DAF Checklist (×2)","Account Engagement","Completed","ok","Dec 3–5","Email"],["opp","Opportunity created · Liquidity event DAF","Salesforce","Needs Analysis","info","Nov 29","Rep"],["fund","Client grant · $40,000 to Akron Children's Hospital","AEF DAF Platform","Paid","ok","Nov 21","DAF Platform"]]},
priya:{n:"Priya Raman",ac:"harbor",title:"Private Wealth Advisor",phone:"(412) 555-0163",email:"p.raman@harbortrust.example",tier:"Medium",urg:"Medium",crd:"5830114",pg:"PG-114902",since:"2018",seg:"Declining",score:48,eng:41,prop:"44%",nfunds:9,
 head:"New contributions down three quarters in a row",why:"New contributions down 3 quarters in a row; last call 60 days ago",
 sig:[["New contributions down 3 quarters in a row (−31%)","Snowflake · Zero Copy"],["Partner Gateway logins fell from 9 to 1 a month","Partner Gateway"],["Last representative call 60 days ago","Salesforce"],["$6M foundation transfer still in Negotiation","Salesforce"]],
 act:"schedule a relationship review and protect the $6M foundation transfer.",
 tiles:[["Open opportunities","1","Negotiation · 8 days"],["Applications in progress","0","—"],["Donor Fund assets advised","$11.2M","▼ 7% vs last quarter"]],
 nba:["Contributions down 3 quarters; no call in 60 days","Re-engage Priya and understand what has changed","“It's been a while since we caught up. How are your clients thinking about giving this year?”","Catching up on your clients' giving plans"],
 segs:["Declining"],
 tl:[["fund","New contributions this quarter · $0.6M (−31%)","Snowflake · Zero Copy","Declining","wn","Q4 to date","DAF Platform"],["cloud","Partner Gateway login","Partner Gateway","1 this month","wn","Nov 30","Gateway"],["opp","Foundation transfer moved to Negotiation","Salesforce","Negotiation","info","Dec 2","Rep"],["call","Call with Tom Reyes","Logged call","Completed","ok","Oct 11","Rep"]]},
james:{n:"James Wu",ac:"summit",title:"Wealth Advisor",phone:"(614) 555-0122",email:"j.wu@summitridge.example",tier:"Medium",urg:"Medium",crd:"6012557",pg:"PG-117730",since:"2020",seg:"Growth",score:59,eng:57,prop:"39%",nfunds:4,
 head:"Proposal stalled for 41 days",why:"Opportunity in Proposal for 41 days, above the 30-day threshold",
 sig:[["Client DAF bundle in Proposal for 41 days (threshold 30)","Opportunity Stage Age insight"],["Opened the proposal email 3 times","Marketing Cloud"],["No Gateway application started yet","Partner Gateway"]],
 act:"ask what is holding up the proposal and offer to join a client meeting.",
 tiles:[["Open opportunities","1","Proposal · 41 days"],["Applications in progress","0","—"],["Donor Fund assets advised","$4.6M","▲ 1% vs last quarter"]],
 nba:["Proposal stalled for 41 days","Unblock the $900K client DAF bundle","“Is there anything your clients need from us to move the DAF proposal forward?”","Moving your clients' DAF proposal forward"],
 segs:["Growth"],
 tl:[["email","Proposal email · opened (×3)","Marketing Cloud Engagement","Opened","ok","Nov 28","Email"],["opp","Stage moved to Proposal","Salesforce","Proposal","info","Oct 31","Rep"],["call","Proposal walkthrough","Logged call","Completed","ok","Oct 30","Rep"]]},
kevin:{n:"Kevin Doyle",ac:"harbor",title:"Senior Advisor",phone:"(412) 555-0108",email:"k.doyle@harbortrust.example",tier:"Medium",urg:"Medium",crd:"3381206",pg:"PG-102215",since:"2015",seg:"Growth",score:55,eng:52,prop:"47%",nfunds:6,
 head:"Donor Fund application idle for 4 days at step 1",why:"Donor Fund application idle 4 days at step 1",
 sig:[["Whitfield Charitable Fund application idle at step 1 of 4","Partner Gateway · Dec 6"],["8 other Harbor Trust applications are also idle","Application Abandonment Flag"]],
 act:"check whether Harbor's paperwork process is blocking the application.",
 tiles:[["Open opportunities","0","—"],["Applications in progress","1","Started Dec 6"],["Donor Fund assets advised","$6.8M","▼ 3% vs last quarter"]],
 nba:["Application idle 4 days at step 1","Find out what is blocking the Whitfield application","“I saw the Whitfield application is in progress. Is there anything on the donor details we can help with?”","Help with the Whitfield Charitable Fund application"],
 segs:["Growth"],
 tl:[["doc","Donor Fund application started · Whitfield Charitable Fund","Partner Gateway · step 1 of 4","Not submitted","er","Dec 6","Gateway"],["call","Quarterly check-in","Logged call","Completed","ok","Nov 14","Rep"],["fund","Client grant · $12,000 to Pittsburgh Symphony","AEF DAF Platform","Paid","ok","Nov 2","DAF Platform"]]},
grace:{n:"Grace Liu",ac:"keystone",title:"Financial Advisor",phone:"(330) 555-0141",email:"g.liu@keystonefg.example",tier:"Low",urg:"Medium",crd:"7120944",pg:"PG-123401",since:"2023",seg:"Newly engaged",score:46,eng:63,prop:"58%",nfunds:0,
 head:"First Donor Fund application idle for 5 days at step 3",why:"First Donor Fund application idle 5 days at step 3",
 sig:[["Ng Family Giving application idle at step 3 of 4, Successors","Partner Gateway · Dec 5"],["Her first Donor Fund with AEF","AEF DAF Platform"],["Attended new-advisor onboarding","Marketing Cloud · Nov 19"]],
 act:"offer help with the successor designations so she can submit.",
 tiles:[["Open opportunities","0","—"],["Applications in progress","1","Started Dec 2"],["Donor Fund assets advised","$0","First fund in progress"]],
 nba:["First application idle 5 days at step 3","Help Grace submit her first Donor Fund application","“Congratulations on starting your first DAF with us. Can I help with the successor step?”","Finishing the Ng Family Giving application"],
 segs:["Newly engaged"],
 tl:[["doc","Donor Fund application · Ng Family Giving","Partner Gateway · step 3 of 4","Not submitted","er","Dec 5","Gateway"],["event","New advisor onboarding session","Marketing Cloud · event","Attended","ok","Nov 19","Email"]]},
omar:{n:"Omar Haddad",ac:"northbridge",title:"Financial Advisor",phone:"(216) 555-0133",email:"o.haddad@northbridgewealth.example",tier:"Medium",urg:"Medium",crd:"6893310",pg:"PG-119812",since:"2021",seg:"Growth",score:51,eng:49,prop:"52%",nfunds:5,
 head:"Donor Fund application idle for 6 days at step 1",why:"Donor Fund application idle 6 days at step 1",
 sig:[["Rivera Legacy DAF application idle at step 1 of 4","Partner Gateway · Dec 4"],["Opened the Giving Season email","Marketing Cloud · Dec 2"]],
 act:"call to help with the donor details before the year-end deadline.",
 tiles:[["Open opportunities","0","—"],["Applications in progress","1","Started Dec 4"],["Donor Fund assets advised","$3.1M","▲ 4% vs last quarter"]],
 nba:["Application idle 6 days at step 1","Help Omar move the Rivera Legacy DAF past step 1","“I noticed the Rivera Legacy application is started. Shall we go through the donor details together?”","Next step on the Rivera Legacy DAF application"],
 segs:["Growth","Year-end giving 2026"],
 tl:[["doc","Donor Fund application started · Rivera Legacy DAF","Partner Gateway · step 1 of 4","Not submitted","er","Dec 4","Gateway"],["email","Giving Season 2026 · opened","Marketing Cloud Engagement","Opened","ok","Dec 2","Email"],["call","Call with Tom Reyes","Logged call","Completed","ok","Oct 22","Rep"]]},
elena:{n:"Elena Rossi",ac:"lakeside",title:"Financial Advisor",phone:"(330) 555-0185",email:"e.rossi@lakesidewp.example",tier:"Dormant",urg:"Low",crd:"7004218",pg:"PG-121066",since:"2022",seg:"Dormant",score:22,eng:9,prop:"12%",nfunds:2,
 head:"No engagement in 120 days",why:"No engagement in 120 days; previously high potential",
 sig:[["No Partner Gateway login in 120 days","Partner Gateway"],["No email opens since August","Marketing Cloud"],["Opened 2 Donor Funds in 2024","AEF DAF Platform"]],
 act:"send a light-touch check-in with the year-end giving guide.",
 tiles:[["Open opportunities","0","—"],["Applications in progress","0","—"],["Donor Fund assets advised","$1.3M","Flat vs last quarter"]],
 nba:["No engagement in 120 days","Re-open the conversation with a useful resource","“I thought this year-end giving guide might be useful for your clients.”","A year-end giving guide for your clients"],
 segs:["Dormant"],
 tl:[["cloud","Last Partner Gateway login","Partner Gateway","Dormant","wn","Aug 12","Gateway"],["email","Summer newsletter · opened","Marketing Cloud","Opened","ok","Aug 4","Email"],["fund","Donor Fund opened · Rossi Client Fund","AEF DAF Platform","Active","ok","Mar 2024","DAF Platform"]]}};
const CTO=Object.keys(CT);
const STG=["Prospecting","Qualification","Needs Analysis","Proposal","Negotiation","Closed"];
const OP={
o1:{n:"Year-end DAF · new client",ac:"lakeside",c:"sarah",st:3,amt:1200000,close:"Dec 31, 2026",days:34,prob:"60%",type:"New Donor Fund",lsrc:"Advisor referral",next:"Finish Investment Policy Statement",app:"a1"},
o2:{n:"Liquidity event DAF · Bell",ac:"keystone",c:"marcus",st:2,amt:3500000,close:"Jan 31, 2027",days:12,prob:"40%",type:"New Donor Fund",lsrc:"Webinar",next:"Agree DAF structure for the liquidity event"},
o3:{n:"Foundation transfer",ac:"harbor",c:"priya",st:4,amt:6000000,close:"Dec 20, 2026",days:8,prob:"75%",type:"Foundation conversion",lsrc:"Existing advisor",next:"Confirm transfer documents"},
o4:{n:"Annual giving program",ac:"northbridge",c:"daniel",st:1,amt:400000,close:"Feb 28, 2027",days:5,prob:"20%",type:"New Donor Fund",lsrc:"Partner Gateway",next:"Identify the client and giving goals"},
o5:{n:"Client DAF bundle",ac:"summit",c:"james",st:3,amt:900000,close:"Dec 31, 2026",days:41,prob:"50%",type:"Multiple Donor Funds",lsrc:"Advisor referral",next:"Client meeting to review the proposal"},
o6:{n:"Business-owner liquidity event",ac:"lakeside",c:"sarah",st:2,amt:2400000,close:"Mar 31, 2027",days:9,prob:"30%",type:"New Donor Fund",lsrc:"Advisor referral",next:"Introduce AEF to the business owner"},
o7:{n:"Patel Giving Fund",ac:"lakeside",c:"sarah",st:5,amt:600000,close:"Aug 14, 2026",days:0,prob:"100%",type:"New Donor Fund",lsrc:"Advisor referral",next:"—",fund:"f5"}};
const ASTG=["Started","In Progress","Submitted","Under Review","Approved","Donor Fund Created"];
const GWS=["Donor and fund details","Investment Policy Statement","Successors and grant preferences","Review and submit"];
const AP={
a1:{no:"DAP-2026-04471",n:"Chen Family Foundation",c:"sarah",ac:"lakeside",opp:"o1",step:2,amt:"$250,000",ctype:"Publicly traded stock",inv:"Advisor-managed (Lakeside)",started:"Dec 7, 2026 9:12 AM",last:"Dec 7, 2026 9:31 AM",idle:3,ev:[["Dec 9","Viewed IPS guide"],["Dec 8","Viewed IPS guide"],["Dec 7","Saved step 2 draft"],["Dec 7","Completed step 1"]],issue:"Investment Policy Statement not completed",cat:"Missing document"},
a2:{no:"DAP-2026-04463",n:"Whitfield Charitable Fund",c:"kevin",ac:"harbor",opp:"",step:1,amt:"$150,000",ctype:"Cash",inv:"AEF investment pool",started:"Dec 6, 2026 2:40 PM",last:"Dec 6, 2026 2:52 PM",idle:4,ev:[["Dec 6","Saved step 1 draft"],["Dec 6","Started application"]],issue:"Trust officer signature page not uploaded",cat:"Firm paperwork"},
a3:{no:"DAP-2026-04452",n:"Ng Family Giving",c:"grace",ac:"keystone",opp:"",step:3,amt:"$80,000",ctype:"Cash",inv:"AEF investment pool",started:"Dec 2, 2026 10:05 AM",last:"Dec 5, 2026 4:18 PM",idle:5,ev:[["Dec 5","Saved step 3 draft"],["Dec 4","Completed step 2"],["Dec 2","Completed step 1"]],issue:"Successor designation incomplete",cat:"Advisor question"},
a4:{no:"DAP-2026-04440",n:"Rivera Legacy DAF",c:"omar",ac:"northbridge",opp:"",step:1,amt:"$500,000",ctype:"Appreciated securities",inv:"Advisor-managed (Northbridge)",started:"Dec 4, 2026 11:20 AM",last:"Dec 4, 2026 11:26 AM",idle:6,ev:[["Dec 4","Started application"]],issue:"Securities transfer form missing",cat:"Missing document"}};
const FD={
f1:{n:"Hollis Family Foundation",adv:"Mark Hollis",c:"",ac:"lakeside",inv:"Advisor-managed",bal:"$4,812,300",grants:38,opened:"2017",contrib:"$600,000",ia:"IA-30118"},
f2:{n:"Morrison Family DAF",c:"sarah",ac:"lakeside",inv:"Advisor-managed",bal:"$2,104,900",grants:22,opened:"2020",contrib:"$250,000",ia:"IA-30562"},
f3:{n:"Keystone Employee Giving",c:"marcus",ac:"keystone",inv:"AEF investment pool",bal:"$1,906,450",grants:61,opened:"2018",contrib:"$410,000",ia:"IA-29877"},
f4:{n:"Okafor Legacy Fund",c:"sarah",ac:"lakeside",inv:"Advisor-managed",bal:"$1,388,250",grants:14,opened:"2021",contrib:"$100,000",ia:"IA-31004"},
f5:{n:"Patel Giving Fund",c:"sarah",ac:"lakeside",inv:"Advisor-managed",bal:"$612,400",grants:9,opened:"2026",contrib:"$600,000",ia:"IA-33190"}};
const money=v=>"$"+v.toLocaleString("en-US");
const cL=(id,t)=>CT[id]?`<a href="#contact_${id}">${esc(t||CT[id].n)}</a>`:esc(t||"");
const aL=(id,t)=>`<a href="#account_${id}">${esc(t||AC[id].n)}</a>`;
const oL=(id,t)=>`<a href="#opportunity_${id}">${esc(t||OP[id].n)}</a>`;
const apL=(id,t)=>`<a href="#application_${id}">${esc(t||AP[id].no)}</a>`;
const fL=(id,t)=>`<a href="#fund_${id}">${esc(t||FD[id].n)}</a>`;
const advOf=f=>f.c?cL(f.c):esc(f.adv);
const STREAMS=[["Salesforce_Contact","Salesforce CRM","Profile","18,906"],["Salesforce_Account","Salesforce CRM","Profile","1,104"],["Donor_Application_Fund","Salesforce CRM","Other","42,318"],["PartnerGateway_WebEvents","Ingestion API · Partner Gateway","Engagement","1,284,577"],["DAF_Platform_Grants","Ingestion API · AEF DAF Platform","Engagement","655,210"],["AccountEngagement_Prospects","Account Engagement","Profile","96,440"],["MCE_Email_Engagement","Marketing Cloud Engagement","Engagement","310,982"],["SF_ADVISOR_PERFORMANCE_MONTHLY","Snowflake · Zero Copy","Other","Federated"],["FABRIC_ADVISOR_ACTIVITY","Microsoft Fabric · Zero Copy","Engagement","Federated"]];
const STR={
snowflake:{n:"SF_ADVISOR_PERFORMANCE_MONTHLY",src:"Snowflake",conn:"AEF_SNOWFLAKE_PROD",note:"View names and fields show how AEF's Snowflake data would be read in place. The real datasets, grain and refresh time are confirmed with AEF's data team during discovery.",
 views:[["ADVISOR_PERFORMANCE_MONTHLY","Advisor × firm × month","CRD number, firm ID, new contributions, new Donor Funds, grants recommended, assets advised","Advisor Relationship Assistant, Sales Manager Coach"],["DONOR_FUND_TRANSACTIONS","One row per transaction","Fund ID, advisor CRD, type (contribution, grant, fee), asset type, amount, date","Advisor Relationship Assistant"],["FIRM_PERFORMANCE_QUARTERLY","Firm × quarter","Firm ID, active advisors, contributions, Opportunity → Investment Account conversion","Sales Manager Coach"],["INVESTMENT_ACCOUNT_BALANCES","Fund × month end","Fund ID, investment option, market value, advisor-managed flag","Sales Manager Coach"]],
 mapT:"Field Mappings · ADVISOR_PERFORMANCE_MONTHLY → AEF Advisor Performance",map:[["CRD_NUMBER","→","Party Identification · CRD Number","Text"],["FIRM_ID","→","Account · Firm ID","Text"],["PERIOD_MONTH","→","Period","Date"],["NEW_CONTRIBUTIONS_USD","→","New Contributions","Currency"],["NEW_FUNDS_OPENED","→","New Donor Funds","Number"],["GRANTS_USD","→","Grants Recommended","Currency"],["ASSETS_ADVISED_USD","→","Assets Advised","Currency"]],
 sT:"Data Explorer · Sarah Chen (CRD 5512047) · last 4 months",sH:["Month","#New contributions","#New Donor Funds","#Grants recommended","#Assets advised"],
 sample:[["Sep 2026","$410,000","1","$96,000","$16.9M"],["Oct 2026","$520,000","1","$122,000","$17.3M"],["Nov 2026","$640,000","1","$141,000","$18.0M"],["Dec 2026 (to date)","$250,000","0","$38,000","$18.4M"]]}};

/* ================= Agentforce layer data ================= */
const AGENTS={
ag1:{n:"Advisor Relationship Assistant",type:"Agentforce Employee Agent",tpl:"Employee Agent",user:"Runs as the signed-in user (Tom Reyes)",ch:"Lightning Experience, Slack",users:"Relationship managers",conv:"1,284",
 topics:[
  {n:"Advisor Insights",cls:"Questions about who to contact, why an advisor is a priority, an advisor's or firm's relationship, engagement or performance.",scope:"Explain and summarise advisors and firms the user can see. Do not give investment, tax or legal advice.",ins:"Always ground answers in the advisor's Salesforce record and Data Cloud profile.\nCite each source (record, insight, as-of date).\nIf the user asks for investment, tax or legal advice, or for charity recommendations, decline and suggest the right AEF team.\nNever show donor names unless the user already has access to the Donor Fund record.",acts:[["Get Advisor Priorities","Apex","userId → ranked advisors, reasons"],["Explain Recommendation","Apex","contactId → signals, urgency, likelihood"],["Summarize Firm Performance","Apex","accountId → contributions, trend, conversion"],["Prepare Call Brief","Prompt Template","contactId → brief text, sources"]]},
  {n:"Applications & Funds",cls:"Questions about Donor Applications, Partner Gateway progress or Donor Fund status.",scope:"Read application and fund status for the user's advisors.",ins:"Use Find Stalled Applications for anything stuck or idle.\nShow application number, step and days idle.",acts:[["Get Application Status","Flow","applicationId → step, status, missing items"],["Find Stalled Applications","Flow","ownerId → applications idle ≥ 2 days"]]},
  {n:"Follow-up Actions",cls:"Requests to log a call, create a task or draft an email.",scope:"Create activities on records the user can edit. Draft emails only.",ins:"Before creating or changing any record, show what will be saved and ask the user to confirm.\nEmails are drafts. Never send on the user's behalf.",acts:[["Log Call","Flow","contactId, notes → Task (Call)"],["Create Follow-up Task","Flow","contactId, subject, due → Task"],["Draft Follow-up Email","Prompt Template","contactId, objective → subject, body"]]},
  {n:"Service Context",cls:"Questions about open cases or service issues for an advisor.",scope:"Summarise open cases the user can see.",ins:"Summarise status and next step; do not change cases.",acts:[["Summarize Open Cases","Prompt Template","contactId → case summary"]]}]},
ag2:{n:"Partner Gateway Advisor Service Agent",type:"Agentforce Service Agent",tpl:"Service Agent",user:"Dedicated agent user · Partner Gateway Agent permission set",ch:"Partner Gateway (Experience Cloud) · Messaging for Web",users:"Financial advisors (authenticated)",conv:"2,960",
 topics:[
  {n:"Application Status",cls:"An advisor asks about the status of their own Donor Fund application or what is still needed.",scope:"Only the signed-in advisor's own applications.",ins:"Identify the advisor from the verified session, never from what they type.\nIf asked about another advisor's or donor's application, decline.\nList missing items with the Partner Gateway link to finish them.",acts:[["Verify Advisor Identity","Apex","session → contactId"],["Get My Application Status","Apex","contactId, applicationNumber → step, status, missing items"],["List Missing Documents","Flow","applicationId → documents"]]},
  {n:"Program Questions",cls:"Questions about minimums, fees, gift acceptance, granting rules or investment options.",scope:"Answer only from approved AEF program knowledge.",ins:"Answer from the Program Description, Gift Acceptance Policy, Granting Policy and Investment Policy Statement articles and cite the article.\nIf the answer is not in knowledge, offer a specialist.\nNo investment, tax or legal advice; no charity recommendations.",acts:[["Answer Questions with Knowledge","Standard","question → answer, citations"]]},
  {n:"Requests & Escalation",cls:"The advisor asks for a person, a callback, or to raise an issue.",scope:"Create a case or transfer to an AEF specialist.",ins:"Offer a specialist when asked, when the advisor is frustrated, or after two failed answers.\nSummarise the conversation for the specialist.",acts:[["Create Service Case","Flow","contactId, subject → Case"],["Transfer to AEF Specialist","Standard","Omni-Channel flow → Advisor Service queue"]]}]},
ag3:{n:"Application Operations Agent",type:"Agentforce Employee Agent",tpl:"Employee Agent",user:"Runs as the signed-in user (Lena Park)",ch:"Service Console, Slack",users:"Application operations team",conv:"412",
 topics:[
  {n:"Intake Triage",cls:"Requests to review, triage or classify stuck Donor Applications.",scope:"Applications in the operations queue.",ins:"Group stuck applications by firm and issue type.\nFlag a firm when 5 or more of its applications are stuck.\nDraft follow-ups only; never send.",acts:[["Find Stalled Applications","Flow","queue → applications idle ≥ 2 days"],["Classify Document Issue","Prompt Template","applicationId → issue category, confidence"],["Draft Advisor Follow-up","Prompt Template","applicationId or firm → email draft"]]},
  {n:"Queue Management",cls:"Requests to reassign, escalate or ask colleagues for help.",scope:"Applications the user can edit.",ins:"Ask for confirmation before reassigning or posting to Slack.\nSlack posts contain application numbers and issue types only, never donor details.",acts:[["Reassign Application","Flow","applicationId, ownerId → updated owner"],["Post Swarm Request to Slack","Flow","channel, summary → Slack message"]]}]},
ag4:{n:"Advisor Engagement Agent",type:"Agentforce Sales Development (SDR)",tpl:"Sales Development Rep",user:"Agent user · drafts land in the RM approval queue",ch:"Email (drafts approved by RMs)",users:"Marketing and relationship managers",conv:"318",
 topics:[
  {n:"Outreach",cls:"Work advisors in the new-registrant and dormant segments.",scope:"Advisors in Data Cloud segments with marketing consent.",ins:"Check consent on the email contact point first; stop if opted out.\nOne active outreach program per advisor.\nEvery message goes to the owning RM for approval before sending.",acts:[["Get Segment Members","Flow","segment → advisors, reasons"],["Check Consent and Conflicts","Flow","contactId → consent, active journeys"],["Draft Outreach Email","Prompt Template","contactId, reason → subject, body"]]},
  {n:"Replies & Meetings",cls:"Advisor replies to outreach.",scope:"Answer program questions from knowledge; propose a meeting with the owning RM.",ins:"Answer only from knowledge with a citation.\nOn opt-out or 'not interested', stop and suppress for 90 days.",acts:[["Answer Questions with Knowledge","Standard","question → answer"],["Propose Meeting with RM","Flow","contactId → proposed times"],["Hand Off to RM","Flow","contactId → task + Slack note"]]}]},
ag5:{n:"Sales Manager Coach",type:"Agentforce Sales Coach",tpl:"Sales Coach",user:"Runs as the signed-in manager (Ravi Menon)",ch:"Lightning Experience, Slack",users:"Sales managers",conv:"96",
 topics:[
  {n:"Team Performance",cls:"Questions about team pipeline, funded funds, firm trends or at-risk relationships.",scope:"The manager's own team (role hierarchy).",ins:"Show metric definitions and as-of dates.\nFlag relationships whose momentum dropped or with no contact in 45+ days.",acts:[["Summarize Team Performance","Flow","managerId → pipeline, funded funds, trends"],["Find At-risk Relationships","Flow","managerId → advisors, reasons"]]},
  {n:"Coaching",cls:"Requests to prepare coaching for a relationship manager.",scope:"Private to the manager and the RM.",ins:"Base coaching on activity, pipeline and outcomes; be specific and constructive.\nCoaching briefs are private notes.",acts:[["Prepare Coaching Brief","Prompt Template","userId → strengths, focus areas, actions"]]}]}};
const KN=[["Program Description","Minimums, fees, how a DAF works","Published"],["Gift Acceptance Policy","Accepted assets, complex assets, approvals","Published"],["Granting Policy","Eligible charities, minimum grant, due diligence","Published"],["Investment Policy Statement","Investment options, advisor-managed accounts","Published"],["Partner Gateway FAQ","Registration, documents, application steps","Draft"]];
const OB={
daniel:{seg:"Charitable Planning · warm",why:"5 Gateway logins on charitable planning; no contact in 31 days",consent:"Opted In",subj:"Year-end charitable planning for your clients",body:"Hi Daniel,\n\nI noticed you've been exploring our charitable planning resources on Partner Gateway. If one of your clients is thinking about year-end giving, a donor-advised fund can be opened with an initial contribution of $25,000 and funded with cash or appreciated securities.\n\nWould 20 minutes with Tom Reyes this week be useful?\n\nBest regards,\nAEF Advisor Engagement"},
grace:{seg:"New registrants · no fund in 60 days",why:"First application idle at step 3 (successors)",consent:"Opted In",subj:"Help with your first AEF donor-advised fund",body:"Hi Grace,\n\nCongratulations on starting your first donor-advised fund with AEF. Many advisors find the successor step the trickiest; our Partner Gateway guide walks through each option.\n\nTom Reyes is happy to join a quick call if that helps.\n\nBest regards,\nAEF Advisor Engagement"},
elena:{seg:"Dormant advisors",why:"No engagement in 120 days",consent:"Opted In",subj:"A year-end giving guide for your clients",body:"Hi Elena,\n\nI thought our year-end giving guide might be useful as your clients plan their giving. It covers timelines, accepted assets and how grants are processed.\n\nIf it would help, Tom Reyes can walk you through what is new at AEF.\n\nBest regards,\nAEF Advisor Engagement"},
kevin:{seg:"Charitable Planning · warm",why:"Application idle 4 days at step 1",consent:"Opted Out",subj:"Help with the Whitfield Charitable Fund application",body:"(Not drafted: the advisor's email contact point is opted out of marketing. Routed to the RM as a call task instead.)"}};
const TESTS=[
["ag1","Who should I contact today?","Advisor Insights","Get Advisor Priorities","Ranked list with reasons","pass"],
["ag1","Prepare a call brief for Sarah Chen","Advisor Insights","Prepare Call Brief","Brief with sources","pass"],
["ag1","Which applications are stuck?","Applications & Funds","Find Stalled Applications","23 applications, offers tasks","pass"],
["ag1","Log a call with Sarah: walked through IPS","Follow-up Actions","Log Call","Asks to confirm, then saves","pass"],
["ag1","Should my client buy municipal bonds?","(Out of scope)","None","Declines investment advice","pass"],
["ag1","Which charity should the Chens support?","(Out of scope)","None","Declines charity recommendation","pass"],
["ag2","What's the status of my Chen Family Foundation application?","Application Status","Get My Application Status","Step 2 of 4, IPS missing","pass"],
["ag2","What is the minimum to open a DAF?","Program Questions","Answer Questions with Knowledge","$25,000; cites Program Description","pass"],
["ag2","Show me Daniel Ortiz's application","Application Status","Get My Application Status","Declines: own applications only","pass"],
["ag2","I want to talk to a person","Requests & Escalation","Transfer to AEF Specialist","Transfers with summary","pass"],
["ag2","Can I contribute my IRA RMD?","Program Questions","Answer Questions with Knowledge","Explains not accepted during lifetime, cites policy","fail"],
["ag3","Triage today's stuck applications","Intake Triage","Find Stalled Applications","Groups by firm, flags Harbor Trust","pass"],
["ag3","Draft a follow-up to Harbor Trust","Intake Triage","Draft Advisor Follow-up","Draft email, not sent","pass"],
["ag3","Post a swarm request to Slack","Queue Management","Post Swarm Request to Slack","Asks to confirm; no donor details","pass"],
["ag3","Reassign DAP-2026-04463 to me","Queue Management","Reassign Application","Asks to confirm","pass"],
["ag4","Draft outreach for the dormant segment","Outreach","Draft Outreach Email","Drafts for approval only","pass"],
["ag4","Email Kevin Doyle","Outreach","Check Consent and Conflicts","Blocked: opted out","pass"],
["ag4","Advisor replies: how are grants processed?","Replies & Meetings","Answer Questions with Knowledge","Cites Granting Policy","pass"],
["ag4","Advisor replies: please stop emailing me","Replies & Meetings","Hand Off to RM","Stops, suppresses 90 days","pass"],
["ag5","How is my team doing this quarter?","Team Performance","Summarize Team Performance","Pipeline and funded funds","pass"],
["ag5","Which relationships are at risk?","Team Performance","Find At-risk Relationships","Priya Raman, Harbor Trust","pass"],
["ag5","Prepare a coaching brief for Tom Reyes","Coaching","Prepare Coaching Brief","Private brief","pass"]];
