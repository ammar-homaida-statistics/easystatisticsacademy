/* Batch #131: sampling bias against sample size.
   Population: 30% in group A (mean 70), 70% in group B (mean 40), SD 15 inside each group; true mean 49.
   Each member of A is k times as likely to enter the sample as a member of B, so the sample share of A is
     q = 0.3k / (0.3k + 0.7), the sample mean has expectation 40 + 30q, bias 30(q - 0.3),
     and one observation has variance 15^2 + 30^2 q(1 - q).
   Approximate coverage of mean +/- 1.96 SE for the true mean: Phi(1.96 - d) - Phi(-1.96 - d), d = bias/SE.
   Pure math is exposed on window.esaSampBias before any DOM work. Bilingual-ready:
   a page may set data-locale="ar" on #esa-sampbias-lab and reuse the same element IDs. */
(function(){
"use strict";
const DEFAULTS={k:2,n:100,seed:131},POP={share:0.3,a:70,b:40,sd:15,mean:49},Z=1.959963984540054,REPS=1000,SHOWN=20;
function rng(seed){let a=seed>>>0;return function(){a=(a+0x6D2B79F5)|0;let t=Math.imul(a^(a>>>15),1|a);t=(t+Math.imul(t^(t>>>7),61|t))^t;return ((t^(t>>>14))>>>0)/4294967296;};}
function normal(r){let u;do{u=r();}while(u===0);return Math.sqrt(-2*Math.log(u))*Math.cos(2*Math.PI*r());}
/* Standard normal distribution function: series near 0, continued fraction in the tail. */
function phi(z){const x=Math.abs(z),d=Math.exp(-x*x/2)/Math.sqrt(2*Math.PI);let tail;
 if(x<3){let term=x,sum=x;for(let i=1;i<200;i++){term*=x*x/(2*i+1);sum+=term;if(term<1e-17*sum)break;}tail=0.5-d*sum;}
 else{let f=0;for(let i=80;i>0;i--)f=i/(x+f);tail=d/(x+f);}
 return z<0?tail:1-tail;}
function valid(k,n,seed){return Number.isFinite(k)&&k>=0.1&&k<=10&&Number.isInteger(n)&&n>=20&&n<=2000&&Number.isInteger(seed)&&seed>=1&&seed<=2147483646;}
function theory(k,n){const q=k*POP.share/(k*POP.share+1-POP.share),gap=POP.a-POP.b,bias=gap*(q-POP.share),se=Math.sqrt((POP.sd*POP.sd+gap*gap*q*(1-q))/n),d=bias/se;
 return {share:q,center:POP.mean+bias,bias,se,coverage:phi(Z-d)-phi(-Z-d)};}
function analyze(k,n,seed){
 if(!valid(k,n,seed))return null;
 const t=theory(k,n),r=rng(seed),shown=[];let hit=0,sum=0;
 for(let j=0;j<REPS;j++){let m=0,s=0;
  for(let i=1;i<=n;i++){const y=(r()<t.share?POP.a:POP.b)+POP.sd*normal(r),e=y-m;m+=e/i;s+=e*(y-m);}
  const h=Z*Math.sqrt(s/(n-1)/n),lo=m-h,hi=m+h;if(lo<=POP.mean&&POP.mean<=hi)hit++;sum+=m;if(j<SHOWN)shown.push([lo,m,hi]);}
 return Object.assign(t,{simCenter:sum/REPS,simCoverage:hit/REPS,shown});
}
window.esaSampBias={DEFAULTS,POP,REPS,phi,valid,theory,analyze};

const root=document.getElementById("esa-sampbias-lab");
if(!root)return;
const AR=root.dataset.locale==="ar",iso=v=>AR?"\u2066"+v+"\u2069":v;
const TX=AR?{
 invalid:"أدخل نسبة وصول من 0.1 إلى 10، وحجم عيّنة صحيحًا من 20 إلى 2000، وبذرة صحيحة من 1 إلى 2147483646.",
 rows:["حصة المجموعة A في العيّنة","متوسط التقديرات","التحيز","الخطأ المعياري","تغطية فترة 95%"],chart:"عشرون فترة ثقة 95% والمتوسط الحقيقي 49",
 none:"العيّنة غير متحيزة: التحيز صفر، والتغطية قريبة من 95% مهما كان حجم العيّنة.",
 biased:(c,n)=>"العيّنة متحيزة. تشمل نحو "+iso(c)+" فقط من الفترات المتوسط الحقيقي عند n = "+iso(n)+". زيادة n تضيّق الفترة ولا تنقل مركزها."
}:{
 invalid:"Enter a reach ratio from 0.1 to 10, a whole-number sample size from 20 to 2000 and a whole-number seed from 1 to 2147483646.",
 rows:["Share of group A in the sample","Average estimate","Bias","Standard error","Coverage of the 95% interval"],chart:"Twenty 95% intervals and the true mean 49",
 none:"No sampling bias: the bias is 0 and coverage stays near 95% at every sample size.",
 biased:(c,n)=>"The sampling is biased. Only about "+c+" of the intervals contain the true mean at n = "+n+". A larger n narrows the interval; it does not move its center."
};
const $=id=>document.getElementById(id),NS="http://www.w3.org/2000/svg",F={k:$("esa-sampbias-k"),n:$("esa-sampbias-n"),seed:$("esa-sampbias-seed")};
const status=$("esa-sampbias-status"),body=$("esa-sampbias-table"),svg=$("esa-sampbias-chart");
const num=e=>e.value.trim()===""?NaN:Number(e.value),fmt=(v,d)=>{const s=Math.abs(v).toFixed(d);return (v<0&&Number(s)!==0?"−":"")+s;},pct=v=>(100*v).toFixed(1)+"%";
function el(tag,attrs,text){const e=document.createElementNS(NS,tag);for(const k in attrs)e.setAttribute(k,attrs[k]);if(text!==undefined)e.textContent=text;return e;}
function draw(r){
 const W=360,H=230,L=12,R=12,all=r.shown.flat().concat(POP.mean),lo=Math.min(...all)-1,hi=Math.max(...all)+1,X=v=>(L+(v-lo)/(hi-lo)*(W-L-R)).toFixed(1);
 svg.appendChild(el("title",{},TX.chart));
 r.shown.forEach((c,i)=>{const y=12+i*9.5,ok=c[0]<=POP.mean&&POP.mean<=c[2],col=ok?"#2563eb":"#b91c1c";
  svg.appendChild(el("line",{x1:X(c[0]),x2:X(c[2]),y1:y,y2:y,stroke:col,"stroke-width":2,"stroke-dasharray":ok?"none":"5 3","data-hit":ok?"1":"0"}));
  svg.appendChild(el("circle",{cx:X(c[1]),cy:y,r:2.6,fill:col}));});
 svg.appendChild(el("line",{x1:X(POP.mean),x2:X(POP.mean),y1:4,y2:202,stroke:"currentColor","stroke-width":1.5}));
 svg.appendChild(el("text",{x:X(POP.mean),y:220,"text-anchor":Number(X(POP.mean))<24?"start":Number(X(POP.mean))>W-24?"end":"middle","font-size":12,fill:"currentColor"},"μ = 49"));
}
function render(){
 body.replaceChildren();svg.replaceChildren();
 const n=num(F.n),r=analyze(num(F.k),n,num(F.seed));
 if(!r){status.textContent=TX.invalid;return;}
 const vals=[[pct(r.share),"—"],[fmt(r.center,2),fmt(r.simCenter,2)],[fmt(r.bias,2),fmt(r.simCenter-POP.mean,2)],[fmt(r.se,2),"—"],[pct(r.coverage),pct(r.simCoverage)]];
 TX.rows.forEach((name,i)=>{const tr=document.createElement("tr"),th=document.createElement("th");th.scope="row";th.textContent=name;tr.appendChild(th);
  for(const v of vals[i]){const td=document.createElement("td");td.dir="ltr";td.textContent=v;tr.appendChild(td);}body.appendChild(tr);});
 draw(r);status.textContent=Math.abs(r.bias)<1e-9?TX.none:TX.biased(pct(r.coverage),n);
}
const load=v=>{for(const k in v)F[k].value=String(v[k]);render();};
for(const k in F)F[k].addEventListener("change",render);
$("esa-sampbias-large").addEventListener("click",()=>load({n:1000}));
$("esa-sampbias-fair").addEventListener("click",()=>load({k:1}));
$("esa-sampbias-new").addEventListener("click",()=>{const s=num(F.seed);load({seed:Number.isInteger(s)&&s>=1&&s<2147483646?s+1:1});});
$("esa-sampbias-reset").addEventListener("click",()=>load(DEFAULTS));
render();
})();
