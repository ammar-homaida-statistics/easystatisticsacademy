/* Batch #124: when a model without a real predictor gives better predictions.
   Truth: Y = 10 + X1 + beta2 * X2 + e, e normal with SD sigma. X1 and X2 are fixed, have mean 0 and mean square 1,
   and their correlation is exactly rho. Models: "full" uses X1 and X2, "small" uses X1 only (both with an intercept).
   Expected mean squared error for new outcomes at the same X values:
     full  = sigma^2 (1 + 3/n)
     small = sigma^2 (1 + 2/n) + beta2^2 (1 - rho^2)
   The small model wins when |beta2| < sigma / sqrt(n (1 - rho^2)), which is the standard error of b2 in the full model.
   The slope of X1 estimates 1 in the full model and 1 + rho * beta2 in the small one.
   Pure math is exposed on window.esaSmall before any DOM work. Bilingual-ready:
   a page may set data-locale="ar" on #esa-small-lab and reuse the same element IDs. */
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
const REPS=2000,B0=10,B1=1,MAXB=2,DEFAULTS={beta2:0.5,rho:0.8,sigma:2,n:20,seed:124};
function valid(beta2,rho,sigma,n,seed){
 return Number.isFinite(beta2)&&beta2>=0&&beta2<=MAXB&&Number.isFinite(rho)&&rho>=0&&rho<=0.95&&Number.isFinite(sigma)&&sigma>=0.5&&sigma<=5&&Number.isInteger(n)&&n>=10&&n<=200&&Number.isInteger(seed)&&seed>=1&&seed<=999999;
}
function theory(beta2,rho,sigma,n){
 const v=sigma*sigma,free=1-rho*rho;
 return {full:v*(1+3/n),small:v*(1+2/n)+beta2*beta2*free,limit:sigma/Math.sqrt(n*free),slope:B1+rho*beta2};
}
// Two predictors with mean 0, mean square 1 and correlation exactly rho.
function design(rho,n,seed){
 const z=normalStream(seed),raw=()=>Array.from({length:n},z),dot=(a,b)=>a.reduce((s,v,i)=>s+v*b[i],0)/n;
 const center=a=>{const m=a.reduce((s,v)=>s+v,0)/n;return a.map(v=>v-m);},unit=a=>{const s=Math.sqrt(dot(a,a));return a.map(v=>v/s);};
 const x1=unit(center(raw())),w=center(raw()),c=dot(w,x1),u=unit(w.map((v,i)=>v-c*x1[i])),k=Math.sqrt(1-rho*rho);
 return {x1,x2:x1.map((v,i)=>rho*v+k*u[i])};
}
// Least squares; the predictors have mean 0, so the intercept is the mean of y.
function fit(x1,x2,y){
 const n=y.length;let m=0,s12=0,s22=0,s11=0,p=0,q=0;for(const v of y)m+=v/n;
 for(let i=0;i<n;i++){s11+=x1[i]*x1[i];s12+=x1[i]*x2[i];s22+=x2[i]*x2[i];p+=x1[i]*y[i];q+=x2[i]*y[i];}
 const d=s11*s22-s12*s12;return {full:[m,(s22*p-s12*q)/d,(s11*q-s12*p)/d],small:[m,p/s11,0]};
}
function analyze(beta2,rho,sigma,n,seed,reps){
 if(!valid(beta2,rho,sigma,n,seed))return null;
 const R=reps||REPS,{x1,x2}=design(rho,n,seed),z=normalStream(seed+1000000),mean=x1.map((v,i)=>B0+B1*v+beta2*x2[i]);
 const out={full:{slope:0,mse:0},small:{slope:0,mse:0}},keys=["full","small"];
 for(let r=0;r<R;r++){
  const y=mean.map(v=>v+sigma*z()),fresh=mean.map(v=>v+sigma*z()),f=fit(x1,x2,y);
  for(const key of keys){
   const b=f[key];let e=0;
   for(let i=0;i<n;i++){const h=b[0]+b[1]*x1[i]+b[2]*x2[i];e+=(fresh[i]-h)**2/n;}
   out[key].slope+=b[1]/R;out[key].mse+=e/R;
  }
 }
 return {reps:R,theory:theory(beta2,rho,sigma,n),...out};
}
window.esaSmall={mulberry32,normalStream,valid,theory,design,fit,analyze,DEFAULTS,REPS};

const root=document.getElementById("esa-small-lab");
if(!root)return;
const AR=root.dataset.locale==="ar",iso=v=>AR?"\u2066"+v+"\u2069":v;
const TX=AR?{
 invalid:"أدخل β₂ بين 0 و2، والارتباط بين 0 و0.95، وσ بين 0.5 و5، وn عددًا صحيحًا بين 10 و200، وبذرة صحيحة من 1 إلى 999999.",
 rows:["متوسط ميل X₁ (القيمة الحقيقية 1)","خطأ التنبؤ بالصيغة","خطأ التنبؤ في المحاكاة"],
 chart:"خطأ التنبؤ للنموذجين مع تغير β₂",axis:"β₂ الحقيقي",
 win:{full:"النموذج الكامل يتنبأ أفضل",small:"النموذج الأصغر يتنبأ أفضل",tie:"النموذجان متعادلان"},
 status:(w,a,b,l,s)=>"تم التحديث: "+w+" في المتوسط. خطأ التنبؤ "+iso(a)+" للكامل و"+iso(b)+" للأصغر. يفوز الأصغر حين يكون β₂ أقل من "+iso(l)+". أما ميل X₁ فيه فيقدّر "+iso(s)+" بدل 1."
}:{
 invalid:"Enter β₂ from 0 to 2, a correlation from 0 to 0.95, σ from 0.5 to 5, a whole-number n from 10 to 200 and a whole-number seed from 1 to 999999.",
 rows:["Average slope of X₁ (true value 1)","Prediction error, formula","Prediction error, simulated"],
 chart:"Prediction error of the two models as β₂ changes",axis:"true β₂",
 win:{full:"the full model predicts better",small:"the smaller model predicts better",tie:"the two models tie"},
 status:(w,a,b,l,s)=>"Updated: "+w+" on average. The prediction error is "+a+" for the full model and "+b+" for the smaller one. The smaller model wins while β₂ is below "+l+". Its slope of X₁ estimates "+s+" instead of 1."
};
const $=id=>document.getElementById(id);
const bIn=$("esa-small-beta"),rIn=$("esa-small-rho"),sIn=$("esa-small-sigma"),nIn=$("esa-small-n"),seedIn=$("esa-small-seed"),status=$("esa-small-status"),body=$("esa-small-table"),svg=$("esa-small-chart");
const NS="http://www.w3.org/2000/svg",fmt=(v,d)=>v.toFixed(d).replace("-","−");
function el(tag,attrs,text){const e=document.createElementNS(NS,tag);for(const k in attrs)e.setAttribute(k,attrs[k]);if(text!==undefined)e.textContent=text;return e;}
function draw(beta2,rho,sigma,n){
 const W=360,H=230,L=44,Rm=12,T=12,B=38,now=theory(beta2,rho,sigma,n),lo=theory(0,rho,sigma,n).small;
 const top=Math.max(now.small,now.full+2*(now.full-lo)),pad=(top-lo)*0.08,X=v=>L+v*(W-L-Rm)/MAXB,Y=v=>T+(top+pad-v)*(H-T-B)/(top-lo+2*pad);
 svg.appendChild(el("title",{},TX.chart));
 svg.appendChild(el("line",{x1:L,y1:T,x2:L,y2:H-B,stroke:"currentColor","stroke-opacity":".4"}));
 svg.appendChild(el("line",{x1:L,y1:H-B,x2:W-Rm,y2:H-B,stroke:"currentColor","stroke-opacity":".4"}));
 for(const v of [0,0.5,1,1.5,2])svg.appendChild(el("text",{x:X(v).toFixed(1),y:H-B+14,"text-anchor":"middle","font-size":"11",fill:"currentColor"},String(v)));
 for(const v of [lo,top])svg.appendChild(el("text",{x:L-4,y:(Y(v)+4).toFixed(1),"text-anchor":"end","font-size":"11",fill:"currentColor"},fmt(v,2)));
 svg.appendChild(el("text",{x:(L+W-Rm)/2,y:H-6,"text-anchor":"middle","font-size":"11",fill:"currentColor"},TX.axis));
 svg.appendChild(el("line",{x1:X(0),x2:X(MAXB),y1:Y(now.full).toFixed(1),y2:Y(now.full).toFixed(1),stroke:"#2563eb","stroke-width":"2.4","data-series":"full"}));
 let d="";for(let i=0;i<=200;i++){const b=MAXB*i/200,v=theory(b,rho,sigma,n).small;if(v>top+pad)break;d+=(d?"L":"M")+X(b).toFixed(1)+" "+Y(v).toFixed(1);}
 svg.appendChild(el("path",{d,fill:"none",stroke:"#b45309","stroke-width":"2.6","stroke-dasharray":"7 4","data-series":"small"}));
 svg.appendChild(el("line",{x1:X(beta2).toFixed(1),x2:X(beta2).toFixed(1),y1:T,y2:H-B,stroke:"currentColor","stroke-opacity":".45","stroke-dasharray":"2 3"}));
 svg.appendChild(el("circle",{cx:X(beta2).toFixed(1),cy:Y(now.full).toFixed(1),r:"4.5",fill:"#2563eb"}));
 svg.appendChild(el("circle",{cx:X(beta2).toFixed(1),cy:Y(now.small).toFixed(1),r:"4.5",fill:"#b45309"}));
}
function render(){
 const inputs=[bIn,rIn,sIn,nIn,seedIn];body.replaceChildren();svg.replaceChildren();
 const v=inputs.map(e=>Number(e.value)),d=inputs.every(e=>e.value.trim())?analyze(...v):null;
 if(!d){status.textContent=TX.invalid;return;}
 const t=d.theory;
 [[fmt(d.full.slope,2),fmt(d.small.slope,2)],[fmt(t.full,3),fmt(t.small,3)],[fmt(d.full.mse,3),fmt(d.small.mse,3)]].forEach((cells,i)=>{
  const tr=document.createElement("tr"),th=document.createElement("th");th.scope="row";th.textContent=TX.rows[i];if(AR)th.dir="rtl";tr.appendChild(th);
  for(const c of cells){const td=document.createElement("td");td.textContent=c;tr.appendChild(td);}body.appendChild(tr);});
 draw(v[0],v[1],v[2],v[3]);
 const gap=t.full-t.small;
 status.textContent=TX.status(TX.win[Math.abs(gap)<1e-9?"tie":gap>0?"small":"full"],fmt(t.full,3),fmt(t.small,3),fmt(t.limit,2),fmt(t.slope,2));
}
[bIn,rIn,sIn,nIn,seedIn].forEach(e=>e.addEventListener("change",render));
$("esa-small-new").addEventListener("click",()=>{seedIn.value=String(1+((Number(seedIn.value)||0)%999999));render();});
$("esa-small-reset").addEventListener("click",()=>{bIn.value=String(DEFAULTS.beta2);rIn.value=String(DEFAULTS.rho);sIn.value=String(DEFAULTS.sigma);nIn.value=String(DEFAULTS.n);seedIn.value=String(DEFAULTS.seed);render();});
render();
})();
