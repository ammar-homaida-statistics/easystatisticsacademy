/* Batch #123: how logistic regression is fitted. Ten students studied 1 to 10 hours; each passed (1) or failed (0).
   Model: P(pass) = 1 / (1 + exp(-(b0 + b1 x))). The log-likelihood is the sum of y log p + (1 - y) log(1 - p),
   computed as y eta - log(1 + exp(eta)) so that extreme coefficients do not overflow.
   The maximum is found by Newton's method with step halving. With distinct x values and one predictor, no finite maximum
   exists exactly when one cut on x separates the failures from the passes, or when all outcomes are equal; the
   log-likelihood then rises toward 0 without reaching it.
   Pure math is exposed on window.esaLogFit before any DOM work. Bilingual-ready:
   a page may set data-locale="ar" on #esa-fit-lab and reuse the same element IDs. */
(function(){
"use strict";
const X=[1,2,3,4,5,6,7,8,9,10],DEFAULTS={y:[0,0,0,1,0,1,0,1,1,1],b0:-2,b1:0.5},SEPARATED=[0,0,0,0,0,1,1,1,1,1],MAX0=100,MAX1=20;
const validY=y=>Array.isArray(y)&&y.length===X.length&&y.every(v=>v===0||v===1);
const validB=(b0,b1)=>Number.isFinite(b0)&&Number.isFinite(b1)&&Math.abs(b0)<=MAX0&&Math.abs(b1)<=MAX1;
const softplus=e=>e>0?e+Math.log1p(Math.exp(-e)):Math.log1p(Math.exp(e));
const prob=e=>e>=0?1/(1+Math.exp(-e)):Math.exp(e)/(1+Math.exp(e));
function sum(y,b0,b1){let s=0;for(let i=0;i<X.length;i++){const e=b0+b1*X[i];s+=y[i]*e-softplus(e);}return s;}
function loglik(y,b0,b1){return validY(y)&&validB(b0,b1)?sum(y,b0,b1):null;}
// "all": every outcome equal. "cut": one value of x splits failures from passes, in either direction.
function separation(y){
 if(!validY(y))return null;
 const a=X.filter((v,i)=>y[i]===0),b=X.filter((v,i)=>y[i]===1);
 if(!a.length||!b.length)return "all";
 return Math.max(...a)<Math.min(...b)||Math.max(...b)<Math.min(...a)?"cut":"none";
}
function fit(y){
 if(separation(y)!=="none")return null;
 const m=X.reduce((s,v)=>s+v,0)/X.length;let c=0,b=0,ll=sum(y,0,0),se=null;   // c is the intercept at the mean of x
 for(let k=0;k<100;k++){
  let g0=0,g1=0,h00=0,h01=0,h11=0;
  for(let i=0;i<X.length;i++){const z=X[i]-m,p=prob(c+b*z),w=p*(1-p),r=y[i]-p;g0+=r;g1+=r*z;h00+=w;h01+=w*z;h11+=w*z*z;}
  const det=h00*h11-h01*h01,d0=(h11*g0-h01*g1)/det,d1=(h00*g1-h01*g0)/det;se=Math.sqrt(h00/det);
  if(Math.abs(d0)+Math.abs(d1)<1e-12)break;
  let t=1,next=sum(y,c+d0-(b+d1)*m,b+d1);
  while(next<ll-1e-13&&t>1e-8){t/=2;next=sum(y,c+t*d0-(b+t*d1)*m,b+t*d1);}
  c+=t*d0;b+=t*d1;ll=next;
 }
 return {b0:c-b*m,b1:b,se,ll:sum(y,c-b*m,b)};
}
window.esaLogFit={X,DEFAULTS,SEPARATED,prob,loglik,separation,fit};

const root=document.getElementById("esa-fit-lab");
if(!root)return;
const AR=root.dataset.locale==="ar";
const iso=s=>"\u2066"+s+"\u2069"; // keeps the minus sign on the left inside Arabic text
const TX=AR?{
 invalid:"أدخل حدًا ثابتًا بين \u2066−100\u2069 و100 وميلًا بين \u2066−20\u2069 و20.",
 rows:["الحد الثابت","الميل","نسبة الأرجحية لكل ساعة","الخطأ المعياري للميل","لوغاريتم الإمكان"],none:"لا يوجد",limit:"أقل من 0",
 chart:"النتائج العشر ومنحناك والمنحنى الملائَم",x:"ساعات الدراسة",
 ok:(a,b)=>"لوغاريتم الإمكان لمنحناك "+iso(a)+"، وأكبر قيمة ممكنة "+iso(b)+".",
 best:"وصل منحناك إلى أكبر قيمة ممكنة تقريبًا.",
 cut:a=>"توجد نقطة قطع واحدة تفصل الراسبين عن الناجحين، فلا توجد تقديرات محدودة. لوغاريتم الإمكان لمنحناك "+iso(a)+"، ويمكن دائمًا رفعه بمنحنى أشد انحدارًا.",
 all:a=>"النتائج كلها متساوية، فلا توجد تقديرات محدودة. لوغاريتم الإمكان لمنحناك "+iso(a)+"."
}:{
 invalid:"Enter an intercept from −100 to 100 and a slope from −20 to 20.",
 rows:["Intercept","Slope","Odds ratio per hour","SE of the slope","Log-likelihood"],none:"none",limit:"below 0",
 chart:"The ten outcomes, your curve and the fitted curve",x:"study hours",
 ok:(a,b)=>"Your curve has log-likelihood "+a+". The largest possible value is "+b+".",
 best:"Your curve is practically at the maximum.",
 cut:a=>"One cut point separates the failures from the passes, so no finite estimates exist. Your curve has log-likelihood "+a+", and a steeper curve can always raise it.",
 all:a=>"All outcomes are equal, so no finite estimates exist. Your curve has log-likelihood "+a+"."
};
const $=id=>document.getElementById(id);
const boxes=X.map(v=>$("esa-fit-y"+v)),b0In=$("esa-fit-b0"),b1In=$("esa-fit-b1"),status=$("esa-fit-status"),body=$("esa-fit-table"),svg=$("esa-fit-chart"),use=$("esa-fit-use");
const NS="http://www.w3.org/2000/svg",minus=s=>s.replace(/-/g,"−");
const fmt=(v,d)=>minus(Math.abs(v)>1e-12&&(Math.abs(v)>=1e5||Math.abs(v)<0.5*Math.pow(10,-d))?v.toExponential(1):v.toFixed(d));
function el(tag,attrs,text){const e=document.createElementNS(NS,tag);for(const k in attrs)e.setAttribute(k,attrs[k]);if(text!==undefined)e.textContent=text;return e;}
function draw(y,b0,b1,f){
 const L=34,R=352,T=14,B=190,px=v=>L+v*(R-L)/11,py=p=>B-p*(B-T);
 svg.appendChild(el("title",{},TX.chart));
 for(const p of [0,0.5,1]){svg.appendChild(el("line",{x1:L,x2:R,y1:py(p),y2:py(p),stroke:"currentColor","stroke-opacity":p===0?".5":".2"}));svg.appendChild(el("text",{x:L-5,y:py(p)+4,"text-anchor":"end","font-size":"11",fill:"currentColor"},String(p)));}
 for(const v of [1,5,10])svg.appendChild(el("text",{x:px(v),y:B+16,"text-anchor":"middle","font-size":"11",fill:"currentColor"},String(v)));
 svg.appendChild(el("text",{x:(L+R)/2,y:B+32,"text-anchor":"middle","font-size":"11",fill:"currentColor"},TX.x));
 const curve=(p0,p1,attrs)=>{let d="";for(let i=0;i<=220;i++){const v=i/20;d+=(i?"L":"M")+px(v).toFixed(1)+" "+py(prob(p0+p1*v)).toFixed(1);}svg.appendChild(el("path",{d,fill:"none",...attrs}));};
 if(f)curve(f.b0,f.b1,{stroke:"#0d9488","stroke-width":"3","data-series":"fitted"});
 curve(b0,b1,{stroke:"#b45309","stroke-width":"2.2","stroke-dasharray":"6 4","data-series":"yours"});
 X.forEach((v,i)=>svg.appendChild(el("circle",{cx:px(v).toFixed(1),cy:py(y[i]),r:"5",fill:y[i]?"#2563eb":"#ffffff",stroke:"#2563eb","stroke-width":"2"})));
}
function render(){
 const y=boxes.map(b=>b.checked?1:0),b0=b0In.value.trim()?Number(b0In.value):NaN,b1=b1In.value.trim()?Number(b1In.value):NaN;
 body.replaceChildren();svg.replaceChildren();
 const f=fit(y),kind=separation(y);use.disabled=!f;
 if(!validB(b0,b1)){status.textContent=TX.invalid;return;}
 const ll=loglik(y,b0,b1),yours=[fmt(b0,3),fmt(b1,3),fmt(Math.exp(b1),3),"—",fmt(ll,3)];
 const best=f?[fmt(f.b0,3),fmt(f.b1,3),fmt(Math.exp(f.b1),3),fmt(f.se,3),fmt(f.ll,3)]:[TX.none,TX.none,TX.none,TX.none,TX.limit];
 TX.rows.forEach((name,i)=>{
  const tr=document.createElement("tr"),th=document.createElement("th");th.scope="row";th.textContent=name;if(AR)th.dir="rtl";tr.appendChild(th);
  for(const v of [yours[i],best[i]]){const td=document.createElement("td");td.textContent=v;tr.appendChild(td);}body.appendChild(tr);});
 draw(y,b0,b1,f);
 status.textContent=f?TX.ok(yours[4],best[4])+(f.ll-ll<5e-4?" "+TX.best:""):TX[kind](yours[4]);
}
function set(y,b0,b1){boxes.forEach((b,i)=>{b.checked=y[i]===1;});b0In.value=String(b0);b1In.value=String(b1);render();}
[...boxes,b0In,b1In].forEach(e=>e.addEventListener("change",render));
use.addEventListener("click",()=>{const f=fit(boxes.map(b=>b.checked?1:0));if(f){b0In.value=f.b0.toFixed(3);b1In.value=f.b1.toFixed(3);render();}});
$("esa-fit-separate").addEventListener("click",()=>set(SEPARATED,-5.5,1));
$("esa-fit-reset").addEventListener("click",()=>set(DEFAULTS.y,DEFAULTS.b0,DEFAULTS.b1));
render();
})();
