/* Demo sample data: fictional. Dates are "days ago" relative to load-time local date. */
const RMS={jordan:{name:'Jordan Ellis',role:'Relationship Manager, East',ini:'JE'},dana:{name:'Dana Whitfield',role:'Relationship Manager, Midwest',ini:'DW'},priya:{name:'Priya Nair',role:'Head of Sales, East',ini:'PN'}};
const ME='jordan';
const FIRMS=[
 {key:'harborline',name:'Harborline Wealth Partners',type:'Independent RIA',city:'Columbus, OH',owner:'jordan',stage:'Strategic',web:'harborline.example',fid:'FRM-10021'},
 {key:'summit-ridge',name:'Summit Ridge Financial',type:'Broker-dealer branch',city:'Pittsburgh, PA',owner:'jordan',stage:'Active',web:'summitridge.example',fid:'FRM-10034'},
 {key:'lakeview',name:'Lakeview Private Wealth',type:'Bank trust department',city:'Cleveland, OH',owner:'jordan',stage:'Onboarding',web:'lakeviewpw.example',fid:'FRM-10047'},
 {key:'cedar-point',name:'Cedar Point Advisors',type:'Independent RIA',city:'Cincinnati, OH',owner:'jordan',stage:'Active',web:'cedarpoint.example',fid:'FRM-10052'},
 {key:'northgate',name:'Northgate Family Office',type:'Multi-family office',city:'Detroit, MI',owner:'dana',stage:'Strategic',web:'northgatefo.example',fid:'FRM-10066'},
 {key:'brightwater',name:'Brightwater Capital Group',type:'Hybrid RIA',city:'Indianapolis, IN',owner:'jordan',stage:'Active',web:'brightwater.example',fid:'FRM-10071'}];
/* bv=business value, eng=engagement, mom=momentum (0-100) from CI-02, CI-01, CI-05 inputs; reg=days since gateway registration */
const ADVISORS=[
 {key:'maya-brennan',first:'Maya',last:'Brennan',cred:'CFP®',title:'Partner, Wealth Advisor',firm:'harborline',owner:'jordan',bv:88,eng:92,mom:74,touch:3,reg:1460,rel:'Strategic',consent:true,phone:'(614) 555-0142',email:'maya.brennan@harborline.example',
  reasons:['3 funds with $4.2M in fund assets (Snowflake, federated)','Partner Gateway activity up: 6 sessions in 7 days','Okafor application stalled 9 days; open service case']},
 {key:'daniel-reyes',first:'Daniel',last:'Reyes',cred:'CFA',title:'Senior Advisor',firm:'harborline',owner:'jordan',bv:55,eng:70,mom:60,touch:6,reg:900,rel:'Active',consent:true,phone:'(614) 555-0155',email:'daniel.reyes@harborline.example',
  reasons:['Harlow application in review (3 days)','Opened 2 of last 3 AEF emails','1 fund, $640K in fund assets']},
 {key:'grace-whitaker',first:'Grace',last:'Whitaker',cred:'CFP®',title:'Financial Advisor',firm:'summit-ridge',owner:'jordan',bv:80,eng:78,mom:72,touch:11,reg:1100,rel:'Active',consent:false,phone:'(412) 555-0118',email:'grace.whitaker@summitridge.example',
  reasons:['Patel application submitted 8 days ago, no movement','2 funds, $1.5M; $620K contributed in 12 months','Open grant status inquiry (case)']},
 {key:'ethan-caldwell',first:'Ethan',last:'Caldwell',cred:'',title:'Financial Advisor',firm:'summit-ridge',owner:'dana',bv:40,eng:42,mom:40,touch:48,reg:1300,rel:'Active',consent:true,phone:'(412) 555-0131',email:'ethan.caldwell@summitridge.example',
  reasons:['No new fund in 16 months','Low email engagement (90 days)','1 fund, $210K']},
 {key:'sofia-marchetti',first:'Sofia',last:'Marchetti',cred:'CPWA®',title:'Trust Officer',firm:'lakeview',owner:'jordan',bv:30,eng:90,mom:95,touch:20,reg:20,rel:'Registered',consent:true,phone:'(216) 555-0167',email:'sofia.marchetti@lakeviewpw.example',
  reasons:['Registered on Partner Gateway 20 days ago','Draft application idle 12 days','Attended onboarding webinar']},
 {key:'marcus-lee',first:'Marcus',last:'Lee',cred:'',title:'Wealth Advisor',firm:'lakeview',owner:'dana',bv:50,eng:58,mom:55,touch:15,reg:700,rel:'Active',consent:true,phone:'(216) 555-0173',email:'marcus.lee@lakeviewpw.example',
  reasons:['1 fund, $450K','Steady email engagement','No open applications']},
 {key:'hannah-osei',first:'Hannah',last:'Osei',cred:'CFP®',title:'Advisor',firm:'cedar-point',owner:'jordan',bv:52,eng:80,mom:75,touch:4,reg:500,rel:'Active',consent:true,phone:'(513) 555-0126',email:'hannah.osei@cedarpoint.example',
  reasons:['Chen application approved 2 days ago','Asked for gift-acceptance policy','1 fund, $380K']},
 {key:'robert-kim',first:'Robert',last:'Kim',cred:'',title:'Advisor',firm:'cedar-point',owner:'jordan',bv:35,eng:28,mom:30,touch:96,reg:1600,rel:'Active',consent:true,phone:'(513) 555-0139',email:'robert.kim@cedarpoint.example',
  reasons:['No new fund in 30 months','No touch in 96 days','1 fund, $290K']},
 {key:'laura-bennett',first:'Laura',last:'Bennett',cred:'CFP®',title:'Principal',firm:'northgate',owner:'dana',bv:85,eng:60,mom:70,touch:9,reg:1200,rel:'Strategic',consent:true,phone:'(313) 555-0181',email:'laura.bennett@northgatefo.example',
  reasons:['2 funds, $2.2M','Dubois application submitted 10 days ago','Private stock contribution awaiting approval']},
 {key:'thomas-grant',first:'Thomas',last:'Grant',cred:'CIMA®',title:'Managing Director',firm:'northgate',owner:'jordan',bv:95,eng:30,mom:45,touch:74,reg:1800,rel:'Strategic',consent:true,phone:'(313) 555-0194',email:'thomas.grant@northgatefo.example',
  reasons:['2 funds, $4.25M in fund assets','No touch in 74 days','Email engagement low (90 days)']},
 {key:'nina-alvarez',first:'Nina',last:'Alvarez',cred:'CFP®',title:'Lead Advisor',firm:'brightwater',owner:'jordan',bv:92,eng:76,mom:70,touch:7,reg:650,rel:'Strategic',consent:true,phone:'(317) 555-0102',email:'nina.alvarez@brightwater.example',
  reasons:['Abernathy Fund funded 25 days ago ($2.0M)','Sullivan application at account opening','2 funds, $2.8M']},
 {key:'oliver-shaw',first:'Oliver',last:'Shaw',cred:'',title:'Advisor',firm:'brightwater',owner:'dana',bv:45,eng:48,mom:42,touch:33,reg:1000,rel:'Active',consent:true,phone:'(317) 555-0115',email:'oliver.shaw@brightwater.example',
  reasons:['No new fund in 14 months','1 fund, $330K','Moderate engagement']}];
const STAGES=['Started','Submitted','In review','Approved','Account opening','Funded'];
/* last = days since last status change or document upload */
const APPS=[
 {id:'app-1042',name:'Okafor Family Giving Fund',adv:'maya-brennan',stage:'Account opening',amt:750000,last:9,cust:'Northbridge Custody',docs:[['Fund application','Received'],['Letter of authorization','Received'],['Custodian account agreement','Rejected: signature mismatch']],case:'00012871'},
 {id:'app-1043',name:'Lindqvist Charitable Fund',adv:'maya-brennan',stage:'Funded',amt:1200000,last:40,cust:'Northbridge Custody',docs:[['Fund application','Received'],['Custodian account agreement','Received']],fund:'f-20411'},
 {id:'app-1044',name:'Harlow Giving Fund',adv:'daniel-reyes',stage:'In review',amt:250000,last:3,cust:'Meridian Clearing',docs:[['Fund application','Received'],['Gift acceptance form','Received']]},
 {id:'app-1045',name:'Patel Family Foundation Fund',adv:'grace-whitaker',stage:'Submitted',amt:500000,last:8,cust:'Meridian Clearing',docs:[['Fund application','Received'],['Letter of authorization','Pending']]},
 {id:'app-1046',name:'Moreno Giving Fund',adv:'sofia-marchetti',stage:'Started',amt:100000,last:12,cust:'To be selected',docs:[['Fund application','Draft']]},
 {id:'app-1047',name:'Chen Family DAF',adv:'hannah-osei',stage:'Approved',amt:300000,last:2,cust:'Northbridge Custody',docs:[['Fund application','Received'],['Letter of authorization','Received']]},
 {id:'app-1048',name:'Abernathy Fund',adv:'nina-alvarez',stage:'Funded',amt:2000000,last:25,cust:'Meridian Clearing',docs:[['Fund application','Received'],['Custodian account agreement','Received']],fund:'f-20190'},
 {id:'app-1049',name:'Sullivan Giving Fund',adv:'nina-alvarez',stage:'Account opening',amt:400000,last:4,cust:'Meridian Clearing',docs:[['Fund application','Received'],['Custodian account agreement','Pending']]},
 {id:'app-1050',name:'Dubois Family Fund',adv:'laura-bennett',stage:'Submitted',amt:600000,last:10,cust:'Northbridge Custody',docs:[['Fund application','Received'],['Private stock valuation','Pending']],case:'00012880'},
 {id:'app-1051',name:'Kowalski Fund',adv:'thomas-grant',stage:'Funded',amt:1900000,last:200,cust:'Northbridge Custody',docs:[['Fund application','Received']],fund:'f-15880'}];
/* Donor funds: federated from Snowflake (DAF platform data). [id,name,adv,assets,contrib12,grants12,openedDaysAgo,custodian] */
const FUNDS=[
 ['f-20411','Lindqvist Charitable Fund','maya-brennan',1240000,1200000,15000,40,'Northbridge Custody'],
 ['f-18230','Ashford Family Fund','maya-brennan',1860000,250000,180000,800,'Northbridge Custody'],
 ['f-19102','Ridgeway Giving Fund','maya-brennan',1100000,100000,95000,540,'Meridian Clearing'],
 ['f-17755','Mercer Family Fund','daniel-reyes',640000,50000,42000,200,'Meridian Clearing'],
 ['f-18877','Tanaka Giving Fund','grace-whitaker',980000,120000,88000,610,'Meridian Clearing'],
 ['f-20015','Holloway Fund','grace-whitaker',520000,500000,10000,150,'Meridian Clearing'],
 ['f-16540','Fischer Family Fund','ethan-caldwell',210000,0,22000,500,'Northbridge Custody'],
 ['f-19530','Bishop Charitable Fund','marcus-lee',450000,60000,35000,300,'Northbridge Custody'],
 ['f-19980','Quinn Family Fund','hannah-osei',380000,75000,30000,170,'Meridian Clearing'],
 ['f-14420','Varga Fund','robert-kim',290000,0,18000,900,'Northbridge Custody'],
 ['f-17320','Castellano Family Fund','laura-bennett',1500000,200000,160000,760,'Northbridge Custody'],
 ['f-19745','Iverson Fund','laura-bennett',700000,90000,50000,260,'Meridian Clearing'],
 ['f-15880','Kowalski Fund','thomas-grant',2350000,0,210000,200,'Northbridge Custody'],
 ['f-17010','Pryor Family Fund','thomas-grant',1900000,0,140000,1100,'Northbridge Custody'],
 ['f-20190','Abernathy Fund','nina-alvarez',2050000,2000000,0,25,'Meridian Clearing'],
 ['f-18640','Delgado Fund','nina-alvarez',760000,80000,64000,650,'Meridian Clearing'],
 ['f-16990','Whitcombe Fund','oliver-shaw',330000,0,25000,420,'Northbridge Custody']
].map(f=>({id:f[0],name:f[1],adv:f[2],assets:f[3],c12:f[4],g12:f[5],opened:f[6],cust:f[7],acct:'****'+f[0].slice(-4)}));
const CASES=[
 {id:'00012871',adv:'maya-brennan',app:'app-1042',subj:'Custodian paperwork rejected: signature mismatch',status:'Open',pri:'High',age:5,desc:'Northbridge Custody returned the custodian account agreement for the Okafor Family Giving Fund. The authorized signer signature does not match the application. Advisor needs to re-submit a signed agreement via Partner Gateway.',feed:[[5,'Case created from Partner Gateway notification'],[4,'Operations emailed advisor with signing instructions'],[1,'Advisor viewed status page 3 times']]},
 {id:'00012874',adv:'grace-whitaker',app:null,subj:'Grant status inquiry: Tanaka Giving Fund',status:'Open',pri:'Medium',age:2,desc:'Advisor asks when a recommended grant from the Tanaka Giving Fund will be paid. Grant was recommended 6 business days ago.',feed:[[2,'Case created by phone']]},
 {id:'00012860',adv:'daniel-reyes',app:null,subj:'Partner Gateway login reset',status:'Closed',pri:'Low',age:18,desc:'Advisor locked out of Partner Gateway. Reset completed.',feed:[[18,'Case created'],[18,'Closed: password reset']]},
 {id:'00012880',adv:'laura-bennett',app:'app-1050',subj:'Contribution of private stock: approval needed',status:'Open',pri:'Medium',age:7,desc:'Proposed contribution of non-public stock to the Dubois Family Fund needs gift-acceptance review and valuation.',feed:[[7,'Case created'],[3,'Valuation requested']]}];
/* engagement timeline seed: [daysAgo,type,text,source] */
const ACTS={
 'maya-brennan':[[1,'Gateway','Viewed Okafor application status (3 sessions)','Partner Gateway'],[2,'Email','Clicked "Completing custodian paperwork" guide','Account Engagement'],[5,'Case','Case 00012871 opened: custodian paperwork rejected','Service Cloud'],[3,'Call','Call with Jordan Ellis: discussed Okafor timeline','Sales Cloud'],[9,'Gateway','Uploaded letter of authorization for Okafor fund','Partner Gateway'],[14,'Meeting','Quarterly review with Jordan Ellis','Sales Cloud'],[21,'Webinar','Attended "Year-end giving strategies"','Marketing'],[40,'Fund','Lindqvist Charitable Fund funded ($1.2M)','Snowflake (DAF platform)']]
};
const TASKS0=[
 {id:'t1',subj:'Stalled application: Okafor Family Giving Fund',adv:'maya-brennan',due:0,owner:'jordan',src:'DA-01 (created 2 days ago)'},
 {id:'t2',subj:'Stalled application: Patel Family Foundation Fund',adv:'grace-whitaker',due:1,owner:'jordan',src:'DA-01 (created 1 day ago)'},
 {id:'t3',subj:'Stalled application: Moreno Giving Fund',adv:'sofia-marchetti',due:-2,owner:'jordan',src:'DA-01 (created 5 days ago)'},
 {id:'t4',subj:'Stalled application: Dubois Family Fund',adv:'laura-bennett',due:0,owner:'dana',src:'DA-01 (created 3 days ago)'},
 {id:'t5',subj:'Send gift-acceptance policy',adv:'hannah-osei',due:1,owner:'jordan',src:'Manual'},
 {id:'t6',subj:'Prepare Q1 review',adv:'nina-alvarez',due:3,owner:'jordan',src:'Manual'}];
/* gateway registrations & marketing prospects for identity resolution (source records) */
const SOURCES={
 'maya-brennan':[
  {sys:'Sales Cloud',obj:'Contact',id:'003…7Qa',name:'Maya Brennan',email:'maya.brennan@harborline.example',phone:'(614) 555-0142',crd:'Not captured',c:'var(--brand)'},
  {sys:'Partner Gateway',obj:'Registration',id:'GW-55120',name:'Maya L. Brennan',email:'mbrennan.home@mailbox.example',phone:'614-555-0142',crd:'Not captured',c:'var(--ok)',rule:'MR-3 phone + last name + fuzzy first name'},
  {sys:'Account Engagement',obj:'Prospect',id:'PR-88412',name:'maya brennan',email:'Maya.Brennan@Harborline.example',phone:'',crd:'',c:'var(--warn)',rule:'MR-2 normalized email + fuzzy first + last name'}]};
const SEGS=[
 {id:'SEG-01',name:'New registrants, no fund within 60 days',ci:'Gateway registration ≤ 60 days and funded funds = 0',journey:'New advisor onboarding'},
 {id:'SEG-02',name:'High value, low engagement',ci:'CI-02 business value ≥ 80 and CI-01 engagement < 50',journey:'High-value check-in'},
 {id:'SEG-03',name:'Dormant advisors (no new fund in 12 months)',ci:'Last fund opened > 365 days ago',journey:'Re-engagement'},
 {id:'SEG-04',name:'Advisors with a stalled application',ci:'Any application with no status change or upload for 7+ days',journey:'Stalled application assist'}];
const JOURNEYS={
 'Stalled application assist':['Entry: SEG-04 (daily publish)','Consent check on email contact point (UC5-BR-01)','Notify owning RM; RM may exclude (UC5-BR-03)','Email: "Need a hand finishing your application?" with gateway link','Wait 3 days','Decision: document uploaded or status changed?','Yes: exit + thank-you email · No: RM follow-up task'],
 'New advisor onboarding':['Entry: SEG-01','Consent check','Email 1: welcome and how AEF works with advisors','Wait 5 days','Email 2: opening your first fund on Partner Gateway','Decision: application started?','No: RM intro call task'],
 'Re-engagement':['Entry: SEG-03','Consent check','Email: what is new at AEF for advisors','Wait 7 days','Decision: clicked?','Yes: RM call task · No: webinar invite'],
 'High-value check-in':['Entry: SEG-02','Consent check','RM notified; personal outreach first','Wait 10 days','Email: year-end giving planning resources']};
