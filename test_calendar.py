"""Compare both layouts of every supported calendar to Python date logic."""
import calendar
import json
import subprocess
from pathlib import Path
page = Path(__file__).with_name("Bookplate.html").read_text(encoding="utf8")
start = page.index("const months=")
end = page.index("function setupMonth(", start)
program=page[start:end]+"""
let out=[];
for(let y=2000;y<=2099;y++)for(let m=1;m<=12;m++)for(let start of [0,1]){
    const grid=monthGrid(y,m,start);
    out.push([grid.title,grid.days.join(','),grid.entries.join(',')]);
}
for(const [a,b,c] of [[1999,1,1],[2100,2,1],[2001,0,0],[2021,13,0],[2024.5,1,0],[2027,12,2],[NaN,1,0]]){
    let failed=false;
    try{monthGrid(a,b,c);}catch(e){failed=e instanceof RangeError;}
    if(!failed)throw Error('accepted bad date');
}
const test = new Uint8Array(bitmap24(1,2,Uint8Array.from([1,2,3,255,5,6,7,255])));
if(test.length!==62||String(test.slice(54))!=='7,6,5,0,3,2,1,0')throw Error('bad row packing');
console.log(JSON.stringify(out));
"""
output = iter(json.loads(subprocess.check_output(['node', '-'], input=program.encode())))
count=0
for year in range(2000,2100):
    for month in range(1,13):
        for first in [6,0]:
            layout=calendar.Calendar(firstweekday=first)
            title,headers,days=next(output)
            assert title==f'{calendar.month_name[month]} {year}'
            assert headers.split(',')==[calendar.day_abbr[d][:2] for d in layout.iterweekdays()]
            expected=[str(d) if d else '' for d in layout.itermonthdays(year,month)]
            expected+=['']*(42-len(expected))
            assert days.split(',')==expected
            count+=1
assert next(output,None) is None
print('Matched',count,'month layouts and rejected malformed inputs. BGR values, padding and bottom-up bitmap rows passed.')
