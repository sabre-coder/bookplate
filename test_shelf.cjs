'use strict';
// Check the bundled file directly. Uses Node's standard library, no network.
const {test}=require('node:test');
const assert=require('node:assert/strict');
const {readFileSync}=require('node:fs');
const {join}=require('node:path');
const {createHash}=require('node:crypto');
const vm=require('node:vm');
const html=readFileSync(join(__dirname,'Year-on-the-Shelf.html'),'utf8');
const script=html.match(/<script>([\s\S]*?)<\/script>/)[1];
const staticPart=script.slice(0,script.indexOf("'use strict';\n(()=>{"));
const sandbox={TextDecoder};
vm.runInNewContext(staticPart+'\nthis.utils={ReadingImport,ShelfCounts};',sandbox,{timeout:1000});
const {ReadingImport:lib,ShelfCounts:counts}=sandbox.utils;
const row=xs=>Array.from(xs);
const bytes=text=>new TextEncoder().encode(text);
test('only one script with verified hash, no upload or persistence APIs',()=>{
  assert.equal(html.split('<script>').length,2);
  assert.match(html,/default-src 'none'/);
  assert.ok(html.includes("'sha256-"+createHash('sha256').update(script).digest('base64')+"'"));
  assert.doesNotMatch(script,/fetch\s*\(|WebSocket|sendBeacon|localStorage|sessionStorage|indexedDB|\.innerHTML|XMLHttpRequest/);
});
test('BOM, multiline, quotes, formula-like strings, case and extra columns',()=>{
  const out=lib.aggregate('\ufeffBook Id,Title,ISBN,DATE READ,Exclusive Shelf\r\n"003","Title,\n""title""",="12345",2024/02/29, Read \r\n2,"=SAMPLE()",,2024-12-15,read');
  assert.equal(out.accepted,2);assert.equal(out.rows,2);
  assert.deepEqual(row(out.years[2024]),[0,1,0,0,0,0,0,0,0,0,0,1]);
  assert.doesNotMatch(JSON.stringify(out),/title|12345|003|SAMPLE/i);
});
test('each row contributes to one count category and rereads count once',()=>{
 const out=lib.aggregate('Date Read,Date Added,Read Count,Exclusive Shelf,Book Id\n2023/02/28,,2,read,449\n2023-02-28,,2,read,449\n2024/02/29,,1,read,449\n2023/02/29,,1,read,448\n,2023/05/02,1,read,447\n2023/03/01,,1,to-read,446');
 assert.deepEqual([out.rows,out.accepted,out.duplicates,out.invalid,out.missing,out.excluded,out.multiple],[6,2,1,1,1,1,1]);
 assert.equal(out.years[2023][1],1);assert.equal(out.years[2024][1],1);
});
test('never guesses slash order, two-digit years, timestamps, shelf or missing data',()=>{
 const out=lib.aggregate('Date Read,Title\r01/01/2026,A\r26/12/01,B\r2024-03-04T10:00:00Z,C\r,D\r2024/3/7,E\r2024/3/7,F');
 assert.equal(out.accepted,2);assert.equal(out.invalid,3);assert.equal(out.missing,1);
 assert.equal(out.years[2024][2],2);
});
test('validate each calendar date without timezone adjustment',()=>{
 let valid=0;
 for(let year=1900;year<2100;year++){
  const leap=year%4===0 && (year%100!==0||year%400===0);
  const days=[31,leap?29:28,31,30,31,30,31,31,30,31,30,31];
  for(let month=1;month<=12;month++)for(let day=1;day<=32;day++){
   const result=lib.finishDate(year+'/'+month+'/'+day);
   if(day<=days[month-1]){assert.deepEqual(row(result),[year,month,day]);valid++;}
   else assert.equal(result,null);
  }
 }
 assert.equal(valid,73049);
 for(const value of ['1899/1/1','2100/1/1','2001/13/31','2026-01/01','2026/0/1','2026-01-00'])assert.equal(lib.finishDate(value),null);
});
test('structural errors do not produce partial totals',()=>{
 for(const text of ['','Date Added\n2026/1/1','Date Read\n','date read,Date Read\n,','Date Read,Title\n2024/1/1,ok\n2024/1/2','Date Read\n"te"st','Date Read\n"unfinished','Date Read\nX\u0000','Date Read,'+'x,'.repeat(166)+'\nX,', 'Date Read\n'+'2024/1/1\n'.repeat(10000)])
  assert.throws(()=>lib.aggregate(text));
});
test('file size and UTF-8 checks',async()=>{
 await assert.rejects(lib.parse({size:8388609}),/8 MiB/);
 await assert.rejects(lib.parse({size:2,arrayBuffer:async()=>Uint8Array.from([0xff,0xfe]).buffer}),/UTF-8/);
 const data=bytes('Date Read,Title\n2001/8/10,Café');
 const out=await lib.parse({size:data.length,arrayBuffer:async()=>data.buffer});
 assert.equal(out.years[2001][7],1);
});
test('zero, ties, maximum, invalid and fractional counts',()=>{
 const zero=Array(12).fill(0);
 assert.equal(counts.card(zero,2026).active,0);
 assert.equal(counts.card(zero,2026).best.length,0);
 zero[0]=zero[6]='4';
 assert.deepEqual(row(counts.card(zero,2026).best),['January','July']);
 assert.equal(counts.card(zero,2026).total,8);
 assert.equal(counts.card(Array(12).fill('9999'),2026).total,119988);
 for(const invalid of [null,'','9k','1e2',-1,1.5,10000])assert.throws(()=>counts.card([invalid,...zero.slice(1)],2026));
 assert.throws(()=>counts.card([],2000));assert.throws(()=>counts.card(zero,2345));
});
test('plain text for assistive technology agrees with the same totals',()=>{
 const summary=counts.card([1,0,0,0,0,0,0,0,0,0,0,0],2026);
 assert.match(counts.caption(summary),/^2026 · 1 book · 1 active month\. January 1, February 0.*December 0\.$/);
});
