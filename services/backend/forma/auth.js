let user, lastState, registration=false, chain=Promise.resolve(), failed=false, pending=0
async function api(path,method='GET',data){
 const res=await fetch('/api/'+path,{method,headers:{'Content-Type':'application/json','X-Forma':'1'},body:JSON.stringify(data)})
 const out=await res.json()
 if(!res.ok)throw Object.assign(new Error(typeof out.detail==='string'?out.detail:'Check the entered values.'),{status:res.status})
 return out
}
function save(){
 const snapshot=JSON.stringify(s)
 if(!user || failed || snapshot===lastState)return
 lastState=snapshot
 pending++
 $('sync').textContent='Saving…'
 chain=chain.then(async()=>{
  if(failed)return
  const saved=await api('students/'+user.id,'PUT',{version:user.version,state:JSON.parse(snapshot)})
  user.version=saved.version
  user.summary=saved.summary
  user.audit=saved.audit
  user.masters=saved.masters
  if(!failed && pending===1 && ['record','audit','plan','home','masters'].includes(page) && !s.draft && !$('modal').open)render()
  if(!--pending)$('sync').textContent=''
 }).catch(e=>{
  failed=true
  if([401,403].includes(e.status))return location.reload()
  $('sync').textContent='Not saved. '+e.message+' Reload to recover the last saved version.'
 })
}
function afterSave(msg){chain.then(()=>{if(!failed)toast(msg)})}
function account(){
 pop('Student profile','<div class="stack"><h3>'+esc(user.name)+'</h3><p>@'+esc(user.login)+' · Software Engineering</p>'+btn('View academic record',"go(\'record\')",'record')+btn('Sign out','signOut()','exit')+'</div>')
}
async function signOut(){
 closePop()
 await chain
 try{await api('logout','POST');location.reload()}catch{toast('Sign out failed. Please retry.')}
}
function showWorkspace(profile){
 user=profile
 s=user.state
 lastState=JSON.stringify(s)
 $('signin').reset()
 go('home')
 $('gate').hidden=true
}
$('switcher').onclick=()=>{
 registration=!registration
 $('authTitle').textContent=registration?'Create account':'Welcome back'
 $('subline').textContent=registration?'Use 3–24 letters, digits or underscores and a password of at least 10 characters.':'Sign in to your academic workspace.'
 $('pass').autocomplete=registration?'new-password':'current-password'
 $('pass').minLength=registration?10:1
 $('pass').value=''
 $('loginError').textContent=''
 $('submitLogin').textContent=registration?'Create account':'Sign in'
 $('switcher').textContent=registration?'Back to sign in':'Create an account'
}
$('signin').onsubmit=async e=>{
 e.preventDefault()
 $('submitLogin').disabled=true
 $('loginError').textContent=''
 try{showWorkspace(await api(registration?'register':'login','POST',{login:$('username').value.trim().toLowerCase(),password:$('pass').value}))}
 catch(e){$('loginError').textContent=e.message}
 finally{$('submitLogin').disabled=false}
}
$('brandmark').innerHTML='<svg width="32" height="32" viewBox="0 0 24 24"><path fill="#202027" d="'+paths.logo+'"/><path stroke="white" d="M7 11v3m3-6v8m3-6v5m3-6v4"/></svg>'
document.querySelectorAll('#signin section b').forEach((b,j)=>b.innerHTML=i(['db','branch','design'][j]))
window.addEventListener('pageshow',e=>{if(e.persisted)location.reload()})
window.addEventListener('focus',async()=>{
 if(!user)return
 try{if((await api('me')).id!==user.id)location.reload()}catch(e){if(e.status===401)location.reload()}
})
api('me').then(showWorkspace).catch(e=>{if(e.status!==401)$('loginError').textContent=e.message}).finally(()=>$('submitLogin').disabled=false)
