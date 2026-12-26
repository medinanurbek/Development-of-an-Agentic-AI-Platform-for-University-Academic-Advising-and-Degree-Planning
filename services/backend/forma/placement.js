function planCourse(k){
 const p=activePlan(),c=p.courses[k],r=bySlot(k)
 const terms=p.caps.map((v,j)=>[p.start+j,'Trimester '+(p.start+j)+' · '+termLabel(p.start+j)])
 const prereq=c.needs?.map(g=>g.join(' | ')).join(', ')??'?'
 pop('Course placement',`<form id="placement" class="stack">
 <div><h3>${esc(c.title)}</h3><p>${k} · ${c.credits} credits · ${p.example?'Example':'Custom'} assumptions</p></div>
 ${r.choices.length>1?pick(k==='FA-1'?'Assessment route (verify with AITU)':'Choose one elective','planChoice',r.choices.map((v,j)=>[j,v]),c.choice):''}
 ${pick('Manual placement','placementTerm',[[0,'Unscheduled'],...terms],p.placed[k]||0)}
 ${field('Offered each year · 1, 2, 3 or ?','offered',c.offered===null?'?':c.offered.join(', ')||'none','maxlength="20"','text')}
 <label>Required before this course<input id="requires" maxlength="300" value="${esc(prereq)}" placeholder="Blank = no prerequisites"></label>
 <small>Use slot IDs. A comma means AND and | means OR. Example BD-1, BD-2 | BD-4. Use ? for unknown. Clear the field for none. Check the rules again after switching electives.</small>
 <details><summary>Find requirement IDs</summary><div style="max-height:160px;overflow:auto">${user.audit.slots.map(x=>'<p>'+x.id+' · '+esc(x.choices.join(' / '))+' · '+x.status+'</p>').join('')}</div></details>
 <div id="planErr" class="danger"></div>
 <div class="chips"><button class="btn">Save & check</button><button value="auto" class="btn dark">Save & rebuild</button></div>
 <small>Save & check keeps other placements. Save & rebuild moves courses automatically.</small></form>`)
 $('placement').onsubmit=e=>{
  e.preventDefault()
  const offered=val('offered')==='?'?null:val('offered').toLowerCase()==='none'?[]:[...new Set(val('offered').split(',').map(Number))]
  const needs=val('requires')==='?'?null:!val('requires')?[]:val('requires').toUpperCase().split(',').map(g=>g.split('|').map(x=>x.trim()))
  if(offered?.some(t=>![1,2,3].includes(t)))return $('planErr').textContent='Use 1, 2, 3, none or ?.'
  if(needs?.flat().some(id=>id===k||!bySlot(id)))return $('planErr').textContent='Use a different, listed requirement ID.'
  const rules=currentRules()
  rules[k]={choice:r.choices.length>1?num('planChoice'):0,offered,needs}
  const manual={...p.placed}
  if(num('placementTerm'))manual[k]=num('placementTerm')
  else delete manual[k]
  submitPlan({start:p.start,caps:p.caps,example:p.example,rules,manual:e.submitter?.value==='auto'?null:manual})
 }
}
async function submitPlan(body){
 const dlg=$('modal')
 dlg.inert=true
 dlg.oncancel=e=>e.preventDefault()
 $('planErr').textContent='Checking the audit and course constraints…'
 try{
  await chain
  if(failed||user.audit.revision!==s.rev)throw Error('Reload your latest confirmed record first.')
  const data=await api('students/'+user.id+'/plan','POST',{...body,version:user.version})
  user.version=data.version
  user.planner=data.planner
  go('plan')
  toast(data.planner.errors.length?'Scenario saved · Check conflicts':'Scenario saved')
 }catch(e){$('planErr').textContent=e.message}
 finally{dlg.inert=false;dlg.oncancel=null}
}
