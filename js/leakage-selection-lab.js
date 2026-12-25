/* Batch #140: choosing predictors before or inside cross-validation.
   Each simulated dataset has n cases (half in each class) and p independent normal predictors with SD 1. The mean of the first
   REAL predictors is higher by `effect` in class 1; all others are noise. The k predictors with the largest |t| are kept, and a
   case goes to the class with the nearer mean, each predictor being scaled by its pooled SD.
     before: predictors chosen once with all n cases, then 5-fold cross-validation of the classifier only (leakage);
     inside: predictors chosen again in every training part of the same five folds;
     truth:  exact accuracy on new cases of the model built from all n cases. The rule is linear in independent normal
             predictors, so this accuracy is a normal probability and needs no simulation.
   Pure math is exposed on window.esaLeak before any DOM work. A page may set data-locale="ar" on #esa-leak-lab. */
(function(){
"use strict";
const REPS=50,FOLDS=5,REAL=5,DEFAULTS={n:50,p:1000,k:10,effect:0,seed:140};
function mulberry32(seed){
 let a=seed>>>0;
 return function(){a=(a+0x6D2B79F5)>>>0;let t=a;t=Math.imul(t^(t>>>15),t|1);t^=t+Math.imul(t^(t>>>7),t|61);return((t^(t>>>14))>>>0)/4294967296;};
}
function normal(seed){
 const u=mulberry32(seed);let spare=null;
 return ()=>{if(spare!==null){const s=spare;spare=null;return s;}let a;do{a=u();}while(a<=0);const r=Math.sqrt(-2*Math.log(a)),b=2*Math.PI*u();spare=r*Math.sin(b);return r*Math.cos(b);};
}
// Standard normal distribution function: Abramowitz & Stegun 26.2.17, absolute error below 7.5e-8.
function phi(x){
 const a=Math.abs(x),t=1/(1+0.2316419*a),d=0.3989422804014327*Math.exp(-a*a/2);
 const q=d*t*(0.319381530+t*(-0.356563782+t*(1.781477937+t*(-1.821255978+t*1.330274429))));
 return x>=0?1-q:q;
}
function valid(n,p,k,effect,seed){
 return Number.isInteger(n)&&n>=20&&n<=100&&n%10===0&&Number.isInteger(p)&&p>=10&&p<=2000&&Number.isInteger(k)&&k>=1&&k<=20&&k<=p&&
  Number.isFinite(effect)&&effect>=0&&effect<=1.5&&Number.isInteger(seed)&&seed>=1&&seed<=999999;
}
/* Keeps the k predictors with the largest |t| without fold f, for f = 0..4 and, at index 5, with every case. Returns also a function
   that fits one predictor without fold f. Sums per fold are computed once. The classes always have equal size, so |b - a| / s orders like |t|. */
function select(x,n,p,k){
 const h=n/2,G=FOLDS,m=h-h/G,s=new Float64Array(2*G),q=new Float64Array(2*G),best=Array.from({length:G+1},()=>[]);
 const sums=j=>{s.fill(0);q.fill(0);for(let i=0;i<n;i++){const v=x[j*n+i],c=(i<h?0:G)+i%G;s[c]+=v;q[c]+=v*v;}};
 const fit=(j,f)=>{ // after sums(j)
  let s0=0,s1=0,qq=0;for(let g=0;g<G;g++)if(g!==f){s0+=s[g];s1+=s[G+g];qq+=q[g]+q[G+g];}
  const M=f<G?m:h,a=s0/M,b=s1/M;return {j,a,b,v:(qq-s0*a-s1*b)/(2*M-2)};
 };
 for(let j=0;j<p;j++){
  sums(j);
  for(let f=0;f<=G;f++){
   const r=fit(j,f),l=best[f];r.t=Math.abs(r.b-r.a)/Math.sqrt(r.v);
   if(l.length===k&&r.t<=l[k-1].t)continue;
   let i=l.length;while(i>0&&l[i-1].t<r.t)i--;l.splice(i,0,r);if(l.length>k)l.pop();
  }
 }
 return {best,refit:(j,f)=>{sums(j);return fit(j,f);}};
}
function correct(x,n,f,model){
 let good=0;
 for(let i=f;i<n;i+=FOLDS){
  let s=0;for(const m of model)s+=(m.b-m.a)*(x[m.j*n+i]-(m.a+m.b)/2)/m.v;
  if((s>0?1:0)===(i<n/2?0:1))good++;
 }
 return good;
}
function truth(model,effect){
 let sd=0,low=0,high=0;
 for(const m of model){const w=(m.b-m.a)/m.v,mid=(m.a+m.b)/2;sd+=w*w;low-=w*mid;high+=w*((m.j<REAL?effect:0)-mid);}
 sd=Math.sqrt(sd);return (phi(-low/sd)+phi(high/sd))/2;
}
function analyze(n,p,k,effect,seed,reps){
 if(!valid(n,p,k,effect,seed))return null;
 const R=reps||REPS,z=normal(seed),x=new Float64Array(n*p),runs=[];
 for(let r=0;r<R;r++){
  for(let j=0;j<p;j++)for(let i=0;i<n;i++)x[j*n+i]=z()+(j<REAL&&i>=n/2?effect:0);
  const c=select(x,n,p,k),all=c.best[FOLDS];let before=0,inside=0;
  for(let f=0;f<FOLDS;f++){before+=correct(x,n,f,all.map(m=>c.refit(m.j,f)));inside+=correct(x,n,f,c.best[f]);}
  runs.push([before/n,inside/n,truth(all,effect)]);
 }
 const mean=c=>runs.reduce((s,r)=>s+r[c],0)/R;
 return {reps:R,before:mean(0),inside:mean(1),truth:mean(2),runs};
}
window.esaLeak={DEFAULTS,REPS,REAL,phi,valid,analyze};

const root=document.getElementById("esa-leak-lab");
if(!root)return;
const AR=root.dataset.locale==="ar";
const TX=AR?{
 invalid:"أدخل عدد حالات من مضاعفات 10 بين 20 و100، وعدد متنبئات صحيحًا من 10 إلى 2000، وعدد متنبئات مختارة من 1 إلى 20 لا يزيد على عددها الكلي، وفرقًا من 0 إلى 1.5، وبذرة صحيحة من 1 إلى 999999.",
 rows:["الاختيار قبل التقسيم","الاختيار داخل كل طية","الدقة الحقيقية على حالات جديدة"],chart:"متوسط الدقة للطرق الثلاث",
 msg:(a,b,c,r)=>"في "+r+" مجموعة بيانات يعلن الاختيار قبل التقسيم دقة "+a+" في المتوسط، ويعلن الاختيار داخل كل طية "+b+". أما الدقة الحقيقية فهي "+c+"."
}:{
 invalid:"Enter a number of cases that is a multiple of 10 from 20 to 100, a whole number of predictors from 10 to 2000, 1 to 20 selected predictors (not more than there are), a difference from 0 to 1.5 and a whole-number seed from 1 to 999999.",
 rows:["Selection before the split","Selection inside each fold","True accuracy on new cases"],chart:"Mean accuracy of the three approaches",
 msg:(a,b,c,r)=>"Over "+r+" datasets, selection before the split reports an accuracy of "+a+" on average. Selection inside each fold reports "+b+". The true accuracy is "+c+"."
};
const $=id=>document.getElementById(id),NS="http://www.w3.org/2000/svg";
const F={n:$("esa-leak-n"),p:$("esa-leak-p"),k:$("esa-leak-k"),effect:$("esa-leak-effect"),seed:$("esa-leak-seed")};
const status=$("esa-leak-status"),body=$("esa-leak-table"),svg=$("esa-leak-chart"),COLORS=["#b45309","#2563eb","#0f766e"];
const pct=v=>(100*v).toFixed(1)+"%";
function el(tag,attrs,text){const e=document.createElementNS(NS,tag);for(const k in attrs)e.setAttribute(k,attrs[k]);if(text!==undefined)e.textContent=text;return e;}
function draw(v){
 const L=14,W=292,X=x=>L+x*W;
 svg.appendChild(el("title",{},TX.chart));
 v.forEach((a,i)=>{const y=12+i*34;
  svg.appendChild(el("rect",{x:L,y,width:(a*W).toFixed(1),height:22,fill:COLORS[i],"data-bar":i}));
  svg.appendChild(el("text",{x:(X(a)+5).toFixed(1),y:y+16,"font-size":"13",fill:"currentColor"},pct(a)));});
 svg.appendChild(el("line",{x1:X(.5),x2:X(.5),y1:6,y2:112,stroke:"currentColor","stroke-dasharray":"5 4"}));
 for(const t of [0,.5,1])svg.appendChild(el("text",{x:X(t),y:128,"text-anchor":"middle","font-size":"12",fill:"currentColor"},100*t+"%"));
}
const num=e=>e.value.trim()===""?NaN:Number(e.value);
function render(){
 body.replaceChildren();svg.replaceChildren();
 const a=analyze(num(F.n),num(F.p),num(F.k),num(F.effect),num(F.seed));
 if(!a){status.textContent=TX.invalid;return;}
 const v=[a.before,a.inside,a.truth];
 v.forEach((x,i)=>{
  const tr=document.createElement("tr"),th=document.createElement("th"),td=document.createElement("td"),k=document.createElement("span");
  k.setAttribute("aria-hidden","true");k.style.cssText="display:inline-block;width:.8em;height:.8em;margin-inline-end:.4em;background:"+COLORS[i];
  th.scope="row";th.append(k,TX.rows[i]);td.dir="ltr";td.textContent=pct(x);tr.append(th,td);body.appendChild(tr);});
 draw(v);status.textContent=TX.msg(pct(v[0]),pct(v[1]),pct(v[2]),a.reps);
}
for(const k in F)F[k].addEventListener("change",render);
$("esa-leak-new").addEventListener("click",()=>{const s=Number(F.seed.value);F.seed.value=String(Number.isInteger(s)&&s>=1&&s<999999?s+1:1);render();});
$("esa-leak-reset").addEventListener("click",()=>{for(const k in F)F[k].value=String(DEFAULTS[k]);render();});
render();
})();
