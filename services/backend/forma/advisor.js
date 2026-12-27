let asking=false,advisorNotice='',advisorText=''
const adviceSamples=[
 ['Master’s & grants','Подбери магистратуры по моему профилю. Какие есть гранты, требования и дедлайны?'],
 ['Personal review','Проанализируй мою успеваемость, остаток кредитов и план. На чём сосредоточиться?'],
 ['GPA & plan','Какой у меня GPA и есть ли конфликты в плане?'],
 ['Graduation','Что осталось закрыть для выпуска?'],
 ['Prerequisites','Проверь пререквизиты и нагрузку по триместрам.']
]
const translatedSamples={
 en:['Recommend master’s programmes for my profile. What funding, deadlines and requirements apply?', 'Review my progress, remaining credits and plan. What should I focus on?', 'What is my GPA and are there conflicts in my plan?', 'Which graduation requirements remain?', 'Check prerequisites and the trimester workload.'],
 kk:['Профилім бойынша магистратура бағдарламаларын ұсын. Гранттар, талаптар мен мерзімдер қандай?', 'Үлгерімімді, қалған кредиттерім мен жоспарымды талда. Неге назар аударуым керек?', 'Менің GPA көрсеткішім қандай? Жоспарымда қайшылықтар бар ма?', 'Оқуды аяқтау үшін қандай пәндер қалды?', 'Пререквизиттер мен триместрлік жүктемені тексер.']
}
function sampleQuestion(n){return translatedSamples[locale]?.[n]??adviceSamples[n][1]}
function staleAnswer(turn){
 if(turn.mastersVersion!==undefined&&(turn.mastersVersion!==user.masters.version||turn.snapshot!==user.masters.snapshot||turn.asOf!==user.masters.asOf))return true
 return turn.revision!==s.rev||turn.catalogue!==user.audit.version||turn.planVersion!==(user.planner?.savedVersion??null)
}
function followAdvice(id,j){
 const turn=user.conversation.find(r=>r.id===id)
 if(!turn||staleAnswer(turn))return toast('Update the review before using this recommendation.')
 const {page:to,slot}=turn.actions[j]
 go(to)
 if(to==='masters')return showProgramme(slot)
 if(slot&&activePlan()?.courses[slot])planCourse(slot)
}
function advisorTurn(t){
 const outdated=staleAnswer(t)
 return `<div class="bubble user">${esc(t.question)}</div>
 <article class="adReply">
 <div class="between"><b class="flex">${i('chat')} Forma</b><small>${t.mode==='local'?'Qwen 2.5 · Local':'Model offline · calculations only'} · Rev ${t.revision}</small></div>
 ${outdated?'<div class="note bad">Earlier snapshot · Ask again for updated advice.</div>':''}
 <div class="adBody">${esc(t.answer)}</div>
 ${t.snapshot?'<small>Sources checked '+esc(t.snapshot)+' · Open a programme below for official links.</small>':''}
 ${outdated?'':t.actions.map((action,j)=>`<button class="adAction" onclick="followAdvice(${t.id},${j})"><span>${esc(action.text)}<small>${esc(nav[action.page])}</small></span>${i('arrow')}</button>`).join('')}
 <details><summary>${t.trace.length} checks · ${(t.ms/1000).toFixed(1)} s · View details</summary>
 <div class="adDetails"><small>Request #${t.id} · ${esc(t.model||'Local model')} · ${esc(t.rules||'Forma')} · ${esc(t.route)} / ${esc(t.catalogue)}</small>
 ${t.trace.map(x=>'<small>'+esc(x.tool)+' · '+esc(x.status)+' · '+x.ms+' ms</small>').join('')}
 <small>Confirmed revision ${t.revision} · Plan version ${t.planVersion??'—'} · Local calculations</small></div></details>
 </article>`
}
function chat(){
 const stats=user.summary,plan=activePlan()
 return heading('AI Advisor','Private workspace · Local language model and academic tools',user.conversation.length?btn('Clear history','confirmClear()'):'')+`
 <div class="adWrap">
 <div class="adStats">${[['Current GPA',stats.gpa==null?'—':fix(stats.gpa),'violet','record'],['Credits matched',user.audit.earned+' / '+user.audit.target,'mint','audit'],['Planned credits',plan?plan.credits:'—','yellow','plan']].map(([l,v,color,k])=>`<button class="${color}" onclick="go('${k}')"><small>${l}</small><strong>${v}</strong></button>`).join('')}</div>
 <div class="box adChat">
 <div id="messages" class="stack" aria-live="polite">
 ${user.conversation.length?user.conversation.map(advisorTurn).join(''):`<div class="adWelcome"><span class="disc violet">${i('chat')}</span><h2>Where should we start, ${esc(user.name)}?</h2><p>Ask in English, Russian or Kazakh. I can check your confirmed grades, degree requirements and proposed schedule.</p></div>`}
 ${asking?'<div class="adWait">Checking your confirmed record…</div>':''}
 ${advisorNotice?'<div class="note bad">'+esc(advisorNotice)+'</div>':''}
 </div>
 <div class="chips">${adviceSamples.map(([label],n)=>btn(label,'ask(sampleQuestion('+n+'))','','chip')).join('')}</div>
 <form onsubmit="event.preventDefault();ask(val('question'))" class="flex">
 <input id="question" aria-label="Question" placeholder="Ask a question about your studies…" maxlength="480" autocomplete="off" required value="${esc(advisorText)}" ${asking?'disabled':''}>
 <button class="btn dark" ${asking?'disabled':''}>${i('arrow')} Send</button></form>
 <small>Local processing · Last 30 exchanges shown. Avoid personal identifiers. Check official decisions with AITU.</small>
 </div></div>`
}
async function ask(q){
 if(asking||!q.trim())return
 asking=true;advisorText=q;advisorNotice=''
 render()
 try{
  await chain
  if(failed)throw Error('Reload the saved record first.')
  user.conversation=await api('students/'+user.id+'/advisor','POST',{question:q,version:user.version,language:locale})
  advisorText=''
 }catch(e){
  if([401,403].includes(e.status))return location.reload()
  advisorNotice=e.message+' · Try the direct academic tools above.'
 }finally{
  asking=false
  if(page==='chat'){render();$('question').focus();const last=$('messages').querySelector('article:last-of-type');if(last&&!advisorNotice)$('messages').scrollTop=last.offsetTop-5}
 }
}
function confirmClear(){
 if(asking)return
 pop('Clear advisor history?',`<div class="stack"><p>This removes all saved AI Advisor messages for this account. Your transcript and plan are unchanged.</p>${btn('Clear history','eraseAdvice()','','btn dark')}</div>`)
}
async function eraseAdvice(){
 try{user.conversation=await api('students/'+user.id+'/advisor','DELETE');closePop();advisorText=advisorNotice='';render()}
 catch{closePop();toast('Unable to clear history. Please retry.')}
}
