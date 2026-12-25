// Phase 5: every changed bank question in the real widget (practice.html served from this branch, no network).
// Picks the keyed choice and expects "Correct!", checks the hint, the per-choice reasons and sideways overflow at phone width.
const NM='/Users/dan/Desktop/Study Games/github/node_modules/';
const {chromium}=require(NM+'playwright');const fs=require('fs'),path=require('path'),cp=require('child_process');
const ids=[];for(const f of fs.readdirSync('bank').filter(x=>x.endsWith('.json'))){
 const old=JSON.parse(cp.execFileSync('git',['show','fece02b:bank/'+f],{maxBuffer:1e8}).toString()),now=JSON.parse(fs.readFileSync('bank/'+f,'utf8'));
 const arr=d=>Array.isArray(d)?d:d.q||d.items||Object.values(d),o=Object.fromEntries(arr(old).map(q=>[q.id,JSON.stringify(q)]));
 for(const q of arr(now))if(o[q.id]!==JSON.stringify(q)){ids.push(q.id);if(!q.w||!q.h||(q.x||[]).slice(1).filter(Boolean).length<q.c.length-1)console.log('missing text',q.id)}}
const chunks=[];for(let i=0;i<ids.length;i+=8)chunks.push(ids.slice(i,i+8));
const type={'.html':'text/html','.js':'text/javascript','.css':'text/css','.json':'application/json','.svg':'image/svg+xml','.png':'image/png'};
(async()=>{const b=await chromium.launch();let ci=0,ok=0;const bad=[];
 const run=async()=>{const ctx=await b.newContext({viewport:{width:390,height:900}});
  await ctx.route('**/*',r=>{const u=new URL(r.request().url());if(u.host!=='book.test')return r.abort();const f=path.join(process.cwd(),decodeURIComponent(u.pathname).replace(/^\/textbook/,''));fs.existsSync(f)?r.fulfill({path:f,contentType:type[path.extname(f)]||'application/octet-stream'}):r.fulfill({status:404,body:''})});
  while(ci<chunks.length){const c=chunks[ci++],p=await ctx.newPage();const errs=[];p.on('pageerror',e=>errs.push(String(e).slice(0,120)));
   await p.goto('http://book.test/textbook/practice.html?ids='+c.join(',')+'&key=t'+ci+'&preview=1');
   try{await p.waitForSelector('.fbx-opt',{timeout:8000});
    for(let i=0;i<c.length;i++){const r=await p.evaluate(()=>{const g=s=>document.querySelector(s),q=g('.fbx-q').textContent.trim().slice(0,70);
      const wide=document.documentElement.scrollWidth>innerWidth+2;g('.fbx-hintb').click();const hint=g('.fbx-hint').textContent.length;g('.fbx-opt[data-k="0"]').click();g('.fbx-check').click();const fb=g('.fbx-fb').textContent;g('.fbx-next').click();return {q,wide,hint,good:fb.includes('Correct!'),undef:/undefined|NaN/.test(fb+q)}});
     if(r.good&&r.hint>5&&!r.wide&&!r.undef)ok++;else bad.push(r)}
   }catch(e){bad.push({c,e:String(e).slice(0,150)})}
   if(errs.length)bad.push({c,errs});await p.close()}
  await ctx.close()};
 await Promise.all([run(),run(),run(),run()]);await b.close();
 console.log('changed questions',ids.length,'| answered right in the widget',ok,'| problems',bad.length);bad.slice(0,20).forEach(x=>console.log(JSON.stringify(x)));
 fs.writeFileSync('audit/final-publication-review-2026-12-25/work/merged/bank_widget_check.json',JSON.stringify({ids,ok,bad},null,1));
})();
