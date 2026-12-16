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

function go(id){if(openTab(id)){document.getElementById('a7').scrollIntoView();return}
 const el=document.getElementById(id);if(el){el.scrollIntoView();el.setAttribute('tabindex','-1');el.focus({preventScroll:true})}}
function onHash(){const h=decodeURIComponent(location.hash.slice(1));if(!h)return;if(openTab(h)){document.getElementById(h).scrollIntoView()}}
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
 {name:'1 Sources',note:'systems of record',fill:'var(--n1)',link:'INT-01 to INT-05',nodes:[
  {t:'Sales Cloud',s:'firms, advisors, opportunities, applications, funds',go:'a4-sales'},
  {t:'Service Cloud',s:'advisor service cases',go:'a4-service'},
  {t:'Partner Gateway',s:'registration, applications, documents',go:'a4-exp'},
  {t:'Pardot / Marketing Cloud',s:'email and web engagement',go:'row-INT-04'},
  {t:'Snowflake',s:'fund, contribution, grant views',go:'a4-d360-enrich'},
  {t:'DAF platform',s:'Ren-based (assumed), feeds Snowflake',go:'row-INT-09'}]},
 {name:'2 Data and integration',note:'Data 360, one data space',fill:'var(--zone)',link:'enrichments, events, graph',nodes:[
  {t:'Streams and federation',s:'CRM connector, Ingestion API, zero copy',go:'a4-d360-streams',k:'var(--co)'},
  {t:'Harmonise',s:'DLO to DMO, custom DAF DMOs',go:'a4-d360-map',k:'var(--co)'},
  {t:'Identity resolution',s:'ADV1 advisors, FRM1 firms',go:'a4-d360-ir',k:'var(--co)'},
  {t:'Insights',s:'CI-01 to CI-05 daily, SI-01',go:'a4-d360-ci',k:'var(--co)'},
  {t:'Segments',s:'SEG-01 to SEG-04',go:'a4-d360-seg',k:'var(--co)'},
  {t:'Data action DA-01',s:'platform event to Flow',go:'a4-d360-si',k:'var(--co)'}]},
 {name:'3 System of action',note:'Salesforce platform',fill:'var(--n1)',link:'pages, panel, channels',nodes:[
  {t:'Sales Cloud records',s:'score and roll-up fields',go:'a6'},
  {t:'Flows',s:'top-10 list, stalled, alerts',go:'a7-uc02'},
  {t:'Advisor Relationship Assistant',s:'4 topics, AF-01 to AF-08',go:'a4-agent',k:'var(--pr)'},
  {t:'Service Cloud cases',s:'blocked paperwork',go:'a4-service'}]},
 {name:'4 Experience',note:'where work happens',fill:'var(--n4)',link:'',nodes:[
  {t:'Advisor 360 page',s:'SCR-01, UI-01 LWC',go:'a7-uc01'},
  {t:'RM Home',s:'priority work list',go:'a7-uc02'},
  {t:'Assistant panel',s:'SCR-06',go:'a7-uc04'},
  {t:'Slack',s:'#aef-advisor-signals',go:'a4-slack'},
  {t:'Tableau Next',s:'manager dashboards',go:'a4-tab'},
  {t:'MC Next journeys',s:'J-01 to J-04',go:'a7-uc05'}]},
 {name:'5 Users',note:'inside and outside AEF',fill:'var(--n5)',nodes:[
  {t:'RMs and sales reps',s:'primary users',go:'a8'},
  {t:'Sales managers',s:'dashboards, escalations',go:'a8'},
  {t:'Marketing',s:'segments, journeys',go:'a7-uc05'},
  {t:'Operations and service',s:'console',go:'a4-service'},
  {t:'Financial advisors',s:'Partner Gateway, email',go:'a7-uc03'}]}
];
const arch=document.getElementById('arch');
const drawA=()=>drawLayers(arch,A,{id:'arch',click:d=>go(d.go)});

const SHORT={'INT-01':'CRM connector, ~10 min','INT-02':'CRM connector, Case','INT-03':'CRM connector or Ingestion API (AD-04)','INT-04':'Marketing connector (to be validated)','INT-05':'Zero-copy query federation','INT-06':'Enrichments + DA-01 platform event','INT-07':'Segments to journeys','INT-08':'Salesforce for Slack, Flow actions','INT-09':'AEF-owned pipeline, out of scope','INT-10':'Native engagement, copy field'};
const IL=id=>{const i=INTS.find(x=>x.id===id);return {t:i.id+' '+i.name,s:SHORT[id],go:id}};
const I=[
 {name:'Upstream of Salesforce',fill:'var(--n1)',link:'',nodes:[IL('INT-09')]},
 {name:'Into Data 360',fill:'var(--zone)',link:'Data 360 hub',nodes:['INT-01','INT-02','INT-03','INT-04','INT-05','INT-10'].map(IL)},
 {name:'Out of Data 360',fill:'var(--n4)',link:'',nodes:['INT-06','INT-07'].map(IL)},
 {name:'Alongside',fill:'var(--n5)',nodes:[IL('INT-08')]}
];
const intmap=document.getElementById('intmap');const det=document.getElementById('intdet');
const esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
function showInt(id){const i=INTS.find(x=>x.id===id);if(!i)return;
 det.innerHTML=`<b>${esc(i.id)} ${esc(i.name)}</b><dl class="kv"><dt>Direction</dt><dd>${esc(i.dir)}</dd><dt>Pattern</dt><dd>${esc(i.pat)}</dd><dt>Frequency</dt><dd>${esc(i.freq)}</dd><dt>Auth</dt><dd>${esc(i.auth)}</dd><dt>Errors</dt><dd>${esc(i.err)}</dd><dt>Owner</dt><dd>${esc(i.own)}</dd><dt>Use cases</dt><dd>${esc(i.uc)}</dd></dl><a href="#row-${esc(i.id)}">See row in table</a>`;
 document.querySelectorAll('tr.hl').forEach(r=>r.classList.remove('hl'));const row=document.getElementById('row-'+id);if(row)row.classList.add('hl');
 intmap.querySelectorAll('.nd').forEach(n=>n.classList.toggle('on',n.dataset.go===id));}
const drawI=()=>{drawLayers(intmap,I,{id:'int',click:d=>showInt(d.go)});const cur=document.querySelector('tr.hl');if(cur)intmap.querySelectorAll('.nd').forEach(n=>n.classList.toggle('on','row-'+n.dataset.go===cur.id))};
const ro=new ResizeObserver(()=>{drawA();drawI()});ro.observe(arch);ro.observe(intmap);
drawA();drawI();showInt('INT-01');

/* rail highlight */
const links=[...document.querySelectorAll('#rail a')];
const secs=links.map(a=>document.querySelector(a.getAttribute('href')));
const io=new IntersectionObserver(es=>{for(const e of es){if(e.isIntersecting){const i=secs.indexOf(e.target);links.forEach((a,j)=>a.classList.toggle('on',j===i));const a=links[i];if(a&&a.parentNode.scrollTo)a.parentNode.scrollTo({left:a.offsetLeft-40,behavior:'auto'})}}},{rootMargin:'-30% 0px -65% 0px'});
secs.forEach(s=>s&&io.observe(s));

/* copy */
for(const b of document.querySelectorAll('button.copy')){b.addEventListener('click',async()=>{const t=b.closest('.codebox').querySelector('code').textContent;try{await navigator.clipboard.writeText(t);b.textContent='Copied'}catch(e){b.textContent='Copy blocked'}setTimeout(()=>b.textContent='Copy',1600)})}
}
