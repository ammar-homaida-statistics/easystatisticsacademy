/* Batch #149: the smallest cross-validation error is too good to be true.
   Each simulated dataset has n cases, `m` candidate predictors and an outcome y = effect * x1 + e; x1, ..., xm and e are independent
   standard normal variables, so only the first candidate can be useful. Candidate j is the least-squares line of y on xj.
     best:   smallest 5-fold cross-validation MSE among the m candidates (the number that is often reported);
     nested: in each of the same five folds the candidate is chosen again by 4-fold cross-validation of the other cases;
     truth:  exact expected squared error on new cases of the chosen candidate, fitted to all n cases. For a line a + b x it is
             1 + a^2 + (b - effect)^2 if the first candidate was chosen and 1 + a^2 + b^2 + effect^2 otherwise;
     none:   the same exact error for the mean of y, a model without predictors: 1 + effect^2 + mean(y)^2.
   Pure math is exposed on window.esaNested before any DOM work. A page may set data-locale="ar" on #esa-nest-lab. */
(function(){
"use strict";
const REPS=200,FOLDS=5,DEFAULTS={n:50,m:50,effect:0,seed:149};
function mulberry32(seed){
 let a=seed>>>0;
 return function(){a=(a+0x6D2B79F5)>>>0;let t=a;t=Math.imul(t^(t>>>15),t|1);t^=t+Math.imul(t^(t>>>7),t|61);return((t^(t>>>14))>>>0)/4294967296;};
}
function normal(seed){
 const u=mulberry32(seed);let spare=null;
 return ()=>{if(spare!==null){const s=spare;spare=null;return s;}let a;do{a=u();}while(a<=0);const r=Math.sqrt(-2*Math.log(a)),b=2*Math.PI*u();spare=r*Math.sin(b);return r*Math.cos(b);};
}
function valid(n,m,effect,seed){
 return Number.isInteger(n)&&n>=20&&n<=200&&n%10===0&&Number.isInteger(m)&&m>=1&&m<=200&&Number.isFinite(effect)&&effect>=0&&effect<=1&&
  Number.isInteger(seed)&&seed>=1&&seed<=999999;
}
/* One dataset. x is an array of m arrays, y an array; case i belongs to fold i % 5. Everything follows from sums per fold. */
function one(x,y,effect){
 const n=y.length,G=FOLDS,size=n/G,sy=new Float64Array(G),syy=new Float64Array(G);
 for(let i=0;i<n;i++){sy[i%G]+=y[i];syy[i%G]+=y[i]*y[i];}
 const line=(s,skip)=>{ // least squares without the folds in skip
  let k=0,a=0,b=0,c=0,d=0;
  for(let g=0;g<G;g++)if(!skip.includes(g)){k+=size;a+=s.x[g];b+=sy[g];c+=s.xx[g];d+=s.xy[g];}
  const slope=(d-a*b/k)/(c-a*a/k);return [(b-slope*a)/k,slope];
 };
 const sse=(s,g,[a,b])=>syy[g]-2*a*sy[g]-2*b*s.xy[g]+size*a*a+2*a*b*s.x[g]+b*b*s.xx[g];
 const top={v:Infinity},inner=Array.from({length:G},()=>({v:Infinity}));
 x.forEach((v,j)=>{
  const s={x:new Float64Array(G),xx:new Float64Array(G),xy:new Float64Array(G)};
  for(let i=0;i<n;i++){const g=i%G;s.x[g]+=v[i];s.xx[g]+=v[i]*v[i];s.xy[g]+=v[i]*y[i];}
  let all=0;for(let g=0;g<G;g++)all+=sse(s,g,line(s,[g]));
  if(all<top.v){top.v=all;top.j=j;top.s=s;}
  for(let f=0;f<G;f++){
   let e=0;for(let g=0;g<G;g++)if(g!==f)e+=sse(s,g,line(s,[f,g]));
   if(e<inner[f].v){inner[f].v=e;inner[f].s=s;}
  }
 });
 let nested=0;inner.forEach((c,f)=>{nested+=sse(c.s,f,line(c.s,[f]));});
 const [a,b]=line(top.s,[]),mean=sy.reduce((p,q)=>p+q,0)/n;
 return {best:top.v/n,nested:nested/n,truth:1+a*a+(top.j===0?(b-effect)**2:b*b+effect*effect),none:1+effect*effect+mean*mean,first:top.j===0};
}
function analyze(n,m,effect,seed,reps){
 if(!valid(n,m,effect,seed))return null;
 const R=reps||REPS,z=normal(seed),runs=[];
 for(let r=0;r<R;r++){
  const x=Array.from({length:m},()=>Float64Array.from({length:n},z)),y=Float64Array.from({length:n},(_,i)=>effect*x[0][i]+z());
  runs.push(one(x,y,effect));
 }
 const mean=k=>runs.reduce((s,r)=>s+Number(r[k]),0)/R;
 return {reps:R,best:mean("best"),nested:mean("nested"),truth:mean("truth"),none:mean("none"),first:mean("first")};
}
window.esaNested={DEFAULTS,REPS,valid,one,analyze};

const root=document.getElementById("esa-nest-lab");
if(!root)return;
const AR=root.dataset.locale==="ar",L=v=>"\u2066"+v+"\u2069";
const TX=AR?{
 invalid:"أدخل عدد حالات من مضاعفات 10 بين 20 و200، وعدد نماذج مرشحة صحيحًا من 1 إلى 200، وأثرًا من 0 إلى 1، وبذرة صحيحة من 1 إلى 999999.",
 rows:["أصغر خطأ في التحقق المتقاطع","التحقق المتقاطع المتداخل","الخطأ الحقيقي على حالات جديدة","الخطأ الحقيقي من دون متنبئات"],chart:"متوسط مربع الخطأ للقيم الأربع",
 msg:(a,b,c,d,f,r)=>"في "+L(r)+" مجموعة بيانات بلغ أصغر خطأ في التحقق المتقاطع "+L(a)+" في المتوسط، وأعطى التحقق المتداخل "+L(b)+". أما الخطأ الحقيقي للنموذج المختار فهو "+L(c)+"، ومن دون أي متنبئ "+L(d)+". وكان المتنبئ الأول هو المختار في "+L(f)+" من مجموعات البيانات."
}:{
 invalid:"Enter a number of cases that is a multiple of 10 from 20 to 200, 1 to 200 candidate models, an effect from 0 to 1 and a whole-number seed from 1 to 999999.",
 rows:["Smallest cross-validation error","Nested cross-validation","True error on new cases","True error without predictors"],chart:"Mean squared error of the four values",
 msg:(a,b,c,d,f,r)=>"Over "+r+" datasets, the smallest cross-validation error is "+a+" on average and nested cross-validation gives "+b+". The true error of the chosen model is "+c+", and "+d+" without any predictor. The first predictor was chosen in "+f+" of the datasets."
};
const $=id=>document.getElementById(id),NS="http://www.w3.org/2000/svg";
const F={n:$("esa-nest-n"),m:$("esa-nest-m"),effect:$("esa-nest-effect"),seed:$("esa-nest-seed")};
const status=$("esa-nest-status"),body=$("esa-nest-table"),svg=$("esa-nest-chart"),COLORS=["#b45309","#2563eb","#0f766e","#64748b"];
function el(tag,attrs,text){const e=document.createElementNS(NS,tag);for(const k in attrs)e.setAttribute(k,attrs[k]);if(text!==undefined)e.textContent=text;return e;}
function draw(v){
 const top=Math.max(...v)*1.02,W=270;
 svg.appendChild(el("title",{},TX.chart));
 v.forEach((a,i)=>{const y=8+i*32;
  svg.appendChild(el("rect",{x:14,y,width:(a/top*W).toFixed(1),height:22,fill:COLORS[i],"data-bar":i}));
  svg.appendChild(el("text",{x:(19+a/top*W).toFixed(1),y:y+16,"font-size":"13",fill:"currentColor"},a.toFixed(3)));});
}
const num=e=>e.value.trim()===""?NaN:Number(e.value);
function render(){
 body.replaceChildren();svg.replaceChildren();
 const a=analyze(num(F.n),num(F.m),num(F.effect),num(F.seed));
 if(!a){status.textContent=TX.invalid;return;}
 const v=[a.best,a.nested,a.truth,a.none];
 v.forEach((x,i)=>{const tr=document.createElement("tr"),th=document.createElement("th"),td=document.createElement("td"),k=document.createElement("span");
  k.setAttribute("aria-hidden","true");k.style.cssText="display:inline-block;width:.8em;height:.8em;margin-inline-end:.4em;background:"+COLORS[i];
  th.scope="row";th.append(k,TX.rows[i]);td.dir="ltr";td.textContent=x.toFixed(3);tr.append(th,td);body.appendChild(tr);});
 draw(v);status.textContent=TX.msg(...v.map(x=>x.toFixed(3)),Math.round(100*a.first)+"%",a.reps);
}
for(const k in F)F[k].addEventListener("change",render);
$("esa-nest-new").addEventListener("click",()=>{const s=Number(F.seed.value);F.seed.value=String(Number.isInteger(s)&&s>=1&&s<999999?s+1:1);render();});
$("esa-nest-reset").addEventListener("click",()=>{for(const k in F)F[k].value=String(DEFAULTS[k]);render();});
render();
})();
