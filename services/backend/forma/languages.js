// Localize visible copy only. Record IDs, form values and advisor history remain original.
const langs={en:'English',ru:'Русский',kk:'Қазақша'}
let locale='en'
try{const stored=localStorage.getItem('forma.language');if(Object.hasOwn(langs,stored))locale=stored}catch{}
const dynamicLabels=[]
for(const [key,pair] of labels){
 if(!key.includes('{0}'))continue
 const source=key.split(/\{\d\}/).map(v=>v.replace(/[.*+?^$(){}|[\]\\]/g,'\\$&')).join('(.+?)')
 dynamicLabels.push([new RegExp('^'+source+'$'),pair,key])
}
dynamicLabels.sort((a,b)=>b[2].length-a[2].length)
function localText(raw){
 if(locale==='en'||!raw.trim())return raw
 const text=raw.trim().replace(/\s+/g,' '),ix=locale==='kk'?1:0
 function part(t){
  if(labels.has(t))return labels.get(t)[ix]
  if(t.startsWith('Forma • '))return 'Forma • '+part(t.slice(8))
  if(t.startsWith('· '))return '· '+part(t.slice(2))
  if(t.endsWith(' ·'))return part(t.slice(0,-2))+' ·'
  if(t.includes(' · '))return t.split(' · ').map(part).join(' · ')
  if(t.endsWith(' ↗'))return part(t.slice(0,-2))+' ↗'
  if(t.includes(' / ')&&!t.includes(' points / ')&&!t.endsWith(' credits'))return t.split(' / ').map(part).join(' / ')
  if(t.includes(' (')&&/ \(\d\.\d\d\)$/.test(t))return part(t.slice(0,-7))+t.slice(-7)
  if(t.includes(' × ')&&t.endsWith(' credits'))return t.replace(/ credits$/,ix?' кредит':' кр.')
  for(const [re,pair,key] of dynamicLabels){
   const match=t.match(re)
   if(match)return pair[ix].replace(/\{(\d)\}/g,(_,n)=>{
    const value=match[+n+1]
    if(key.startsWith('Requires')||key.startsWith('Needs'))return part(value).replaceAll(' or ',ix?' немесе ':' или ')
    if(key.includes('is higher')&&/^Scenario [XY]$/.test(value))return part(value)
    return value
   })
  }
  if(t.includes('. '))return t.split(/(?<=\.) (?=[A-Z])/).map(x=>x===t?x:part(x)).join(' ')
  return t
 }
 return raw.slice(0,raw.indexOf(raw.trim()))+part(text)+raw.slice(raw.indexOf(raw.trim())+raw.trim().length)
}
function languageMenu(){
 const caption={en:'Language',ru:'Язык',kk:'Тіл'}[locale]
 return '<label class="language" translate="no"><svg aria-hidden="true" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><circle cx="12" cy="12" r="9"/><ellipse cx="12" cy="12" rx="4" ry="9"/><path d="M3 12h18"/></svg><span>'+locale.toUpperCase()+'</span><select aria-label="'+caption+'" onchange="changeLanguage(this.value)">'+options(Object.entries(langs),locale)+'</select><span aria-hidden="true">⌄</span></label>'
}
const originals=new WeakMap()
function updateLabel(node,key,read,write){
 const values=originals.get(node)??{}
 const value=read()
 if(!value)return
 const source=values[key]?.shown===value?values[key].source:value
 const shown=localText(source)
 values[key]={source,shown}
 originals.set(node,values)
 if(shown!==value)write(shown)
}
function localize(node){
 if(node.nodeType===3){
  if(node.parentElement&&!node.parentElement.closest('script,style,svg,textarea,[translate=no],.bubble.user,.adBody,.profile .grow,#subjects input,.adAction>span>b'))
   updateLabel(node,'text',()=>node.data,v=>node.data=v)
  return
 }
 if(node.nodeType!==1||node.matches('script,style,svg,textarea,[translate=no],.bubble.user,.adBody'))return
 for(const attr of ['placeholder','title','aria-label']){
  if(node.hasAttribute(attr))updateLabel(node,attr,()=>node.getAttribute(attr),v=>node.setAttribute(attr,v))
 }
 for(const child of node.childNodes)localize(child)
}
function changeLanguage(code){
 if(!Object.hasOwn(langs,code))return
 locale=code
 try{localStorage.setItem('forma.language',code)}catch{}
 document.documentElement.lang=code
 for(const menu of document.querySelectorAll('.language'))menu.outerHTML=languageMenu()
 localize(document.body)
 localize(document.querySelector('title'))
}
document.querySelector('.badgeF').insertAdjacentHTML('beforeend',languageMenu())
changeLanguage(locale)
new MutationObserver(changes=>{
 for(const c of changes){
  if(c.type==='childList'){
   for(const n of c.addedNodes)if(n.isConnected)localize(n)
  }else if(c.target.isConnected)localize(c.target)
 }
}).observe(document.documentElement,{subtree:true,childList:true,characterData:true})
