/* Batch #143: which combinations of two slopes can be estimated when the predictors are correlated?
   Model y = b0 + 1 x1 + 0.5 x2 + e, normal errors with SD s; both predictors are centred with variance 1 (divisor n) and correlation r.
   The least squares slopes are exactly bivariate normal: Var(b1) = Var(b2) = s^2/(n(1-r^2)), correlation -r,
   Var(b1+b2) = 2s^2/(n(1+r)), Var(b1-b2) = 2s^2/(n(1-r)). The dots are 1000 draws from this distribution, one per imagined study.
   Wrong sign: exact normal probability that the estimate has the opposite sign of the true value.
   Pure math is exposed on window.esaColle before any DOM work. Bilingual through data-locale="ar" on #esa-colle-lab. */
(function(){
"use strict";
const DEFAULTS={r:0.9,n:50,s:2,seed:143},B=[1,0.5],REPS=1000,SHOWN=300;
function rng(seed){let a=seed>>>0;return function(){a=(a+0x6D2B79F5)|0;let t=Math.imul(a^(a>>>15),1|a);t=(t+Math.imul(t^(t>>>7),61|t))^t;return ((t^(t>>>14))>>>0)/4294967296;};}
const valid=(r,n,s,seed)=>[r,n,s,seed].every(v=>typeof v==="number"&&Number.isFinite(v))&&Math.abs(r)<=.99&&Number.isInteger(n)&&n>=10&&n<=1000&&s>=.1&&s<=10&&Number.isInteger(seed)&&seed>=1&&seed<=2147483646;
/* Lower tail of the standard normal distribution at -z, z >= 0: Simpson's rule on [z, z + 10]. */
function tail(z){const f=x=>Math.exp(-x*x/2),N=2000,h=10/N;let a=f(z)+f(z+10);for(let i=1;i<N;i++)a+=f(z+i*h)*(i%2?4:2);return a*h/3/Math.sqrt(2*Math.PI);}
function exact(r,n,s){
 const one=s/Math.sqrt(n*(1-r*r)),sum=s*Math.sqrt(2/(n*(1+r))),diff=s*Math.sqrt(2/(n*(1-r)));
 return [["b1",B[0],one],["b2",B[1],one],["sum",B[0]+B[1],sum],["diff",B[0]-B[1],diff]].map(([key,value,sd])=>({key,value,sd,wrong:tail(value/sd)}));
}
function draws(r,n,s,seed){
 const z=rng(seed),sd=s/Math.sqrt(n*(1-r*r)),c=Math.sqrt(1-r*r),out=[];
 for(let i=0;i<REPS;i++){const m=Math.sqrt(-2*Math.log(1-z())),a=2*Math.PI*z(),u=m*Math.cos(a),v=m*Math.sin(a);out.push([B[0]+sd*u,B[1]+sd*(-r*u+c*v)]);}
 return out;
}
function analyze(r,n,s,seed){
 if(!valid(r,n,s,seed))return null;
 const d=draws(r,n,s,seed),q=exact(r,n,s),f=[p=>p[0],p=>p[1],p=>p[0]+p[1],p=>p[0]-p[1]];
 q.forEach((row,i)=>{const v=d.map(f[i]),m=v.reduce((a,b)=>a+b,0)/REPS;row.simSD=Math.sqrt(v.reduce((a,b)=>a+(b-m)**2,0)/(REPS-1));});
 return {rows:q,vif:1/(1-r*r),index:Math.sqrt((1+Math.abs(r))/(1-Math.abs(r))),draws:d};
}
window.esaColle={DEFAULTS,B,REPS,valid,tail,exact,draws,analyze};

const root=document.getElementById("esa-colle-lab");
if(!root)return;
const $=id=>document.getElementById(id),NS="http://www.w3.org/2000/svg",E={r:$("esa-colle-r"),n:$("esa-colle-n"),s:$("esa-colle-s"),seed:$("esa-colle-seed")};
const status=$("esa-colle-status"),body=$("esa-colle-table"),svg=$("esa-colle-chart"),AR=root.dataset.locale==="ar",iso=v=>"\u2066"+v+"\u2069",NAMES=AR?{b1:"الميل 1",b2:"الميل 2",sum:"المجموع",diff:"الفرق"}:{b1:"Slope 1",b2:"Slope 2",sum:"Sum",diff:"Difference"};
const read=e=>e.value.trim()===""?NaN:Number(e.value),pct=v=>v<.0005?(AR?iso("< 0.1%"):"< 0.1%"):(100*v).toFixed(1)+"%";
function el(tag,attrs,text){const e=document.createElementNS(NS,tag);for(const k in attrs)e.setAttribute(k,attrs[k]);if(text!==undefined)e.textContent=text;svg.appendChild(e);}
/* Estimated slopes, same scale on both axes, centred at the true values. */
function draw(q,r){
 const h=Math.max(.6,3.6*q.rows[0].sd),X=v=>190+(v-B[0])/h*140,Y=v=>150-(v-B[1])/h*140,inside=p=>Math.abs(p[0]-B[0])<=h&&Math.abs(p[1]-B[1])<=h;
 svg.setAttribute("aria-label",AR?"الميول المقدَّرة في 300 دراسة متخيَّلة. القيم الحقيقية: الميل 1 يساوي 1، والميل 2 يساوي 0.5. وارتباط التقديرين هو "+iso((-r||0).toFixed(2).replace("-","\u2212"))+".":"Estimated slopes in 300 imagined studies. True values: slope 1 is 1, slope 2 is 0.5. The correlation of the two estimates is "+(-r||0).toFixed(2)+".");
 el("rect",{x:50,y:10,width:280,height:280,fill:"none",stroke:"currentColor"});
 for(const p of q.draws.slice(0,SHOWN))if(inside(p))el("circle",{cx:X(p[0]).toFixed(1),cy:Y(p[1]).toFixed(1),r:2.2,fill:"#0f766e","fill-opacity":.55});
 if(Math.abs(B[0])<h)el("line",{x1:X(0),x2:X(0),y1:10,y2:290,stroke:"currentColor","stroke-dasharray":"4 4"});
 if(Math.abs(B[1])<h)el("line",{x1:50,x2:330,y1:Y(0),y2:Y(0),stroke:"currentColor","stroke-dasharray":"4 4"});
 el("circle",{cx:190,cy:150,r:7,fill:"none",stroke:"#c2410c","stroke-width":3});
 const label=v=>v.toFixed(1).replace("-","\u2212");
 for(const [v,x,a] of [[B[0]-h,50,"start"],[B[0],190,"middle"],[B[0]+h,330,"end"]])el("text",{x,y:305,"text-anchor":a,"font-size":11,fill:"currentColor"},label(v));
 for(const [v,y] of [[B[1]-h,290],[B[1],154],[B[1]+h,20]])el("text",{x:45,y,"text-anchor":"end","font-size":11,fill:"currentColor"},label(v));
 el("text",{x:190,y:322,"text-anchor":"middle","font-size":12,fill:"currentColor"},AR?"تقدير الميل 1":"estimate of slope 1");
 el("text",{x:14,y:150,"text-anchor":"middle","font-size":12,fill:"currentColor",transform:"rotate(-90 14 150)"},AR?"تقدير الميل 2":"estimate of slope 2");
}
function render(){
 body.replaceChildren();svg.replaceChildren();
 const r=read(E.r),q=analyze(r,read(E.n),read(E.s),read(E.seed));
 if(!q){status.textContent=AR?"أدخل ارتباطًا من "+iso("\u22120.99")+" إلى 0.99، وعددًا صحيحًا من الحالات من 10 إلى 1000، وانحرافًا معياريًا للخطأ من 0.1 إلى 10، وبذرة صحيحة من 1 إلى 2147483646.":"Enter a correlation from \u22120.99 to 0.99, a whole number of cases from 10 to 1000, an error SD from 0.1 to 10 and a whole-number seed from 1 to 2147483646.";return;}
 for(const row of q.rows){
  const tr=document.createElement("tr"),th=document.createElement("th");th.scope="row";th.textContent=NAMES[row.key];tr.appendChild(th);
  for(const c of [row.value.toFixed(1),row.sd.toFixed(3),row.simSD.toFixed(3),pct(row.wrong)]){const td=document.createElement("td");td.textContent=c;tr.appendChild(td);}body.appendChild(tr);}
 draw(q,r);
 const a=q.rows[2].sd,b=q.rows[3].sd;
 status.textContent=AR?"عامل تضخم التباين "+q.vif.toFixed(2)+"، ومؤشر الشرط "+q.index.toFixed(1)+". "+(Math.abs(a/b-1)<.005?"المجموع والفرق متساويان في الدقة.":"دقة "+(a<b?"المجموع":"الفرق")+" تبلغ "+(Math.max(a,b)/Math.min(a,b)).toFixed(1)+" أمثال دقة "+(a<b?"الفرق":"المجموع")+"."):"VIF "+q.vif.toFixed(2)+", condition index "+q.index.toFixed(1)+". "+(Math.abs(a/b-1)<.005?"The sum and the difference are equally precise.":"The "+(a<b?"sum":"difference")+" is estimated "+(Math.max(a,b)/Math.min(a,b)).toFixed(1)+" times as precisely as the "+(a<b?"difference":"sum")+".");
}
const load=v=>{for(const k in v)E[k].value=String(v[k]);render();};
for(const k in E)E[k].addEventListener("change",render);
$("esa-colle-new").addEventListener("click",()=>{const s=read(E.seed);load({seed:Number.isInteger(s)&&s>=1&&s<2147483646?s+1:1});});
$("esa-colle-reset").addEventListener("click",()=>load(DEFAULTS));
render();
})();
