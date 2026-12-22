/* Batch #122: why R-squared changes when only the range of X changes.
   Model: Y = 56 + beta * (X - 6.5) + e, e normal with SD sigma, X uniform on an interval of width w centered at 6.5.
   With beta = 4 this is Y = 30 + 4X. Var(X) = w^2 / 12, so the population R-squared is
     beta^2 w^2 / 12 / (beta^2 w^2 / 12 + sigma^2).
   Both columns of the table use the same uniform and normal draws; only w differs (11, that is X from 1 to 12, or yours).
   Pure math is exposed on window.esaRange before any DOM work. Bilingual-ready:
   a page may set data-locale="ar" on #esa-rng-lab and reuse the same element IDs. */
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
const REPS=2000,FULL=11,MID=6.5,BASE=56,DEFAULTS={beta:4,sigma:8,w:3,n:60,seed:122};
function valid(beta,sigma,w,n,seed){
 return Number.isFinite(beta)&&Math.abs(beta)<=10&&Number.isFinite(sigma)&&sigma>=0.5&&sigma<=20&&Number.isFinite(w)&&w>=1&&w<=FULL&&Number.isInteger(n)&&n>=10&&n<=200&&Number.isInteger(seed)&&seed>=1&&seed<=999999;
}
function theory(beta,sigma,w){const v=beta*beta*w*w/12;return {sdx:w/Math.sqrt(12),r2:v/(v+sigma*sigma)};}
// Least squares with an intercept: slope, residual standard error (n - 2) and R-squared.
function fit(x,y){
 const n=x.length;let mx=0,my=0;for(let i=0;i<n;i++){mx+=x[i];my+=y[i];}mx/=n;my/=n;
 let xx=0,xy=0,yy=0;for(let i=0;i<n;i++){const p=x[i]-mx,q=y[i]-my;xx+=p*p;xy+=p*q;yy+=q*q;}
 const b1=xy/xx,rss=Math.max(0,yy-b1*xy);return {b0:my-b1*mx,b1,s:Math.sqrt(rss/(n-2)),r2:1-rss/yy};
}
function analyze(beta,sigma,w,n,seed,reps){
 if(!valid(beta,sigma,w,n,seed))return null;
 const R=reps||REPS,u=mulberry32(seed),z=normalStream(seed+1000000),out=[FULL,w].map(v=>({w:v,...theory(beta,sigma,v),avg:{b1:0,s:0,r2:0}}));
 for(let r=0;r<R;r++){
  const a=[],e=[];for(let i=0;i<n;i++){a.push(u()-0.5);e.push(sigma*z());}
  for(const o of out){
   const x=a.map(v=>MID+o.w*v),y=x.map((v,i)=>BASE+beta*(v-MID)+e[i]),f=fit(x,y);
   if(r===0){o.x=x;o.y=y;o.fit=f;}
   for(const m in o.avg)o.avg[m]+=f[m]/R;
  }
 }
 return {reps:R,full:out[0],yours:out[1]};
}
window.esaRange={mulberry32,normalStream,valid,theory,fit,analyze,DEFAULTS,REPS,FULL};

const root=document.getElementById("esa-rng-lab");
if(!root)return;
const AR=root.dataset.locale==="ar";
const TX=AR?{
 invalid:"أدخل ميلًا بين −10 و10، وσ بين 0.5 و20، وn عددًا صحيحًا بين 10 و200، وبذرة صحيحة من 1 إلى 999999.",
 rows:["الانحراف المعياري لـ X","R² الحقيقي","هذه العيّنة: الميل","هذه العيّنة: s","هذه العيّنة: R²","متوسط الميل","متوسط s","متوسط R²"],
 chart:"العيّنة ضمن مداك مع الخط الملائَم",x:"ساعات الدراسة x",range:(a,b)=>"من "+a+" إلى "+b,
 status:(a,b,p,q)=>"تم التحديث: x من "+a+" إلى "+b+". قيمة R² الحقيقية "+q+"، وهي "+p+" على المدى الكامل، مع الميل نفسه وσ نفسها."
}:{
 invalid:"Enter a slope from −10 to 10, σ from 0.5 to 20, a whole-number n from 10 to 200 and a whole-number seed from 1 to 999999.",
 rows:["SD of X","True R²","This sample: slope","This sample: s","This sample: R²","Average slope","Average s","Average R²"],
 chart:"The sample inside your range with its fitted line",x:"study hours x",range:(a,b)=>a+" to "+b,
 status:(a,b,p,q)=>"Updated: x runs from "+a+" to "+b+". The true R² is "+q+", against "+p+" over the full range, with the same slope and the same σ."
};
const $=id=>document.getElementById(id);
const bIn=$("esa-rng-beta"),sIn=$("esa-rng-sigma"),wIn=$("esa-rng-width"),wOut=$("esa-rng-wvalue"),nIn=$("esa-rng-n"),seedIn=$("esa-rng-seed"),status=$("esa-rng-status"),body=$("esa-rng-table"),svg=$("esa-rng-chart");
const NS="http://www.w3.org/2000/svg",pct=v=>(100*v).toFixed(1)+"%",fmt=(v,d)=>v.toFixed(d).replace("-","−").replace(/^−(0(\.0+)?)$/,"$1");
function el(tag,attrs,text){const e=document.createElementNS(NS,tag);for(const k in attrs)e.setAttribute(k,attrs[k]);if(text!==undefined)e.textContent=text;return e;}
function draw(d){
 const W=360,H=240,L=36,Rm=8,T=10,B=36,all=[...d.full.y,...d.yours.y],lo=Math.min(...all),hi=Math.max(...all),pad=(hi-lo)*0.04||1;
 const X=v=>L+v*(W-L-Rm)/13,Y=v=>T+(hi+pad-v)*(H-T-B)/(hi-lo+2*pad),a=MID-d.yours.w/2,b=MID+d.yours.w/2;
 svg.appendChild(el("title",{},TX.chart));
 svg.appendChild(el("rect",{x:X(a).toFixed(1),y:T,width:(X(b)-X(a)).toFixed(1),height:H-T-B,fill:"#0d9488","fill-opacity":".12"}));
 svg.appendChild(el("line",{x1:L,y1:T,x2:L,y2:H-B,stroke:"currentColor","stroke-opacity":".4"}));
 svg.appendChild(el("line",{x1:L,y1:H-B,x2:W-Rm,y2:H-B,stroke:"currentColor","stroke-opacity":".4"}));
 for(const v of [1,6.5,12])svg.appendChild(el("text",{x:X(v).toFixed(1),y:H-B+14,"text-anchor":"middle","font-size":"11",fill:"currentColor"},String(v)));
 for(const v of [lo,hi])svg.appendChild(el("text",{x:L-4,y:(Y(v)+4).toFixed(1),"text-anchor":"end","font-size":"11",fill:"currentColor"},fmt(v,0)));
 svg.appendChild(el("text",{x:(L+W-Rm)/2,y:H-5,"text-anchor":"middle","font-size":"11",fill:"currentColor"},TX.x));
 d.yours.x.forEach((v,i)=>svg.appendChild(el("circle",{cx:X(v).toFixed(1),cy:Y(d.yours.y[i]).toFixed(1),r:"3",fill:"#2563eb","fill-opacity":".75"})));
 const f=d.yours.fit;svg.appendChild(el("line",{x1:X(a).toFixed(1),x2:X(b).toFixed(1),y1:Y(f.b0+f.b1*a).toFixed(1),y2:Y(f.b0+f.b1*b).toFixed(1),stroke:"#b45309","stroke-width":"2.6","data-series":"fit"}));
}
function render(){
 const inputs=[bIn,sIn,wIn,nIn,seedIn],w=Number(wIn.value),a=(MID-w/2).toFixed(2),b=(MID+w/2).toFixed(2);
 wOut.textContent=TX.range(a,b);body.replaceChildren();svg.replaceChildren();
 const d=inputs.every(e=>e.value.trim())?analyze(...inputs.map(e=>Number(e.value))):null;
 if(!d){status.textContent=TX.invalid;return;}
 [[o=>fmt(o.sdx,2)],[o=>pct(o.r2)],[o=>fmt(o.fit.b1,2)],[o=>fmt(o.fit.s,2)],[o=>pct(o.fit.r2)],[o=>fmt(o.avg.b1,2)],[o=>fmt(o.avg.s,2)],[o=>pct(o.avg.r2)]].forEach(([f],i)=>{
  const tr=document.createElement("tr"),th=document.createElement("th");th.scope="row";th.textContent=TX.rows[i];if(AR)th.dir="rtl";tr.appendChild(th);
  for(const o of [d.full,d.yours]){const td=document.createElement("td");td.textContent=f(o);tr.appendChild(td);}body.appendChild(tr);});
 draw(d);status.textContent=TX.status(a,b,pct(d.full.r2),pct(d.yours.r2));
}
[bIn,sIn,nIn,seedIn].forEach(e=>e.addEventListener("change",render));
wIn.addEventListener("input",render);
$("esa-rng-new").addEventListener("click",()=>{seedIn.value=String(1+((Number(seedIn.value)||0)%999999));render();});
$("esa-rng-reset").addEventListener("click",()=>{bIn.value=String(DEFAULTS.beta);sIn.value=String(DEFAULTS.sigma);wIn.value=String(DEFAULTS.w);nIn.value=String(DEFAULTS.n);seedIn.value=String(DEFAULTS.seed);render();});
render();
})();
