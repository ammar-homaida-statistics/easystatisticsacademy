/* Batch #120: when does adding a third variable Z to a regression of Y on X help, and when does it hurt?
   Three linear structures; every noise term is an independent standard normal variable:
     confounder  Z = u,            X = aZ + v,  Y = tX + bZ + w     (Z causes X and Y)
     mediator    X = v,            Z = aX + u,  Y = tX + bZ + w     (X acts on Y partly through Z)
     collider    X = v,            Y = tX + w,  Z = aX + bY + u     (X and Y both cause Z)
   Long-run least-squares slopes of X:
                 total effect   Y on X                 Y on X and Z
     confounder  t              t + ab/(a^2 + 1)       t
     mediator    t + ab         t + ab                 t
     collider    t              t                      (t - ab)/(b^2 + 1)
   The simulation draws complete data sets and fits both regressions by least squares.
   Pure math is exposed on window.esaAdjust before any DOM work. Bilingual-ready:
   a page may set data-locale="ar" on #esa-adj-lab and reuse the same element IDs. */
(function(){
"use strict";
function mulberry32(seed){
 let a=seed>>>0;
 return function(){a=(a+0x6D2B79F5)>>>0;let t=a;t=Math.imul(t^(t>>>15),t|1);t^=t+Math.imul(t^(t>>>7),t|61);return((t^(t>>>14))>>>0)/4294967296;};
}
function normalStream(seed){
 const u=mulberry32(seed);let spare=null;
 return function(){
  if(spare!==null){const s=spare;spare=null;return s;}
  let a;do{a=u();}while(a<=0);const b=u(),r=Math.sqrt(-2*Math.log(a));
  spare=r*Math.sin(2*Math.PI*b);return r*Math.cos(2*Math.PI*b);
 };
}
const ROLES=["confounder","mediator","collider"],REPS=1000,LIMIT=3,MINN=20,MAXN=500;
const DEFAULTS={role:"confounder",t:0.5,a:1,b:1,n:100,seed:120};
function valid(role,t,a,b,n,seed){
 return ROLES.includes(role)&&[t,a,b].every(v=>Number.isFinite(v)&&Math.abs(v)<=LIMIT)&&Number.isInteger(n)&&n>=MINN&&n<=MAXN&&Number.isInteger(seed)&&seed>=1&&seed<=999999;
}
function theory(role,t,a,b){
 if(role==="confounder")return {total:t,without:t+a*b/(a*a+1),with:t};
 if(role==="mediator")return {total:t+a*b,without:t+a*b,with:t};
 return {total:t,without:t,with:(t-a*b)/(b*b+1)};
}
function sample(role,t,a,b,n,z){
 const x=[],y=[],g=[];
 for(let i=0;i<n;i++){
  const u=z(),v=z(),w=z();let X,Y,Z;
  if(role==="confounder"){Z=u;X=a*Z+v;Y=t*X+b*Z+w;}
  else if(role==="mediator"){X=v;Z=a*X+u;Y=t*X+b*Z+w;}
  else{X=v;Y=t*X+w;Z=a*X+b*Y+u;}
  x.push(X);y.push(Y);g.push(Z);
 }
 return {x,y,z:g};
}
// Slope of x in y ~ x and in y ~ x + z, with an intercept in both models.
function slopes(x,y,z){
 const n=x.length;let mx=0,my=0,mz=0;for(let i=0;i<n;i++){mx+=x[i];my+=y[i];mz+=z[i];}mx/=n;my/=n;mz/=n;
 let xx=0,zz=0,xz=0,xy=0,zy=0;
 for(let i=0;i<n;i++){const p=x[i]-mx,q=y[i]-my,r=z[i]-mz;xx+=p*p;zz+=r*r;xz+=p*r;xy+=p*q;zy+=r*q;}
 return {without:xy/xx,with:(xy*zz-zy*xz)/(xx*zz-xz*xz)};
}
function simulate(role,t,a,b,n,seed,reps){
 if(!valid(role,t,a,b,n,seed))return null;
 const R=reps||REPS,s=normalStream(seed),A=[],B=[];let ma=0,mb=0;
 for(let r=0;r<R;r++){const d=sample(role,t,a,b,n,s),e=slopes(d.x,d.y,d.z);A.push(e.without);B.push(e.with);ma+=e.without;mb+=e.with;}
 return {reps:R,without:A,with:B,first:{without:A[0],with:B[0]},mean:{without:ma/R,with:mb/R}};
}
window.esaAdjust={mulberry32,normalStream,valid,theory,sample,slopes,simulate,ROLES,DEFAULTS,REPS};

const root=document.getElementById("esa-adj-lab");
if(!root)return;
const AR=root.dataset.locale==="ar";
const PATH={confounder:"Z → X, Z → Y, X → Y",mediator:"X → Z → Y, X → Y",collider:"X → Z, Y → Z, X → Y"};
const TX=AR?{
 invalid:"أدخل t وa وb بين −3 و3، وn عددًا صحيحًا بين 20 و500، وبذرة صحيحة من 1 إلى 999999.",
 rows:["الأثر الكلي الحقيقي","الميل في المدى البعيد","التحيز عن الأثر الكلي","العيّنة الأولى","متوسط 1000 عيّنة"],
 chart:"توزيع ميل X المقدَّر مع Z ومن دونه",truth:"الأثر الكلي",
 best:{with:"إدخال Z يعطي الأثر الكلي، وإغفاله يعطي نتيجة متحيزة.",without:"إغفال Z يعطي الأثر الكلي، وإدخاله يعطي نتيجة متحيزة.",both:"النموذجان يعطيان الأثر الكلي بهذه القيم."},
 updated:s=>"تم التحديث: "+s
}:{
 invalid:"Enter t, a and b from −3 to 3, a whole-number n from 20 to 500 and a whole-number seed from 1 to 999999.",
 rows:["True total effect","Long-run slope","Bias for the total effect","First sample","Mean of 1,000 samples"],
 chart:"Distribution of the estimated slope of X with and without Z",truth:"total effect",
 best:{with:"Including Z gives the total effect. Leaving it out gives a biased answer.",without:"Leaving Z out gives the total effect. Including it gives a biased answer.",both:"Both models give the total effect at these values."},
 updated:s=>"Updated: "+s
};
const $=id=>document.getElementById(id);
const role=$("esa-adj-role"),tIn=$("esa-adj-t"),aIn=$("esa-adj-a"),bIn=$("esa-adj-b"),nIn=$("esa-adj-n"),seedIn=$("esa-adj-seed"),path=$("esa-adj-path"),status=$("esa-adj-status"),body=$("esa-adj-table"),svg=$("esa-adj-chart");
const NS="http://www.w3.org/2000/svg";
const fmt=v=>v.toFixed(3).replace("-","−").replace(/^−(0\.0+)$/,"$1");
function el(tag,attrs,text){const e=document.createElementNS(NS,tag);for(const k in attrs)e.setAttribute(k,attrs[k]);if(text!==undefined)e.textContent=text;return e;}
function draw(s,total){
 const W=360,H=200,L=12,R=12,T=24,B=30,N=50,all=[...s.without,...s.with,total];
 let lo=Math.min(...all),hi=Math.max(...all);const pad=(hi-lo)*0.05||0.1;lo-=pad;hi+=pad;
 const X=v=>L+(v-lo)*(W-L-R)/(hi-lo),count=a=>{const c=Array(N).fill(0);for(const v of a)c[Math.min(N-1,Math.floor((v-lo)*N/(hi-lo)))]++;return c;};
 const ca=count(s.without),cb=count(s.with),top=Math.max(...ca,...cb),Y=c=>H-B-c*(H-T-B)/top;
 svg.replaceChildren();svg.appendChild(el("title",{},TX.chart));
 svg.appendChild(el("line",{x1:L,y1:H-B,x2:W-R,y2:H-B,stroke:"currentColor","stroke-opacity":".4"}));
 for(const [c,color,dash,key] of [[ca,"#2563eb","6 4","without"],[cb,"#b45309","","with"]]){
  let d="M"+X(lo).toFixed(1)+" "+Y(0).toFixed(1);
  c.forEach((v,i)=>{d+=" L"+X(lo+i*(hi-lo)/N).toFixed(1)+" "+Y(v).toFixed(1)+" L"+X(lo+(i+1)*(hi-lo)/N).toFixed(1)+" "+Y(v).toFixed(1);});
  const at={d:d+" L"+X(hi).toFixed(1)+" "+Y(0).toFixed(1),fill:"none",stroke:color,"stroke-width":"2","data-series":key};if(dash)at["stroke-dasharray"]=dash;svg.appendChild(el("path",at));
 }
 const x=X(total);svg.appendChild(el("line",{x1:x,x2:x,y1:T-6,y2:H-B,stroke:"currentColor","stroke-width":"1.6","data-series":"truth"}));
 svg.appendChild(el("text",{x:Math.min(W-50,Math.max(50,x)),y:12,"text-anchor":"middle","font-size":"11",fill:"currentColor"},TX.truth));
 [0.1,0.5,0.9].forEach(q=>{const v=lo+q*(hi-lo);svg.appendChild(el("text",{x:X(v),y:H-10,"text-anchor":"middle","font-size":"11",fill:"currentColor"},v.toFixed(2).replace("-","−")));});
}
function render(){
 const inputs=[tIn,aIn,bIn,nIn,seedIn],p=[role.value,...inputs.map(e=>Number(e.value))];
 body.replaceChildren();svg.replaceChildren();path.textContent=PATH[role.value]||"";
 const s=inputs.every(e=>e.value.trim())?simulate(...p):null;
 if(!s){status.textContent=TX.invalid;return;}
 const q=theory(...p.slice(0,4)),cells=[[q.total,q.total],[q.without,q.with],[q.without-q.total,q.with-q.total],[s.first.without,s.first.with],[s.mean.without,s.mean.with]];
 cells.forEach((c,i)=>{const tr=document.createElement("tr"),th=document.createElement("th");th.scope="row";th.textContent=TX.rows[i];if(AR)th.dir="rtl";tr.appendChild(th);
  for(const v of c){const td=document.createElement("td");td.textContent=fmt(v);tr.appendChild(td);}body.appendChild(tr);});
 draw(s,q.total);
 const w=Math.abs(q.with-q.total)<1e-12,o=Math.abs(q.without-q.total)<1e-12;
 status.textContent=TX.updated(TX.best[w&&o?"both":w?"with":"without"]);
}
[role,tIn,aIn,bIn,nIn,seedIn].forEach(e=>e.addEventListener("change",render));
$("esa-adj-new").addEventListener("click",()=>{seedIn.value=String(1+((Number(seedIn.value)||0)%999999));render();});
$("esa-adj-reset").addEventListener("click",()=>{role.value=DEFAULTS.role;tIn.value=String(DEFAULTS.t);aIn.value=String(DEFAULTS.a);bIn.value=String(DEFAULTS.b);nIn.value=String(DEFAULTS.n);seedIn.value=String(DEFAULTS.seed);render();});
render();
})();
