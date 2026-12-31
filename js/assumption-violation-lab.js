/* Batch #135: what a violated assumption does to the usual results of simple linear regression.
   n equally spaced x from -1 to 1, mean 1 + 2x, average error variance 1, strength s from 0 to 1.
   none; curve: mean + 2s x^2 (A1); spread: SD proportional to 1 + 0.9 s x (A2); serial: corr(e_i, e_j) = (0.9 s)^|i-j| (A3);
   skew: error (1 - s)Z + s(E - 1), scaled to variance 1, Z normal and E exponential (A4).
   Exact: bias w'm - target, SD = sqrt(w'Vw), E(s^2) = (tr(MV) + m'Mm)/(n - 2). Coverage: simulation, 4000 samples.
   Pure math is exposed on window.esaViolation before any DOM work. Bilingual through data-locale="ar" on #esa-viol-lab. */
(function(){
"use strict";
const DEFAULTS={kind:"spread",strength:0.8,n:40,x0:1,seed:135},KINDS=["none","curve","spread","serial","skew"],REPS=4000;
function rng(seed){let a=seed>>>0;return function(){a=(a+0x6D2B79F5)|0;let t=Math.imul(a^(a>>>15),1|a);t=(t+Math.imul(t^(t>>>7),61|t))^t;return ((t^(t>>>14))>>>0)/4294967296;};}
const num=v=>typeof v==="number"&&Number.isFinite(v);
const valid=(kind,s,n,x0,seed)=>KINDS.includes(kind)&&num(s)&&s>=0&&s<=1&&Number.isInteger(n)&&n>=10&&n<=200&&num(x0)&&x0>=-1&&x0<=1&&Number.isInteger(seed)&&seed>=1&&seed<=2147483646;
function lgamma(z){const c=[76.18009172947146,-86.50532032941677,24.01409824083091,-1.231739572450155,.001208650973866179,-.000005395239384953];let y=z,t=z+5.5;t-=(z+.5)*Math.log(t);let s=1.000000000190015;for(const v of c)s+=v/++y;return -t+Math.log(2.5066282746310005*s/z);}
/* 97.5% point of the t distribution: Simpson's rule for the density and bisection. */
function tcrit(df){const k=Math.exp(lgamma((df+1)/2)-lgamma(df/2))/Math.sqrt(df*Math.PI),f=x=>k*Math.pow(1+x*x/df,-(df+1)/2);let a=1.9,b=2.6;
 for(let i=0;i<40;i++){const m=(a+b)/2,N=200,h=m/N;let s=f(0)+f(m);for(let j=1;j<N;j++)s+=f(j*h)*(j%2?4:2);if(s*h/3<.475)a=m;else b=m;}return (a+b)/2;}
const at=(kind,s,x)=>({mean:1+2*x+(kind==="curve"?2*s*x*x:0),raw:kind==="spread"?1+.9*s*x:1});
function setup(kind,s,n,x0){
 const x=Array.from({length:n},(_,i)=>-1+2*i/(n-1)),sxx=x.reduce((a,v)=>a+v*v,0),info=x.map(v=>at(kind,s,v)),scale=Math.sqrt(info.reduce((a,v)=>a+v.raw*v.raw,0)/n);
 const mean=info.map(v=>v.mean),sd=info.map(v=>v.raw/scale),p=at(kind,s,x0),rho=kind==="serial"?.9*s:0;
 return {x,sxx,mean,sd,rho,target:{slope:2,mean:p.mean},sdNew:p.raw/scale,w:{slope:x.map(v=>v/sxx),mean:x.map(v=>1/n+x0*v/sxx)},h0:1/n+x0*x0/sxx};
}
function exact(kind,s,n,x0){
 const d=setup(kind,s,n,x0),cov=(i,j)=>(d.rho?Math.pow(d.rho,Math.abs(i-j)):i===j?1:0)*d.sd[i]*d.sd[j];
 let tr=0,fit=0;for(let i=0;i<n;i++)for(let j=0;j<n;j++){const h=1/n+d.x[i]*d.x[j]/d.sxx,m=(i===j?1:0)-h;tr+=m*cov(i,j);fit+=m*d.mean[i]*d.mean[j];}
 const s2=(tr+fit)/(n-2),out={s2};
 for(const k of ["slope","mean"]){const w=d.w[k];let e=0,v=0;for(let i=0;i<n;i++){e+=w[i]*d.mean[i];for(let j=0;j<n;j++)if(d.rho||i===j)v+=w[i]*w[j]*cov(i,j);}
  out[k]={bias:e-d.target[k],sd:Math.sqrt(v),se:Math.sqrt(s2*(k==="slope"?1/d.sxx:d.h0))};}
 out.fresh={bias:out.mean.bias,sd:Math.sqrt(out.mean.sd**2+d.sdNew**2),se:Math.sqrt(s2*(1+d.h0))};
 return out;
}
function simulate(kind,s,n,x0,seed){
 const d=setup(kind,s,n,x0),r=rng(seed),t=tcrit(n-2),z=()=>Math.sqrt(-2*Math.log(1-r()))*Math.cos(2*Math.PI*r()),k=Math.hypot(1-s,s);
 const err=kind==="skew"?()=>((1-s)*z()+s*(-Math.log(1-r())-1))/k:z,hit={slope:0,mean:0,fresh:0},y=new Array(n),step=Math.sqrt(1-d.rho*d.rho);
 for(let q=0;q<REPS;q++){
  let e=0,b0=0,b1=0;for(let i=0;i<n;i++){const u=err();e=d.rho&&i?d.rho*e+step*u:u;y[i]=d.mean[i]+d.sd[i]*e;b0+=y[i];b1+=d.x[i]*y[i];}
  b0/=n;b1/=d.sxx;let sse=0;for(let i=0;i<n;i++)sse+=(y[i]-b0-b1*d.x[i])**2;
  const sd=Math.sqrt(sse/(n-2)),fit=b0+b1*x0,fresh=d.target.mean+d.sdNew*err();
  if(Math.abs(b1-2)<=t*sd/Math.sqrt(d.sxx))hit.slope++;if(Math.abs(fit-d.target.mean)<=t*sd*Math.sqrt(d.h0))hit.mean++;if(Math.abs(fit-fresh)<=t*sd*Math.sqrt(1+d.h0))hit.fresh++;
 }
 for(const v in hit)hit[v]/=REPS;return hit;
}
function analyze(kind,s,n,x0,seed){if(!valid(kind,s,n,x0,seed))return null;const e=exact(kind,s,n,x0),c=simulate(kind,s,n,x0,seed);for(const k in c)e[k].cover=c[k];return e;}
window.esaViolation={DEFAULTS,KINDS,REPS,valid,tcrit,setup,exact,analyze};

const root=document.getElementById("esa-viol-lab");
if(!root)return;
const $=id=>document.getElementById(id),NS="http://www.w3.org/2000/svg",E={kind:$("esa-viol-kind"),strength:$("esa-viol-strength"),n:$("esa-viol-n"),x0:$("esa-viol-x0"),seed:$("esa-viol-seed")};
const status=$("esa-viol-status"),body=$("esa-viol-table"),svg=$("esa-viol-chart"),AR=root.dataset.locale==="ar",iso=v=>"\u2066"+v+"\u2069",NAMES=AR?{slope:"الميل",mean:"المتوسط",fresh:"حالة جديدة"}:{slope:"Slope",mean:"Mean",fresh:"New case"};
const read=e=>e.value.trim()===""?NaN:Number(e.value),fix=(v,d)=>{const s=v.toFixed(d);return Number(s)===0?(0).toFixed(d):s.replace("-","−");},pct=v=>(100*v).toFixed(1)+"%";
function el(tag,attrs,text){const e=document.createElementNS(NS,tag);for(const k in attrs)e.setAttribute(k,attrs[k]);if(text!==undefined)e.textContent=text;svg.appendChild(e);}
function draw(r){
 const X=v=>108+Math.max(0,Math.min(1,v))*220;svg.setAttribute("aria-label",(AR?"التغطية المحاكاة لفترات 95%: ":"Simulated coverage of the 95% intervals: ")+Object.keys(NAMES).map(k=>NAMES[k]+" "+pct(r[k].cover)).join(AR?"، ":", "));
 Object.keys(NAMES).forEach((k,i)=>{const y=14+i*34,ok=Math.abs(r[k].cover-.95)<=.015;
  el("text",{x:102,y:y+14,"text-anchor":"end","font-size":12,fill:"currentColor"},NAMES[k]);el("rect",{x:108,y,width:(X(r[k].cover)-108).toFixed(1),height:20,fill:ok?"#0f766e":"#c2410c","data-bar":k});});
 el("line",{x1:X(.95),x2:X(.95),y1:6,y2:112,stroke:"currentColor","stroke-width":2,"stroke-dasharray":"5 3"});
 for(const p of [0,.5,.95])el("text",{x:X(p),y:128,"text-anchor":"middle","font-size":11,fill:"currentColor"},Math.round(100*p)+"%");
}
function render(){
 body.replaceChildren();svg.replaceChildren();
 const kind=E.kind.value,r=analyze(kind,read(E.strength),read(E.n),read(E.x0),read(E.seed));
 if(!r){status.textContent=AR?"أدخل شدة من 0 إلى 1، وعددًا صحيحًا من المشاهدات من 10 إلى 200، وقيمة x₀ من "+iso("−1")+" إلى 1، وبذرة صحيحة من 1 إلى 2147483646.":"Enter a strength from 0 to 1, a whole number of observations from 10 to 200, x₀ from −1 to 1 and a whole-number seed from 1 to 2147483646.";return;}
 for(const k in NAMES){const tr=document.createElement("tr"),th=document.createElement("th");th.scope="row";th.textContent=NAMES[k];tr.appendChild(th);
  for(const c of [fix(r[k].bias,3),r[k].sd.toFixed(3),r[k].se.toFixed(3),pct(r[k].cover)]){const td=document.createElement("td");td.textContent=c;tr.appendChild(td);}body.appendChild(tr);}
 draw(r);
 const bad=Object.keys(NAMES).filter(k=>Math.abs(r[k].cover-.95)>.015).map(k=>NAMES[k].toLowerCase());
 status.textContent=AR?(bad.length?"تختلف التغطية عن 95% بأكثر من 1.5 نقطة مئوية في: "+bad.join("، ")+".":"تغطية الفترات الثلاث كلها ضمن 1.5 نقطة مئوية من 95%."):bad.length?"Coverage differs from 95% by more than 1.5 points for: "+bad.join(", ")+".":"All three intervals have a coverage within 1.5 points of 95%.";
}
const load=v=>{for(const k in v)E[k].value=String(v[k]);render();};
for(const k in E)E[k].addEventListener("change",render);
$("esa-viol-new").addEventListener("click",()=>{const s=read(E.seed);load({seed:Number.isInteger(s)&&s>=1&&s<2147483646?s+1:1});});
$("esa-viol-reset").addEventListener("click",()=>load(DEFAULTS));
render();
})();
