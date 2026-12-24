'use strict';
const fs = require('node:fs');
const path = require('node:path');
const assert = require('node:assert/strict');
const docs = path.resolve(__dirname, '../docs');
const read = name => fs.readFileSync(path.join(docs,name+'.md'),'utf8').replace(/\r/g,'');
const rows = n => read('pa2/'+n).split('\n').filter(x=>/^\| N?FR-\d\d \|/.test(x)).map(x=>x.split('|').map(v=>v.trim()).slice(1,-1));
const trace = new Map(rows('traceability').map(r=>[r[0],r]));
const map = new Map(rows('architecture-map').map(r=>[r[0],r]));
const register = read('pa2/architecture-decisions');
const diagrams = read('pa2/architecture');
const controls = read('pa2/standards-evidence');
const examples = read('pa2/acceptance-cases');
const covered = new Set();
const allViews = new Set();
const records = [...register.matchAll(/\[(ADR-\d{4})\]\(\.\.\/adr\/([^)]+)\.md\)/g)].filter(m=>m[1]!=='ADR-0001');
assert.equal(records.length,4);
for (const [,id,filename] of records) {
  const adr=read('adr/'+filename);
  assert(adr.startsWith('# '+id+'. '));
  for (const title of ['Context','Decision','Alternatives and trade-offs','Consequences for implementation','Worked scenario','Verification plan','When to reconsider','Traceability','Evidence']) assert(adr.includes('## '+title+'\n'),id+' missing '+title);
  assert.equal(adr.split('\n').filter(l=>l.startsWith('| ')).length,5);
  const field = name => adr.split('- '+name+': ')[1].split('\n')[0];
  const ids = name=>field(name).split(' ');
  const requirements = ids('Requirements');
  const matches = requirements.map(k=>{
    assert(trace.has(k) && map.has(k),id+' unknown '+k);
    covered.add(k);
    return trace.get(k);
  });
  for(const [n,col] of [['Acceptance tests',4],['Related backlog items',2],['Related issues',3]])
    assert.deepEqual(new Set(ids(n)),new Set(matches.map(row=>row[col])),id+' '+n);
  for (const v of ids('Views')) {
    assert(diagrams.includes('## '+v+'. '),id+' '+v);
    allViews.add(v);
  }
  const parts = ids('Components');
  const componentDiagram=fs.readFileSync(path.resolve(docs,'../diagrams/pa2/src/03_components.svg'),'utf8');
  for (const c of parts) assert(componentDiagram.includes('id="'+c+'"'),id+' '+c);
  for (const k of requirements) {
    assert(map.get(k)[1].split(' ').some(v=>ids('Views').includes(v)),id+' unrelated view '+k);
    assert(map.get(k)[2].split(' ').some(c=>parts.includes(c)),id+' unrelated module '+k);
  }
  for (const k of adr.match(/\bSC-\d\d\b/g)||[]) assert(controls.includes('| '+k+' |'));
  for (const k of adr.split('## Traceability')[0].match(/\bP\d\d\b/g)||[]) assert(examples.includes('| '+k+' |'));
  for(const [,link] of adr.matchAll(/\[Publisher\]\((https:[^)]+)\)/g)) assert(register.includes(link));
}
const missing=[...trace.values()].filter(row=>row[1]==='Must'&&!covered.has(row[0]));
assert.deepEqual(missing,[]);
assert.equal(allViews.size,7);
console.log('PASS: 4 ADRs, '+covered.size+' linked requirements including every Must, 7 views. Documentation only.');
