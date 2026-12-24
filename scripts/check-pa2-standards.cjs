'use strict';
const fs = require('node:fs');
const path = require('node:path');
const assert = require('node:assert/strict');
const base = path.resolve(__dirname, '../docs/pa2');
const read = name => fs.readFileSync(path.join(base, name+'.md'), 'utf8');
const report = read('standards-check');
const evidence = read('standards-evidence');
const matrix = read('traceability');
const backlog = read('product-backlog');
const cases = read('acceptance-cases');
const combined = report + '\n' + evidence;
const ids = new Set(combined.match(/\b(?:N?FR|AT|NT|PB)-\d{2}\b/g));
for (const id of ids) assert((id.startsWith('PB-') ? backlog : matrix).includes(id),id);
for (const row of report.split('\n').filter(s => /^\| R\d/.test(s))) {
  for (const id of row.match(/\bN?FR-\d{2}\b/g)) {
    const reference = matrix.split('\n').find(s=>s.startsWith('| '+id+' |')).split('|').map(x=>x.trim());
    assert(row.includes(reference[3]) && row.includes(reference[5]),'Review mapping '+id);
  }
}
for (const id of report.match(/\b[CDPXQ]\d{2}\b/g)||[]) assert(cases.includes(id),id);
for (const [,target] of combined.matchAll(/\]\(([^)]+)\)/g)) {
  if (!target.startsWith('https:')) assert(fs.existsSync(path.resolve(base,target)),target);
}
for (let n=1;n<=5;n++){
  assert(report.includes('| V'+n+' ') && evidence.includes('## V'+n+'.'));
  assert(report.includes('\n['+n+'] '));
}
assert.equal((evidence.match(/^```mermaid/gm)||[]).length,5);
for(let n=1;n<=8;n++)assert.equal(evidence.split('| SC-0'+n+' |').length,2);
for(let n=1;n<=6;n++)assert(report.includes('| K'+n+' ') && evidence.includes('· K'+n+' |'));
console.log('PASS: local references, 9 review rows, 5 view mappings, 6 privacy topics and 8 follow-up checks. No product or compliance tests executed.');
