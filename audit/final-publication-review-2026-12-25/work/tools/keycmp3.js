const fs=require("fs");const {answerKey}=require(process.cwd()+"/tools/answerkey.js");
const dec=s=>s.replace(/&nbsp;/g," ").replace(/&[a-z]+;|&#\d+;/g,m=>({"&amp;":"&","&lt;":"<","&gt;":">","&ldquo;":"“","&rdquo;":"”","&hellip;":"…","&deg;":"°","&ndash;":"–","&mdash;":"—","&rarr;":"→","&minus;":"−","&alpha;":"α","&beta;":"β","&rsquo;":"’","&lsquo;":"‘","&quot;":'"',"&#39;":"'"}[m]||m));
const norm=s=>dec(s.replace(/<[^>]+>/g," ")).replace(/\s+/g," ").trim();
const parseKey=h=>{const s=h.indexOf('<div class="showprint answer-key">');if(s<0)return null;
  const parts=h.slice(s).split('<div class="answer-key-item">').slice(1);
  return parts.map((p,n)=>{ if(n===parts.length-1) p=p.split(/<\/div>\s*<\/div>\s*(?:<\/div>\s*)*(?:<style|$)/)[0];
    const m=p.match(/^<p[^>]*><strong>([\s\S]*?)<\/strong><\/p>([\s\S]*)/); return m?[norm(m[1]),norm(m[2])]:["?",norm(p)];});};
const out=[];let pages=0,n=0;
for(const f of fs.readdirSync("pages/live").filter(x=>x.endsWith(".html"))){
  const b=fs.readFileSync("pages/live/"+f,"utf8"); if(!/<summary>Answer<\/summary>/.test(b)) continue; pages++;
  const live=parseKey(b); const fresh=parseKey(answerKey(b).html); const pid=f.slice(0,6);
  if(!live){out.push({page:pid,kind:"no print key",answers:fresh.length});continue;}
  const L=new Map(live.map(x=>[x[0],x[1]]));
  const strip=a=>a.replace(/\s*If you missed it, review Section [\d.]+ ?\.$/,"");
  for(const [lab,c] of fresh){ n++;
    if(!L.has(lab)){ const other=live.find(x=>x[1]===c||x[1]===strip(c)); out.push({page:pid,kind:other?"label differs":"missing from print key",label:lab,keylabel:other?other[0]:"",inline:c.slice(0,150)}); continue;}
    const k=L.get(lab); if(k===c||k===strip(c)) continue;
    const kind=c.startsWith(k.replace(/[. ]+$/,""))?"print key cut short":"text differs";
    let j=0; while(j<Math.min(c.length,k.length)&&c[j]===k[j]) j++;
    out.push({page:pid,kind,label:lab,inline:c.slice(Math.max(0,j-60),j+150),key:k.slice(Math.max(0,j-60),j+150),li:c.length,lk:k.length});
  }
  const F=new Set(fresh.map(x=>x[0])); for(const [lab,c] of live) if(!F.has(lab)&&!fresh.find(x=>x[1]===c||strip(x[1])===c)) out.push({page:pid,kind:"print key item with no inline answer",label:lab,key:c.slice(0,150)});
}
const c={};out.forEach(o=>{c[o.kind]=c[o.kind]||{};c[o.kind][o.page]=(c[o.kind][o.page]||0)+1;});
console.log("pages",pages,"answers",n,"issues",out.length);console.log(JSON.stringify(c));
fs.writeFileSync(process.argv[2],JSON.stringify(out,null,1));
for(const o of out) if(o.kind!=="print key cut short") console.log(JSON.stringify(o).slice(0,430));
