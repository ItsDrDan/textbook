// Phase 5: axe-core on every changed page, live source against proposed source, in one plain wrapper (no network).
// Usage: node check_axe_pages.js   (from the repository root). Writes work/merged/axe_before_after.json
const NM='/Users/dan/Desktop/Study Games/github/node_modules/';
const {chromium}=require(NM+'playwright');const fs=require('fs');
const axe=fs.readFileSync(NM+'axe-core/axe.min.js','utf8');
const A='audit/final-publication-review-2026-12-25/',O=A+'corrections/pages/';
const ids=fs.readdirSync(O).map(f=>f.slice(0,6)).sort();
const wrap=t=>'<!doctype html><html lang="en"><head><title>t</title></head><body><main><h1>Page title</h1>'+t+'</main></body></html>';
(async()=>{
 const b=await chromium.launch();const out={};let i=0;
 const run=async()=>{const ctx=await b.newContext({viewport:{width:1000,height:900},javaScriptEnabled:true});await ctx.route('**/*',r=>r.abort());const p=await ctx.newPage();
  while(i<ids.length){const id=ids[i++];out[id]={};
   for(const [k,f] of [['before','pages/live/'+id+'.html'],['after',O+id+'.html']]){
    await p.setContent(wrap(fs.readFileSync(f,'utf8')),{waitUntil:'domcontentloaded'});await p.evaluate(axe);
    out[id][k]=await p.evaluate(async()=>{const r=await axe.run(document,{resultTypes:['violations'],iframes:false,rules:{'color-contrast':{enabled:false}},runOnly:{type:'tag',values:['wcag2a','wcag2aa','wcag21a','wcag21aa','best-practice']}});return Object.fromEntries(r.violations.map(v=>[v.id,v.nodes.length]))});
   }}await ctx.close()};
 await Promise.all([run(),run(),run(),run()]);await b.close();
 fs.writeFileSync(A+'work/merged/axe_before_after.json',JSON.stringify(out,null,1));
 const sum=k=>{const s={};for(const x of Object.values(out))for(const [r,n] of Object.entries(x[k]))s[r]=(s[r]||0)+n;return s};
 console.log('pages',ids.length,'\nbefore',sum('before'),'\nafter ',sum('after'));
 for(const [id,x] of Object.entries(out))for(const [r,n] of Object.entries(x.after))if(n>(x.before[r]||0))console.log('WORSE',id,r,x.before[r]||0,'->',n);
 for(const [id,x] of Object.entries(out))if(x.after['heading-order'])console.log('heading-order left',id,x.after['heading-order']);
})();
