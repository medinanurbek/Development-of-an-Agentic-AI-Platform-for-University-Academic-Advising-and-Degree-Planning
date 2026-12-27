function auditRules(){
 const a=user.audit
 return `<h3>How Forma checks your record</h3>
 <p>The audit uses confirmed revision ${a.revision} only. Imported titles or manually entered catalogue codes must match the listed credits. TR numbers are local row IDs. Unmatched entries need review.</p>
 <p>Forma counts graded attempts with at least 1.00 point, excluding F, FX and ongoing work. This is a working assumption. Each requirement counts once. One listed option completes an elective group. Repeated Physical Education entries need separate terms. Industrial Practice has distinct 4- and 8-credit requirements.</p>
 <p><b>${a.version}</b> · Public programme catalogue, not verified for your intake. Identical duplicate rows for Computational Mathematics and WEB Technologies 2 are counted once. Language variants are treated as alternatives.</p>
 <p>The listed requirements add up to ${a.total} credits. The 2019 programme reference specifies ${a.target}. The 8-credit final attestation comes from the student-provided curriculum table, row 14. It is counted once under Core. Confirm the permitted route with AITU. This audit cannot certify graduation.</p>
 <div class="chips"><a class="btn" href="${a.catalogue}" target="_blank" rel="noopener">AITU course list ↗</a><a class="btn" href="${a.reference}" target="_blank" rel="noopener">Programme reference ↗</a></div>`
}
function explainAudit(){pop('Degree audit sources','<div class="stack">'+auditRules()+'</div>')}
function auditAnswer(){
 const a=user.audit
 if(a.revision!==s.rev)return 'Please wait for the confirmed revision to be saved.'
 const missing=a.slots.filter(r=>r.status!=='Completed')
 const intro='Software Engineering · revision '+a.revision+' · provisional audit\n'+a.earned+' matched credits. '+a.left+' credits outstanding, including all remaining final assessment requirements.'
 return intro+'\n'+missing.map(r=>(r.elective?'Choose one of ':'')+r.choices.join(' / ')+' · '+r.credits).join('\n')+(a.review.length?'\nCheck '+a.review.length+' uncounted entries in Degree audit.':'')
}
function audit(){
 const a=user.audit
 if(!a||a.revision!==s.rev)return '<h1>Degree audit</h1><p>Waiting for a confirmed record. Reload if saving failed.</p>'
 const missing=a.slots.filter(r=>r.status!=='Completed')
 const completed=a.slots.filter(r=>r.status==='Completed')
 const filters=[['Remaining',missing],['Completed',completed],['Electives',a.slots.filter(r=>r.elective)],['Not counted',a.review]]
 const list=filters[tab][1]
 const percent=Math.round(100*a.earned/a.target)
 const bar=(n,max)=>'<div class="bar"><span style="width:'+100*n/max+'%"></span></div>'
 const shortcut=btn('Sources','explainAudit()','book')+btn('Academic record',"go('record')",'record')+btn('Degree planner',"go('plan')",'plan','btn dark')
 const row=r=>{
  if(tab===3)return `<div class="row flex"><span class="disc yellow">${i('warn')}</span><div class="grow"><b>${esc(r.title)}</b><br><small>Term ${r.term} · ${r.credits} credits</small></div>${status(r.reason,'warn')}</div>`
  const title=r.choices.length>1?'Choose one · '+r.choices.join(' / '):r.choices[0]
  const detail=r.match?' · '+esc(r.match.title)+' · Term '+r.match.term:''
  return `<div class="row flex"><span class="disc ${r.elective?'yellow':r.status==='Completed'?'mint':'violet'}">${i(r.elective?'layers':r.status==='Completed'?'check':'book')}</span>
   <div class="grow"><b>${esc(title)}</b><br><small>${esc(r.code)}${detail}</small></div>
   <div class="right"><b>${r.credits} credits</b><br><small>${r.status}</small></div></div>`
 }
 return heading('Degree audit',a.programme+' · '+a.code+' · Confirmed revision '+a.revision,shortcut)+`
 <div class="da">
 ${s.draft?'<p class="note">A draft is waiting for confirmation. Its changes are excluded.</p>':''}
 ${!s.grades.length?'<div class="note between">No confirmed subjects yet. Import your transcript to start.'+uploadButton()+'</div>':''}
 <div class="grid three">
 <div class="box stack violet"><div class="between"><b>Matched credits</b><span>${percent}%</span></div><div class="big">${a.earned} <small>/ ${a.target}</small></div>${bar(a.earned,a.target)}<small>${a.gap} credits to the reference total</small></div>
 ${Object.entries(a.groups).map(([name,g],j)=>`<div class="box stack ${j?'yellow':'mint'}"><b>${name}</b><div class="big">${g.earned} <small>/ ${g.total}</small></div>${bar(g.earned,g.total)}<small>${g.left} credits remaining</small></div>`).join('')}
 </div>
 <div class="note mt"><b>${a.left} credits remaining · ${missing.length} requirements</b><p>Core includes the 8-credit final attestation from the supplied study plan. Confirm your intake requirements with AITU before planning graduation.</p></div>
 ${a.review.length?'<div class="mt">'+btn(a.review.length+' entries not counted · Review','tab=3;render()','warn')+'</div>':''}
 <div class="tools line">${filters.map(([name,items],j)=>btn(name+' · '+items.length,'tab='+j+';render()','','chip '+(tab===j?'chosen':''))).join('')}</div>
 ${list.map(row).join('')||'<p>'+(tab===0?'All listed requirements are matched. Confirm graduation eligibility with AITU.':'No entries in this view.')+'</p>'}
 <div class="mt"><small>Catalogue + study plan · ${a.version} · Provisional result</small></div></div>`
}
