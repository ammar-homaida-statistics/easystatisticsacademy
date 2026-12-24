/* Batch #135: CDF, jumps and quantiles for a discrete, a continuous and a mixed distribution.
   die:   fair die.   wait: exponential, mean 5.   mixed: 0 with probability 0.3, otherwise exponential with mean 5.
   Quantile: Q(u) = min{x : F(x) >= u}. Simulation: Q(U) with U uniform has the CDF F.
   Pure math is exposed on window.esaQuantile before any DOM work. Bilingual:
   a page may set data-locale="ar" on #esa-quant-lab and reuse the same element IDs. */
(function(){
"use strict";
const DEFAULTS={dist:"mixed",x:0,u:0.5,seed:135},MEAN=5,ZERO=0.3,DRAWS=5000,EPS=1e-12;
const DISTS={
 die:{F:x=>x<1?0:Math.min(6,Math.floor(x+EPS))/6,left:x=>x<=1?0:Math.min(6,Math.ceil(x-EPS)-1)/6,Q:u=>Math.max(1,Math.ceil(6*u-1e-9)),mean:3.5,max:7},
 wait:{F:x=>x<=0?0:-Math.expm1(-x/MEAN),left:x=>x<=0?0:-Math.expm1(-x/MEAN),Q:u=>-MEAN*Math.log1p(-u),mean:MEAN,max:20},
 mixed:{F:x=>x<0?0:1-(1-ZERO)*Math.exp(-x/MEAN),left:x=>x<=0?0:1-(1-ZERO)*Math.exp(-x/MEAN),Q:u=>u<=ZERO+EPS?0:-MEAN*Math.log((1-u)/(1-ZERO)),mean:(1-ZERO)*MEAN,max:20}
};
function rng(seed){let a=seed>>>0;return function(){a=(a+0x6D2B79F5)|0;let t=Math.imul(a^(a>>>15),1|a);t=(t+Math.imul(t^(t>>>7),61|t))^t;return ((t^(t>>>14))>>>0)/4294967296;};}
const num=v=>typeof v==="number"&&Number.isFinite(v);
const valid=(dist,x,u,seed)=>Object.prototype.hasOwnProperty.call(DISTS,dist)&&num(x)&&Math.abs(x)<=100&&num(u)&&u>=0.001&&u<=0.999&&Number.isInteger(seed)&&seed>=1&&seed<=2147483646;
function analyze(dist,x,u,seed){
 if(!valid(dist,x,u,seed))return null;
 const D=DISTS[dist],F=D.F(x),left=D.left(x),q=D.Q(u),r=rng(seed);let below=0,sum=0;
 for(let i=0;i<DRAWS;i++){const v=D.Q(r());if(v<=x)below++;sum+=v;}
 return {F,left,point:F-left,q,atQ:D.F(q),leftQ:D.left(q),mean:D.mean,share:below/DRAWS,average:sum/DRAWS};
}
window.esaQuantile={DEFAULTS,DISTS,DRAWS,valid,analyze};

const root=document.getElementById("esa-quant-lab");
if(!root)return;
const AR=root.dataset.locale==="ar",iso=v=>AR?"\u2066"+v+"\u2069":String(v);
const TX=AR?{
 invalid:"اختر توزيعًا وأدخل قيمة من "+iso("−100")+" إلى 100، واحتمالًا من 0.001 إلى 0.999، وبذرة صحيحة من 1 إلى 2147483646.",
 rows:["F(x)","P(X = x)","P(X < x)","Q(u)","F(Q(u))","المتوسط النظري","متوسط 5000 قيمة مولَّدة","نسبة القيم المولَّدة ≤ x"],
 chart:"دالة التوزيع التراكمي مع خط أفقي عند الاحتمال المختار",
 jump:(q,a,b,u)=>"للدالة قفزة عند "+iso(q)+" من "+iso(a)+" إلى "+iso(b)+"، والاحتمال "+iso(u)+" يقع عليها. لذلك "+iso("F(Q(u))")+" ليست بالضرورة "+iso("u")+".",
 smooth:(q,u)=>"الدالة متصلة عند "+iso(q)+"، ولذلك "+iso("F(Q(u)) = "+u)+"."
}:{
 invalid:"Choose a distribution and enter a value from −100 to 100, a probability from 0.001 to 0.999 and a whole-number seed from 1 to 2147483646.",
 rows:["F(x)","P(X = x)","P(X < x)","Q(u)","F(Q(u))","Theoretical mean","Mean of 5000 generated values","Share of generated values ≤ x"],
 chart:"Cumulative distribution function with a horizontal line at the chosen probability",
 jump:(q,a,b,u)=>"The CDF jumps at "+q+" from "+a+" to "+b+", and the probability "+u+" falls on this jump. So F(Q(u)) need not equal u.",
 smooth:(q,u)=>"The CDF is continuous at "+q+", so F(Q(u)) = "+u+"."
};
const $=id=>document.getElementById(id),NS="http://www.w3.org/2000/svg",E={dist:$("esa-quant-dist"),x:$("esa-quant-x"),u:$("esa-quant-u"),seed:$("esa-quant-seed")};
const status=$("esa-quant-status"),body=$("esa-quant-table"),svg=$("esa-quant-chart");
const read=e=>e.value.trim()===""?NaN:Number(e.value),fix=(v,d)=>{const s=v.toFixed(d);return Number(s)===0?(0).toFixed(d):s.replace("-","−");},trim=v=>String(Number(v.toFixed(3))).replace("-","−");
function el(tag,attrs,text){const e=document.createElementNS(NS,tag);for(const k in attrs)e.setAttribute(k,attrs[k]);if(text!==undefined)e.textContent=text;svg.appendChild(e);return e;}
function draw(dist,u,r){
 const D=DISTS[dist],lo=-1,X=v=>36+(v-lo)/(D.max-lo)*310,Y=p=>176-p*150;svg.setAttribute("aria-label",TX.chart);
 for(const p of [0,.5,1]){el("line",{x1:36,x2:346,y1:Y(p),y2:Y(p),stroke:"currentColor","stroke-opacity":p?.2:.7});el("text",{x:30,y:Y(p)+4,"text-anchor":"end","font-size":11,fill:"currentColor"},String(p));}
 for(let v=0;v<=D.max;v+=dist==="die"?1:5)el("text",{x:X(v).toFixed(1),y:194,"text-anchor":"middle","font-size":11,fill:"currentColor"},String(v));
 const line=(a,b,y1,y2,dash)=>el("line",{x1:X(a).toFixed(1),x2:X(b).toFixed(1),y1:Y(y1).toFixed(1),y2:Y(y2).toFixed(1),stroke:"#1d4ed8","stroke-width":dash?1:2.5,...(dash?{"stroke-dasharray":"2 3"}:{})});
 const dot=(v,p,full)=>el("circle",{cx:X(v).toFixed(1),cy:Y(p).toFixed(1),r:3.5,fill:full?"#1d4ed8":"#fff",stroke:"#1d4ed8","stroke-width":1.5,"data-jump":full?"value":"limit"});
 if(dist==="die"){for(let k=0;k<=6;k++){line(k?k:lo,k<6?k+1:D.max,k/6,k/6);if(k){line(k,k,(k-1)/6,k/6,true);dot(k,(k-1)/6,false);dot(k,k/6,true);}}}
 else{line(lo,0,0,0);let d="";for(let i=0;i<=100;i++){const v=D.max*i/100;d+=(i?"L":"M")+X(v).toFixed(1)+" "+Y(D.F(v)).toFixed(1);}el("path",{d,fill:"none",stroke:"#1d4ed8","stroke-width":2.5});
  if(dist==="mixed"){line(0,0,0,ZERO,true);dot(0,0,false);dot(0,ZERO,true);}}
 const end=Math.min(r.q,D.max);
 el("line",{x1:36,x2:X(end).toFixed(1),y1:Y(u).toFixed(1),y2:Y(u).toFixed(1),stroke:"#c2410c","stroke-width":2,"stroke-dasharray":"6 4"});
 if(r.q<=D.max)el("line",{x1:X(r.q).toFixed(1),x2:X(r.q).toFixed(1),y1:Y(u).toFixed(1),y2:176,stroke:"#c2410c","stroke-width":2,"stroke-dasharray":"6 4","data-quantile":1});
}
function render(){
 body.replaceChildren();svg.replaceChildren();
 const dist=E.dist.value,x=read(E.x),u=read(E.u),r=analyze(dist,x,u,read(E.seed));
 if(!r){status.textContent=TX.invalid;return;}
 [r.F,r.point,r.left,r.q,r.atQ,r.mean,r.average,r.share].forEach((v,i)=>{const tr=document.createElement("tr"),th=document.createElement("th"),td=document.createElement("td");
  th.scope="row";if(i<5)th.dir="ltr";th.textContent=TX.rows[i];td.dir="ltr";td.textContent=fix(v,3);tr.append(th,td);body.appendChild(tr);});
 draw(dist,u,r);
 status.textContent=r.atQ-r.leftQ>1e-9?TX.jump(trim(r.q),fix(r.leftQ,3),fix(r.atQ,3),trim(u)):TX.smooth(trim(r.q),trim(u));
}
const load=v=>{for(const k in v)E[k].value=String(v[k]);render();};
for(const k in E)E[k].addEventListener("change",render);
$("esa-quant-low").addEventListener("click",()=>load({u:0.2}));
$("esa-quant-reset").addEventListener("click",()=>load(DEFAULTS));
render();
})();
