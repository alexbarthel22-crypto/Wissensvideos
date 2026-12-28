// 28.12. (Alex: Startzeit zu lang): teilt den Programmcode in zwei Pakete. Paket 1 = Karte und Erkunden (sofort),
// Paket 2 = alles, was nur über die Einstiege in EIN erreichbar ist (Fenster, Cappy, Spiele). Paket 2 lädt direkt nach Paket 1.
// Bis es da ist, stehen kleine Platzhalter bereit, die warten und dann den echten Aufruf nachholen.
// Aufruf: node teilen.cjs <code.js> <raus1> <raus2> [pruefen]
const fs=require('fs'),ac=require('acorn');const [,,q,r1,r2,pr]=process.argv,s=fs.readFileSync(q,'utf8');
const EIN=fs.readFileSync(__dirname+'/teilen.txt','utf8').split(/\s+/).filter(Boolean);
const t=ac.parse(s,{ecmaVersion:'latest'});
const kinder=(n,f)=>{for(const k in n){const v=n[k];if(k==='type')continue;if(Array.isArray(v))v.forEach(x=>x&&x.type&&f(x,k));else if(v&&v.type)f(v,k);}};
// Konstanten dürfen nur wandern, wenn beim Anlegen nichts ausgeführt wird
const still=n=>{if(/Function/.test(n.type))return true;if(n.type==='NewExpression'?!/^(Map|Set|WeakMap|WeakSet)$/.test(n.callee.name):/^(CallExpression|TaggedTemplateExpression|AssignmentExpression|UpdateExpression|AwaitExpression|ClassExpression|MemberExpression|SpreadElement)$/.test(n.type))return false;let ok=true;kinder(n,x=>{if(ok&&!still(x))ok=false;});return ok;};
const namen=p=>!p?[]:p.type==='Identifier'?[p.name]:p.type==='ObjectPattern'?p.properties.flatMap(x=>namen(x.value||x.argument)):p.type==='ArrayPattern'?p.elements.flatMap(namen):p.type==='AssignmentPattern'?namen(p.left):[];
const N=t.body.map(n=>{const c=s.slice(n.start,n.end),fn=n.type==='FunctionDeclaration',va=n.type==='VariableDeclaration';return{n,c,fn,d:fn?[n.id.name]:va?n.declarations.flatMap(x=>namen(x.id)):[],mv:fn||(va&&n.kind==='const'&&n.declarations.every(x=>x.id.type==='Identifier'&&x.init&&still(x.init))),w:new Set(c.match(/[A-Za-z_$][\w$]*/g)||[])};});
const by=new Map(),zahl=new Map();for(const n of N)for(const d of n.d){by.set(d,n);zahl.set(d,(zahl.get(d)||0)+1);}
for(const n of N)if(n.d.some(d=>zahl.get(d)>1))n.mv=false;
for(const m of s.matchAll(/(?<![\w$.])([A-Za-z_$][\w$]*)=(?:async )?function\b/g)){const n=by.get(m[1]);if(n&&n.fn)n.mv=false;}/* später umhüllte Funktionen bleiben in Paket 1 */
for(const f of['P2WARTE','P2DA','P2Q','nachLaden','artNach']){const n=by.get(f);if(n)n.mv=false;}
const E=new Set();for(const e of EIN){const n=by.get(e);if(!n||!n.fn||!n.mv){console.error('ACHTUNG – teilen.txt: '+e+' gibt es nicht (mehr) als einfache Funktion');continue;}E.add(n);}
const da=new Set(N.filter(n=>!n.mv)),st=[...da];while(st.length){const n=st.pop();for(const w of n.w){const x=by.get(w);if(x&&!da.has(x)&&!E.has(x)){da.add(x);st.push(x);}}}
const a=[],b=[];for(const n of N){if(n.d[0]==='ERFART'&&n.d.length===1){/* Erfolgsbilder: Paket 1 kennt nur die Namen */const o=n.n.declarations[0].init;a.push('const ERFART={'+o.properties.map(p=>s.slice(p.key.start,p.key.end)+":''").join(',')+'};');b.push('artNach('+s.slice(o.start,o.end)+');');}else(da.has(n)?a:b).push(n.c);}
// ruft Paket 1 die Einstiege nur so auf, dass der Rückgabewert egal ist?
if(pr){const eN=new Set([...E].map(n=>n.d[0]));const lauf=(n,pa)=>{if(n.type==='Identifier'&&eN.has(n.name)){const p=pa[pa.length-1];if(!(p.type==='FunctionDeclaration'&&p.id===n)&&!((p.type==='Property'&&p.key===n&&!p.shorthand)||(p.type==='MemberExpression'&&p.property===n&&!p.computed))){let i=pa.length-1,x=n,ok=false,g='';if(p.type==='CallExpression'&&p.callee===n){x=p;i--;for(;i>=0;i--){const y=pa[i];if((y.type==='ExpressionStatement'&&(x=y,1))||y.type==='AwaitExpression'||y.type==='UnaryExpression'){ok=true;break;}if((y.type==='LogicalExpression'&&y.right===x)||(y.type==='ConditionalExpression'&&y.test!==x)||y.type==='SequenceExpression'){x=y;continue;}g=y.type;break;}}else g='Verweis/'+p.type;if(ok&&pr==='danach')console.log(n.name,'>>',s.slice(n.start-50,n.start).replace(/\n/g,' '),'##',s.slice(x.end,x.end+110).replace(/\n/g,' '));if(!ok&&pr!=='danach')console.log(n.name,g,'|',s.slice(Math.max(0,n.start-60),n.end+45).replace(/\n/g,' '));}}
pa.push(n);kinder(n,x=>lauf(x,pa));pa.pop();};for(const n of N)if(da.has(n))lauf(n.n,[]);}
const stub=[...E].map(n=>{const f=n.d[0];return'function '+f+'(...a){return P2WARTE('+JSON.stringify(f)+',a);}';}).join('\n');
fs.writeFileSync(r1,a.join('\n')+'\n'+stub+'\n');fs.writeFileSync(r2,b.join('\n')+'\nP2DA();\n');
console.log('Paket 1',(a.join('').length/1024|0)+' KB, Paket 2',(b.join('').length/1024|0)+' KB,',b.length,'Teile,',E.size,'Einstiege');
