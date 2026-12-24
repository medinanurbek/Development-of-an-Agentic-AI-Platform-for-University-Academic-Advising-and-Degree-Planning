const {chromium}=require('playwright'),assert=require('node:assert/strict');
(async()=>{const b=await chromium.launch({executablePath:'C:/Program Files/Google/Chrome/Application/chrome.exe'});try{
const p=await b.newPage({viewport:{width:1410,height:925}});p.setDefaultTimeout(2200);p.on('pageerror',console.error);await p.goto(require('url').pathToFileURL(require('path').join(__dirname,'index.html')).href);
const click=x=>p.locator(x).first().click(),txt=x=>p.getByText(x,{exact:true}).first().click(),check=async x=>assert.ok((await p.locator('body').innerText()).includes(x),x),go=k=>p.evaluate(k=>go(k),k)

await p.setViewportSize({width:390,height:844});
await click('#cardE .inset');await p.selectOption('#term','1');await p.selectOption('#exchange','B');await txt('Save changes');await check('All planned courses meet')
await go('record');await p.locator('#screen .row button').nth(2).click();await p.fill('#score','2');await txt('Save draft');await check('70 points');await txt('Confirm revision');await check('80 points');await p.reload();await go('compare');await check('0.50');await check('Outdated');await click('#screen .box .btn');await p.fill('#grade','3');await txt('Save scenario');await check('0.25')
await go('calc');await check('55');await txt('Target GPA');await check('Required average');await go('audit');await txt('Outstanding');await check('Missing B and C');await go('chat');await txt('GPA and plan');await check('2.67');await txt('Simulate outage');await txt('Direct calculator')
for(let width of [375,768,1050,1366]){await p.setViewportSize({width,height:850});for(const k of ['home','plan','record','calc','compare','audit','chat','book']){await go(k);let overflow=await p.evaluate(()=>[...document.querySelectorAll('main, .row, .card, .inset, .tabs, .box')].filter(x=>x.scrollWidth>x.clientWidth+2).map(x=>x.className));if(overflow.length)console.log(width,k,overflow)}}
await go('plan');await txt('Reset demo');await click('dialog .dark');await check('E requires B');await click('.profile');await txt('Sign out of demo');await p.fill('#pin','2409');await txt('Sign in');await check('Welcome, Medina');console.log('PASS')
}finally{await b.close()}})()
