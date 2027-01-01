const NM='../../../node_modules/';const {chromium}=require(NM+'playwright');const fs=require('fs');
const axe=fs.readFileSync(NM+'axe-core/axe.min.js','utf8');const D='../tb2/pages/live/';const ids=fs.readdirSync(D).filter(f=>/^\d+\.html$/.test(f)).map(f=>f.slice(0,-5));
const W=+process.argv[2]||320;
const css='body{margin:0;padding:0 10px;font:14.4px/1.2 Tahoma,Arial,serif;color:#000;background:#fff}a{color:rgb(3,114,166)}img{max-width:100%;height:auto}table{border-collapse:collapse}';
const R={};let i=0;
(async()=>{const b=await chromium.launch();
const run=async()=>{const c=await b.newContext({viewport:{width:W,height:800}});
 await c.route('**/*',r=>{const u=r.request().url();const m=u.match(/^https:\/\/itsdrdan\.github\.io\/textbook\/([^?#]+)/);if(m&&/image/.test(r.request().resourceType())&&fs.existsSync('../tb2/'+decodeURI(m[1])))return r.fulfill({path:'../tb2/'+decodeURI(m[1])});return r.abort()});
 const p=await c.newPage();
 while(i<ids.length){const id=ids[i++];try{
  await p.setContent('<!doctype html><html lang="en"><head><title>t</title><style>'+css+'</style></head><body><main><h1>Page title</h1>'+fs.readFileSync(D+id+'.html','utf8')+'</main></body></html>',{waitUntil:'load',timeout:20000});
  await p.evaluate(axe);
  R[id]=await p.evaluate(async()=>{document.querySelectorAll('details').forEach(d=>d.open=true);
   const x=await axe.run(document,{resultTypes:['violations','incomplete'],iframes:false,runOnly:{type:'tag',values:['wcag2a','wcag2aa','wcag21a','wcag21aa','wcag22aa','best-practice']}});
   const f=v=>({id:v.id,tags:v.tags.filter(t=>/wcag\d|best/.test(t)).join(),n:v.nodes.length,ex:v.nodes.slice(0,3).map(n=>n.html.slice(0,220)),why:(v.nodes[0].failureSummary||'').slice(0,250)});
   const w=document.documentElement.scrollWidth-innerWidth;const wide=w>1?[...document.querySelectorAll('main *')].filter(e=>e.getBoundingClientRect().right>innerWidth+1&&!e.closest('[style*=overflow-x]')).slice(0,3).map(e=>e.outerHTML.slice(0,140)):[];
   return {v:x.violations.map(f),inc:x.incomplete.map(f),over:w,wide,det:document.querySelectorAll('details[open]').length,els:document.querySelectorAll('*').length}});
 }catch(e){R[id]={error:String(e).slice(0,200)}}}await c.close()};
await Promise.all([1,2,3,4,5].map(run));
// planted faults prove the scanner can fail
const p=await b.newPage();await p.setContent('<html><body><img src=x><p style="color:#bbb;background:#fff">faint</p></body></html>');await p.evaluate(axe);console.log('planted:',(await p.evaluate(async()=>(await axe.run()).violations.map(v=>v.id))).join());
await b.close();fs.writeFileSync('pages'+W+'.json',JSON.stringify(R));
for(const k of ['v','inc']){const s={};for(const [id,x] of Object.entries(R))for(const v of x[k]||[]){const o=s[v.id]=s[v.id]||{n:0,pg:[],t:v.tags};o.n+=v.n;o.pg.push(id);o.ex=o.ex||v.ex[0]}console.log(k,JSON.stringify(s,(a,b)=>a=='pg'?b.length+' pages '+b.slice(0,6):b,1))}
console.log('pages',Object.keys(R).length,'errors',Object.values(R).filter(x=>x.error).map(x=>x.error),'opened',Object.values(R).reduce((a,x)=>a+(x.det||0),0),'overflow',Object.entries(R).filter(([k,x])=>x.over>1).map(([k,x])=>k+':'+x.over+' '+(x.wide[0]||'').slice(0,90)));
})();
