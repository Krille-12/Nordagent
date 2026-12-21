// ── Indtrædning ved scroll. Står først, så indholdet altid bliver synligt. ──
const REDUCE = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
(function(){
  const els=document.querySelectorAll('[data-rv]');
  if(!('IntersectionObserver' in window) || REDUCE){ els.forEach(el=>el.classList.add('in')); return; }
  const io=new IntersectionObserver(es=>{es.forEach(e=>{ if(e.isIntersecting){ e.target.classList.add('in'); io.unobserve(e.target); } });},{threshold:.1,rootMargin:'0px 0px -5% 0px'});
  els.forEach(el=>io.observe(el));
})();

// ── Sproget er dansk. Den engelske version er fjernet i december 2026 (ligger i git-historikken). ──
const LANG='da';
function el(tag,cls,txt){const e=document.createElement(tag); if(cls) e.className=cls; if(txt!==undefined) e.textContent=txt; return e;}
function icon(id,size){const s=document.createElementNS('http://www.w3.org/2000/svg','svg'); s.setAttribute('width',size||14); s.setAttribute('height',size||14); s.setAttribute('aria-hidden','true'); const u=document.createElementNS('http://www.w3.org/2000/svg','use'); u.setAttribute('href','#'+id); s.append(u); return s;}

// ── Hero: fakturaen går fra Outlook til økonomisystemet (kun forsiden) ──
if(document.getElementById('stage')){
const STAGE_TX={
  da:{steps:["En faktura lander i Outlook","AI-agenten læser fakturaen","Den finder fakturalinjerne og foreslår en konto til hver","Den sender et konteret udkast til økonomisystemet","En medarbejder godkender"],
      wait:"Venter på post",done:"Godkendt af en medarbejder",count:"Trin {n} af 5",
      p1:["Ingen ny post","Ny mail","Læst"],p2:["Venter","Læser","3 linjer konteret"],p3:["Venter","Udkast oprettet","Afventer godkendelse","Godkendt"],
      tog:["Sæt animationen på pause","Afspil animationen"]},
  en:{steps:["An invoice arrives in Outlook","The AI agent reads the invoice","It finds the invoice lines and suggests an account for each","It sends a coded draft to the accounting system","An employee approves"],
      wait:"Waiting for mail",done:"Approved by an employee",count:"Step {n} of 5",
      p1:["No new mail","New email","Read"],p2:["Waiting","Reading","3 lines coded"],p3:["Waiting","Draft created","Awaiting approval","Approved"],
      tog:["Pause the animation","Play the animation"]}
};
const stage=document.getElementById('stage'), stageStatus=document.getElementById('stage-status'), stageCount=document.getElementById('stage-count'), stageOk=document.getElementById('stage-ok'), stageTog=document.getElementById('stage-toggle');
const stageRail=[...document.querySelectorAll('#stage-rail li')], stageParts=[...stage.querySelectorAll('[data-from]')], stageStn=[...stage.querySelectorAll('.stn')], stageLinks=[...stage.querySelectorAll('.link')];
const stagePills=[1,2,3].map(n=>document.getElementById('pill-'+n));
const STAGE_DUR=[1000,1700,2100,2300,2000,2000,3600];
let sg=6, sgTimer=null, sgPress=null, sgPaused=false, sgVisible=true;
function stagePaint(){
  const T=STAGE_TX[LANG];
  stage.classList.toggle('scanning',sg===2);
  stage.classList.toggle('done',sg===6);
  stageParts.forEach(e=>e.classList.toggle('on',sg>=+e.dataset.from));
  stageRail.forEach((li,i)=>{const n=i+1; li.classList.toggle('done',n<sg); li.classList.toggle('now',n===sg);});
  const idleAt=[1,2,4], actAt=[[1],[2,3],[4,5]];
  stageStn.forEach((s,i)=>{ s.classList.toggle('idle',sg<idleAt[i]); s.classList.toggle('act',actAt[i].includes(sg)); });
  stageLinks[0].classList.toggle('on',sg>=2); stageLinks[1].classList.toggle('on',sg>=4);
  stageOk.classList.toggle('yes',sg>=6); stageOk.classList.remove('press');
  stageStatus.textContent = sg===0 ? T.wait : sg===6 ? T.done : T.steps[sg-1];
  stageCount.textContent = sg===0 ? '' : T.count.replace('{n}',Math.min(sg,5));
  stagePills[0].textContent=T.p1[sg>=2?2:sg===1?1:0];
  stagePills[1].textContent=T.p2[sg>=3?2:sg===2?1:0];
  stagePills[2].textContent=T.p3[sg>=6?3:sg===5?2:sg===4?1:0];
  stageTog.setAttribute('aria-label',T.tog[sgPaused?1:0]);
}
function stageSchedule(){
  clearTimeout(sgTimer); clearTimeout(sgPress);
  if(sgPaused||!sgVisible) return;
  if(sg===5) sgPress=setTimeout(()=>stageOk.classList.add('press'),STAGE_DUR[5]-460);
  sgTimer=setTimeout(()=>{sg=(sg+1)%7; stagePaint(); stageSchedule();},STAGE_DUR[sg]);
}
if(!REDUCE){
  stage.classList.add('live'); sg=0; stagePaint();
  if('IntersectionObserver' in window){ new IntersectionObserver(e=>{sgVisible=e[0].isIntersecting; stageSchedule();},{threshold:.15}).observe(stage); } else stageSchedule();
  stageTog.addEventListener('click',()=>{sgPaused=!sgPaused; stage.classList.toggle('paused',sgPaused); stagePaint(); stageSchedule();});
}

}

// ── Piletaster i fanerækker ──
function tabKeys(tabs,go){
  tabs.forEach((t,i)=>t.addEventListener('keydown',e=>{
    let n=null;
    if(e.key==='ArrowRight'||e.key==='ArrowDown') n=(i+1)%tabs.length;
    else if(e.key==='ArrowLeft'||e.key==='ArrowUp') n=(i+tabs.length-1)%tabs.length;
    else if(e.key==='Home') n=0; else if(e.key==='End') n=tabs.length-1;
    if(n!==null){ e.preventDefault(); go(n,true); }
  }));
}

// ── Demonstration (siden Systemer). Simulation med opdigtede data. ──
if(document.getElementById('demo-tabs')){
const DEMO={
da:{ui:{start:"Start AI-agenten",working:"Arbejder…",again:"Kør igen",ready:"Klar til at gå i gang",busy:"Arbejder",wait:"Venter på jer",done:"Færdig",back:"Sendt tilbage",
        sysl:"Arbejder i:",sysw:"Venter på:",sysn:"Ikke startet",human:"en medarbejder",
        idleLog:"Loggen er tom. Tryk start, så kan I følge med i, hvad AI-agenten gør.",idleFoot:"Tryk start for at se opgaven blive løst.",runFoot:"AI-agenten arbejder. Den spørger jer, før noget bliver gennemført.",
        st:{todo:"",run:"Arbejder",ok:"Færdig",ask:"Venter på jer",yes:"Godkendt",no:"Sendt tilbage"},from:"Fra",empty:"–"},
 tasks:[
  {where:"Outlook",inc:{from:"Eksempel A/S",subj:"Faktura for november",att:"faktura-2041.pdf"},
   steps:[
    {lb:"Læser mailen og fakturaen",sys:"Outlook",log:["Åbnede mailen “Faktura for november”","Åbnede faktura-2041.pdf"]},
    {lb:"Finder oplysningerne",sys:"Fakturaen",log:[["Fandt leverandøren",["Leverandør","Eksempel A/S"]],["Fandt beløbet",["Beløb","4.250,00 kr."]],["Fandt fakturadatoen",["Fakturadato","12.11.2026"]]]},
    {lb:"Opretter et udkast",sys:"Økonomisystemet",log:[["Oprettede et udkast til bogføring",["Status","Udkast, ikke bogført"]]]},
    {lb:"En medarbejder godkender"}],
   res:{ask:"Udkastet er klar. Vil I godkende det?",yes:"Godkend",no:"Send tilbage",yesT:"Godkendt. Fakturaen er bogført.",noT:"Sendt tilbage. Intet er bogført.",yesL:"En medarbejder godkendte udkastet",noL:"En medarbejder sendte udkastet tilbage",yesD:["Status","Bogført"],noD:["Status","Sendt tilbage, ikke bogført"]}},
  {where:"Outlook",inc:{from:"En kunde",subj:"Hvornår kommer min ordre?",body:"Hej. Jeg bestilte i sidste uge og har ikke hørt noget. Ordre nr. 1087."},
   steps:[
    {lb:"Læser henvendelsen",sys:"Outlook",log:["Åbnede mailen fra kunden"]},
    {lb:"Forstår, hvad den handler om",sys:"Mailen",log:[["Fandt ud af, hvad kunden spørger om",["Handler om","Levering"]],["Fandt ordrenummeret",["Ordre","nr. 1087"]]]},
    {lb:"Skriver et svarudkast",sys:"Ordresystemet og Outlook",log:[["Slog ordren op",["Ordrestatus","Afsendt"]],["Skrev et svarudkast",["Svar","Udkast klar i Outlook"]]]},
    {lb:"En medarbejder sender"}],
   res:{ask:"Svaret er klar. Vil I sende det?",yes:"Send svaret",no:"Ret selv",yesT:"Sendt af en medarbejder.",noT:"Udkastet ligger klar, så medarbejderen selv kan rette det. Intet er sendt.",yesL:"En medarbejder sendte svaret",noL:"En medarbejder valgte selv at rette svaret",yesD:["Svar","Sendt af en medarbejder"],noD:["Svar","Udkast, ikke sendt"]}},
  {where:"Jeres kriterier",inc:{rows:[["Branche","Håndværk"],["Størrelse","10–50 ansatte"],["Område","Fyn"]]},
   steps:[
    {lb:"Finder virksomheder",sys:"Offentlige registre",log:[["Fandt virksomheder, der passer",["Fundet","En liste over virksomheder"]]]},
    {lb:"Undersøger hver enkelt",sys:"Virksomhedernes hjemmesider",log:["Læste virksomhedernes hjemmesider",["Noterede, hvad de laver",["Undersøgt","Branche og størrelse"]]]},
    {lb:"Udvælger dem, der passer",sys:"Jeres CRM",log:[["Sorterede listen",["Passer","Lagt øverst, med begrundelse"]],["Lagde listen klar",["Liste","Klar i jeres CRM"]]]},
    {lb:"Et menneske ringer"}],
   res:{ask:"Listen er klar. Vil I gå videre med den?",yes:"Godkend listen",no:"Send tilbage",yesT:"Godkendt. Nu ringer et menneske.",noT:"Sendt tilbage. Ingen bliver kontaktet.",yesL:"En medarbejder godkendte listen",noL:"En medarbejder sendte listen tilbage",yesD:["Liste","Godkendt"],noD:["Liste","Sendt tilbage"]}}
 ]},
en:{ui:{start:"Start the AI employee",working:"Working…",again:"Run again",ready:"Ready to begin",busy:"Working",wait:"Waiting for you",done:"Done",back:"Sent back",
        sysl:"Working in:",sysw:"Waiting for:",sysn:"Not started",human:"an employee",
        idleLog:"The log is empty. Press start to follow what the AI employee does.",idleFoot:"Press start to see the task being solved.",runFoot:"The AI employee is working. It asks you before anything is carried out.",
        st:{todo:"",run:"Working",ok:"Done",ask:"Waiting for you",yes:"Approved",no:"Sent back"},from:"From",empty:"–"},
 tasks:[
  {where:"Outlook",inc:{from:"Example Ltd",subj:"Invoice for November",att:"invoice-2041.pdf"},
   steps:[
    {lb:"Reads the email and the invoice",sys:"Outlook",log:["Opened the email “Invoice for November”","Opened invoice-2041.pdf"]},
    {lb:"Finds the details",sys:"The invoice",log:[["Found the supplier",["Supplier","Example Ltd"]],["Found the amount",["Amount","DKK 4,250.00"]],["Found the invoice date",["Invoice date","12 Nov 2026"]]]},
    {lb:"Creates a draft",sys:"The accounting system",log:[["Created a draft for posting",["Status","Draft, not posted"]]]},
    {lb:"An employee approves"}],
   res:{ask:"The draft is ready. Do you want to approve it?",yes:"Approve",no:"Send back",yesT:"Approved. The invoice is posted.",noT:"Sent back. Nothing is posted.",yesL:"An employee approved the draft",noL:"An employee sent the draft back",yesD:["Status","Posted"],noD:["Status","Sent back, not posted"]}},
  {where:"Outlook",inc:{from:"A customer",subj:"When will my order arrive?",body:"Hi. I ordered last week and have not heard anything. Order no. 1087."},
   steps:[
    {lb:"Reads the enquiry",sys:"Outlook",log:["Opened the email from the customer"]},
    {lb:"Understands what it is about",sys:"The email",log:[["Worked out what the customer is asking",["About","Delivery"]],["Found the order number",["Order","no. 1087"]]]},
    {lb:"Writes a draft reply",sys:"The order system and Outlook",log:[["Looked up the order",["Order status","Shipped"]],["Wrote a draft reply",["Reply","Draft ready in Outlook"]]]},
    {lb:"An employee sends"}],
   res:{ask:"The reply is ready. Do you want to send it?",yes:"Send the reply",no:"Edit it myself",yesT:"Sent by an employee.",noT:"The draft is ready for the employee to edit. Nothing has been sent.",yesL:"An employee sent the reply",noL:"An employee chose to edit the reply",yesD:["Reply","Sent by an employee"],noD:["Reply","Draft, not sent"]}},
  {where:"Your criteria",inc:{rows:[["Industry","Trades"],["Size","10–50 employees"],["Area","Funen"]]},
   steps:[
    {lb:"Finds companies",sys:"Public registers",log:[["Found companies that match",["Found","A list of companies"]]]},
    {lb:"Researches each one",sys:"The companies' websites",log:["Read the companies' websites",["Noted what they do",["Researched","Industry and size"]]]},
    {lb:"Picks out the ones that fit",sys:"Your CRM",log:[["Sorted the list",["Fits","Placed at the top, with an explanation"]],["Made the list ready",["List","Ready in your CRM"]]]},
    {lb:"A person makes the call"}],
   res:{ask:"The list is ready. Do you want to go ahead with it?",yes:"Approve the list",no:"Send back",yesT:"Approved. Now a person makes the call.",noT:"Sent back. Nobody is contacted.",yesL:"An employee approved the list",noL:"An employee sent the list back",yesD:["List","Approved"],noD:["List","Sent back"]}}
 ]}
};
const dTabs=[...document.querySelectorAll('#demo-tabs .tab')], dPanel=document.getElementById('demo-panel'), dScreen=document.getElementById('demo-screen');
const dIn=document.getElementById('demo-in'), dWhere=document.getElementById('demo-where'), dStart=document.getElementById('demo-start'), dStepsEl=document.getElementById('demo-steps');
const dStatus=document.getElementById('demo-status'), dSysL=document.getElementById('demo-sysl'), dSys=document.getElementById('demo-sys'), dLog=document.getElementById('demo-log'), dData=document.getElementById('demo-data'), dFoot=document.getElementById('demo-foot');
let dT=0, dState='idle', dTimers=[];
const dWait=(fn,ms)=>dTimers.push(setTimeout(fn,ms));
function demoStep(i,state){
  const li=dStepsEl.children[i]; if(!li) return;
  li.className = state==='run'?'is-run' : (state==='ok'||state==='yes')?'is-ok' : (state==='ask'||state==='no')?'is-ask' : '';
  li.querySelector('.st').textContent=DEMO[LANG].ui.st[state]||'';
}
function demoSys(label,name){ dSysL.textContent=label; dSys.textContent=name; }
function demoFoot(cls,nodes){ dFoot.className='screen-foot'+(cls?' '+cls:''); dFoot.textContent=''; nodes.forEach(n=>dFoot.append(n)); }
function demoLog(text,cls){
  const e=dLog.querySelector('.empty'); if(e) e.remove();
  const li=el('li',cls||''); if(cls!=='sys') li.append(icon(cls==='hum'?'i-person':'i-check',14)); li.append(el('span','',text)); dLog.append(li);
}
function demoData(pair){
  const row=[...dData.children].find(d=>d.dataset.k===pair[0]); if(!row) return;
  row.className='new'; row.querySelector('dd').textContent=pair[1];
  dWait(()=>{row.className='';},1400);
}
function demoReset(){
  dTimers.forEach(clearTimeout); dTimers=[]; dState='idle';
  const D=DEMO[LANG], ui=D.ui, task=D.tasks[dT];
  dScreen.classList.remove('busy');
  dWhere.textContent=task.where;
  dIn.textContent='';
  if(task.inc.rows){ task.inc.rows.forEach(r=>{const kv=el('div','kv'); kv.append(el('span','',r[0]),el('b','',r[1])); dIn.append(kv);}); }
  else{
    const fr=el('div','fr'); fr.append(el('span','',ui.from+': '+task.inc.from)); if(task.inc.att) fr.append(el('span','tag',task.inc.att));
    dIn.append(fr, el('b','',task.inc.subj)); if(task.inc.body) dIn.append(el('span','',task.inc.body));
  }
  dStepsEl.textContent='';
  task.steps.forEach((s,i)=>{ const li=el('li'), n=el('span','n'); n.append(el('span','',String(i+1)),icon('i-check',14)); li.append(n,el('span','',s.lb),el('span','st','')); dStepsEl.append(li); });
  dLog.textContent=''; dLog.append(el('li','empty',ui.idleLog));
  dData.textContent='';
  task.steps.forEach(s=>(s.log||[]).forEach(l=>{ if(Array.isArray(l)){ const d=el('div','pend'); d.dataset.k=l[1][0]; d.append(el('dt','',l[1][0]),el('dd','',ui.empty)); dData.append(d);} }));
  dStatus.textContent=ui.ready; demoSys('',ui.sysn);
  demoFoot('',[el('span','hint',ui.idleFoot)]);
  dStart.disabled=false; dStart.textContent=ui.start;
}
function demoAsk(){
  const D=DEMO[LANG], ui=D.ui, task=D.tasks[dT];
  dState='ask'; dScreen.classList.remove('busy');
  demoStep(3,'ask'); dStatus.textContent=ui.wait; demoSys(ui.sysw,ui.human);
  const acts=el('div','acts'), y=el('button','btn btn-primary',task.res.yes), n=el('button','btn btn-ghost',task.res.no);
  y.type='button'; n.type='button';
  y.addEventListener('click',()=>demoDecide(true)); n.addEventListener('click',()=>demoDecide(false));
  acts.append(y,n);
  demoFoot('ask',[el('span','q',task.res.ask),acts]);
  // er godkendelsen uden for skærmen, mens demoen er i syne, så rul den ind
  const sr=dScreen.getBoundingClientRect(), fr=dFoot.getBoundingClientRect();
  if(sr.bottom>0 && sr.top<window.innerHeight && fr.bottom>window.innerHeight) dFoot.scrollIntoView({behavior:REDUCE?'auto':'smooth',block:'end'});
}
function demoDecide(yes){
  const D=DEMO[LANG], ui=D.ui, task=D.tasks[dT];
  dState='done';
  demoStep(3,yes?'yes':'no'); demoLog(yes?task.res.yesL:task.res.noL,'hum'); demoData(yes?task.res.yesD:task.res.noD);
  dStatus.textContent=yes?ui.done:ui.back; demoSys('',yes?ui.done:ui.back);
  const out=el('span','q',yes?task.res.yesT:task.res.noT); out.tabIndex=-1;
  demoFoot('',[out]); out.focus({preventScroll:true});
  dStart.disabled=false; dStart.textContent=ui.again;
}
function demoStart(){
  if(dState==='run'||dState==='ask') return;
  demoReset();
  const D=DEMO[LANG], ui=D.ui, task=D.tasks[dT];
  dState='run'; dScreen.classList.add('busy');
  dStart.disabled=true; dStart.textContent=ui.working;
  dLog.textContent='';
  demoFoot('',[el('span','hint',ui.runFoot)]);
  // på smalle skærme ligger skærmbilledet under startknappen: rul det ind, så man kan følge med
  if(window.matchMedia('(max-width:900px)').matches) dScreen.scrollIntoView({behavior:REDUCE?'auto':'smooth',block:'start'});
  const gap=REDUCE?260:760; let t=120;
  task.steps.slice(0,3).forEach((s,i)=>{
    dWait(()=>{ demoStep(i,'run'); dStatus.textContent=s.lb; demoSys(ui.sysl,s.sys); demoLog(ui.sysl+' '+s.sys,'sys'); },t);
    s.log.forEach(l=>{ t+=gap; dWait(()=>{ if(Array.isArray(l)){ demoLog(l[0]); demoData(l[1]); } else demoLog(l); },t); });
    t+=gap*.7; dWait(()=>demoStep(i,'ok'),t); t+=gap*.4;
  });
  dWait(demoAsk,t);
}
function demoTask(i,focus){
  dT=i; dTabs.forEach((t,k)=>{ t.setAttribute('aria-selected',String(k===i)); t.tabIndex=k===i?0:-1; });
  dPanel.setAttribute('aria-labelledby','tab-'+i);
  demoReset();
  if(focus) dTabs[i].focus();
}
dTabs.forEach((t,i)=>t.addEventListener('click',()=>demoTask(i)));
tabKeys(dTabs,demoTask);
dStart.addEventListener('click',demoStart);
demoTask(0);

}

// ── Kontaktformular (siden Kontakt) ──
if(document.getElementById('contact-form')){
// Uden data-endpoint på formularen laves en færdig e-mail (mailto). Med data-endpoint sendes felterne dertil med POST.
const FORM_TX={
 da:{name:"Skriv dit navn.",email1:"Skriv en e-mailadresse, vi kan svare på.",email2:"E-mailadressen ser ikke rigtig ud. Tjek den en gang til.",task:"Skriv kort, hvad I gerne vil have hjælp til.",
     send:"Send besked",mail:"Åbn e-mail med beskeden",copy:"Kopiér beskeden",copied:"Kopieret",sending:"Sender…",hintMail:"Knappen åbner jeres mailprogram med beskeden udfyldt.",hintSend:"",
     ok:"Tak for jeres besked. Vi har modtaget den og svarer på mail.",fail:"Beskeden blev ikke sendt. Prøv igen om lidt, eller skriv til ",
     mailed:"Vi har åbnet en e-mail med jeres besked. Tryk send i jeres mailprogram, så har vi den. Skete der ikke noget, så skriv til ",
     subj:"Henvendelse via nordagent.dk",l:{name:"Navn",company:"Virksomhed",email:"E-mail",task:"Emne",more:"Uddybning"}},
 en:{name:"Please enter your name.",email1:"Please enter an email address we can reply to.",email2:"The email address does not look right. Please check it again.",task:"Please describe briefly which task it is about.",
     send:"Send message",mail:"Open email with the message",copy:"Copy the message",copied:"Copied",sending:"Sending…",hintMail:"The button opens your mail program with the message filled in.",hintSend:"",
     ok:"Thank you for your message. We have received it and will reply by email.",fail:"The message was not sent. Please try again shortly, or write to ",
     mailed:"We have opened an email with your message. Press send in your mail program and we will have it. If nothing happened, write to ",
     subj:"Task we would like to automate",l:{name:"Name",company:"Company",email:"Email",task:"Task",more:"Details"}}
};
const cForm=document.getElementById('contact-form'), cStatus=document.getElementById('form-status'), cSend=document.getElementById('form-send'), cHint=document.getElementById('form-hint');
const cEndpoint=(cForm.dataset.endpoint||'').trim();
const cFields={name:document.getElementById('f-name'),company:document.getElementById('f-company'),email:document.getElementById('f-email'),task:document.getElementById('f-task'),more:document.getElementById('f-more')};
let cTried=false;
cForm.setAttribute('novalidate','');
function formCheck(k){
  const T=FORM_TX[LANG], v=cFields[k].value.trim();
  if(k==='name') return v?'':T.name;
  if(k==='email') return !v?T.email1 : /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v)?'':T.email2;
  if(k==='task') return v?'':T.task;
  return '';
}
function formShow(k){
  const msg=formCheck(k), wrap=cFields[k].closest('.field'), out=document.getElementById('e-'+k);
  if(!out) return !msg;
  wrap.classList.toggle('err',!!msg); cFields[k].setAttribute('aria-invalid',String(!!msg));
  out.textContent=''; if(msg){ out.append(icon('i-alert',15),el('span','',msg)); }
  return !msg;
}
function formStatus(kind,text,mail,copyText){
  cStatus.className='fstatus show is-'+kind; cStatus.textContent='';
  cStatus.setAttribute('role',kind==='bad'?'alert':'status');
  const box=el('div'), p=el('span','',text);
  if(mail){ const a=el('a','','kontakt@nordagent.dk'); a.href='mailto:kontakt@nordagent.dk'; p.append(a,'.'); }
  box.append(p);
  if(copyText && navigator.clipboard && navigator.clipboard.writeText){
    const T=FORM_TX[LANG], b=el('button','btn btn-ghost',T.copy); b.type='button';
    b.addEventListener('click',()=>navigator.clipboard.writeText(copyText).then(()=>{b.textContent=FORM_TX[LANG].copied;},()=>{}));
    box.append(b);
  }
  cStatus.append(icon(kind==='bad'?'i-alert':kind==='info'?'i-mail':'i-check',18),box);
  cStatus.focus({preventScroll:false});
}
function formLabels(){
  const T=FORM_TX[LANG];
  cSend.textContent=cEndpoint?T.send:T.mail; cHint.textContent=cEndpoint?T.hintSend:T.hintMail;
  if(cTried) ['name','email','task'].forEach(formShow);
  if(!cForm.classList.contains('sent')){ cStatus.className='fstatus'; cStatus.textContent=''; }
}
['name','email','task'].forEach(k=>{
  cFields[k].addEventListener('blur',()=>{ if(cTried||cFields[k].value) formShow(k); });
  cFields[k].addEventListener('input',()=>{ if(cFields[k].closest('.field').classList.contains('err')) formShow(k); });
});
cForm.addEventListener('submit',e=>{
  e.preventDefault(); cTried=true;
  const T=FORM_TX[LANG];
  const bad=['name','email','task'].filter(k=>!formShow(k));
  if(bad.length){ cFields[bad[0]].focus(); return; }
  if(document.getElementById('f-web').value) return; // udfyldt af en robot
  const v={}; Object.keys(cFields).forEach(k=>v[k]=cFields[k].value.trim());
  if(!cEndpoint){
    const body=[T.l.name+': '+v.name, v.company?T.l.company+': '+v.company:null, T.l.email+': '+v.email, '', T.l.task+': '+v.task, v.more?'\n'+v.more:null].filter(x=>x!==null).join('\n');
    const url='mailto:kontakt@nordagent.dk?subject='+encodeURIComponent(T.subj)+'&body='+encodeURIComponent(body);
    cForm.dataset.lastMail=url;
    window.location.href=url;
    formStatus('info',T.mailed,true,body);
    return;
  }
  cSend.disabled=true; cSend.textContent=T.sending;
  fetch(cEndpoint,{method:'POST',body:new FormData(cForm),headers:{'Accept':'application/json'}})
    .then(r=>{ if(!r.ok) throw new Error('HTTP '+r.status); cForm.classList.add('sent'); formStatus('ok',FORM_TX[LANG].ok); })
    .catch(()=>{ formStatus('bad',FORM_TX[LANG].fail,true); })
    .finally(()=>{ cSend.disabled=false; cSend.textContent=FORM_TX[LANG].send; });
});
formLabels();
// Forudfyld emnet, når man kommer fra et system eller en rådgivningsydelse (?emne=...)
try{ const em=new URLSearchParams(location.search).get('emne'); if(em && !cFields.task.value) cFields.task.value=em.slice(0,140); }catch(e){}

}

// ── Mobilmenu ──
const toggle=document.getElementById('mobile-toggle'), mob=document.getElementById('mobile-menu');
toggle.addEventListener('click',()=>{const o=mob.classList.toggle('open'); toggle.setAttribute('aria-expanded',String(o));});
mob.querySelectorAll('a').forEach(a=>a.addEventListener('click',()=>{mob.classList.remove('open');toggle.setAttribute('aria-expanded','false');}));
document.addEventListener('keydown',e=>{ if(e.key==='Escape'&&mob.classList.contains('open')){mob.classList.remove('open');toggle.setAttribute('aria-expanded','false');toggle.focus();} });

// ── Cookies ──
function acceptCookies(){try{localStorage.setItem('nordagent_cookies','accepted');}catch(e){} document.getElementById('cookie-banner').style.display='none'; loadGA();}
function declineCookies(){try{localStorage.setItem('nordagent_cookies','declined');}catch(e){} document.getElementById('cookie-banner').style.display='none';}
try{ if(!localStorage.getItem('nordagent_cookies')) document.getElementById('cookie-banner').style.display='block'; }catch(e){}
