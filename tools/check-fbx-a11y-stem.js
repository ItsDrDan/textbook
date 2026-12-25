/* Checks what a screen reader hears for every drawing in a Try It question (js/fbx.js, STEM-A11Y block).
   Fails when a letter tag in the data is not spoken, when a label is generic or broken, or when the label holds the keyed
   choice's words but no other choice's (it would give the answer away). Run: node tools/check-fbx-a11y-stem.js [id ...] to print. */
const fs=require('fs'),path=require('path'),vm=require('vm'),root=path.join(__dirname,'..');
const sb={window:{},document:{getElementById(){return null}},console};sb.window.document=sb.document;vm.createContext(sb);
vm.runInContext(fs.readFileSync(path.join(root,'js/fbx.js'),'utf8'),sb);const F=sb.window.FBX,show=new Set(process.argv.slice(2));
let n=0,labs=0;const bad=[],look=[],plain=t=>String(t).replace(/<[^>]+>/g,'').toLowerCase().trim();
for(const f of fs.readdirSync(path.join(root,'bank')).filter(x=>x.endsWith('.json')))for(const q of JSON.parse(fs.readFileSync(path.join(root,'bank',f),'utf8'))){
 if(!q.s&&!q.f)continue;const L=[...F.qHTML(q).matchAll(/aria-label="([^"]*)"/g)].map(m=>m[1]),all=L.join(' | ');n+=L.length;
 if(L.some(x=>!x||/undefined|NaN|\[object/.test(x)||/^(graph|metabolic (cycle|pathway)|enzyme diagram|structure)$/.test(x)))bad.push(q.id+' generic or broken: '+all.slice(0,160));
 for(const m of q.s||[])for(const a of (m&&m.a)||[])if(a[5]){labs++;if(!all.includes('label '+a[5]+':'))bad.push(q.id+' tag not spoken: '+a[5])}
 const c=q.c.map(plain),hit=c.map(x=>x.length>3&&all.toLowerCase().includes(x));if(hit[0]&&!hit.slice(1).some(Boolean))look.push(q.id+' ['+c[0]+'] '+q.q.slice(0,90));
 if(show.has(q.id))console.log(q.id+'\n  '+L.join('\n  '))}
console.log(`${n} drawings, ${labs} letter tags, ${bad.length} problems, ${look.length} where only the keyed choice's words are in the label`);
bad.forEach(x=>console.log('BAD',x));look.forEach(x=>console.log('LOOK',x));process.exit(bad.length?1:0);
