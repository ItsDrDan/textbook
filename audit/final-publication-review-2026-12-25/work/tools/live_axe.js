// NOTE 2026-12-25: LibreTexts answered this scanner with 403 on every page, so it was stopped. Do not work around the block; ask LibreTexts.
// axe-core on the live public LibreTexts pages, four at a time, saved after every page so it can be resumed.
const NM='/Users/dan/Desktop/Study Games/github/node_modules/';
const {chromium}=require(NM+'playwright');const fs=require('fs');const axe=fs.readFileSync(NM+'axe-core/axe.min.js','utf8');
const I='audit/final-publication-review-2026-12-25/work/inventory/',F=I+'axe_live.json';
const reg=JSON.parse(fs.readFileSync(I+'register.json','utf8'));const out=fs.existsSync(F)?JSON.parse(fs.readFileSync(F,'utf8')):{};
const todo=reg.filter(r=>!out[r.id]||out[r.id].error);
(async()=>{const b=await chromium.launch();let i=0;
 const run=async()=>{const ctx=await b.newContext({viewport:{width:1100,height:900},bypassCSP:true});
  await ctx.route('**/*',r=>{const u=r.request().url(),t=r.request().resourceType();return (t==='media'||/youtube|googlevideo|doubleclick|google-analytics|googletagmanager|script\.google|firebase|itsdrdan\.github\.io/.test(u))?r.abort():r.continue()});
  while(i<todo.length){const r=todo[i++],p=await ctx.newPage();
   try{const s=await p.goto(r.uri,{waitUntil:'domcontentloaded',timeout:40000});await p.waitForSelector('.mt-content-container',{timeout:20000});await p.waitForTimeout(3500);await p.evaluate(axe);
    out[r.id]=await p.evaluate(async()=>{const x=await axe.run(document.querySelector('.mt-content-container'),{resultTypes:['violations','incomplete'],iframes:false,runOnly:{type:'tag',values:['wcag2a','wcag2aa','wcag21a','wcag21aa','best-practice']}});const f=v=>({id:v.id,impact:v.impact,n:v.nodes.length,ex:v.nodes.slice(0,2).map(n=>n.html.slice(0,160))});const im=[...document.querySelectorAll('.mt-content-container img')];return {v:x.violations.map(f),inc:x.incomplete.map(f),imgs:im.length,noalt:im.filter(e=>!e.hasAttribute('alt')).length}});out[r.id].status=s.status();
   }catch(e){out[r.id]={error:String(e).slice(0,160)}}
   await p.close();fs.writeFileSync(F,JSON.stringify(out,null,1))}
  await ctx.close()};
 await Promise.all([run(),run(),run(),run()]);await b.close();
 const s={},pg={};let e=0,im=0,na=0;for(const [k,x] of Object.entries(out)){if(x.error){e++;continue}im+=x.imgs;na+=x.noalt;for(const v of x.v){s[v.id]=(s[v.id]||0)+v.n;pg[v.id]=(pg[v.id]||0)+1}}
 console.log('pages',Object.keys(out).length,'errors',e,'images',im,'no alt attribute',na,'\nnodes',s,'\npages',pg);
})();
