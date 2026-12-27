const msFields=[['overall','Overall'],['writing','Writing'],['reading','Reading'],['listening','Listening'],['speaking','Speaking'],['ct','CT total'],['language','Language'],['first','Subject 1'],['second','Subject 2'],['readiness','Readiness']]
const msTopics=[['any','All subjects'],['software','Software engineering'],['data','Data science'],['ai','Artificial intelligence'],['security','Cybersecurity']]
const msTone={AITU:'violet',NU:'mint',Aalto:'yellow'}
const msGet=id=>user.masters.cards.find(c=>c.id===id)
const msFunding=c=>({AITU:'State grant competition',NU:'NU financial support',Aalto:'Excellence tuition waiver'})[c.school]
function msAsk(q){go('chat');ask(q)}
function msCard(c){
 const p=user.masters.prefs,kept=p.saved.includes(c.id),met=c.checks.filter(x=>x.status==='Met').length
 const deadline=c.school==='Aalto'?'5 Jan 2027 · '+c.phase:c.school==='NU'?'Deadline TBA':'Annual CT windows'
 const why=c.evidence.slice(0,2).map(x=>esc(x.name)).join(' · ')
 return `<section class="msCard ${msTone[c.school]}">
 <div class="between"><span class="msSchool">${c.school}</span><small>${c.country}</small></div>
 <h3>${esc(c.name)}</h3>
 <div class="msWhy"><small>${c.evidence.length} related subjects${c.focus===p.focus?' · Preferred field':''}</small><p>${why||'Add a confirmed transcript for subject matches.'}</p></div>
 <div class="msMeta">${i('plan')} ${deadline}</div>
 <div class="msMeta">${i('masters')} ${msFunding(c)}</div>
 <div class="msMeta">${i('audit')} ${c.below?c.below+' scores below minimum':met===c.checks.length?'Listed score checks met':(c.checks.length-met)+' scores to verify'}</div>
 <div class="between">${btn('Details',"showProgramme('"+c.id+"')",'arrow')}${btn(kept?'Saved':'Save',"toggleProgramme('"+c.id+"')",kept?'check':'plus',kept?'btn dark':'btn')}</div></section>`
}
function mastersHome(){
 const m=user.masters,p=m.prefs
 const all=m.cards.filter(c=>p.country==='any'||p.country===c.country)
 const kept=m.cards.filter(c=>p.saved.includes(c.id))
 const buttons=btn('Edit profile','editMasters()','design')+btn('Ask advisor',"msAsk(sampleQuestion(0))",'chat','btn dark')
 const intro=heading('Master’s preparation','2027 intake · '+m.cards.length+' programmes · 3 universities',buttons)
 const list=tab===1?kept:all
 const deadline=m.cards.find(c=>c.school==='Aalto')
 return intro+`<div class="msWrap"><div class="msProfile"><div><small>Confirmed GPA</small><b>${m.gpa==null?'—':fix(m.gpa)}</b></div>
 <div><small>Bachelor credits left</small><b>${m.remaining}</b></div>
 <div><small>Interest</small><b>${msTopics.find(t=>t[0]===p.focus)[1]}</b></div>
 <div><small>Destination</small><b>${p.country==='any'?'All countries':p.country}</b></div></div>
 <div class="msBar">${tabs(['Explore','Saved · '+kept.length,'Deadlines'])}${btn('How matches work','msMethod()','help','link')}</div>
 ${tab===2?'<div class="msDates">'+[deadline,...['AITU','NU'].map(k=>m.cards.find(c=>c.school===k))].map(c=>`<section class="msDate ${msTone[c.school]}"><span class="msSchool">${c.school}</span><div><b>${c.phase}</b><p>${esc(c.dates)}</p><small>${esc(c.funding)}</small></div>${btn('Details',"showProgramme('"+c.id+"')",'arrow')}</section>`).join('')+'</div>':
 '<div class="msGrid">'+list.map(msCard).join('')+'</div>'}
 ${tab===1&&!kept.length?'<div class="note">Save a programme from Explore to keep its checklist here.</div>':''}
 <small>Sources checked ${m.snapshot} · Local catalogue. Verify deadlines and funding conditions with each university. Matches do not predict admission.</small></div>`
}
function msMethod(){
 pop('How matches work','<div class="stack"><p>Forma compares each programme with up to five related courses in your confirmed Degree Audit. Each match contributes one point plus its grade divided by four. Your preferred field adds three points.</p><p>Closed programmes and known score gaps are ranked lower. Missing scores are marked unknown. These subject links are planning suggestions, not official prerequisites.</p><p>Check admission rules, funding eligibility and dates directly before applying. The dates tab shows all three universities. The saved list is independent of the country filter.</p></div>')
}
let msBusy=false
async function msSave(next,after){
 if(msBusy)return
 msBusy=true
 const modal=$('modal'),opened=modal.open
 if(opened){modal.inert=true;modal.oncancel=e=>e.preventDefault()}
 try{
  await chain
  if(failed)throw Error('Reload your latest record.')
  const data=await api('students/'+user.id+'/masters','PUT',{version:user.version,prefs:next})
  user.version=data.version;user.masters=data.masters
  if(page==='masters'){render();if(after)after()}
 }catch(e){
  const msg=e.status===422?'Check the scores. The CT sections must add up to the total.':e.message
  if(opened&&$('msError'))$('msError').textContent=msg
  else toast(msg)
 }finally{msBusy=false;if(opened){modal.inert=false;modal.oncancel=null}}
}
function toggleProgramme(id,inside=false){
 const p=structuredClone(user.masters.prefs)
 p.saved=p.saved.includes(id)?p.saved.filter(x=>x!==id):[...p.saved,id]
 msSave(p,inside?()=>showProgramme(id):null)
}
function editMasters(){
 const p=user.masters.prefs
 const inputs=(start,end)=>msFields.slice(start,end).map(([key,label],j)=>`<label>${label}<input id="ms_${key}" type="number" min="0" max="${start?[150,50,30,40,30][j]:9}" step="${start?1:0.5}" placeholder="—" value="${p[key]??''}"></label>`).join('')
 pop('Application profile',`<form id="msForm" class="stack"><div class="fields">${pick('Preferred field','msFocus',msTopics,p.focus)}${pick('Destination','msCountry',[['any','All countries'],['Kazakhstan','Kazakhstan'],['Finland','Finland']],p.country)}</div>
 <p>Scores are optional. Leave unknown results blank. Your GPA comes from confirmed grades.</p>
 <div class="fields">${pick('NU funding route','nuRoute',[['unknown','Not set'],['domestic','Kazakh citizen'],['international','International applicant']],p.nu_route)}${pick('Aalto tuition status','aaltoFee',[['unknown','Not sure'],['liable','Fee-paying'],['exempt','Fee-exempt']],p.aalto_fee)}</div>
 <h3>IELTS Academic</h3><div class="msScores">${inputs(0,5)}</div>
 <h3>Comprehensive testing · Kazakhstan</h3><div class="msScores">${inputs(5,10)}</div>
 <small>Profiles are saved only to your Forma account. No application is submitted.</small>
 <div role="alert" id="msError" class="danger"></div><button class="btn dark">Save profile</button></form>`)
 $('msForm').onsubmit=e=>{
  e.preventDefault()
  const next={...p,focus:val('msFocus'),country:val('msCountry'),nu_route:val('nuRoute'),aalto_fee:val('aaltoFee')}
  for(const [key] of msFields)next[key]=val('ms_'+key)===''?null:num('ms_'+key)
  msSave(next,()=>{closePop();tab=0;render();toast('Profile updated')})
 }
}
function showProgramme(id){
 const c=msGet(id)
 if(!c)return
 const p=user.masters.prefs,done=p.done[id]||[],saved=p.saved.includes(id)
 const dlg=$('modal'),y=dlg.open?dlg.scrollTop:0
 pop(c.school+' · '+(c.code||c.country),`<div class="stack msDetail"><div class="msHero ${msTone[c.school]}"><small>${c.university}</small><h2>${esc(c.name)}</h2>
 <div class="chips">${btn(saved?'Saved':'Save programme',"toggleProgramme('"+id+"',true)",saved?'check':'plus','btn dark')}${btn('Edit scores','editMasters()','design')}</div></div>
 <h3>Why this match</h3><p>${c.evidence.length?c.evidence.map(x=>esc(x.name)+' ('+fix(x.points)+')').join(' · '):'No related confirmed courses found.'}</p>
 <h3>Entry requirements</h3><p>${esc(c.requirements)}</p>
 <div>${c.checks.map(x=>`<div class="msCheck"><span>${x.label}</span><b>${x.value??'—'} / ≥ ${x.min}</b><small class="ms${x.status}">${x.status}</small></div>`).join('')}</div>
 <small>Numeric checks only. Verify alternative tests, exemptions and eligibility with admissions.</small>
 <h3>Deadlines · ${c.phase}</h3><p>${esc(c.dates)}</p>
 <h3>${msFunding(c)}</h3><p>${esc(c.funding)}</p>
 <div class="note">${esc(c.funding_note)}</div>
 <h3>Preparation · ${done.length} / ${c.documents.length}</h3>
 <div>${c.documents.map((d,j)=>`<label class="msTask"><input type="checkbox" ${done.includes(j)?'checked':''} onchange="msCheckTask('${id}',${j},this.checked)">${esc(d)}</label>`).join('')}</div>
 <small>Starter checklist. Check all official documents for your route.</small>
 <h3>Official sources</h3><div class="chips">${Object.entries(c.links).map(([label,url])=>`<a class="btn" target="_blank" rel="noopener noreferrer" href="${esc(url)}">${label} ↗</a>`).join('')}</div>
 <div id="msError" class="danger" role="alert"></div>
 ${btn('Ask about this programme',"askProgramme('"+id+"')",'chat','btn dark')}</div>`)
 dlg.scrollTop=y
}
function askProgramme(id){
 const c=msGet(id),name=c.school+' '+(c.code||c.name)
 msAsk({en:'What are the requirements, deadlines and grants for the master’s programme '+name+'?',ru:'Какие требования, дедлайны и гранты для магистратуры '+name+'?',kk:name+' магистратурасына қандай талаптар, мерзімдер мен гранттар бар?'}[locale])
}
function msCheckTask(id,j,on){
 const p=structuredClone(user.masters.prefs)
 p.done[id]=on?[...(p.done[id]||[]),j]:p.done[id].filter(n=>n!==j)
 msSave(p,()=>showProgramme(id))
}
