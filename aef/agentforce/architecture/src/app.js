{
const NS='http://www.w3.org/2000/svg';
const INTS={{INT_JSON}};
const mk=(t,a,p)=>{const e=document.createElementNS(NS,t);for(const k in a)e.setAttribute(k,a[k]);if(p)p.appendChild(e);return e;};
const wrapT=(t,n)=>{const w=t.split(' ');const L=[];let c='';for(const x of w){if(c&&(c+' '+x).length>n){L.push(c);c=x}else c=(c?c+' ':'')+x}if(c)L.push(c);return L;};

/* tabs */
const tabs=[...document.querySelectorAll('[role=tab]')];
function openTab(id,focus){const t=tabs.find(b=>b.getAttribute('aria-controls')===id);if(!t)return false;
 for(const b of tabs){const on=b===t;b.setAttribute('aria-selected',on);b.tabIndex=on?0:-1;document.getElementById(b.getAttribute('aria-controls')).hidden=!on}
 if(focus)t.focus();return true;}
for(const b of tabs){b.addEventListener('click',()=>openTab(b.getAttribute('aria-controls')));
 b.addEventListener('keydown',e=>{const i=tabs.indexOf(b);let j=null;if(e.key==='ArrowRight')j=(i+1)%tabs.length;if(e.key==='ArrowLeft')j=(i-1+tabs.length)%tabs.length;if(e.key==='Home')j=0;if(e.key==='End')j=tabs.length-1;if(j!==null){e.preventDefault();openTab(tabs[j].getAttribute('aria-controls'),true)}});}

function go(id){if(openTab(id)){document.getElementById('a7').scrollIntoView({behavior:'instant'});return}
 const el=document.getElementById(id);if(el){el.scrollIntoView();el.setAttribute('tabindex','-1');el.focus({preventScroll:true})}}
function onHash(){const h=decodeURIComponent(location.hash.slice(1));if(!h)return;if(openTab(h)){document.getElementById('a7').scrollIntoView({behavior:'instant'})}}
addEventListener('hashchange',onHash);onHash();

/* layered diagram renderer */
function drawLayers(svg,layers,opt){
 const W=svg.clientWidth||svg.parentNode.clientWidth;if(!W)return;
 while(svg.firstChild)svg.removeChild(svg.firstChild);
 const side=W>=760?120:0, pad=8, gap=8;
 const per=W>=1100?6:W>=760?4:W>=520?3:2;
 let y=4;
 const defs=mk('defs',{},svg);const m=mk('marker',{id:opt.id+'-ah',viewBox:'0 0 10 10',refX:5,refY:5,markerWidth:8,markerHeight:8,orient:'auto'},defs);mk('path',{d:'M0 0L10 5L0 10z',fill:'var(--co)'},m);
 layers.forEach((L,li)=>{
  const inner=W-side-pad*2;const n=Math.min(per,L.nodes.length);
  const bw=(inner-gap*(n-1))/n;const cpl=Math.max(10,Math.floor((bw-16)/7.4));
  const lines=L.nodes.map(d=>({t:wrapT(d.t,cpl),s:wrapT(d.s||'',cpl).slice(0,3)}));
  const nh=16+Math.max(...lines.map(l=>l.t.length*17+l.s.length*16));
  const rows=Math.ceil(L.nodes.length/per);const top=side?0:24;
  const bh=top+rows*(nh+gap)+gap;
  mk('rect',{x:0,y,width:W,height:bh,fill:L.fill,stroke:'var(--line)'},svg);
  const nl=side?wrapT(L.name,13):[L.name];
  nl.forEach((t,i)=>{const lab=mk('text',{x:10,y:y+(side?22:17)+i*16,'font-size':13,'font-weight':700,fill:'var(--ink)'},svg);lab.textContent=t});
  if(side&&L.note){wrapT(L.note,13).forEach((t,i)=>{const tt=mk('text',{x:10,y:y+26+nl.length*16+i*16,'font-size':13,fill:'var(--mute)'},svg);tt.textContent=t})}
  L.nodes.forEach((d,i)=>{
   const r=Math.floor(i/per),c=i%per;const x=side+pad+c*(bw+gap),ny=y+top+gap+r*(nh+gap);
   const g=mk('g',{class:'nd',tabindex:0,role:'button','aria-label':d.t+(d.s?': '+d.s:'')},svg);g.dataset.go=d.go;
   mk('rect',{class:'box',x,y:ny,width:bw,height:nh,rx:5,fill:'var(--bg)',stroke:d.k||'var(--line)','stroke-width':1.5},g);
   mk('rect',{x,y:ny,width:5,height:nh,fill:d.k||'var(--co)'},g);
   lines[i].t.forEach((t,j)=>{const e=mk('text',{x:x+13,y:ny+19+j*17,'font-size':13,'font-weight':700,fill:'var(--ink)'},g);e.textContent=t});
   lines[i].s.forEach((t,j)=>{const e=mk('text',{x:x+13,y:ny+19+lines[i].t.length*17+j*16,'font-size':13,fill:'var(--mute)'},g);e.textContent=t});
   const act=()=>opt.click(d,g);g.addEventListener('click',act);g.addEventListener('keydown',e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();act()}});
  });
  y+=bh;
  if(li<layers.length-1){const ah=30;const cx=side+(W-side)/2;
   mk('path',{d:`M${cx} ${y+3}V${y+ah-4}`,stroke:'var(--co)','stroke-width':2,'marker-end':`url(#${opt.id}-ah)`},svg);
   if(L.link){const t=mk('text',{x:cx+10,y:y+20,'font-size':13,fill:'var(--mute)'},svg);t.textContent=L.link}
   y+=ah;}
 });
 svg.setAttribute('height',y+4);svg.setAttribute('viewBox',`0 0 ${W} ${y+4}`);
}


const A=[
 {name:'1 Users and channels',note:'where people meet the agents',fill:'var(--n5)',link:'utterance + context',nodes:[
  {t:'Lightning panel',s:'RMs, managers, ops on records and Home',go:'a4-channels'},
  {t:'Slack',s:'AG-01, AG-03, AG-05 in DMs and channels',go:'a4-slack'},
  {t:'Partner Gateway web chat',s:'advisors, Messaging for In-App and Web (TBV)',go:'a4-exp'},
  {t:'Service Console',s:'human hand-off for AG-02',go:'a4-service'},
  {t:'Salesforce mobile',s:'RMs between meetings',go:'a4-channels'},
  {t:'Approval queue',s:'RM approves AG-04 drafts',go:'tab-ag04'}]},
 {name:'2 Five agents',note:'one purpose each (AD-13)',fill:'var(--n2)',link:'topics route to actions',nodes:[
  {t:'AG-01 Advisor Relationship Assistant',s:'Employee Agent · RMs',go:'tab-ag01',k:'var(--co)'},
  {t:'AG-02 Gateway Advisor Service Agent',s:'Service Agent · advisors',go:'tab-ag02',k:'var(--co)'},
  {t:'AG-03 Application Operations Agent',s:'Employee Agent · ops',go:'tab-ag03',k:'var(--co)'},
  {t:'AG-04 Advisor Engagement Agent',s:'SDR template · RM approval',go:'tab-ag04',k:'var(--co)'},
  {t:'AG-05 Sales Manager Coach',s:'Sales Coach template · managers',go:'tab-ag05',k:'var(--co)'}]},
 {name:'3 Agentforce platform',note:'reasoning, trust, testing',fill:'var(--zone)',link:'secured actions',nodes:[
  {t:'Atlas Reasoning Engine',s:'classifies topic, plans actions',go:'a4-platform'},
  {t:'Topics and instructions',s:'TP-01 to TP-13',go:'a4-platform'},
  {t:'Agent Script steps',s:'identity check, hand-off (TBV)',go:'a4-script'},
  {t:'Einstein Trust Layer',s:'masking, toxicity, audit',go:'a9'},
  {t:'Prompt templates',s:'PT-01 to PT-08',go:'a4-prompts'},
  {t:'Testing Center',s:'batch tests gate release',go:'a4-testing'}]},
 {name:'4 System of action',note:'Salesforce records and logic',fill:'var(--n1)',link:'grounding reads',nodes:[
  {t:'Flows',s:'most actions, user context',go:'a4-actions'},
  {t:'Apex invocable actions',s:'ownership checks, multi-object',go:'a4-apex'},
  {t:'Sales Cloud',s:'advisors, firms, applications, tasks',go:'a4-sales'},
  {t:'Service Cloud + Omni-Channel',s:'cases, routing, hand-off',go:'a4-service'},
  {t:'Knowledge',s:'KN-01 to KN-05 program documents',go:'a4-knowledge'},
  {t:'Experience Cloud',s:'Partner Gateway site (AD-04)',go:'a4-exp'}]},
 {name:'5 Data 360 foundation',note:'built in the Data 360 set',fill:'var(--n4)',nodes:[
  {t:'Unified advisor and firm',s:'ADV1, FRM1 (MR-1 to MR-4)',go:'a4-d360'},
  {t:'Data graph',s:'advisor profile for grounding',go:'a4-d360'},
  {t:'Insights CI-01 to CI-05',s:'scores and reasons',go:'a4-d360'},
  {t:'Segments SEG-01 to SEG-04',s:'AG-04 worklists',go:'a4-d360'},
  {t:'DA-01 stalled signal',s:'AG-03 queue',go:'a4-d360'},
  {t:'Search index / retriever',s:'knowledge grounding (TBV)',go:'a4-knowledge'}]}
];
const arch=document.getElementById('arch');
const drawA=()=>drawLayers(arch,A,{id:'arch',click:d=>go(d.go)});
const IL=id=>{const i=INTS.find(x=>x.id===id);return {t:i.name,s:i.short,go:id}};
const I=[
 {name:'Channels in',fill:'var(--n5)',link:'',nodes:['c-panel','c-slack','c-chat','c-mobile'].map(IL)},
 {name:'Agent runtime',fill:'var(--n2)',link:'',nodes:['c-actions','c-prompt','c-handoff'].map(IL)},
 {name:'Data and services',fill:'var(--n4)',nodes:['INT-01','INT-03','INT-06','INT-08','c-know','c-email','c-audit'].map(IL)}
];
const intmap=document.getElementById('intmap');const det=document.getElementById('intdet');
const esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
function showInt(id){const i=INTS.find(x=>x.id===id);if(!i)return;
 det.innerHTML=`<b>${esc(i.ref)} · ${esc(i.name)}</b><dl class="kv"><dt>Direction</dt><dd>${esc(i.dir)}</dd><dt>Pattern</dt><dd>${esc(i.pat)}</dd><dt>Agents</dt><dd>${esc(i.ag)}</dd><dt>Auth / identity</dt><dd>${esc(i.auth)}</dd><dt>Errors</dt><dd>${esc(i.err)}</dd><dt>Status</dt><dd>${esc(i.st)}</dd></dl><a href="#row-${esc(i.id)}">See row in table</a>`;
 document.querySelectorAll('tr.hl').forEach(r=>r.classList.remove('hl'));const row=document.getElementById('row-'+id);if(row)row.classList.add('hl');
 intmap.querySelectorAll('.nd').forEach(n=>n.classList.toggle('on',n.dataset.go===id));}
const drawI=()=>{drawLayers(intmap,I,{id:'int',click:d=>showInt(d.go)});const cur=document.querySelector('tr.hl');if(cur)intmap.querySelectorAll('.nd').forEach(n=>n.classList.toggle('on','row-'+n.dataset.go===cur.id))};
const ro=new ResizeObserver(()=>{drawA();drawI()});ro.observe(arch);ro.observe(intmap);
drawA();drawI();showInt('c-chat');

/* rail highlight */
const links=[...document.querySelectorAll('#rail a')];
const secs=links.map(a=>document.querySelector(a.getAttribute('href')));
const io=new IntersectionObserver(es=>{for(const e of es){if(e.isIntersecting){const i=secs.indexOf(e.target);links.forEach((a,j)=>a.classList.toggle('on',j===i));const a=links[i];if(a&&a.parentNode.scrollTo)a.parentNode.scrollTo({left:a.offsetLeft-40,behavior:'auto'})}}},{rootMargin:'-30% 0px -65% 0px'});
secs.forEach(s=>s&&io.observe(s));

/* copy */
for(const b of document.querySelectorAll('button.copy')){b.addEventListener('click',async()=>{const t=b.closest('.codebox').querySelector('code').textContent;try{await navigator.clipboard.writeText(t);b.textContent='Copied'}catch(e){b.textContent='Copy blocked'}setTimeout(()=>b.textContent='Copy',1600)})}
}
