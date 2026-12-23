/* Batch FJ figures (Chapters 4-6). node draw.js <textbook clone> <out folder>
   Layout comes from the textbook's own engine (js/engine.js). Added here: carbon numbers, shading, titles, Na+ partners,
   cut marks, expanded (grid) drawings, four-group "cross" drawings of one carbon, Fischer projections and arrows. */
const fs=require('fs'),path=require('path');const [clone,out]=process.argv.slice(2);
global.window={};eval(fs.readFileSync(path.join(clone,'js/engine.js'),'utf8').replace(/window\.ENGINE=\{/,'window.ENGINE={layoutGraph,adjOf,hCount,'));
const E=window.ENGINE,PF=require(path.resolve(clone,'tools/printfix.js'));fs.mkdirSync(out,{recursive:true});
const FIG={},S=1.16,INK='#2d3f4b',NUM='#1d4f7a',FILL='#ffe08a',EDGE='#b7791f',FONT='font-family="Inter,Helvetica,Arial,sans-serif"';
const COL={O:'#c0392b',N:'#2f5fc4',Cl:'#2e8b57',Br:'#8a5a1c',S:'#7a5c00',I:'#6b3fa0',H:'#55687a'},f1=x=>(+x).toFixed(1);
const esc=s=>s.replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/"/g,'&quot;');
const W19={C:13.5,H:13.7,O:15,N:14,S:12.8,Cl:19.5,Br:20.5,I:5.5,F:11.5};
/* a label is a list of [element, count]; returns width and svg. anchorEl: index of the element that sits on the atom position */
const toks=s=>[...s.matchAll(/(Cl|Br|Na|[A-Z])(\d*)/g)].map(m=>[m[1],m[2]]);
const wOf=(el,n)=>(W19[el]||(el==='Na'?25:14))+(n?8.5:0);
function label(x,y,s,at,ch){const T=toks(s);let x0=x-T.slice(0,at).reduce((a,[e,n])=>a+wOf(e,n),0)-(W19[T[at][0]]||14)/2,o='',l=x0;
 for(const [e,n] of T){o+=`<text x="${f1(l)}" y="${f1(y+6.8)}" font-size="19" font-weight="800" ${FONT} fill="${COL[e]||INK}">${e}</text>`;l+=W19[e]||(e==='Na'?25:14);
  if(n){o+=`<text x="${f1(l)}" y="${f1(y+11.6)}" font-size="14.8" font-weight="800" ${FONT} fill="${COL[e]||INK}">${n}</text>`;l+=8.5}}
 if(ch){o+=`<text x="${f1(l+1)}" y="${f1(y-2)}" font-size="17" font-weight="900" ${FONT} fill="${INK}">${ch>0?'+':'\u2212'}</text>`;l+=11}
 return {o,x0,x1:l}}
const line=(a,b,w,c)=>`<line x1="${f1(a.x)}" y1="${f1(a.y)}" x2="${f1(b.x)}" y2="${f1(b.y)}" stroke="${c||INK}" stroke-width="${w||2.4}" stroke-linecap="round"/>`;
/* scene: atoms [{x,y,s:label|'' ,at,ch}], bonds [{a,b,o}] in px; opt: n numbers, h shaded groups, t title, cut, extra text */
function render(name,at,bonds,o,alt){
 const nb=at.map(()=>[]);bonds.forEach(b=>{nb[b.a].push(b.b);nb[b.b].push(b.a)});
 let ink='',shade1='',shade2='';const box=[];const L=at.map(a=>a.s?label(a.x,a.y,a.s,a.at||0,a.ch):null);
 L.forEach((l,i)=>box.push(l?[l.x0-3,at[i].y-12,l.x1+3,at[i].y+14]:[at[i].x-2,at[i].y-2,at[i].x+2,at[i].y+2]));
 // distance from atom centre to the edge of its label along a direction
 const trim=(i,ux,uy)=>{if(!L[i])return 0;const l=L[i],rx=ux>0?l.x1-at[i].x+2:at[i].x-l.x0+2,ry=11.5;return Math.min(Math.abs(ux)<1e-3?1e9:rx/Math.abs(ux),Math.abs(uy)<1e-3?1e9:ry/Math.abs(uy))};
 bonds.forEach(b=>{const A=at[b.a],B=at[b.b],d=Math.hypot(B.x-A.x,B.y-A.y),ux=(B.x-A.x)/d,uy=(B.y-A.y)/d,ta=trim(b.a,ux,uy),tb=trim(b.b,-ux,-uy);
  (b.o===2?[-3.1,3.1]:b.o===3?[-4.7,0,4.7]:[0]).forEach(q=>ink+=line({x:A.x+ux*ta-uy*q,y:A.y+uy*ta+ux*q},{x:B.x-ux*tb-uy*q,y:B.y-uy*tb+ux*q}))});
 (o.h||[]).forEach(g=>{const R=12.5;const seg=[];g.forEach(i=>{const l=L[i];seg.push(l?[l.x0+6,at[i].y+1,l.x1-6,at[i].y+1]:[at[i].x,at[i].y,at[i].x+.01,at[i].y])});
  bonds.forEach(b=>{if(g.includes(b.a)&&g.includes(b.b))seg.push([at[b.a].x,at[b.a].y,at[b.b].x,at[b.b].y])});
  seg.forEach(s=>{const l=(w,c)=>`<line x1="${f1(s[0])}" y1="${f1(s[1])}" x2="${f1(s[2])}" y2="${f1(s[3])}" stroke="${c}" stroke-width="${w}" stroke-linecap="round"/>`;shade1+=l(2*R+3,EDGE);shade2+=l(2*R,FILL)});
  g.forEach(i=>box.push([Math.min(at[i].x,L[i]?L[i].x0:1e9)-14,at[i].y-15,Math.max(at[i].x,L[i]?L[i].x1:-1e9)+14,at[i].y+16]))});
 const hit=new Set((o.h||[]).flat());
 Object.entries(o.n||{}).forEach(([i,t])=>{i=+i;const a=at[i],an=nb[i].map(j=>Math.atan2(at[j].y-a.y,at[j].x-a.x)).sort((p,q)=>p-q);let best=0,g=-1;an.forEach((p,k)=>{const q=k+1<an.length?an[k+1]:an[0]+2*Math.PI;if(q-p>g){g=q-p;best=p+(q-p)/2}});
  if(o.dir&&o.dir[i]!==undefined)best=o.dir[i]*Math.PI/180;const r=(hit.has(i)?23:14)+(o.far&&o.far[i]||0)+(t.length>1?3:0),x=a.x+Math.cos(best)*r,y=a.y+Math.sin(best)*r;
  ink+=`<text x="${f1(x)}" y="${f1(y+5.3)}" text-anchor="middle" font-size="15" font-weight="700" ${FONT} fill="${NUM}">${t}</text>`;box.push([x-5*t.length-2,y-9,x+5*t.length+2,y+9])});
 (o.cut||[]).forEach(([p,q])=>{const A=at[p],B=at[q],tA=L[p]?11:0,tB=L[q]?11:0,d=Math.hypot(B.x-A.x,B.y-A.y),ux=(B.x-A.x)/d,uy=(B.y-A.y)/d,m=(tA+d-tB)/2,x=A.x+ux*m,y=A.y+uy*m;ink+=`<line x1="${f1(x-uy*15)}" y1="${f1(y+ux*15)}" x2="${f1(x+uy*15)}" y2="${f1(y-ux*15)}" stroke="#b4232a" stroke-width="3" stroke-dasharray="5 3.5"/>`;box.push([x-15,y-15,x+15,y+15])});
 L.forEach(l=>{if(l)ink+=l.o});
 let x0=Math.min(...box.map(b=>b[0]))-8,x1=Math.max(...box.map(b=>b[2]))+8,y0=Math.min(...box.map(b=>b[1]))-8,y1=Math.max(...box.map(b=>b[3]))+8;
 const T=o.t?o.t.split('|'):[];const tw=Math.max(0,...T.map(s=>s.length*8.3+14));if(x1-x0<tw){const m=(x0+x1)/2;x0=m-tw/2;x1=m+tw/2}
 T.forEach((s,k)=>ink+=`<text x="${f1((x0+x1)/2)}" y="${f1(y1+13+19*k)}" text-anchor="middle" font-size="15" font-weight="800" ${FONT} fill="${INK}">${esc(s)}</text>`);if(T.length)y1+=19*T.length+4;
 write(name,x0,y0,x1-x0,y1-y0,shade1+shade2+ink,alt,o.s||S)}
function write(name,x0,y0,w,h,body,alt,s){if(FIG[name])throw new Error('twice '+name);if(/[^\x20-\x7e]/.test(alt))throw new Error('alt '+name+alt);
 const W=Math.round(w*s),H=Math.round(h*s);fs.writeFileSync(path.join(out,name+'.svg'),PF.fixSvg(`<svg xmlns="http://www.w3.org/2000/svg" viewBox="${f1(x0)} ${f1(y0)} ${f1(w)} ${f1(h)}" width="${W}" height="${H}" role="img" aria-label="${esc(alt)}"><title>${esc(alt)}</title><rect x="${f1(x0)}" y="${f1(y0)}" width="${f1(w)}" height="${f1(h)}" fill="#ffffff"/>${body}</svg>`));FIG[name]=[W,H,alt]}
const cond=g=>{const c=E.condensedStr(g);return c?c.replace('\u207b','-').replace('\u207a','+'):null};
const CHECK=[];
function mol(name,smi,o={}){const g=E.parseSmi(smi),adj=E.adjOf(g),P=o.pos?Object.values(o.pos):E.layoutGraph(g),BL=o.bl||37,small=g.atoms.length<=2;
 let c=o.pos?P.map(p=>({x:p[0]*BL,y:p[1]*BL})):P.map(p=>({x:p.x*BL*(o.fx?-1:1),y:p.y*BL*(o.fy?-1:1)}));
 const at=g.atoms.map((a,i)=>{const h=E.hCount(g,adj,i),hs=h>0?'H'+(h>1?h:''):'';if(a.el==='C'&&!small&&!(o.show||[]).includes(i))return {...c[i],s:''};
  const left=adj[i].length===1&&c[adj[i][0].n].x>c[i].x+2&&hs;return {...c[i],s:left?hs+a.el:a.el+hs,at:left?1:0,ch:a.charge}});
 const bonds=g.bonds.map(b=>({a:b.a,b:b.b,o:b.o}));
 if(o.na||o.k){const i=g.atoms.findIndex(a=>a.charge<0),a=at[i],lf=c[adj[i][0].n].x>a.x+2;at.push({x:a.x+(lf?-56:40),y:a.y,s:o.k?'K':'Na',at:0,ch:1})}
 const cf=cond(g);CHECK.push([name,smi,E.formula(g).text,cf]);
 const nm=o.nm||(o.t||'').replace(/^\([a-z]\) /,'').replace(/\|/g,' ');
 const alt=o.a||`Skeletal structure of ${nm}${o.na||o.k?` with a ${o.k?'potassium ion, K+':'sodium ion, Na+'}, beside the negative `+(g.atoms.some(a=>a.el==='S'&&a.charge)?'sulfur':'oxygen'):''}${cf?', '+cf:''}.${o.x?' '+o.x:''}`;
 render(name,at,bonds,o,alt)}
/* expanded drawing: grid atoms "El x y" */
function grid(name,A,B,o){const U=40,at=A.map(([s,x,y,ch])=>({x:x*U,y:y*U,s,at:0,ch})),b=B.map(([a,c,k])=>({a,b:c,o:k||1}));render(name,at,b,o,o.a)}
/* one carbon with its four groups: top, right, bottom, left */
function cross(name,gr,o){const [t,r,b,l]=gr,at=[{x:0,y:0,s:'C',at:0},{x:0,y:-42,s:t,at:0},{x:44,y:0,s:r,at:0},{x:0,y:42,s:b,at:0},{x:-44,y:0,s:l,at:Math.max(0,toks(l).length-1)}];
 if(/^CH3$/.test(l))at[4]={x:-44,y:0,s:'H3C',at:1};if(/^CH2CH3$/.test(l))at[4]={x:-44,y:0,s:'CH3CH2',at:2};
 render(name,at,[1,2,3,4].map(i=>({a:0,b:i,o:1})),o,o.a)}
function fischer(name,sides,o){const rows=[{s:o.top||'CHO'},...[...sides],{s:o.bottom||'CH2OH'}],G=42,at=[],b=[];let prev;const n={};
 rows.forEach((r,k)=>{const y=k*G,c=at.length;if(r.s){at.push({x:0,y,s:r.s,at:0});n[c]=String(k+1)}
  else{at.push({x:0,y,s:''});const R=r==='R';at.push({x:-38,y,s:R?'H':'HO',at:R?0:1});at.push({x:38,y,s:R?'OH':'H',at:0});b.push({a:c,b:c+1,o:1},{a:c,b:c+2,o:1});if((o.hc||[]).includes(k+1))(o.h=o.h||[]).push([c+(R?2:1)])}
  if(prev!==undefined)b.push({a:prev,b:c,o:1});prev=c});
 const sd=[...sides].map((s,i)=>`OH on the ${s==='R'?'right':'left'} at C${i+2}`).join(' and ');
 // numbers in a column at the far left
 const o2={...o};const L0=-84;rows.forEach((r,k)=>at.push({x:L0,y:k*G,s:'',num:k+1}));
 const base=at.filter(a=>a.num===undefined),sv=o2.extraNum=at.filter(a=>a.num!==undefined);
 renderF(name,base,b,o2,sv,`Fischer projection${o.nm?' of '+o.nm:''}: ${rows[0].s} at the top, ${sd}, and ${rows[rows.length-1].s} at the bottom.${o.x?' '+o.x:''}`)}
function renderF(name,at,b,o,nums,alt){const k0=at.length;const o3={...o,n:{},dir:{},far:{}};nums.forEach((q,i)=>{at.push({x:q.x,y:q.y,s:''});});
 // draw numbers as plain text through a tiny trick: number text centred on the point
 const n={};nums.forEach((q,i)=>n[k0+i]=String(q.num));o3.n=n;nums.forEach((q,i)=>{o3.dir[k0+i]=0;o3.far[k0+i]=-14});render(name,at,b,o3,alt)}
function arrow(name,top,bottom,alt){const w=Math.max(74,8.6*Math.max(top.replace(/<[^>]*>/g,'').length,(bottom||'').length)+16),cy=26;const tx=(s,y)=>`<text x="${w/2}" y="${y}" text-anchor="middle" font-size="15.5" font-weight="800" ${FONT} fill="${NUM}">${s}</text>`;
 write(name,0,0,w,bottom?52:40,(top?tx(top,16):'')+(bottom?tx(bottom,47):'')+line({x:6,y:cy},{x:w-16,y:cy},2.6)+`<path d="M${w-18} ${cy-6.5} L${w-5} ${cy} L${w-18} ${cy+6.5} Z" fill="${INK}"/>`,alt,S)}

/* ---------- arrows ---------- */
arrow('arrow-O','[O]','','Reaction arrow with [O] written over it.');arrow('arrow-H','[H]','','Reaction arrow with [H] written over it.');
arrow('arrow-NaOH','NaOH','','Reaction arrow with NaOH written over it.');
const HP='H<tspan dy="-6" font-size="13">+</tspan>';arrow('arrow-water','H<tspan dy="4" font-size="13">2</tspan><tspan dy="-4">O, </tspan>'+HP,'','Reaction arrow with H2O and H+ written over it.');
arrow('arrow-dehyd',HP+'<tspan dy="6">, heat</tspan>','','Reaction arrow with H+ and heat written over it.');arrow('arrow-plain','','','Reaction arrow.');
/* ---------- Chapter 4 ---------- */
mol('15-pentanediol','OCCCCCO',{t:'(b)',a:'Skeletal structure of compound (b), HOCH2CH2CH2CH2CH2OH.'});
const ECP='A five-membered ring (cyclopentane) with an OH on one carbon and an ethyl group, CH2CH3, two carbons away.';
mol('ethylcyclopentanol','OC1CCC(CC)C1',{t:'(a)',a:ECP});
mol('ethylcyclopentanol-n','OC1CCC(CC)C1',{t:'3-ethylcyclopentanol',n:{1:'1',7:'2',4:'3',3:'4',2:'5'},h:[[0],[5,6]],a:ECP+' The ring carbons are numbered: the OH is on C1 and the ethyl group is on C3. Both groups are shaded.'});
mol('neopentyl-alcohol-n','OCC(C)(C)C',{t:'2,2-dimethyl-1-propanol',n:{1:'1',2:'2',5:'3'},dir:{2:90},h:[[0]],x:'C1 holds the OH, shaded. C2 holds two CH3 groups.'});
mol('1-butene','C=CCC',{t:'1-butene'});mol('1-butene-n','C=CCC',{t:'1-butene',n:{0:'1',1:'2',2:'3',3:'4'},h:[[0,1]],x:'The carbons are numbered from the double bond, C1=C2, which is shaded.'});
mol('2-butanol','CC(O)CC',{t:'2-butanol'});
mol('2-butanol-n','CC(O)CC',{t:'2-butanol',n:{0:'1',1:'2',3:'3',4:'4'},h:[[2]],x:'The carbons are numbered. The OH, on C2, is shaded.'});
mol('ethanol','CCO',{t:'ethanol|(ethyl alcohol)',nm:'ethanol (ethyl alcohol)'});mol('isopropyl-alcohol','CC(O)C',{t:'2-propanol|(isopropyl alcohol)',nm:'2-propanol (isopropyl alcohol)'});
mol('2-propanol','CC(O)C',{t:'2-propanol'});
mol('2-butene-major','CC=CC',{t:'2-butene: major',nm:'trans-2-butene',h:[[1,2]],n:{0:'1',1:'2',2:'3',3:'4'},x:'The C=C is between C2 and C3 and is shaded. Major product.'});
mol('1-butene-minor','C=CCC',{t:'1-butene: minor',nm:'1-butene',h:[[0,1]],n:{0:'1',1:'2',2:'3',3:'4'},x:'The C=C is between C1 and C2 and is shaded. Minor product.'});
mol('2-methylcyclohexanol','OC1CCCCC1C',{t:'2-methylcyclohexanol',a:'Skeletal structure of 2-methylcyclohexanol: a six-membered ring with an OH on one carbon and a CH3 on the next carbon.'});
mol('2-methylcyclohexanol-n','OC1CCCCC1C',{t:'2-methylcyclohexanol',n:{1:'1',6:'2',5:'3',4:'4',3:'5',2:'6'},h:[[0]],a:'2-Methylcyclohexanol with the ring carbons numbered: OH (shaded) on C1, CH3 on C2. C2 and C6 are the two neighbors of the OH carbon.'});
mol('1-methylcyclohexene','CC1=CCCCC1',{t:'1-methylcyclohexene: major',n:{1:'1',2:'2'},dir:{},h:[[1,2]],a:'1-Methylcyclohexene, the major product: a six-membered ring with the C=C (shaded) between C1 and C2 and the CH3 on C1.'});
mol('3-methylcyclohexene','CC1C=CCCC1',{t:'3-methylcyclohexene: minor',n:{3:'1',2:'2',1:'3'},h:[[2,3]],a:'3-Methylcyclohexene, the minor product: a six-membered ring with the C=C (shaded) between C1 and C2 and the CH3 on C3.'});
mol('ethylene-glycol','OCCO',{t:'ethylene glycol'});
mol('glycolaldehyde','O=CCO',{t:'glycolaldehyde',h:[[0,1]],a:'Skeletal structure of glycolaldehyde, HOCH2CHO. The new aldehyde group is shaded.'});
mol('glycolic-acid','OC(=O)CO',{t:'glycolic acid',h:[[0,1,2]],a:'Skeletal structure of glycolic acid, HOCH2COOH. The new COOH group is shaded.'});
mol('glyoxylic-acid','O=CC(=O)O',{t:'glyoxylic acid',h:[[0,1]],a:'Skeletal structure of glyoxylic acid, OHC-COOH. The new aldehyde group is shaded.'});
mol('oxalic-acid','OC(=O)C(=O)O',{t:'oxalic acid',h:[[0,1,2]],a:'Skeletal structure of oxalic acid, HOOC-COOH. The new COOH group is shaded.'});
mol('oxalate','[O-]C(=O)C(=O)[O-]',{t:'oxalate ion',a:'Skeletal structure of the oxalate ion: two carbons joined together, each with one C=O and one O with a negative charge.'});
const CMP='A benzene ring with an OH on one carbon, a Cl on the next carbon around the ring, and a CH3 on the carbon directly across from the OH.';
mol('chloromethylphenol','OC1=CC=C(C)C=C1Cl',{a:CMP});
mol('chloromethylphenol-n','OC1=CC=C(C)C=C1Cl',{t:'2-chloro-4-methylphenol',n:{1:'1',7:'2',6:'3',4:'4',3:'5',2:'6'},h:[[0]],a:CMP+' The ring carbons are numbered: OH (shaded) on C1, Cl on C2, CH3 on C4.'});
mol('ether-a','CCCOCCC',{t:'(a)',a:'Skeletal structure of ether (a), CH3CH2CH2OCH2CH2CH3.'});
mol('dipropyl-ether-hl','CCCOCCC',{t:'(a) dipropyl ether',h:[[0,1,2],[4,5,6]],x:'The two propyl groups are shaded.'});
mol('isopropyl-methyl-ether-hl','CC(C)OC',{t:'(b) isopropyl methyl ether',h:[[0,1,2]],a:'Skeletal structure of isopropyl methyl ether, (CH3)2CHOCH3. The isopropyl group, attached to O by its middle carbon, is shaded.'});
mol('ether-q','COCCC',{a:'Skeletal structure of CH3OCH2CH2CH3.'});
mol('1-methoxypropane-n','COCCC',{t:'1-methoxypropane',n:{2:'1',3:'2',4:'3'},h:[[0,1]],x:'The propane chain is numbered 1 to 3 and the methoxy group, CH3O, on C1 is shaded.'});
mol('1-butanol','CCCCO',{t:'1-butanol'});mol('1-butanol-hl','CCCCO',{t:'1-butanol, 118 \u00b0C'.replace('\u00b0','\u00b0'),nm:'1-butanol',h:[[4]],x:'Its O-H group is shaded.'});
mol('diethyl-ether','CCOCC',{t:'diethyl ether'});mol('diethyl-ether-hl','CCOCC',{t:'diethyl ether, 35 \u00b0C',nm:'diethyl ether',h:[[2]],x:'Its O is shaded; there is no O-H.'});
mol('pentane','CCCCC',{t:'pentane'});mol('pentane-bp','CCCCC',{t:'pentane, 36 \u00b0C',nm:'pentane',x:'It has no oxygen.'});
mol('2-methoxybutane','CC(OC)CC',{t:'2-methoxybutane',n:{0:'1',1:'2',4:'3',5:'4'},h:[[2,3]],x:'The methoxy group on C2 is shaded.'});
mol('1-methoxypentane','COCCCCC',{t:'1-methoxypentane',n:{2:'1',3:'2',4:'3',5:'4',6:'5'},h:[[0,1]],x:'The methoxy group on C1 is shaded.'});
mol('thiol-q','CCC(S)C',{a:'Skeletal structure of CH3CH2CH(SH)CH3.'});
mol('2-butanethiol-n','CCC(S)C',{t:'2-butanethiol',n:{4:'1',2:'2',1:'3',0:'4'},h:[[3]],x:'The carbons are numbered so that the SH, shaded, is on C2.'});
mol('2-methyl-1-propanethiol-n','CC(C)CS',{t:'2-methyl-1-propanethiol',n:{3:'1',1:'2',0:'3'},h:[[4]],x:'The SH, shaded, is on C1 and a CH3 is on C2.'});
const ar={p:'OC1=CC=C(C)C=C1',b:'OCC1=CC=CC=C1'};
mol('a-2-propanol','CC(O)C',{t:'(a) 2-propanol'});mol('b-4-methylphenol',ar.p,{t:'(b) 4-methylphenol',x:'The OH is attached directly to the benzene ring; the CH3 is directly across the ring.'});
mol('c-benzyl-alcohol',ar.b,{t:'(c) benzyl alcohol',x:'A benzene ring carries a CH2OH group.'});mol('d-1-butanethiol','CCCCS',{t:'(d) 1-butanethiol'});
mol('a-2-propanol-hl','CC(O)C',{t:'(a) alcohol: no reaction',nm:'2-propanol',h:[[2]],x:'The alcohol OH is shaded. No reaction.'});
mol('b-4-methylphenol-hl',ar.p,{t:'(b) phenol: reacts',nm:'4-methylphenol',h:[[0]],x:'The OH on the ring is shaded. It reacts.'});
mol('c-benzyl-alcohol-hl',ar.b,{t:'(c) alcohol: no reaction',nm:'benzyl alcohol',h:[[0,1]],x:'The CH2OH group is shaded: a CH2 sits between the ring and the OH. No reaction.'});
mol('d-1-butanethiol-hl','CCCCS',{t:'(d) thiol: reacts',nm:'1-butanethiol',h:[[4]],x:'The SH is shaded. It reacts.'});
mol('sodium-4-methylphenoxide','[O-]C1=CC=C(C)C=C1',{t:'sodium 4-methylphenoxide',na:1});mol('sodium-1-butanethiolate','CCCC[S-]',{t:'sodium 1-butanethiolate',na:1,a:'Skeletal structure of sodium 1-butanethiolate: a four-carbon chain ending in S with a negative charge, with a sodium ion, Na+, beside it.'});
mol('acetic-acid','CC(=O)O',{t:'acetic acid'});mol('phenol','OC1=CC=CC=C1',{t:'phenol',x:'An OH on a benzene ring.'});mol('2-methyl-2-propanol','CC(C)(O)C',{t:'2-methyl-2-propanol'});mol('ethanol-plain','CCO',{t:'ethanol'});
mol('rank1','CC(C)(O)C',{t:'1. 2-methyl-2-propanol|3\u00b0 alcohol, weakest',nm:'2-methyl-2-propanol',h:[[3]],x:'Rank 1, a 3-degree alcohol, the weakest acid. The OH is shaded.'});
mol('rank2','CCO',{t:'2. ethanol|1\u00b0 alcohol',nm:'ethanol',h:[[2]],x:'Rank 2, a 1-degree alcohol. The OH is shaded.'});
mol('rank3','OC1=CC=CC=C1',{t:'3. phenol|OH on a ring',nm:'phenol',h:[[0]],x:'Rank 3. The OH on the ring is shaded.'});
mol('rank4','CC(=O)O',{t:'4. acetic acid|COOH, strongest',nm:'acetic acid',h:[[1,2,3]],x:'Rank 4, the strongest acid. The COOH group is shaded.'});
mol('3-chlorophenol','OC1=CC=CC(Cl)=C1',{t:'3-chlorophenol',x:'A benzene ring with OH on C1 and Cl on C3.'});
mol('sodium-3-chlorophenoxide','[O-]C1=CC=CC(Cl)=C1',{t:'sodium 3-chlorophenoxide',na:1,n:{1:'1',7:'2',5:'3'},h:[[0]],x:'The O that lost its H is shaded. Cl stays on C3.'});
mol('2-pentanol-q','CC(O)CCC',{a:'Skeletal structure of CH3CH(OH)CH2CH2CH3.'});
mol('2-pentanol-n','CC(O)CCC',{t:'2-pentanol',n:{0:'1',1:'2',3:'3',4:'4',5:'5'},h:[[2]],x:'The carbons are numbered and the OH on C2 is shaded.'});
mol('a-1-propanol','CCCO',{t:'(a) 1-propanol'});mol('b-cyclohexanol','OC1CCCCC1',{t:'(b) cyclohexanol',x:'A six-membered ring with one OH.'});mol('c-2-methyl-2-butanol','CC(C)(O)CC',{t:'(c) 2-methyl-2-butanol'});
mol('propanal-hl','CCC=O',{t:'propanal',h:[[2,3]],x:'The aldehyde C=O is shaded.'});mol('propanoic-acid-hl','CCC(=O)O',{t:'propanoic acid',h:[[2,3,4]],x:'The COOH group is shaded.'});
mol('cyclohexanone-hl','O=C1CCCCC1',{t:'cyclohexanone',h:[[0,1]],x:'A six-membered ring; its C=O is shaded.'});
mol('1-propanol','CCCO',{t:'1-propanol'});mol('cyclohexanol','OC1CCCCC1',{t:'cyclohexanol',x:'A six-membered ring with one OH.'});
mol('3-methyl-2-butanol','CC(O)C(C)C',{t:'3-methyl-2-butanol'});
mol('3-methyl-2-butanol-n','CC(O)C(C)C',{t:'3-methyl-2-butanol',n:{0:'1',1:'2',3:'3',5:'4'},h:[[2]],x:'The carbons are numbered. The OH on C2 is shaded; its neighbors are C1 and C3.'});
mol('2-methyl-2-butene','CC(C)=CC',{t:'2-methyl-2-butene:|major',nm:'2-methyl-2-butene',h:[[1,3]],x:'The C=C is shaded and carries three alkyl groups. Major product.'});
mol('3-methyl-1-butene','C=CC(C)C',{t:'3-methyl-1-butene:|minor',nm:'3-methyl-1-butene',h:[[0,1]],x:'The C=C is shaded and carries one alkyl group. Minor product.'});
mol('ethyl-methyl-ether','COCC',{t:'ethyl methyl ether'});mol('12-propanediol','CC(O)CO',{t:'1,2-propanediol'});mol('butane','CCCC',{t:'butane'});
mol('bp1','CCCC',{t:'1. butane, \u22121 \u00b0C',nm:'butane',x:'No oxygen. Lowest boiling point.'});mol('bp2','COCC',{t:'2. ethyl methyl ether,|7 \u00b0C',nm:'ethyl methyl ether',h:[[1]],x:'The O is shaded; there is no O-H.'});
mol('bp3','CCCO',{t:'3. 1-propanol, 97 \u00b0C',nm:'1-propanol',h:[[3]],x:'One O-H group, shaded.'});mol('bp4','CC(O)CO',{t:'4. 1,2-propanediol,|188 \u00b0C',nm:'1,2-propanediol',h:[[2],[4]],x:'Two O-H groups, both shaded. Highest boiling point.'});
mol('a-cyclohexanone','O=C1CCCCC1',{t:'(a) cyclohexanone',x:'A six-membered ring with one C=O.'});mol('b-cyclohexene','C1=CCCCC1',{t:'(b) cyclohexene',x:'A six-membered ring with one C=C.'});
mol('cyclohexene-hl','C1=CCCCC1',{t:'cyclohexene',h:[[0,1]],x:'A six-membered ring; its C=C is shaded.'});
mol('benzyl-alcohol-p','OCC1=CC=CC=C1',{h:[[0,1]],a:'A benzene ring with a CH2OH group on it. The CH2OH group is shaded: the OH is on the CH2 carbon, not on a ring carbon.'});
mol('4-methyl-2-pentanol-n','CC(O)CC(C)C',{t:'4-methyl-2-pentanol',n:{0:'1',1:'2',3:'3',4:'4',5:'5'},h:[[2]],x:'The carbons are numbered: the OH, shaded, is on C2 and a CH3 is on C4.'});
mol('2-ethyl-4-methylphenol-n','OC1=CC=C(C)C=C1CC',{t:'2-ethyl-4-methylphenol',n:{1:'1',7:'2',6:'3',4:'4'},h:[[0]],a:'A benzene ring with the OH (shaded) on C1, an ethyl group on C2 and a CH3 on C4: 2-ethyl-4-methylphenol.'});
mol('benzyl-alcohol-q','OCC1=CC=CC=C1',{a:'A benzene ring bonded to a CH2 carbon, which is bonded to an OH.'});
mol('4-methyl-2-pentanol-q','CC(O)CC(C)C',{a:'Skeletal structure of the compound to name, CH3CH(OH)CH2CH(CH3)CH3.'});
mol('ethylmethylphenol-q','OC1=CC=C(C)C=C1CC',{a:'A benzene ring with an OH, an ethyl group on the next ring carbon and a CH3 two carbons further around.'});
mol('methoxypentane-q','COCCCCC',{a:'Skeletal structure of the ether to name, CH3-O-CH2CH2CH2CH2CH3.'});
mol('oxid-a','CCCCCO',{t:'(a)',a:'Skeletal structure of alcohol (a), CH3CH2CH2CH2CH2OH.'});
/* answers, Chapter 4 */
mol('3-heptanol','CCC(O)CCCC',{t:'(a) 3-heptanol',n:{0:'1',1:'2',2:'3',4:'4',5:'5',6:'6',7:'7'},x:'The OH is on C3.'});
mol('2-methyl-3-hexanol','CC(C)C(O)CCC',{t:'(b) 2-methyl-3-hexanol',n:{0:'1',1:'2',3:'3',5:'4',6:'5',7:'6'},x:'A CH3 is on C2 and the OH is on C3.'});
mol('1-pentanol','CCCCCO',{t:'1-pentanol'});mol('pentanal','CCCCC=O',{t:'pentanal',h:[[4,5]],x:'The aldehyde C=O is shaded.'});mol('pentanoic-acid-hl','CCCCC(=O)O',{t:'pentanoic acid',h:[[4,5,6]],x:'The COOH group is shaded.'});
mol('dimethyl-ether','COC',{t:'dimethyl ether'});
mol('2-butene','CC=CC',{t:'2-butene (trans)',nm:'trans-2-butene'});
mol('2-methyl-2-butanol','CC(C)(O)CC',{t:'2-methyl-2-butanol|(3\u00b0 alcohol)',nm:'2-methyl-2-butanol, a 3-degree alcohol'});mol('ethyl-propyl-ether','CCOCCC',{t:'ethyl propyl ether'});
/* ---------- Chapter 5 ---------- */
mol('a-pentanal','CCCCC=O',{t:'(a) pentanal: aldehyde',nm:'pentanal',h:[[4,5]],x:'The aldehyde C=O, at the end of the chain, is shaded.'});
mol('b-2-pentanone','CC(=O)CCC',{t:'(b) 2-pentanone: ketone',nm:'2-pentanone',h:[[1,2]],x:'The ketone C=O, between two carbons, is shaded.'});
mol('c-diethyl-ether','CCOCC',{t:'(c) diethyl ether: ether',nm:'diethyl ether',h:[[2]],x:'The O between two carbons is shaded.'});
mol('d-2-butanol','CC(O)CC',{t:'(d) 2-butanol: 2\u00b0 alcohol',nm:'2-butanol',fx:1,h:[[2]],x:'The OH, a 2-degree alcohol, is shaded.'});
mol('butanal','CCCC=O',{t:'butanal'});mol('2-butanone','CC(=O)CC',{t:'2-butanone'});
mol('butanal-bp','CCCC=O',{t:'butanal, 75 \u00b0C',nm:'butanal',h:[[3,4]],x:'The C=O is shaded.'});mol('2-butanone-bp','CC(=O)CC',{t:'2-butanone, 80 \u00b0C',nm:'2-butanone',h:[[1,2]],x:'The C=O is shaded.'});
mol('acetal-q','CC(OCC)(OCC)CC',{a:'Skeletal structure of CH3C(OCH2CH3)2CH2CH3: one carbon holds a CH3, a CH2CH3 and two OCH2CH3 groups.'});
mol('acetal-n','CC(OCC)(OCC)CC',{t:'the acetal',h:[[1,2,5]],a:'The same acetal with its C2 and the two single-bonded oxygens on it shaded.'});
mol('butanone-hl','CC(=O)CC',{t:'butanone',h:[[1,2]],x:'The new C=O is shaded.'});mol('two-ethanol','CCO',{t:'2 ethanol',nm:'ethanol (two molecules form)'});
const Et=[['C',0,0],['C',1,0],['O',2,0],['H',3,0],['H',-1,0],['H',0,-1],['H',0,1],['H',1,-1],['H',1,1]],EtB=[[0,1],[1,2],[2,3],[0,4],[0,5],[0,6],[1,7],[1,8]];
const Al=[['C',0,0],['C',1,0],['O',1,-1],['H',2,0],['H',-1,0],['H',0,-1],['H',0,1]],AlB=[[0,1],[1,2,2],[1,3],[0,4],[0,5],[0,6]];
const Ac=[['C',0,0],['C',1,0],['O',1,-1],['O',2,0],['H',3,0],['H',-1,0],['H',0,-1],['H',0,1]],AcB=[[0,1],[1,2,2],[1,3],[3,4],[0,5],[0,6],[0,7]];
grid('ethanol-x',Et,EtB,{t:'ethanol',a:'Expanded structure of ethanol, CH3CH2OH, with every bond drawn.'});grid('ethanal-x',Al,AlB,{t:'ethanal',a:'Expanded structure of ethanal, CH3CHO, with every bond drawn.'});grid('acetic-x',Ac,AcB,{t:'acetic acid',a:'Expanded structure of acetic acid, CH3COOH, with every bond drawn.'});
grid('ethanol-xh',Et,EtB,{t:'ethanol|1 C\u2013O, 2 C\u2013H',h:[[1]],a:'Expanded structure of ethanol. The carbon that changes is shaded: it has 1 C-O bond and 2 C-H bonds.'});grid('ethanal-xh',Al,AlB,{t:'ethanal|2 C\u2013O, 1 C\u2013H',h:[[1]],a:'Expanded structure of ethanal. The carbon that changes is shaded: its C=O counts as 2 C-O bonds, and it has 1 C-H bond.'});grid('acetic-xh',Ac,AcB,{t:'acetic acid|3 C\u2013O, 0 C\u2013H',h:[[1]],a:'Expanded structure of acetic acid. The carbon that changes is shaded: C=O plus C-OH count as 3 C-O bonds, and it has no C-H bond.'});
const IB='CC(C)CC1=CC=C(C(C)C(=O)O)C=C1',IBa='a benzene ring with a (CH3)2CHCH2 group on one carbon and a CH(CH3)COOH group on the carbon directly across the ring';
mol('ibuprofen','CC(C)CC1=CC=C(C(C)C(=O)O)C=C1',{t:'ibuprofen',a:'Skeletal structure of ibuprofen: '+IBa+'.'});
mol('ibuprofen-c',IB,{t:'ibuprofen:|1 chiral carbon',h:[[8]],a:'Ibuprofen with its one chiral carbon shaded: the carbon next to the COOH, which holds H, CH3, COOH and the ring.'});
const CP={0:[-2.6,.5],1:[-1.73,0],2:[-1.73,-1],3:[-.87,.5],4:[0,0],5:[0,-1],6:[0,1],7:[-.87,1.5],8:[.87,1.5],9:[.87,.5],10:[1.73,0],11:[1.73,-1],12:[2.6,.5]},CI='OC(=O)CC(O)(C(=O)O)CC(=O)O';
mol('citric-acid',CI,{t:'citric acid',pos:CP,a:'Skeletal structure of citric acid: a central carbon with an OH, a COOH and two CH2COOH groups.'});
mol('citric-acid-c',CI,{t:'citric acid:|two identical arms, 0 chiral carbons',pos:CP,h:[[0,1,2,3],[9,10,11,12]],a:'Citric acid with its two identical CH2COOH arms shaded. The central carbon holds both, so it is not chiral.'});
fischer('fischer-W','RR',{t:'W'});fischer('fischer-X','LL',{t:'X'});fischer('fischer-Y','LR',{t:'Y'});fischer('fischer-Z','RL',{t:'Z'});fischer('fischer-V','RR',{t:'the projection in (c)',nm:'the compound in part (c)'});
fischer('fischer-Wh','RR',{t:'W',nm:'W',hc:[2,3],x:'Both OH groups are shaded.'});fischer('fischer-Xh','LL',{t:'X',nm:'X',hc:[2,3],x:'Both OH groups are shaded.'});fischer('fischer-Yh','LR',{t:'Y',nm:'Y',hc:[2,3],x:'Both OH groups are shaded.'});fischer('fischer-Zh','RL',{t:'Z',nm:'Z',hc:[2,3],x:'Both OH groups are shaded.'});
/* ---------- answers to the "Write ..." questions and 6.70 ---------- */
function equil(name,top,alt){const w=80,c=INK;write(name,0,0,w,44,(top?`<text x="${w/2}" y="15" text-anchor="middle" font-size="15.5" font-weight="800" ${FONT} fill="${NUM}">${top}</text>`:'')+line({x:7,y:25},{x:72,y:25},2.4)+`<path d="M60 17.5 L73 25 L60 25 Z" fill="${c}"/>`+line({x:8,y:32},{x:73,y:32},2.4)+`<path d="M20 39.5 L7 32 L20 32 Z" fill="${c}"/>`,alt,S)}
equil('arrow-equil','','Equilibrium arrows.');equil('arrow-equil-acid',HP,'Equilibrium arrows with H+ written over them.');arrow('arrow-KOH','KOH','','Reaction arrow with KOH written over it.');
arrow('arrow-H3PO4','H<tspan dy="4" font-size="13">3</tspan><tspan dy="-4">PO</tspan><tspan dy="4" font-size="13">4</tspan>','','Reaction arrow with H3PO4 written over it.');
mol('cyclopentene','C1=CCCC1',{t:'cyclopentene',h:[[0,1]],a:'Skeletal structure of cyclopentene: a five-membered ring with one C=C, shaded.'});mol('cyclopentanol','OC1CCCC1',{t:'cyclopentanol',h:[[0]],a:'Skeletal structure of cyclopentanol: a five-membered ring with one OH, shaded.'});
mol('methanethiol-2','CS',{t:'2 methanethiol',nm:'methanethiol (two molecules)'});mol('dimethyl-disulfide','CSSC',{t:'dimethyl disulfide',h:[[1,2]],a:'Skeletal structure of dimethyl disulfide, CH3-S-S-CH3. The S-S bond is shaded.'});
mol('4-methylphenol','OC1=CC=C(C)C=C1',{t:'4-methylphenol'});mol('4-methylphenoxide','[O-]C1=CC=C(C)C=C1',{t:'4-methylphenoxide ion',h:[[0]],x:'The O with the negative charge is shaded.'});
mol('sodium-2-chlorophenoxide','[O-]C1=CC=CC=C1Cl',{t:'(b) sodium|2-chlorophenoxide',nm:'sodium 2-chlorophenoxide',na:1});mol('sodium-ethanethiolate','CC[S-]',{t:'(c) sodium ethanethiolate',nm:'sodium ethanethiolate',na:1});
mol('ethanethiol-2','CCS',{t:'2 ethanethiol',nm:'ethanethiol (two molecules)'});mol('diethyl-disulfide','CCSSCC',{t:'diethyl disulfide',h:[[2,3]],a:'Skeletal structure of diethyl disulfide, CH3CH2-S-S-CH2CH3. The S-S bond is shaded.'});
mol('sodium-phenoxide','[O-]C1=CC=CC=C1',{t:'sodium phenoxide',na:1,h:[[0]],x:'The O that lost its H is shaded.'});
mol('1-propanethiol-2','CCCS',{t:'1-propanethiol|(two molecules)',nm:'1-propanethiol (two molecules)'});mol('dipropyl-disulfide','CCCSSCCC',{t:'the disulfide',h:[[3,4]],a:'Skeletal structure of the disulfide CH3CH2CH2-S-S-CH2CH2CH3. The S-S bond is shaded.'});
mol('methanal','C=O',{t:'methanal|(formaldehyde)',nm:'methanal (formaldehyde)'});grid('methanoic-acid',[['C',0,0],['O',0,-1],['H',-1,0],['O',1,0],['H',2,0]],[[0,1,2],[0,2],[0,3],[3,4]],{t:'methanoic acid|(formic acid)',a:'Structure of methanoic acid (formic acid), HCOOH, with every bond drawn: one C bonded to H, to OH and by a double bond to O.'});
mol('3-methyl-2-pentanol','CC(O)C(C)CC',{t:'(a) 3-methyl-2-pentanol',n:{0:'1',1:'2',3:'3',5:'4',6:'5'},x:'The OH is on C2 and the CH3 is on C3.'});mol('2-ethoxypropane','CC(OCC)C',{t:'(b) 2-ethoxypropane',n:{0:'1',1:'2',5:'3'},h:[[2,3,4]],x:'The ethoxy group on C2 is shaded.'});
mol('3-chloro-1-butanethiol','SCCC(Cl)C',{t:'(c) 3-chloro-1-butanethiol',n:{1:'1',2:'2',3:'3',5:'4'},x:'The SH is on C1 and the Cl is on C3.'});mol('3-methyl-1-pentanol','OCCC(C)CC',{t:'(d) 3-methyl-1-pentanol',n:{1:'1',2:'2',3:'3',5:'4',6:'5'},x:'The OH is on C1 and the CH3 is on C3.'});
mol('hexanoic-acid','CCCCCC(=O)O',{t:'(a) hexanoic acid',h:[[5,6,7]],x:'The COOH group is shaded.'});mol('2-methylbutanoic-acid','CCC(C)C(=O)O',{t:'(c) 2-methylbutanoic acid',h:[[4,5,6]],x:'The COOH group is shaded.'});
mol('bromomethylhexanoic','CC(C)C(Br)CCC(=O)O',{t:'4-bromo-5-methylhexanoic acid',n:{7:'1',6:'2',5:'3',3:'4',1:'5',0:'6'},x:'COOH is C1, Br is on C4 and the CH3 is on C5.'});
mol('methyl-butanoate-cut','CCCC(=O)OC',{t:'methyl butanoate',cut:[[3,5]],h:[[5,6]],x:'A dashed line marks the bond that breaks, between the C=O carbon and the single-bonded O. The side that becomes methanol is shaded.'});mol('butanoic-acid','CCCC(=O)O',{t:'butanoic acid'});mol('methanol-hl','CO',{t:'methanol',h:[[0,1]],x:'The whole molecule is shaded: it came from the shaded side of the ester.'});
mol('ethyl-propanoate-cut','CCC(=O)OCC',{t:'ethyl propanoate',cut:[[2,4]],h:[[4,5,6]],x:'A dashed line marks the bond that breaks, between the C=O carbon and the single-bonded O. The side that becomes ethanol is shaded.'});mol('sodium-propanoate','CCC(=O)[O-]',{t:'sodium propanoate',na:1});
mol('aspirin-g','OC(=O)C1=CC=CC=C1OC(C)=O',{t:'aspirin',pos:[[.87,-2.5],[0,-2],[-.87,-2.5],[0,-1],[.87,-.5],[.87,.5],[0,1],[-.87,.5],[-.87,-.5],[-1.73,-1],[-2.6,-.5],[-3.46,-1],[-2.6,.5]],h:[[0,1,2],[9,10,12]],a:'Skeletal structure of aspirin: a benzene ring with a COOH group on one carbon and an ester, OC(=O)CH3, on the next. The COOH group and the ester group are each shaded.'});
mol('salicylic-acid','OC(=O)C1=CC=CC=C1O',{t:'salicylic acid',h:[[9]],a:'Skeletal structure of salicylic acid: a benzene ring with a COOH group on one carbon and an OH on the next. The OH, where the ester used to be, is shaded.'});
mol('glycerol-plain','OCC(O)CO',{t:'glycerol'});mol('sodium-butanoate-3','CCCC(=O)[O-]',{t:'3 sodium butanoate',nm:'sodium butanoate (three form)',na:1});
mol('benzoic-acid','C1=CC=CC=C1C(=O)O',{t:'benzoic acid',a:'Skeletal structure of benzoic acid: a benzene ring with a COOH group.'});
mol('potassium-benzoate','C1=CC=CC=C1C(=O)[O-]',{t:'potassium benzoate',k:1,h:[[6,7,8]],a:'Skeletal structure of potassium benzoate: a benzene ring with a COO- group (shaded) and a potassium ion, K+, beside the negative oxygen.'});
mol('sodium-benzoate','C1=CC=CC=C1C(=O)[O-]',{t:'sodium benzoate',na:1,h:[[6,7,8]],a:'Skeletal structure of sodium benzoate: a benzene ring with a COO- group (shaded) and a sodium ion, Na+, beside the negative oxygen.'});
mol('propanoic-acid','CCC(=O)O',{t:'propanoic acid'});mol('butyl-propanoate','CCC(=O)OCCCC',{t:'butyl propanoate',h:[[2,3,4]],x:'The ester group is shaded.'});mol('sodium-propanoate-hl','CCC(=O)[O-]',{t:'sodium propanoate',na:1,h:[[2,3,4]],x:'The COO- group is shaded.'});
grid('formic-acid',[['C',0,0],['O',0,-1],['H',-1,0],['O',1,0],['H',2,0]],[[0,1,2],[0,2],[0,3],[3,4]],{t:'formic acid',a:'Structure of formic acid, HCOOH, with every bond drawn: one C bonded to H, to OH and by a double bond to O.'});grid('potassium-formate',[['C',0,0],['O',0,-1],['H',-1,0],['O',1,0,-1],['K',2.15,0,1]],[[0,1,2],[0,2],[0,3]],{t:'potassium formate',h:[[0,1,3]],a:'Structure of potassium formate: one C bonded to H, by a double bond to O and to an O with a negative charge, with a potassium ion, K+, beside it. The COO- group is shaded.'});
mol('butanoate-ion','CCCC(=O)[O-]',{t:'butanoate ion',h:[[3,4,5]],x:'The COO- group is shaded.'});mol('acetate-ion','CC(=O)[O-]',{t:'acetate ion',h:[[1,2,3]],x:'The COO- group is shaded.'});
mol('lactic-acid-p','CC(O)C(=O)O',{t:'lactic acid'});mol('lactate-ion','CC(O)C(=O)[O-]',{t:'lactate ion',h:[[3,4,5]],x:'The COO- group is shaded.'});
mol('flavor-g','CC(O)CC(=O)OCC=C',{t:'(a) three groups shaded',h:[[2],[4,5,6],[8,9]],a:'Skeletal structure of CH3CH(OH)CH2COOCH2CH=CH2 with three groups shaded: the OH of the 2 degree alcohol, the ester and the C=C.'});
mol('3-hydroxybutanoic-acid','CC(O)CC(=O)O',{t:'(b) 3-hydroxybutanoic|acid',nm:'3-hydroxybutanoic acid'});mol('allyl-alcohol','OCC=C',{t:'(b), (c)|2-propen-1-ol',nm:'2-propen-1-ol'});mol('sodium-3-hydroxybutanoate','CC(O)CC(=O)[O-]',{t:'(c) sodium|3-hydroxybutanoate',nm:'sodium 3-hydroxybutanoate',na:1});

/* Figure 5.5.6 without the labels that answer part (a) of the example: a copy of figures/batchFB/four-stereoisomers.svg */
{let s=fs.readFileSync(path.join(clone,'figures/batchFB/four-stereoisomers.svg'),'utf8');const cut=(a,b)=>{if(s.split(a).length!==2)throw Error('Figure 5.5.6 changed: '+a);s=s.replace(a,b)};
 cut('L (mirror of Y)','L');cut('<line x1="617" y1="30" x2="617" y2="250" stroke="#9aa5ad" stroke-width="2" stroke-dasharray="8 6"/>','');cut('<text x="617" y="20" font-size="12" fill="#6b7a85">mirror</text>','');
 cut('; Y and Z are enantiomers. W and Y differ at only one carbon and are not mirror images, so they are diastereomers, as are W and Z, X and Y, and X and Z.','.');cut('; X is the mirror image of W, so W and X are enantiomers.','.');
 fs.writeFileSync(path.join(out,'four-stereoisomers.svg'),PF.fixSvg(s))}
mol('ald-q','CCC(C)C=O',{t:'(a)',a:'Skeletal structure of compound (a), CH3CH2CH(CH3)CHO.'});mol('ket-q','CCC(=O)CCC',{t:'(b)',a:'Skeletal structure of compound (b), CH3CH2COCH2CH2CH3.'});
mol('2-methylbutanal-n','CCC(C)C=O',{t:'(a) 2-methylbutanal',n:{4:'1',2:'2',1:'3',0:'4'},h:[[4,5]],x:'The CHO carbon, shaded, is C1 and the CH3 is on C2.'});
mol('3-hexanone-n','CCC(=O)CCC',{t:'(b) 3-hexanone',n:{0:'1',1:'2',2:'3',4:'4',5:'5',6:'6'},h:[[2,3]],x:'The C=O, shaded, is C3.'});
mol('propanal','CCC=O',{t:'propanal'});mol('propanone','CC(=O)C',{t:'propanone (acetone)'});
mol('1-propanol-hl','CCCO',{t:'1-propanol (1\u00b0)',nm:'1-propanol, a 1-degree alcohol',h:[[3]],x:'The OH is shaded.'});mol('2-propanol-hl','CC(O)C',{t:'2-propanol (2\u00b0)',nm:'2-propanol, a 2-degree alcohol',h:[[2]],x:'The OH is shaded.'});
mol('ethanal','CC=O',{t:'ethanal'});mol('methanol','CO',{t:'methanol'});
mol('me-hemiacetal','CC(O)OC',{t:'hemiacetal',h:[[1,2,3]],a:'Skeletal structure of the hemiacetal CH3CH(OH)OCH3. The old C=O carbon is shaded with its OH and its OCH3 oxygen.'});
mol('me-acetal','CC(OC)OC',{t:'acetal',h:[[1,2,4]],a:'Skeletal structure of the acetal CH3CH(OCH3)2. The old C=O carbon is shaded with its two OCH3 oxygens.'});
mol('3-pentanol','CCC(O)CC',{t:'3-pentanol'});
cross('x-2-propanol',['OH','CH3','H','CH3'],{t:'2-propanol: not chiral|(two methyl groups)',h:[[2],[4]],a:'The OH carbon of 2-propanol with its four groups: OH, H, CH3 and CH3. The two identical CH3 groups are shaded. Not chiral.'});
cross('x-2-butanol',['OH','CH2CH3','H','CH3'],{t:'2-butanol: chiral|(four different groups)',h:[[0]],a:'The OH carbon of 2-butanol with its four groups: OH, H, CH3 and CH2CH3. All four are different. The chiral carbon is shaded.'});
cross('x-3-pentanol',['OH','CH2CH3','H','CH2CH3'],{t:'3-pentanol: not chiral|(two ethyl groups)',h:[[2],[4]],a:'The OH carbon of 3-pentanol with its four groups: OH, H, CH2CH3 and CH2CH3. The two identical CH2CH3 groups are shaded. Not chiral.'});
fischer('glyceraldehyde-q','L',{t:'glyceraldehyde',nm:'glyceraldehyde'});fischer('L-glyceraldehyde','L',{t:'L-glyceraldehyde',nm:'L-glyceraldehyde',hc:[2],x:'The OH is shaded.'});fischer('D-glyceraldehyde','R',{t:'D-glyceraldehyde',nm:'D-glyceraldehyde',hc:[2],x:'The OH is shaded.'});
mol('4-hydroxy-2-pentanone-n','CC(=O)CC(O)C',{t:'(a) 4-hydroxy-2-pentanone',n:{0:'1',1:'2',3:'3',4:'4',6:'5'},h:[[1,2]],x:'The carbons are numbered: C=O (shaded, the suffix group) on C2, OH on C4.'});
mol('3-oxobutanal-n','O=CCC(=O)C',{t:'(b) 3-oxobutanal',n:{1:'1',2:'2',3:'3',5:'4'},h:[[0,1]],a:'Skeletal structure of 3-oxobutanal with the carbons numbered: CHO (shaded, the suffix group) is C1 and the ketone C=O is C3.'});
mol('butanal-hemiacetal','CCCC(O)OC',{t:'hemiacetal|(after one methanol)',h:[[3,4,5]],a:'Skeletal structure of the hemiacetal CH3CH2CH2CH(OH)OCH3. The old C=O carbon, its OH and its OCH3 oxygen are shaded.'});
mol('butanal-acetal','CCCC(OC)OC',{t:'acetal|(after two methanols)',h:[[3,4,6]],a:'Skeletal structure of the acetal CH3CH2CH2CH(OCH3)2. The old C=O carbon and its two OCH3 oxygens are shaded.'});
/* answers, Chapter 5 */
mol('bromoiodoheptanal','CCC(Br)CC(I)CC=O',{t:'(a) 5-bromo-3-iodoheptanal',n:{8:'1',7:'2',5:'3',4:'4',2:'5',1:'6',0:'7'},x:'CHO is C1, I is on C3 and Br is on C5.'});
mol('bromoethylheptanone','CC(=O)CC(CC)C(Br)CC',{t:'(b) 5-bromo-4-ethyl-2-heptanone',n:{0:'1',1:'2',3:'3',4:'4',7:'5',9:'6',10:'7'},a:'Skeletal structure of 5-bromo-4-ethyl-2-heptanone, CH3COCH2CH(CH2CH3)CHBrCH2CH3. The C=O is C2, the ethyl group is on C4 and Br is on C5.'});
mol('propanal-diethyl-acetal','CCC(OCC)OCC',{h:[[2,3,6]],a:'Skeletal structure of the acetal CH3CH2CH(OCH2CH3)2. The old C=O carbon and its two single-bonded oxygens are shaded.'});
mol('butanone-hemiacetal','CC(O)(OC)CC',{t:'hemiacetal',h:[[1,2,3]],a:'Skeletal structure of the hemiacetal CH3C(OH)(OCH3)CH2CH3. The old C=O carbon, its OH and its OCH3 oxygen are shaded.'});
mol('butanone-acetal','CC(OC)(OC)CC',{t:'acetal',h:[[1,2,4]],a:'Skeletal structure of the acetal CH3C(OCH3)2CH2CH3. The old C=O carbon and its two OCH3 oxygens are shaded.'});
fischer('fischer-enantiomer','RL',{t:'the enantiomer (L)',nm:'the enantiomer'});
mol('et-hemiacetal','CC(O)OCC',{t:'hemiacetal',h:[[1,2,3]],a:'Skeletal structure of the hemiacetal CH3CH(OH)OCH2CH3. The old C=O carbon, its OH and its OCH2CH3 oxygen are shaded.'});
mol('3-methylbutanal-n','CC(C)CC=O',{t:'3-methylbutanal',n:{4:'1',3:'2',1:'3',0:'4'},x:'CHO is C1 and the CH3 is on C3.'});
/* ---------- Chapter 6 ---------- */
mol('4-chlorobutanoic-q','ClCCCC(=O)O',{t:'(1)',a:'Skeletal structure of compound 1, ClCH2CH2CH2COOH.'});
mol('3-chloropropanoic-n','ClCCC(=O)O',{t:'\u03b2-chloropropionic acid',n:{2:'\u03b1',1:'\u03b2'},h:[[0]],a:'Skeletal structure of beta-chloropropionic acid, ClCH2CH2COOH. The carbon next to the COOH is labeled alpha and the one after that is labeled beta. The Cl on the beta carbon is shaded.'});
mol('3-methyl-1-butanol','CC(C)CCO',{t:'3-methyl-1-butanol'});mol('3-methylbutanal-hl','CC(C)CC=O',{t:'3-methylbutanal',h:[[4,5]],x:'The aldehyde C=O is shaded.'});mol('3-methylbutanoic-hl','CC(C)CC(=O)O',{t:'3-methylbutanoic acid',h:[[4,5,6]],x:'The COOH group is shaded.'});
mol('methyl-formate','COC=O',{t:'methyl formate',a:'Skeletal structure of methyl formate, HCOOCH3.'});
mol('bpa1','COC=O',{t:'1. methyl formate, 32 \u00b0C',h:[[1,2,3]],a:'Skeletal structure of methyl formate, HCOOCH3. The ester group is shaded; there is no O-H. Lowest boiling point.'});mol('bpa2','CCCO',{t:'2. 1-propanol, 97 \u00b0C',nm:'1-propanol',h:[[3]],x:'One O-H group, shaded.'});mol('bpa3','CC(=O)O',{t:'3. acetic acid, 118 \u00b0C',nm:'acetic acid',h:[[1,2,3]],x:'The COOH group, with a C=O and an O-H, is shaded. Highest boiling point.'});
mol('propionic-acid','CCC(=O)O',{t:'propionic acid'});mol('propionate','CCC(=O)[O-]',{t:'propionate ion',h:[[2,3,4]],x:'The COO- group is shaded.'});mol('sodium-propionate','CCC(=O)[O-]',{t:'sodium propionate',na:1,h:[[2,3,4]],x:'The COO- group is shaded.'});
mol('decanoic-acid','CCCCCCCCCC(=O)O',{t:'decanoic acid',bl:30});mol('sodium-decanoate','CCCCCCCCCC(=O)[O-]',{t:'sodium decanoate',na:1,h:[[9,10,11]],x:'The COO- group is shaded.',bl:30});
mol('ester-a','CCCC(=O)OCC',{t:'(a)',a:'Skeletal structure of ester (a), CH3CH2CH2COOCH2CH3.'});
const SA='A benzene ring carrying a COOCH3 group on one carbon and an OH on the carbon next to it.',SAL='OC1=CC=CC=C1C(=O)OC';
mol('ester-b',SAL,{t:'(b)',a:SA});
mol('ethyl-butanoate-n','CCCC(=O)OCC',{t:'(a) ethyl butanoate',n:{3:'1',2:'2',1:'3',0:'4'},h:[[6,7]],x:'The four carbons of the acid part are numbered from the C=O. The ethyl group on the single-bonded O is shaded.'});
mol('methyl-salicylate-n',SAL,{t:'(b) methyl 2-hydroxybenzoate|(methyl salicylate)',n:{6:'1',1:'2'},h:[[10]],dir:{6:10,1:-35},a:SA+' Ring carbon C1 holds the ester and C2 holds the OH. The methyl group on the single-bonded O is shaded.'});
mol('chloroester-q','CC(C)CC(=O)OCCCl',{t:'(a)',a:'Skeletal structure of ester (a), CH3CH(CH3)CH2COOCH2CH2Cl.'});
mol('chloroester-n','CC(C)CC(=O)OCCCl',{t:'(a) 2-chloroethyl 3-methylbutanoate',n:{4:'1',3:'2',1:'3',0:'4',7:'1',8:'2'},h:[[7,8,9]],x:'The acid part is numbered 1 to 4 from the C=O, with a CH3 on C3. The 2-chloroethyl group is shaded and numbered 1, 2 from the O, with Cl on C2.'});
mol('oxoester-n','CC(=O)CC(=O)OC(C)C',{t:'(b) 1-methylethyl 3-oxobutanoate',n:{4:'1',3:'2',1:'3',0:'4'},h:[[7,8,9]],a:'Skeletal structure of 1-methylethyl 3-oxobutanoate, CH3COCH2COOCH(CH3)2. The acid part is numbered 1 to 4 from the ester C=O, with a ketone C=O on C3. The 1-methylethyl group is shaded.'});
mol('pentanoic-acid','CCCCC(=O)O',{t:'pentanoic acid'});mol('3-methylbutanoic-acid','CC(C)CC(=O)O',{t:'3-methylbutanoic acid'});mol('methyl-butanoate','CCCC(=O)OC',{t:'methyl butanoate'});mol('ethyl-propanoate','CCC(=O)OCC',{fy:1,t:'ethyl propanoate'});
const mp=[[0,0],[.87,.5],[1.73,0],[1.73,-1],[2.6,.5],[3.46,0]],mq=[[0,0],[.87,.5],[1.73,0],[1.73,-1],[2.6,.5],[3.46,0]];
mol('mp-1','CCC(=O)OC',{t:'(d) first formula',pos:mp,a:'Skeletal structure drawn as written for the first formula in (d), CH3CH2COOCH3.'});
mol('mp-2','COC(=O)CC',{t:'(d) second formula',pos:mq,a:'Skeletal structure drawn as written for the second formula in (d), CH3OOCCH2CH3.'});
mol('iso-a1','CCCCC(=O)O',{t:'(a) straight chain',h:[[0,1,2,3,4]],a:'Pentanoic acid with its unbranched five-carbon chain shaded.'});mol('iso-a2','CC(C)CC(=O)O',{t:'(a) branched chain',h:[[0,1,2,3,4]],a:'3-Methylbutanoic acid with its branched five-carbon skeleton shaded.'});
mol('iso-b1','CCCC(=O)OC',{t:'(b) methyl butanoate',h:[[3,4,5]],a:'Methyl butanoate with its ester group shaded: four carbons on the C=O side and one on the O.'});mol('iso-b2','CCC(=O)OCC',{fy:1,t:'(b), (c) ethyl propanoate',h:[[2,3,4]],a:'Ethyl propanoate with its ester group shaded: three carbons on the C=O side and two on the O.'});
mol('iso-c','CCCCC(=O)O',{t:'(c) pentanoic acid',h:[[4,5,6]],a:'Pentanoic acid with its COOH group shaded.'});
mol('ethyl-butyrate','CCCC(=O)OCC',{t:'ethyl butyrate'});mol('methyl-benzoate','C1=CC=CC=C1C(=O)OC',{t:'methyl benzoate',x:'A benzene ring attached to the C=O of a COOCH3 group.'});
const TA='CC(=O)OCC(OC(=O)C)COC(=O)C',TAa='Skeletal structure of triacetin: a three-carbon glycerol backbone with an acetate ester, OC(=O)CH3, on each carbon.';
mol('triacetin',TA,{t:'triacetin',a:TAa});mol('triacetin-cut',TA,{t:'cut here, three times',cut:[[1,3],[7,6],[12,11]],h:[[3,4,5,6,10,11]],a:TAa+' The glycerol part, with its three oxygens, is shaded. A dashed line marks the three bonds that break, each between a C=O carbon and the oxygen next to it.'});
mol('tributyrin','CCCC(=O)OCC(OC(=O)CCC)COC(=O)CCC',{t:'tributyrin',a:'Skeletal structure of tributyrin: a three-carbon glycerol backbone with a butanoate ester, OC(=O)CH2CH2CH3, on each carbon.'});
mol('glycerol','OCC(O)CO',{t:'glycerol',h:[[0,1,2,3,4,5]],x:'The whole molecule is shaded, like the glycerol part of triacetin.'});mol('acetic-3','CC(=O)O',{t:'(a) 3 acetic acid',nm:'acetic acid (three molecules form)'});mol('acetate-3na','CC(=O)[O-]',{t:'(b) 3 sodium acetate',nm:'sodium acetate (three form)',na:1});mol('acetate-3','CC(=O)[O-]',{t:'(c) 3 acetate ions',nm:'the acetate ion (three form)'});
mol('acid-q','CC(C)CC(=O)O',{a:'Skeletal structure of CH3CH(CH3)CH2COOH.'});
mol('3-methylbutanoic-n','CC(C)CC(=O)O',{t:'3-methylbutanoic acid',n:{4:'1',3:'2',1:'3',0:'4'},h:[[4,5,6]],x:'The COOH carbon, shaded, is C1 and the CH3 is on C3.'});
mol('sodium-3-methylbutanoate','CC(C)CC(=O)[O-]',{t:'sodium 3-methylbutanoate',na:1,h:[[4,5,6]],x:'The COO- group is shaded.'});
mol('pentyl-ethanoate-hl','CC(=O)OCCCCC',{t:'pentyl ethanoate',h:[[4,5,6,7,8]],x:'The pentyl group, from the alcohol, is shaded.'});
mol('ethyl-butanoate','CCCC(=O)OCC',{t:'ethyl butanoate'});
mol('ethyl-butanoate-cut','CCCC(=O)OCC',{t:'split here',cut:[[3,5]],h:[[5,6,7]],a:'Ethyl butanoate with a dashed line through the bond between the C=O carbon and the single-bonded O. The OCH2CH3 side, which becomes the alcohol, is shaded.'});
mol('sodium-butanoate','CCCC(=O)[O-]',{t:'sodium butanoate',na:1});mol('ethanol-hl','CCO',{t:'ethanol',h:[[0,1,2]],x:'The whole molecule is shaded: it came from the shaded side of the ester.'});
mol('subacid-q','CC(Cl)CC(=O)CC(=O)O',{a:'Skeletal structure of CH3CH(Cl)CH2C(=O)CH2COOH.'});
mol('5-chloro-3-oxohexanoic-n','CC(Cl)CC(=O)CC(=O)O',{t:'5-chloro-3-oxohexanoic acid',n:{7:'1',6:'2',4:'3',3:'4',1:'5',0:'6'},h:[[7,8,9]],a:'Skeletal structure of 5-chloro-3-oxohexanoic acid with the carbons numbered: COOH (shaded) is C1, the ketone C=O is C3 and Cl is on C5.'});
mol('3-hydroxy-4-methoxybutanoic-n','COCC(O)CC(=O)O',{t:'3-hydroxy-4-methoxybutanoic acid',n:{6:'1',5:'2',3:'3',2:'4'},h:[[6,7,8]],a:'Skeletal structure of 3-hydroxy-4-methoxybutanoic acid, CH3OCH2CH(OH)CH2COOH, with the carbons numbered: COOH (shaded) is C1, OH is on C3 and OCH3 is on C4.'});
mol('ibuprofen-acid',IB,{t:'ibuprofen (R\u2013COOH)',h:[[10,11,12]],a:'Skeletal structure of ibuprofen: '+IBa+'. The COOH group is shaded; the rest of the molecule is R.'});
mol('ibuprofen-salt','CC(C)CC1=CC=C(C(C)C(=O)[O-])C=C1',{t:'the sodium salt',na:1,h:[[10,11,12]],a:'The sodium salt of ibuprofen: the same molecule with COO- (shaded) in place of COOH, and a sodium ion, Na+, beside the negative oxygen.'});
/* answers, Chapter 6 */
mol('phenyl-pentanoate','CCCCC(=O)OC1=CC=CC=C1',{t:'phenyl pentanoate',n:{4:'1',3:'2',2:'3',1:'4',0:'5'},x:'A five-carbon acid part, numbered from the C=O, with a benzene ring on the single-bonded oxygen.',pos:{0:[-.87,.5-1],1:[0,0],2:[.87,-.5],3:[1.73,0],4:[2.6,-.5],5:[2.6,-1.5],6:[3.46,0],7:[4.33,-.5],8:[5.2,0],9:[6.06,-.5],10:[6.06,-1.5],11:[5.2,-2],12:[4.33,-1.5]},s:1.12});
mol('methyl-butanoate-a','CCCC(=O)OC',{t:'methyl butanoate',h:[[3,4,5]],x:'The ester group is shaded.'});mol('propyl-propanoate','CCC(=O)OCCC',{fy:1,t:'propyl propanoate',h:[[2,3,4]],x:'The ester group is shaded.'});
mol('pentyl-methanoate','O=COCCCCC',{t:'pentyl methanoate',h:[[0,1,2]],a:'Skeletal structure of pentyl methanoate, HCOOCH2CH2CH2CH2CH3. The ester group is shaded.'});mol('propyl-benzoate','C1=CC=CC=C1C(=O)OCCC',{t:'propyl benzoate',h:[[6,7,8]],a:'Skeletal structure of propyl benzoate: a benzene ring attached to the C=O of a COOCH2CH2CH3 group. The ester group is shaded.'});
mol('lactic-acid','CC(O)C(=O)O',{t:'lactic acid|(2-hydroxypropanoic acid)',nm:'lactic acid (2-hydroxypropanoic acid)',n:{3:'1',1:'2',0:'3'},x:'The OH is on C2.'});
mol('ethyl-butanoate-hl','CCCC(=O)OCC',{t:'ethyl butanoate',h:[[3,4,5]],x:'The ester group is shaded.'});
mol('benzocaine','NC1=CC=C(C(=O)OCC)C=C1',{t:'benzocaine: ester shaded',h:[[5,6,7]],a:'Skeletal structure of benzocaine: a benzene ring with NH2 on one carbon and COOCH2CH3 on the carbon directly across the ring. The ester group is shaded.'});
mol('3-bromobenzoic-acid','OC(=O)C1=CC=CC(Br)=C1',{t:'(a) 3-bromobenzoic acid',n:{3:'1',9:'2',7:'3'},a:'Skeletal structure of 3-bromobenzoic acid: a benzene ring with COOH on C1 and Br on C3.'});
mol('ethyl-4-hydroxybutanoate','OCCCC(=O)OCC',{t:'(b) ethyl 4-hydroxybutanoate',n:{4:'1',3:'2',2:'3',1:'4'},a:'Skeletal structure of ethyl 4-hydroxybutanoate, HOCH2CH2CH2COOCH2CH3. The acid part is numbered from the C=O, with OH on C4.'});
mol('2-methylpropyl-methanoate','O=COCC(C)C',{t:'(c) 2-methylpropyl methanoate',a:'Skeletal structure of 2-methylpropyl methanoate, HCOOCH2CH(CH3)2.'});
mol('methyl-propanoate','CCC(=O)OC',{fy:1,t:'methyl propanoate',h:[[2,3,4]],x:'The ester group is shaded.'});
fs.writeFileSync(path.join(out,'..','figs.json'),JSON.stringify(FIG,null,0));fs.writeFileSync(path.join(out,'..','check.json'),JSON.stringify(CHECK));console.log(Object.keys(FIG).length,'figures; widest',Math.max(...Object.values(FIG).map(f=>f[0])));
