const activePlan=()=>user.planner?.rev===s.rev&&user.planner.catalogue===user.audit.version?user.planner:null
const pendingSlots=()=>user.audit.slots.filter(r=>r.status!=='Completed')
const nextTerm=()=>1+Math.max(0,...s.grades.filter(r=>r[3]!==null).map(r=>r[1]))
const termLabel=t=>'Year '+Math.ceil(t/3)+' · T'+((t-1)%3+1)
const bySlot=k=>user.audit.slots.find(r=>r.id===k)
const planName=k=>activePlan()?.courses[k]?.title||bySlot(k)?.choices[0]||k
const planError=e=>(e.id?planName(e.id)+' · ':'')+'Term '+e.term+' · '+e.reason
function issues(){
 const p=activePlan()
 if(!p)return user.planner?[['','Record changed. Rebuild the plan.']]:[]
 return [...p.errors.map(e=>[e.id,planError(e)]),...Object.entries(p.blocked).map(([k,v])=>[k,planName(k)+' · '+v.join('. ')])]
}
function planSummary(){
 const p=activePlan()
 if(!p)return user.planner?'Record changed. Rebuild the plan.':'Set up your trimester plan.'
 return (p.example?'Example assumptions':'Custom assumptions')+' · '+p.credits+' scheduled credits · '+Object.keys(p.blocked).length+' unscheduled · '+p.errors.length+' checks to review'
}
function planAnswer(){
 const p=activePlan()
 if(!p)return planSummary()
 return [planSummary(),...p.caps.map((cap,j)=>termLabel(p.start+j)+' · '+Object.keys(p.placed).filter(k=>p.placed[k]===p.start+j).map(planName).join(', ')),...issues().slice(0,6).map(x=>x[1])].join('\n')
}
function validation(){return '<div class="note between mt">'+esc(planSummary())+btn('Degree planner',"go('plan')",'plan')+'</div>'}
function notifications(){pop('Notifications',validation()+(s.draft?btn('Review unconfirmed grades',"go('record')",'record'):'')+issues().map(x=>'<p class="mt">'+esc(x[1])+'</p>').join(''))}
function planGuide(){
 return '<div class="stack"><h3>Planning assumptions</h3><p>Only remaining requirements in the confirmed audit are scheduled. Each elective slot takes one selection. Earlier courses count only if passed. A course in the same trimester does not satisfy a prerequisite.</p><p>Offerings repeat each academic year across T1, T2 and T3. The example uses illustrative limits and rules, including a 25-credit limit in the last example term. Check every rule with AITU. Unspecified rules prevent automatic placement.</p><p>Automatic planning prioritises scheduled credits, then earlier completion. The 8-credit final attestation is included once. Check the permitted assessment route and any unresolved transfers with your advisor.</p>'+btn('Open planner',"go(\'plan\')",'plan')+'</div>'
}
function planRulesText(c){
 const offers=c.offered===null?'Unknown offerings':c.offered.map(n=>'T'+n).join(', ')||'No offerings'
 const needs=c.needs===null?'Unknown prerequisites':c.needs.map(g=>g.join(' or ')).join(' + ')||'None'
 return offers+' · Requires '+needs
}
function planner(){
 const a=user.audit,p=activePlan()
 const top=heading('Degree planner',a.programme+' · Revision '+a.revision,btn('Degree audit',"go('audit')",'audit')+btn('How it works','pop("Planning rules",planGuide())','help'))
 if(a.revision!==s.rev)return top+'<p>Waiting for the confirmed record.</p>'
 if(!pendingSlots().length)return top+'<p>All listed requirements are matched. Confirm graduation eligibility with AITU.</p>'
 const intro=`<div class="note between"><div><b>${a.left} listed credits remaining · ${pendingSlots().length} requirements</b><p>Includes outstanding final assessment requirements. ${a.review.length} uncounted entries. ${s.draft?'Draft grades excluded.':''}</p></div></div>`
 if(!p)return top+intro+`<div class="box stack mt plStart"><span class="disc violet">${i('plan')}</span><h2>${user.planner?'Rebuild from your latest audit':'Plan your next trimesters'}</h2>
 <p>Start with trimester ${nextTerm()}. Set your credit limits, choose electives and enter course availability and prerequisites.</p>
 <p>The AITU catalogue supplies subjects and credits. Offering dates, prerequisites and credit caps are unverified. Use your own rules or try a clearly marked example.</p>
 <div class="chips">${btn('Set up my plan','planSettings(false)','design','btn dark')}${btn('Try example rules','planSettings(true)','plan')}</div>
 ${btn('Review academic record',"go('record')",'record','link')}</div>`
 const card=k=>{
  const c=p.courses[k], errs=p.errors.filter(e=>e.id===k)
  const why=p.blocked[k]||errs.map(x=>x.reason)
  const color=why.length?'peach':bySlot(k).elective?'yellow':c.title.includes('Practice')?'mint':k.startsWith('BD')?'violet':'sky'
  return `<button class="plCard ${color}" onclick="planCourse('${k}')"><span class="between"><small>${k} · ${k==='FA-1'?'Final assessment':bySlot(k).elective?'Elective':'Core'}</small>${i('design')}</span><strong>${esc(c.title)}</strong><span class="between"><b>${c.credits} credits</b><small>${c.offered?.map(n=>'T'+n).join(' / ')||'Check dates'}</small></span><small>${esc(why.join(' · ')||planRulesText(c).split(' · ')[1])}</small></button>`
 }
 const blocked=Object.keys(p.blocked)
 return top+intro+`<div class="between mt plTools"><div><h2>${p.example?'Example rules':'Custom rules'} · ${p.credits} credits scheduled</h2><p>Unverified scenario · ${blocked.length} unscheduled · ${p.errors.length} checks to review</p></div>
 <div class="chips">${btn('Settings','planSettings()','design')}${btn('Rebuild','rebuildPlan()','reset','btn dark')}</div></div>
 ${p.fallback?'<p class="note">Search time reached. Showing a feasible partial schedule.</p>':''}
 ${p.errors.length?'<div class="note bad mt">'+p.errors.map(e=>esc(planError(e))).join('<br>')+'</div>':''}
 <div class="plColumns mt">${p.caps.map((limit,j)=>{
  const t=p.start+j,ids=Object.keys(p.placed).filter(k=>p.placed[k]===t),load=ids.reduce((v,k)=>v+p.courses[k].credits,0)
  return `<section><div class="between"><h3>Trimester ${t}</h3><small>${termLabel(t)}</small></div><p class="${load>limit?'danger':''}">${load} / ${limit??'?'} credits</p><div class="bar"><span style="width:${Math.min(100,100*load/(limit||1))}%"></span></div><div class="plRows">${ids.map(card).join('')||'<p>No courses scheduled</p>'}</div></section>`
 }).join('')}</div>
 ${blocked.length?'<h2 class="mt">Unscheduled · '+blocked.length+'</h2><p>Select a subject to edit its rules or place it manually.</p><div class="plRows mt">'+blocked.map(card).join('')+'</div>':''}
 <div class="mt"><small>Assumes all earlier planned courses pass. Rebuild replaces manual placements. No enrolment is submitted.</small></div>`
}
function currentRules(){
 return Object.fromEntries(Object.entries(activePlan().courses).map(([k,{choice,offered,needs}])=>[k,{choice,offered,needs}]))
}
function exampleRules(){
 const prereqs={'FA-1':['BD-21'],'BD-19':['BD-18'],'BD-20':['BD-21'],'BD-21':['BD-4'],'MD-7':['BD-4'],'MD-8':['MD-3'],'MD-9':['MD-3'],'BD-5':['BD-2'],'BD-10':['BD-1'],'BD-13':['BD-11'],'GED-6':['GED-3'],'GED-14':['GED-13'],'GED-4':['GED-1'],'GED-7':['GED-4'],'GED-12':['GED-7']}
 const calendars={'FA-1':[3],'BD-19':[2],'BD-21':[2],'BD-20':[3],'MD-8':[3],'MD-9':[3],'MD-7':[2,3]}
 return Object.fromEntries(pendingSlots().map(r=>[r.id,{choice:0,offered:calendars[r.id]||[1,2,3],needs:(prereqs[r.id]||[]).map(k=>[k])}]))
}
function planSettings(example){
 const p=activePlan(),reset=example!==undefined
 if(!reset)example=p.example
 const start=reset?nextTerm():p.start
 const caps=reset?Array.from({length:Math.min(9,Math.max(2,Math.ceil((user.audit.left-(example?5:0))/20)))},()=>20):p.caps
 if(reset&&example)caps[caps.length-1]=25
 pop('Plan settings',`<form id="settingsPlan" class="stack"><p>${example?'Example only. Illustrative caps of 20 credits and 25 in the last term. Offerings and prerequisites are examples. Each group defaults to its first option, including the diploma route.':'Custom scenario. Edit the proposed limits below. Courses with unknown rules stay unscheduled until you enter their rules.'}</p>
 ${field('First trimester (absolute number)','startTerm',start,'min="'+nextTerm()+'" max="24"')}
 ${field('Credit limits · one per trimester, separated by commas','planCaps',caps.map(c=>c??'?').join(', '),'maxlength="64"','text')}
 <small>Up to 12 trimesters. Use ? for unknown. For example, 20, 18, 22. Generating replaces your current placements.</small>
 ${!reset?btn(example?'Start fresh with unknown rules':'Switch to example rules','planSettings('+(!example)+')','','link'):''}
 <span id="planErr" class="danger"></span><button class="btn dark">Generate plan</button></form>`)
 $('settingsPlan').onsubmit=e=>{
  e.preventDefault()
  const caps=val('planCaps').split(',').map(x=>x.trim()==='?'?null:Number(x))
  if(caps.length>12||num('startTerm')+caps.length>25||caps.some(x=>x!==null&&(!Number.isInteger(x)||x<1||x>60)))return $('planErr').textContent='Use limits of 1–60 or ?. End by trimester 24.'
  submitPlan({start:num('startTerm'),caps,example,rules:reset?(example?exampleRules():{}):currentRules()})
 }
}
function rebuildPlan(){
 const p=activePlan()
 pop('Rebuild schedule',`<div class="stack"><p>Keep the current course rules and recalculate all placements, including manual moves?</p><span id="planErr" class="danger"></span>${btn('Rebuild plan','runRebuild()','reset','btn dark')}</div>`)
}
function runRebuild(){const {start,caps,example}=activePlan();submitPlan({start,caps,example,rules:currentRules()})}

