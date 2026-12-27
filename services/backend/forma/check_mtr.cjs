// Run with a disposable account from test_mtr.py. Never print its credentials.
const {chromium}=require('playwright')
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict')
async function check(){
 const browser=await chromium.launch({channel:process.env.FORMA_BROWSER||'chrome'})
 const page=await browser.newPage({viewport:{width:1350,height:940}})
 const {login,password}=JSON.parse(fs.readFileSync(0,'utf8'))
 const click=text=>page.getByText(text,{exact:true}).first().click()
 const go=label=>page.locator('#side button[title="'+label+'"]').click()
 const fill=(id,value)=>page.fill('#'+id,String(value))
 const text=selector=>page.locator(selector).innerText()
 const synced=async()=>page.waitForFunction(()=>!document.querySelector('#sync').textContent)
 const snap=async name=>{
  if(!process.env.FORMA_SHOTS)return
  await page.locator('#screen').screenshot({path:path.join(process.env.FORMA_SHOTS,name+'.png')})
 }
 const signIn=async()=>{
  await fill('username',login);await fill('pass',password)
  await page.click('#submitLogin');await page.waitForSelector('#side nav')
 }
 try{
  page.setDefaultTimeout(9000)
  await page.goto('http://127.0.0.1:18785/')
  await signIn()
  await go('Grade calculator');await click('Target GPA')
  assert.match(await text('#result'),/Confirm at least one graded attempt/)
  await go('Academic record');await click('Import transcript')
  await page.setInputFiles('#filePick',path.join(__dirname,'mtr_demo.tsv'))
  await page.waitForSelector('#ack')
  assert.equal(await page.locator('#subjects .entry').count(),6)
  assert.equal(await page.isDisabled('#confirmImport'),true)
  await page.check('#ack');await page.click('#confirmImport')
  await page.waitForSelector('#review',{state:'detached'})
  assert.match(await text('#screen'),/70 points \/ 30 credits/)
  assert.equal(await text('.big'),'2.33')
  await snap('record')
  await go('Grade calculator');await click('Target GPA')
  for(const [c,g,v,reachable] of [[15,3,'4.33',false],[10,2.75,'4.00',true]]){
   await fill('newCredits',c);await fill('target',g)
   assert.equal(await text('#result .big'),v)
   assert.equal((await text('#result')).includes('unreachable'),!reachable)
   if(!reachable)assert.match(await text('#result'),/2.89/)
  }
  await click('Final exam')
  for(const [x,w,t,y] of [[80,60,70,55],[70,70,70,70],[80,70,75,64],[100,80,75,0],[30,80,70,230],[0,60,40,100]]){
   await fill('score',x);await fill('cw',w);await fill('fw',100-w);await fill('target',t)
   assert.equal(await text('#result .big'),String(y))
   if(y===230)assert.match(await text('#result'),/44.00/)
  }
  for(const id of ['score','fw']){
   await fill(id,'');assert.match(await text('#result'),/Complete all fields/);await fill(id,40)
  }
  await go('Scenarios')
  const projected=()=>page.locator('#screen .big').allTextContents()
  assert.deepEqual(await projected(),['2.75','2.25'])
  assert.match(await text('#screen'),/0.50 GPA points/)
  await page.locator('[title="Edit scenario 2"]').click()
  await fill('grade',3);await click('Save scenario');await synced()
  await go('Sign out');await page.waitForSelector('#gate:not([hidden])')
  await signIn();await go('Scenarios')
  assert.deepEqual(await projected(),['2.75','2.50'])
  await snap('scenarios')
  await go('Academic record');assert.equal(await text('.big'),'2.33')
  await page.locator('#screen .row').nth(2).getByText('Edit',{exact:true}).click()
  await fill('score',2);await click('Save draft');await synced()
  assert.equal(await text('.big'),'2.33')
  await click('Confirm revision');await synced()
  assert.equal(await text('.big'),'2.67')
  await go('Scenarios');assert.match(await text('#screen'),/Outdated record/)
  assert.deepEqual(await projected(),['2.75','2.50'])
  await click('Use revision 3');await synced();assert.equal((await projected())[0],'3.00')
  await go('Degree audit');assert.match(await text('#screen'),/210 credits remaining/)
  await go('Degree planner');await click('Try example rules');await click('Generate plan')
  await page.waitForSelector('.plCard',{timeout:30000})
  await go('AI Advisor');await click('GPA & plan')
  await page.waitForSelector('.adReply',{timeout:45000})
  assert.match(await text('.adBody'),/2.67/)
  assert.match(await text('.adReply'),/2 checks/)
  assert.match(await text('.adBody'),/Term loads/)
  await snap('advisor')
  console.log('PASS | Browser import, C01 C02 C05 C06 C09-C20 equivalents, logout, revision 3, audit, plan, two advisor tools')
 }finally{await browser.close()}
}
check().catch(e=>{console.error(e);process.exitCode=1})
