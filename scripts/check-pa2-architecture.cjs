'use strict';
const fs = require('node:fs');
const path = require('node:path');
const assert = require('node:assert/strict');
const root=path.resolve(__dirname,'..');
const file=p=>fs.readFileSync(path.join(root,p));
const md=name=>file('docs/pa2/'+name+'.md').toString();
const rows=name=>md(name).split(/\r?\n/).filter(l=>/^\| N?FR-\d\d \|/.test(l)).map(l=>l.split('|').slice(1,-1).map(s=>s.trim()));
const chart=md('architecture');
const figures=['01_context','02_use_cases','03_components','04_sequence','05_deployment','06_data_model','07_plan_activity'];
const views=new Set();
for (const [i,n] of figures.entries()) {
  const v='V'+(i+1);
  views.add(v);
  const svg=file('diagrams/pa2/src/'+n+'.svg').toString();
  const png=file('diagrams/pa2/exports/'+n+'.png');
  assert(svg.includes('<title') && svg.includes('<desc') && !/<(?:image|script)\b/.test(svg),n);
  const [,width,height]=svg.match(/viewBox="0 0 (\d+) (\d+)"/);
  assert.equal(png.toString('hex',0,8),'89504e470d0a1a0a');
  assert.equal(png.readUInt32BE(16),Number(width)*2);
  assert.equal(png.readUInt32BE(20),Number(height)*2);
  const section=chart.split('## '+v+'. ')[1].split('\n## ')[0];
  assert(section.includes('/exports/'+n+'.png') && section.includes('### Alternative'),v);
}
const comp=file('diagrams/pa2/src/03_components.svg').toString();
const ref=rows('traceability');
const mapped=rows('architecture-map');
assert.equal(mapped.length,23);
assert.equal(mapped.length,ref.length);
const used=new Set();
for(const [i,[id,vs,cs,test,pb,verification]] of mapped.entries()){
  assert.equal(id,ref[i][0]);assert.equal(pb,ref[i][2]);assert.equal(test,ref[i][4]);
  for(const v of vs.split(' ')){assert(views.has(v),id+' unknown '+v);used.add(v);}
  for(const c of cs.split(' '))assert(comp.includes('id="'+c+'"'),id+' unknown '+c);
  assert(verification.length>25,id);
}
assert.deepEqual(used,views);
for (const name of ['P08','P02','P09','P25','P27','P30','C17','C20']) {
  assert(chart.includes(name) && md('acceptance-cases').includes('| '+name+' |'),name);
}
console.log('PASS: 7 SVG/PNG pairs, 23 mapped SRS entries, matching tests and stories, 8 fixture references. Documentation only.');
