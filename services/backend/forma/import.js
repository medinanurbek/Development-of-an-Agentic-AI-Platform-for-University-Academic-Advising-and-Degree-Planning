const uploadButton=()=>btn('Import transcript','chooseTranscript()','record','btn dark')
function termBadges(summary){
 return '<div class="termBar">'+Object.entries(summary.terms).map(([term,data])=>'<span>Term '+term+'<strong>'+(data.gpa==null?'—':fix(data.gpa))+'</strong></span>').join('')+'</div>'
}
function chooseTranscript(){
 if(s.draft)return toast('Confirm or discard your current draft before importing.')
 if(failed)return toast('Reload the page before importing.')
 pop('Import transcript',`<div id="picker"><p>Choose an AITU transcript or paste its table. You can review every subject before saving.</p>
 <label id="dropzone"><span class="disc violet">${i('record')}</span><b>Drop your transcript here</b>
 <small>Text PDF, Excel (.xlsx), CSV, TSV or TXT · Up to 5 MB</small>
 <input type="file" id="filePick" accept=".pdf,.xlsx,.csv,.txt,.tsv"></label>
 <details><summary>Paste a transcript table</summary><textarea id="pasteTable" aria-label="Transcript table" placeholder="Include numbered subjects and the Trimester GPA lines."></textarea>${btn('Review table','readTable()','arrow','btn dark')}</details>
 <small>Processed locally. Only confirmed course information is saved. Remove student IDs and other personal details first.</small>
 <span id="readStatus" role="status"></span><div id="readError" class="danger" role="alert"></div></div>`)
 const zone=$('dropzone')
 $('filePick').onchange=e=>loadTranscript(e.target.files[0])
 zone.ondragover=e=>{e.preventDefault();zone.classList.add('over')}
 zone.ondragleave=()=>zone.classList.remove('over')
 zone.ondrop=e=>{e.preventDefault();zone.classList.remove('over');loadTranscript(e.dataTransfer.files[0])}
}
function readTable(){loadTranscript(new File([$('pasteTable').value],'table.txt'))}
async function loadTranscript(file){
 const picker=$('picker')
 if(!file||picker.dataset.wait)return
 $('filePick').value=''
 $('readError').textContent=''
 if(!file.size||file.size>5242880)return $('readError').textContent='Please provide a nonempty table up to 5 MB.'
 picker.dataset.wait='1'
 $('readStatus').textContent='Reading subjects and checking grades…'
 try{
  await chain
  if(failed)throw Error('Reload before importing.')
  const res=await fetch('/api/students/'+user.id+'/transcript/preview',{method:'POST',headers:{'X-Forma':'1','X-Format':file.name.split('.').pop().toLowerCase(),'Content-Type':'application/octet-stream'},body:file})
  const data=await res.json()
  if(!res.ok)throw Error(data.detail)
  if($('modal').open&&picker===$('picker'))reviewTable(data)
 }catch(e){
  if(picker===$('picker')){
   delete picker.dataset.wait
   $('readStatus').textContent=''
   $('readError').textContent=e.message
  }
 }
}
function reviewTable({rows,reported,marks,notices}){
 const fields=['name','term','credits','percent','letter','points']
 const labels=['Subject','Term','Credits','Percent','Letter','Points']
 const attrs=['maxlength="240"','type="number" min="1" max="12"','type="number" min="1" max="60"','type="number" min="0" max="100" step="0.01"','maxlength="4" pattern="[A-Za-z]{1,3}[+\\-]?"','type="number" min="0" max="4" step="0.01"']
 pop('Review transcript',`<form id="review"><div id="metrics"></div><div id="advice" role="status"></div>
 <div class="scrollRows"><div class="entry captions">${labels.map(x=>'<span>'+x+'</span>').join('')}</div><div id="subjects"></div></div>
 <div class="between">${btn('Add subject','', 'plus','btn addRow')}<small>GPA uses credit-weighted points.</small></div>
 <div class="foot"><label class="ack"><input type="checkbox" required id="ack">I checked these rows. Replace my current ${s.grades.length} course entries and use this GPA for scenarios.</label>
 ${btn('Cancel','closePop()')}<button class="btn dark" id="confirmImport" disabled>Confirm import</button></div>
 <div id="importError" role="alert" class="danger"></div></form>`)
 const form=$('review'), list=$('subjects'), accept=$('ack'),confirm=$('confirmImport')
 const add=row=>{
  const el=document.createElement('div')
  el.className='entry'
  el.innerHTML=fields.map((key,j)=>'<label><span>'+labels[j]+'</span><input aria-label="'+labels[j]+'" required '+attrs[j]+' value="'+esc(row[key]??'')+'"></label>').join('')+ic('close','Remove subject','')
  el.querySelector('button').onclick=()=>{el.remove();refresh()}
  list.append(el)
 }
 rows.forEach(add)
 form.querySelector('.addRow').onclick=()=>{add({});refresh();list.lastChild.querySelector('input').focus()}
 let values=[]
 function refresh(){
  accept.checked=false
  confirm.disabled=true
  const seen=new Set(),terms={},warnings=new Set(notices)
  let credits=0,weighted=0,invalid=false
  values=Array.from(list.children,(el,j)=>{
   const inputs=[...el.querySelectorAll('input')]
   const obj=Object.fromEntries(fields.map((k,n)=>[k,inputs[n].type==='number'?inputs[n].valueAsNumber:inputs[n].value.trim()]))
   obj.letter=obj.letter.toUpperCase()
   const {name,term,percent,letter,points}=obj
   const key=term+'|'+name.toLowerCase().replace(/\s+/g,' ')
   const duplicate=seen.has(key)
   seen.add(key)
   let problem=duplicate||!name||inputs.some(x=>!x.validity.valid)
   if(problem){
    invalid=true
    warnings.add(duplicate?'Repeated subject in the same term.':'Complete or correct the highlighted fields.')
   }else{
    const t=terms[term]??={credits:0,points:0}
    t.credits+=obj.credits
    t.points+=Math.round(points*100)*obj.credits
    credits+=obj.credits
    weighted+=Math.round(points*100)*obj.credits
    if(marks[letter]!==points){
     warnings.add('Check letter grades against points. Points determine the GPA.')
     problem=true
    }
   }
   el.classList.toggle('problem',problem)
   return obj
  })
  const avg=(p,c)=>c?Math.round(p/c)/100:null
  for(const t of Object.values(terms))t.gpa=avg(t.points,t.credits)
  const g=avg(weighted,credits)
  for(const [key,value] of Object.entries(reported)){
   if((key==='overall'?g:terms[key]?.gpa)!==value)warnings.add((key==='overall'?'Document GPA':'Term '+key+' GPA')+' is '+value+'. Check the imported rows.')
  }
  if(!values.length||values.length>300){invalid=true;warnings.add('Include between 1 and 300 subjects.')}
  $('metrics').innerHTML='<div class="results">'+[['Subjects',values.length,'#e8e6ff'],['Credits',credits,'#d9f7ec'],['Calculated GPA',g==null||invalid?'—':fix(g),'#fff0cf'],['Document GPA',reported.overall==null?'—':fix(reported.overall),'#e5efff']].map(([k,v,c])=>'<div style="background:'+c+'"><small>'+k+'</small><b>'+v+'</b></div>').join('')+'</div>'+termBadges({terms})
  $('advice').className=warnings.size?'warn':''
  $('advice').textContent=warnings.size?[...warnings].slice(0,4).join(' '):'Review the values below. Edit any cell to recalculate.'
  accept.disabled=invalid
 }
 refresh()
 list.oninput=refresh
 accept.onchange=()=>confirm.disabled=!accept.checked
 form.onsubmit=async e=>{
  e.preventDefault()
  if(!accept.checked||accept.disabled||confirm.disabled)return
  const dialog=$('modal')
  confirm.disabled=true
  dialog.inert=true
  dialog.oncancel=e=>e.preventDefault()
  try{
   const result=await api('students/'+user.id+'/transcript/confirm','POST',{version:user.version,rows:values})
   user=result;s=user.state;lastState=JSON.stringify(s)
   go('record')
   toast('Imported '+s.grades.length+' subjects · GPA '+fix(user.summary.gpa))
  }catch(e){$('importError').textContent=e.message;confirm.disabled=false}
  finally{dialog.inert=false;dialog.oncancel=null}
 }
}
$('modal').addEventListener('close',()=>{if(!$('modal').open)$('modal').replaceChildren()})

