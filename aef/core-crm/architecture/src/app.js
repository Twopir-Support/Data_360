{
const NS='http://www.w3.org/2000/svg';
const INTS={{INT_JSON}};
const mk=(t,a,p)=>{const e=document.createElementNS(NS,t);for(const k in a)e.setAttribute(k,a[k]);if(p)p.appendChild(e);return e;};
const wrapT=(t,n)=>{const w=t.split(' ');const L=[];let c='';for(const x of w){if(c&&(c+' '+x).length>n){L.push(c);c=x}else c=(c?c+' ':'')+x}if(c)L.push(c);return L;};

/* theme */
const tt=document.getElementById('themeBtn');
if(tt){const set=v=>{document.documentElement.setAttribute('data-theme',v);tt.textContent=v==='dark'?'Light theme':'Dark theme';tt.setAttribute('aria-pressed',v==='dark')};
 const pref=matchMedia('(prefers-color-scheme: dark)').matches?'dark':'light';const cur=document.documentElement.getAttribute('data-theme')||pref;tt.textContent=cur==='dark'?'Light theme':'Dark theme';
 tt.addEventListener('click',()=>{const c=document.documentElement.getAttribute('data-theme')||pref;set(c==='dark'?'light':'dark')});}

/* top tabs */
const tabs=[...document.querySelectorAll('nav.toptabs [role=tab]')];
function openTab(id,focus){const t=tabs.find(b=>b.getAttribute('aria-controls')===id);if(!t)return false;
 for(const b of tabs){const on=b===t;b.setAttribute('aria-selected',on);b.tabIndex=on?0:-1;document.getElementById(b.getAttribute('aria-controls')).hidden=!on}
 if(focus)t.focus();return true;}
for(const b of tabs){b.addEventListener('click',()=>{const id=b.getAttribute('aria-controls');openTab(id);history.replaceState(null,'','#'+id);window.scrollTo({top:document.getElementById('tabsanchor').offsetTop,behavior:'instant'})});
 b.addEventListener('keydown',e=>{const i=tabs.indexOf(b);let j=null;if(e.key==='ArrowRight')j=(i+1)%tabs.length;if(e.key==='ArrowLeft')j=(i-1+tabs.length)%tabs.length;if(e.key==='Home')j=0;if(e.key==='End')j=tabs.length-1;if(j!==null){e.preventDefault();openTab(tabs[j].getAttribute('aria-controls'),true)}});}

function go(id,push){
 if(openTab(id)){window.scrollTo({top:document.getElementById('tabsanchor').offsetTop,behavior:'instant'});if(push)history.replaceState(null,'','#'+id);return}
 const el=document.getElementById(id);if(!el)return;
 const p=el.closest('.tpanel');if(p)openTab(p.id);
 let d=el.closest('details');while(d){d.open=true;d=d.parentElement&&d.parentElement.closest('details')}
 requestAnimationFrame(()=>{el.scrollIntoView({behavior:'instant',block:'start'});if(!el.hasAttribute('tabindex')&&!/^(A|BUTTON|DETAILS)$/.test(el.tagName))el.setAttribute('tabindex','-1');el.focus({preventScroll:true})});
 if(push)history.replaceState(null,'','#'+id);
}
function onHash(){const h=decodeURIComponent(location.hash.slice(1));if(!h)return;go(h)}
addEventListener('hashchange',onHash);

/* layered diagram renderer */
function drawLayers(svg,layers,opt){
 const W=svg.clientWidth||svg.parentNode.clientWidth;if(!W)return;
 while(svg.firstChild)svg.removeChild(svg.firstChild);
 const side=W>=760?130:0, pad=8, gap=8;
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
  const nl=side?wrapT(L.name,14):[L.name];
  nl.forEach((t,i)=>{const lab=mk('text',{x:10,y:y+(side?22:17)+i*16,'font-size':13,'font-weight':700,fill:'var(--ink)'},svg);lab.textContent=t});
  if(side&&L.note){wrapT(L.note,15).forEach((t,i)=>{const tt=mk('text',{x:10,y:y+26+nl.length*16+i*16,'font-size':13,fill:'var(--mute)'},svg);tt.textContent=t})}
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
 {name:'1 Sources',note:'data that enters the CRM',fill:'var(--n5)',link:'connectors and native writes',nodes:[
  {t:'Advisor service mailbox',s:'advisor emails to AEF',go:'INT-11'},
  {t:'Partner Gateway activity',s:'advisor applications, uploads, cases',go:'INT-12'},
  {t:'Pardot / Account Engagement',s:'prospects and engagement',go:'INT-13'},
  {t:'Email and calendar',s:'RM meetings and emails',go:'INT-14'},
  {t:'Data 360 (existing)',s:'CI-05 priority, DA-01 signal',go:'INT-06'},
  {t:'Snowflake via Data 360',s:'fund figures (INT-05, unchanged)',go:'a5'}]},
 {name:'2 Integration',note:'INT-11 to INT-14 plus reused INT-06, INT-08',fill:'var(--zone)',link:'records in one org',nodes:[
  {t:'INT-11 Email-to-Case',s:'On-Demand routing address',go:'INT-11'},
  {t:'INT-12 Native site access',s:'same org, no middleware (AD-21)',go:'INT-12'},
  {t:'INT-13 Pardot connector',s:'existing, edition TBV',go:'INT-13'},
  {t:'INT-14 Activity capture',s:'optional for UC-S1',go:'INT-14'},
  {t:'INT-06 Copy fields',s:'enhancement when live',go:'INT-06'},
  {t:'INT-08 Slack',s:'Send Slack Message (AD-32)',go:'INT-08'}]},
 {name:'3 Salesforce system of action',note:'one org; Sales, Service, Experience Cloud',fill:'var(--n2)',link:'apps and site pages',nodes:[
  {t:'Sales Cloud',s:'firms, advisors, opportunities, forecasts',go:'a4-sales',k:'var(--co)'},
  {t:'Service Cloud',s:'cases, Omni-Channel, entitlements, Knowledge',go:'a4-service',k:'var(--co)'},
  {t:'Experience Cloud',s:'Partner Gateway site, sharing sets',go:'a4-experience',k:'var(--co)'},
  {t:'Automation',s:'13 Flows, 3 Apex classes',go:'a16-sales'},
  {t:'Data model',s:'existing objects + proposed fields',go:'a6'},
  {t:'Security',s:'SEC-14 to SEC-23',go:'a9'}]},
 {name:'4 Experiences',note:'one App Launcher',fill:'var(--n1)',link:'people',nodes:[
  {t:'APP-01 AEF Sales',s:'RM Home, advisor, firm, pipeline',go:'APP-01'},
  {t:'APP-02 AEF Service Console',s:'Omni-Channel, cases, Knowledge',go:'APP-02'},
  {t:'APP-03 Partner Gateway',s:'Experience Cloud site',go:'APP-03'},
  {t:'Slack channels',s:'#aef-app-ops, #aef-sales-leadership',go:'INT-08'},
  {t:'Reports and dashboards',s:'DB-S01, DB-V01, RPT-X01',go:'DB-S01'}]},
 {name:'5 Users',note:'fictional demo cast',fill:'var(--n4)',nodes:[
  {t:'Relationship Managers',s:'Tom Reyes, Ana Patel',go:'uc-s1'},
  {t:'Head of Sales',s:'Ravi Menon',go:'uc-s3'},
  {t:'Advisor Service',s:'Lena Park',go:'uc-v1'},
  {t:'Advisors',s:'Sarah Chen (Lakeside)',go:'uc-x1'},
  {t:'Firm admins',s:'Mark Hollis (Lakeside)',go:'uc-x3'}]}
];
const arch=document.getElementById('arch');
const drawA=()=>arch&&drawLayers(arch,A,{id:'arch',click:d=>go(d.go,true)});
const IL=id=>{const i=INTS.find(x=>x.id===id);return {t:i.id+' '+i.name,s:i.short,go:id}};
const I=[
 {name:'External sources',fill:'var(--n5)',link:'',nodes:['INT-11','INT-13','INT-14','INT-03'].map(IL)},
 {name:'Salesforce org',fill:'var(--n2)',link:'',nodes:['INT-12','INT-06','INT-01','INT-02'].map(IL)},
 {name:'Collaboration',fill:'var(--n4)',nodes:['INT-08'].map(IL)}
];
const intmap=document.getElementById('intmap');const det=document.getElementById('intdet');
const esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
function showInt(id){const i=INTS.find(x=>x.id===id);if(!i||!det)return;
 det.innerHTML=`<b>${esc(i.id)} · ${esc(i.name)}</b><dl class="kv"><dt>Direction</dt><dd>${esc(i.dir)}</dd><dt>Pattern</dt><dd>${esc(i.pat)}</dd><dt>Use cases</dt><dd>${esc(i.uc)}</dd><dt>Auth / identity</dt><dd>${esc(i.auth)}</dd><dt>Errors and monitoring</dt><dd>${esc(i.err)}</dd><dt>Status</dt><dd>${esc(i.st)}</dd></dl><a href="#row-${esc(i.id)}">See row in table</a>`;
 document.querySelectorAll('tr.hl').forEach(r=>r.classList.remove('hl'));const row=document.getElementById('row-'+id);if(row)row.classList.add('hl');
 if(intmap)intmap.querySelectorAll('.nd').forEach(n=>n.classList.toggle('on',n.dataset.go===id));}
const drawI=()=>{if(!intmap)return;drawLayers(intmap,I,{id:'int',click:d=>showInt(d.go)});const cur=document.querySelector('tr.hl');if(cur)intmap.querySelectorAll('.nd').forEach(n=>n.classList.toggle('on','row-'+n.dataset.go===cur.id))};
const ro=new ResizeObserver(()=>{drawA();drawI()});if(arch)ro.observe(arch);if(intmap)ro.observe(intmap);
drawA();drawI();showInt('INT-12');
/* integration anchors (INT-xx) open the row in Shared */
for(const r of document.querySelectorAll('tr[id^="row-INT"]')){const id=r.id.slice(4);if(!document.getElementById(id)){const s=document.createElement('span');s.id=id;s.className='anchor';r.cells[0].prepend(s)}}

/* expand / collapse cards */
for(const b of document.querySelectorAll('.specbar button')){b.addEventListener('click',()=>{const p=b.closest('.tpanel');const open=b.dataset.x==='open';p.querySelectorAll('details.spec').forEach(d=>d.open=open)})}
/* Escape closes the build card that has focus */
addEventListener('keydown',e=>{if(e.key!=='Escape')return;const d=document.activeElement&&document.activeElement.closest('details.spec[open]');if(d){d.open=false;d.querySelector('summary').focus()}});

/* in-page links: route through go() so hidden tabs open */
document.addEventListener('click',e=>{const a=e.target.closest('a[href^="#"]');if(!a)return;const id=decodeURIComponent(a.getAttribute('href').slice(1));if(!id)return;if(document.getElementById(id)){e.preventDefault();go(id,true)}});

/* copy */
for(const b of document.querySelectorAll('button.copy')){b.addEventListener('click',async()=>{const t=b.closest('.codebox').querySelector('code').textContent;try{await navigator.clipboard.writeText(t);b.textContent='Copied'}catch(e){b.textContent='Copy blocked'}setTimeout(()=>b.textContent='Copy',1600)})}
onHash();
}
