/* Batch #126: estimating a variance with divisor d: V(d) = sum (X - mean)^2 / d.
   With a = (n - 1) / d and v = Var(S^2) / sigma^4 = 2 / (n - 1) + k / n (k = excess kurtosis):
     bias = a - 1   (in units of sigma^2),   MSE = a^2 v + (a - 1)^2   (in units of sigma^4).
   The MSE is smallest at d = (n - 1)(1 + v), which is n + 1 for normal data.
   Pure math is exposed on window.esaDivisor before any DOM work. Bilingual-ready:
   a page may set data-locale="ar" on #esa-divisor-lab and reuse the same element IDs. */
(function(){
"use strict";
function mulberry32(seed){
 let a=seed>>>0;
 return function(){a=(a+0x6D2B79F5)>>>0;let t=a;t=Math.imul(t^(t>>>15),t|1);t^=t+Math.imul(t^(t>>>7),t|61);return((t^(t>>>14))>>>0)/4294967296;};
}
const KURTOSIS={normal:0,uniform:-1.2,laplace:3,exponential:6},REPS=4000,DEFAULTS={dist:"normal",n:10,seed:126};
// Every generator has variance 1.
function sampler(dist,seed){
 const u=mulberry32(seed),pos=()=>{let a;do{a=u();}while(a<=0);return a;};
 if(dist==="uniform")return ()=>Math.sqrt(12)*(u()-0.5);
 if(dist==="exponential")return ()=>-Math.log(pos());
 if(dist==="laplace")return ()=>{const s=u()<0.5?-1:1;return -s*Math.log(pos())/Math.SQRT2;};
 let spare=null;
 return ()=>{if(spare!==null){const s=spare;spare=null;return s;}const r=Math.sqrt(-2*Math.log(pos())),b=2*Math.PI*u();spare=r*Math.sin(b);return r*Math.cos(b);};
}
function valid(dist,n,seed){return Object.prototype.hasOwnProperty.call(KURTOSIS,dist)&&Number.isInteger(n)&&n>=2&&n<=100&&Number.isInteger(seed)&&seed>=1&&seed<=999999;}
function theory(dist,n,d){const v=2/(n-1)+KURTOSIS[dist]/n,a=(n-1)/d;return {bias:a-1,variance:a*a*v,mse:a*a*v+(a-1)**2};}
function best(dist,n){return (n-1)*(1+2/(n-1)+KURTOSIS[dist]/n);}
function analyze(dist,n,seed,reps){
 if(!valid(dist,n,seed))return null;
 const R=reps||REPS,x=sampler(dist,seed),divisors=[n-1,n,n+1],sum=[0,0,0],sq=[0,0,0];
 for(let r=0;r<R;r++){
  let m=0,s=0;
  for(let i=1;i<=n;i++){const v=x(),d=v-m;m+=d/i;s+=d*(v-m);}
  divisors.forEach((d,j)=>{const e=s/d-1;sum[j]+=e;sq[j]+=e*e;});
 }
 return {reps:R,best:best(dist,n),rows:divisors.map((d,j)=>({divisor:d,...theory(dist,n,d),simBias:sum[j]/R,simMse:sq[j]/R}))};
}
window.esaDivisor={KURTOSIS,DEFAULTS,REPS,sampler,theory,best,analyze};

const root=document.getElementById("esa-divisor-lab");
if(!root)return;
const AR=root.dataset.locale==="ar",iso=v=>AR?"\u2066"+v+"\u2069":v;
const TX=AR?{
 invalid:"أدخل حجم عيّنة صحيحًا n من 2 إلى 100، وبذرة صحيحة من 1 إلى 999999.",chart:"متوسط مربع الخطأ بحسب المقام",axis:"المقام",
 msg:(w,b)=>"تم التحديث: من بين المقامات الثلاثة يعطي "+iso(w)+" أصغر متوسط مربع خطأ. أفضل مقام على الإطلاق هو "+iso(b)+"."
}:{
 invalid:"Enter a whole-number sample size n from 2 to 100 and a whole-number seed from 1 to 999999.",chart:"Mean squared error by divisor",axis:"divisor",
 msg:(w,b)=>"Updated: of the three divisors, "+w+" gives the smallest MSE. The best divisor of all is "+b+"."
};
const $=id=>document.getElementById(id),NAMES=["n − 1","n","n + 1"],NS="http://www.w3.org/2000/svg";
const dist=$("esa-divisor-dist"),size=$("esa-divisor-n"),seed=$("esa-divisor-seed"),status=$("esa-divisor-status"),body=$("esa-divisor-table"),svg=$("esa-divisor-chart");
const fmt=v=>{const s=Math.abs(v).toFixed(3);return (v<0&&Number(s)!==0?"−":"")+s;};
function el(tag,attrs,text){const e=document.createElementNS(NS,tag);for(const k in attrs)e.setAttribute(k,attrs[k]);if(text!==undefined)e.textContent=text;return e;}
function draw(d,name,n){
 const W=360,H=230,L=46,R=12,T=12,B=38,lo=Math.max(1,n-3),hi=Math.max(n+4,1.25*d.best),f=x=>theory(name,n,x).mse;
 const xs=Array.from({length:121},(_,i)=>lo+(hi-lo)*i/120),ys=xs.map(f),top=1.05*Math.max(...ys),bot=0.9*f(d.best);
 const X=v=>L+(v-lo)*(W-L-R)/(hi-lo),Y=v=>H-B-(v-bot)*(H-T-B)/(top-bot);
 svg.appendChild(el("title",{},TX.chart));
 svg.appendChild(el("line",{x1:L,y1:T,x2:L,y2:H-B,stroke:"currentColor","stroke-opacity":".4"}));
 svg.appendChild(el("line",{x1:L,y1:H-B,x2:W-R,y2:H-B,stroke:"currentColor","stroke-opacity":".4"}));
 for(const v of [lo,(lo+hi)/2,hi])svg.appendChild(el("text",{x:X(v).toFixed(1),y:H-B+14,"text-anchor":v===hi?"end":"middle","font-size":"11",fill:"currentColor"},String(Math.round(10*v)/10)));
 for(const v of [bot,top])svg.appendChild(el("text",{x:L-4,y:(Y(v)+4).toFixed(1),"text-anchor":"end","font-size":"11",fill:"currentColor"},v.toFixed(3)));
 svg.appendChild(el("text",{x:(L+W-R)/2,y:H-6,"text-anchor":"middle","font-size":"11",fill:"currentColor"},TX.axis));
 svg.appendChild(el("line",{x1:X(d.best).toFixed(1),x2:X(d.best).toFixed(1),y1:T,y2:H-B,stroke:"#b45309","stroke-width":"1.6","stroke-dasharray":"5 4","data-best":""}));
 svg.appendChild(el("path",{d:xs.map((x,i)=>(i?"L":"M")+X(x).toFixed(1)+" "+Y(ys[i]).toFixed(1)).join(""),fill:"none",stroke:"#2563eb","stroke-width":"2.2"}));
 d.rows.forEach(r=>svg.appendChild(el("circle",{cx:X(r.divisor).toFixed(1),cy:Y(r.mse).toFixed(1),r:"4.5",fill:"#2563eb","data-divisor":r.divisor})));
}
function render(){
 body.replaceChildren();svg.replaceChildren();
 const n=Number(size.value),d=size.value.trim()&&seed.value.trim()?analyze(dist.value,n,Number(seed.value)):null;
 if(!d){status.textContent=TX.invalid;return;}
 d.rows.forEach((r,i)=>{
  const tr=document.createElement("tr"),th=document.createElement("th");th.scope="row";th.textContent=NAMES[i]+" = "+r.divisor;th.dir="ltr";tr.appendChild(th);
  for(const [a,b] of [[r.bias,r.simBias],[r.mse,r.simMse]]){const td=document.createElement("td");td.dir="ltr";td.textContent=fmt(a)+" ("+fmt(b)+")";tr.appendChild(td);}
  body.appendChild(tr);
 });
 draw(d,dist.value,n);
 const w=d.rows.reduce((a,r)=>r.mse<a.mse?r:a),k=d.rows.indexOf(w);
 status.textContent=TX.msg(NAMES[k]+" = "+w.divisor,d.best.toFixed(1));
}
[dist,size,seed].forEach(e=>e.addEventListener("change",render));
$("esa-divisor-new").addEventListener("click",()=>{const s=Number(seed.value);seed.value=String(Number.isInteger(s)&&s>=1&&s<999999?s+1:1);render();});
$("esa-divisor-reset").addEventListener("click",()=>{dist.value=DEFAULTS.dist;size.value=String(DEFAULTS.n);seed.value=String(DEFAULTS.seed);render();});
render();
})();
