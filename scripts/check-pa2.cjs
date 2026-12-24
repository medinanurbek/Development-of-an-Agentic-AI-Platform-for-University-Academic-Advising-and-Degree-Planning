'use strict';
const fs = require('node:fs');
const path = require('node:path');
const assert = require('node:assert/strict');
const root = path.resolve(__dirname, '../docs/pa2');
const read = name => fs.readFileSync(path.join(root, name + '.md'), 'utf8').replace(/\r/g, '');
const rows = name => read(name).split('\n').filter(line => line.startsWith('| ')).map(line => line.slice(1,-1).split('|').map(x => x.trim()));
const all = rows('product-backlog');
const stories = new Map();
for (const [id, goal, due, deps, issue, evidence] of all.filter(r => r[0].startsWith('PB-'))) {
  const [, key, prio] = id.match(/^(PB-\d\d) (Must|Should|Could)$/);
  const [, week, hrs] = due.match(/^(W\d+|Unscheduled) \/ (\d+)$/);
  assert.equal(key, 'PB-'+String(stories.size+1).padStart(2,'0'));
  assert.match(issue,/^\[(ACP-\d+)\]\(https:\/\/medina-academic-planner\.youtrack\.cloud\/issue\/\1\)$/);
  assert(goal && evidence && Number(hrs)>0);
  const parents = deps==='None'?[]:deps.split(', ').map(x=>'PB-'+x);
  for (const p of parents) assert(stories.has(p), key+' has an invalid predecessor '+p);
  stories.set(key, {prio,week,hrs:Number(hrs),parents,issue});
}
assert.equal(stories.size,22);
const schedule = all.filter(([n]) => /^\d+$/.test(n));
assert.equal(schedule.length,10);
const totals=new Map();
for(const [i,[w,items,h]] of schedule.entries()){
  assert.equal(+w,i+1);
  let sum=0;
  for(const item of items.split(', ')){
    const [,key,hours]=item.match(/^(PB-\d\d) \((\d+)\)$/);
    const s=stories.get(key);
    assert.equal(s.prio,'Must');
    for(const p of s.parents) assert.equal(totals.get(p),stories.get(p).hrs,key+' starts before '+p);
    sum+=+hours;
    totals.set(key,(totals.get(key)||0)+Number(hours));
    assert(+w<=Number(s.week.slice(1)));
  }
  assert.equal(sum,15); assert.equal(sum,Number(h));
}
for(const [k,s] of stories) if(s.prio==='Must') assert.equal(totals.get(k),s.hrs,k);
else assert.equal(s.week,'Unscheduled');
const catalog=rows('acceptance-cases').map(r=>r[0].split(', ')).flat();
for(const [letter,count] of Object.entries({C:20,P:30,D:4,X:12,Q:20,U:4})){
  const ids=catalog.filter(x=>new RegExp('^'+letter+'[0-9]+$').test(x));
  assert.deepEqual(ids.sort(),Array.from({length:count},(_,i)=>letter+String(i+1).padStart(letter==='U'?1:2,'0')));
}
const keys=['Session','Draft edits','Revision 1 → 2','Weight errors','C01–C04','C05–C08','C09–C16','C17–C20','D01–D04','P01–P30','Source variants','Two calls + gap','Two outages','P08 correction','Export X and Y','C01–C20','X01–X12','Restart X and Y','Q01–Q20, paired','U1–U4 × 5','20 agent traces','Privacy markers','100 requests'];
const methods=['API','UI + API','DB + API','Unit','Unit','Unit','Unit','UI + DB','Unit','Unit','Review','Integration','Fault injection','UI','Inspection','Reference','API','DB','Scored pairs','Observation','Replay','Inspection','Load'];
const reqs=rows('requirements').filter(([k])=>/^(N?FR)-/.test(k));
assert.equal(reqs.length,keys.length);
let out='# Requirements traceability matrix\n\nEach row links a primary story to one acceptance check. All checks are planned. DB means database, UI means browser interface and API means service interface. See the [SRS](requirements.md), [backlog](product-backlog.md) and [test catalogue](acceptance-cases.md).\n\n| Requirement | Priority | Story | Issue | Test | Method | Fixture | Initial status |\n| --- | --- | --- | --- | --- | --- | --- | --- |\n';
for(const [i,[id,statement,acceptance,pb]] of reqs.entries()){
  const [k,priority]=id.split(' ');
  const n=String(i<15?i+1:i-14).padStart(2,'0');
  const test=(i<15?'AT-':'NT-')+n;
  assert.equal(k,(i<15?'FR-':'NFR-')+n);
  assert(acceptance.startsWith(test+'. ') && acceptance.length>40 && statement.length>20);
  const s=stories.get(pb);
  assert.equal(s.prio,priority);
  out+='| '+[k,priority,pb,s.issue,test,methods[i],keys[i],'NOT RUN'].join(' | ')+' |\n';
}
const pathOut=path.join(root,'traceability.md');
if(process.argv.includes('--write')) fs.writeFileSync(pathOut,out);
assert.equal(read('traceability'),out,'Regenerate the matrix with --write.');
console.log({requirements:reqs.length,mandatory:reqs.filter(r=>r[0].endsWith('Must')).length,stories:stories.size,scheduled:totals.size,hours:[...totals.values()].reduce((a,b)=>a+b),optionalHours:[...stories.values()].filter(s=>s.prio!=='Must').reduce((a,s)=>a+s.hrs,0),productTestsRun:0});
