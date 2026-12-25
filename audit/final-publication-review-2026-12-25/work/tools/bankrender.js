const {chromium}=require('/Users/dan/Desktop/Study Games/github/node_modules/playwright');
const fs=require('fs'),path=require('path');
const W=process.argv[2],S=process.argv[3];
(async()=>{
 const b=await chromium.launch();const p=await b.newPage({viewport:{width:760,height:900},deviceScaleFactor:1.5});
 const css1=fs.readFileSync(W+'/css/widget-base.css','utf8'),css2=fs.readFileSync(W+'/css/widget.css','utf8'),js=fs.readFileSync(W+'/js/fbx.js','utf8');
 await p.setContent(`<html><head><style>${css1}\n${css2}\nbody{background:#fff;font-family:Helvetica,Arial,sans-serif;padding:12px} .card{border:1px solid #999;padding:10px;margin:0 0 10px;width:700px} .opt{border:1px solid #ccc;margin:4px 0;padding:4px} .key{background:#e6f6e6} .lab{font-size:12px;color:#555}</style></head><body><div id="host"></div><script>${js}</script></body></html>`);
 let total=0,vis=0;const out=[];
 for(const f of fs.readdirSync(W+'/bank').filter(x=>x.endsWith('.json')&&!x.includes('adapt'))){
  const items=JSON.parse(fs.readFileSync(W+'/bank/'+f,'utf8'));
  let txt='';
  for(const q of items){
   total++;
   const hasVis=!!(q.s||q.cs||q.f);
   const labels=await p.evaluate(q=>{try{return window.FBX.optLabels?window.FBX.optLabels(q):null}catch(e){return 'ERR '+e.message}},q);
   const sdesc=await p.evaluate(q=>{try{return (q.s||[]).filter(x=>x&&x.a).map(m=>window.FBX.molDesc(m))}catch(e){return ['ERR '+e.message]}},q);
   let card='';
   if(hasVis){
    vis++;
    await p.evaluate(q=>{const h=document.getElementById('host');h.innerHTML='<div class="card" id="card"><div class="lab">'+q.id+' (sec '+q.sec+')</div><div class="q">'+window.FBX.qHTML(q)+'</div>'+q.c.map((c,k)=>'<div class="opt'+(k===q.k?' key':'')+'"><span class="lab">choice '+k+(k===q.k?' = KEYED ANSWER':'')+'</span><br>'+window.FBX.optHTML(q,k)+'</div>').join('')+'</div>'},q);
    card=S+'/bank/cards/'+q.id+'.png';
    await (await p.$('#card')).screenshot({path:card});
   }
   const strip=s=>String(s==null?'':s).replace(/<sub>(.*?)<\/sub>/g,'_{$1}').replace(/<sup>(.*?)<\/sup>/g,'^{$1}').replace(/<[^>]+>/g,'');
   txt+=`\n=== ${q.id} | topic ${q.t} | first taught in section ${q.sec} | difficulty ${q.d}\nQ: ${strip(q.q)}\n`;
   if(q.s) txt+=`STEM STRUCTURES (screen-reader descriptions): ${JSON.stringify(sdesc)}\n`;
   if(q.f) txt+=`STEM FIGURE DATA: ${JSON.stringify(q.f).slice(0,900)}\n`;
   if(hasVis) txt+=`CARD IMAGE (view it): ${card}\n`;
   q.c.forEach((c,k)=>{txt+=`  choice ${k}${k===q.k?' [KEYED]':''}: ${strip(c)}${labels&&labels[k]&&String(c).startsWith('§')?' {drawn structure; screen-reader label: '+labels[k]+'}':''}\n     feedback: ${k===q.k?'(right) '+strip(q.w):strip((q.x||[])[k])}\n`});
   txt+=`HINT: ${strip(q.h)}\n`;
  }
  fs.writeFileSync(S+'/bank/'+f.replace('.json','.txt'),txt);
  out.push([f,items.length]);
 }
 console.log(total,'questions',vis,'cards',JSON.stringify(out));
 await b.close();
})();
