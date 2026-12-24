/* Batch #135: paired design compared with two independent groups, both with 2n measurements and SD sigma in each condition.
   Var(D) = 2 sigma^2 (1 - rho). SE paired = sigma sqrt(2(1 - rho)/n), df n - 1; SE independent = sigma sqrt(2/n), df 2n - 2.
   Power of the two-sided 5% t test: 1 - E[Phi(tS - d) - Phi(-tS - d)], S = sqrt(chi2_df/df), d = effect/SE (Simpson's rule).
   Pure math is exposed on window.esaPairing before any DOM work. Bilingual:
   a page may set data-locale="ar" on #esa-pair-lab and reuse the same element IDs. */
(function(){
"use strict";
const DEFAULTS={n:12,sd:10,effect:6,rho:0.7},LOW=-0.9,HIGH=0.95,STEPS=1200;
const num=v=>typeof v==="number"&&Number.isFinite(v);
const valid=(n,sd,effect,rho)=>Number.isInteger(n)&&n>=3&&n<=200&&num(sd)&&sd>=0.1&&sd<=1000&&num(effect)&&Math.abs(effect)<=10000&&num(rho)&&rho>=LOW&&rho<=HIGH;
function erfc(x){const z=Math.abs(x),t=1/(1+z/2);
 const r=t*Math.exp(-z*z-1.26551223+t*(1.00002368+t*(0.37409196+t*(0.09678418+t*(-0.18628806+t*(0.27886807+t*(-1.13520398+t*(1.48851587+t*(-0.82215223+t*0.17087277)))))))));
 return x>=0?r:2-r;}
const phi=x=>erfc(-x/Math.SQRT2)/2;
/* Nodes and normalized weights for the density of S = sqrt(chi2_df/df). */
const cache={};
function nodes(df){
 if(cache[df])return cache[df];
 const top=Math.sqrt((df+12*Math.sqrt(2*df)+60)/df),low=Math.max(0,1-9/Math.sqrt(2*df)),h=(top-low)/STEPS,s=[],w=[];let sum=0;
 for(let i=0;i<=STEPS;i++){const x=low+i*h,l=x>0?(df-1)*Math.log(x)-df*(x*x-1)/2:-Infinity,v=Math.exp(l)*(i===0||i===STEPS?1:i%2?4:2);s.push(x);w.push(v);sum+=v;}
 return cache[df]={s,w:w.map(v=>v/sum)};
}
function reject(t,df,d){const q=nodes(df);let inside=0;for(let i=0;i<=STEPS;i++)inside+=q.w[i]*(phi(t*q.s[i]-d)-phi(-t*q.s[i]-d));return Math.min(1,Math.max(0,1-inside));}
const crit={};
function critical(df){if(crit[df])return crit[df];let a=1.9,b=5;for(let i=0;i<50;i++){const m=(a+b)/2;if(reject(m,df,0)>0.05)a=m;else b=m;}return crit[df]=(a+b)/2;}
function design(se,df,effect){const t=critical(df);return {se,df,t,half:t*se,power:reject(t,df,effect/se)};}
const paired=(n,sd,effect,rho)=>design(sd*Math.sqrt(2*(1-rho)/n),n-1,effect);
const separate=(n,sd,effect)=>design(sd*Math.sqrt(2/n),2*n-2,effect);
/* Correlation at which both designs give intervals of the same expected-width factor t x SE. */
const even=n=>1-Math.pow(critical(2*n-2)/critical(n-1),2);
function analyze(n,sd,effect,rho){
 if(!valid(n,sd,effect,rho))return null;
 return {sdDiff:sd*Math.sqrt(2*(1-rho)),paired:paired(n,sd,effect,rho),separate:separate(n,sd,effect),even:even(n)};
}
window.esaPairing={DEFAULTS,valid,critical,reject,paired,separate,even,analyze};

const root=document.getElementById("esa-pair-lab");
if(!root)return;
const AR=root.dataset.locale==="ar",iso=v=>AR?"\u2066"+v+"\u2069":String(v);
const TX=AR?{
 invalid:"أدخل عدد أزواج صحيحًا من 3 إلى 200، وانحرافًا معياريًا من 0.1 إلى 1000، وفرقًا حقيقيًا، وارتباطًا من "+iso("−0.90")+" إلى 0.95.",
 rows:["الخطأ المعياري للفرق","درجات الحرية","قيمة t الحرجة","هامش الخطأ عند 95%","قوة الاختبار"],
 chart:"قوة الاختبار بحسب الارتباط داخل الأزواج، مع خط أفقي للمجموعتين المستقلتين",xaxis:"الارتباط داخل الأزواج",
 better:(r,a,b)=>"عند ارتباط "+iso(r)+" يكون التصميم المزدوج أدق: قوته "+iso(a)+" مقابل "+iso(b)+" للمجموعتين المستقلتين.",
 worse:(r,a,b)=>"عند ارتباط "+iso(r)+" لا يفيد الازدواج: قوته "+iso(a)+" مقابل "+iso(b)+" للمجموعتين المستقلتين.",
 even:v=>" نقطة التعادل في هامش الخطأ عند ارتباط "+iso(v)+"."
}:{
 invalid:"Enter a whole number of pairs from 3 to 200, a standard deviation from 0.1 to 1000, a true difference, and a correlation from −0.90 to 0.95.",
 rows:["Standard error","Degrees of freedom","Critical t","95% margin of error","Power"],
 chart:"Power by the correlation within pairs, with a horizontal line for two independent groups",xaxis:"Correlation within pairs",
 better:(r,a,b)=>"With correlation "+r+" the paired design is more precise: power "+a+" against "+b+" for two independent groups.",
 worse:(r,a,b)=>"With correlation "+r+" pairing does not help: power "+a+" against "+b+" for two independent groups.",
 even:v=>" The margins of error are equal at correlation "+v+"."
};
const $=id=>document.getElementById(id),NS="http://www.w3.org/2000/svg",F={n:$("esa-pair-n"),sd:$("esa-pair-sd"),effect:$("esa-pair-effect"),rho:$("esa-pair-rho")};
const status=$("esa-pair-status"),body=$("esa-pair-table"),svg=$("esa-pair-chart");
const read=e=>e.value.trim()===""?NaN:Number(e.value),fix=(v,d)=>{const s=v.toFixed(d);return Number(s)===0?(0).toFixed(d):s.replace("-","−");},pct=v=>(100*v).toFixed(1)+"%";
function el(tag,attrs,text){const e=document.createElementNS(NS,tag);for(const k in attrs)e.setAttribute(k,attrs[k]);if(text!==undefined)e.textContent=text;svg.appendChild(e);return e;}
function draw(n,sd,effect,rho,r){
 const X=v=>40+(v+0.9)/1.85*304,Y=p=>176-p*150;svg.setAttribute("aria-label",TX.chart);
 for(const p of [0,.5,1]){el("line",{x1:40,x2:344,y1:Y(p),y2:Y(p),stroke:"currentColor","stroke-opacity":p?.2:.7});el("text",{x:34,y:Y(p)+4,"text-anchor":"end","font-size":11,fill:"currentColor"},100*p+"%");}
 for(const v of [-.5,0,.5])el("text",{x:X(v),y:192,"text-anchor":"middle","font-size":11,fill:"currentColor"},String(v).replace("-","−"));
 el("text",{x:192,y:210,"text-anchor":"middle","font-size":12,fill:"currentColor",direction:AR?"rtl":"ltr"},TX.xaxis);
 let d="";for(let i=0;i<=74;i++){const v=LOW+i*.025;d+=(i?"L":"M")+X(v).toFixed(1)+" "+Y(paired(n,sd,effect,Math.min(v,HIGH)).power).toFixed(1);}
 el("line",{x1:40,x2:344,y1:Y(r.separate.power).toFixed(1),y2:Y(r.separate.power).toFixed(1),stroke:"#c2410c","stroke-width":2,"stroke-dasharray":"6 4","data-line":"separate"});
 el("path",{d,fill:"none",stroke:"#1d4ed8","stroke-width":2.5,"data-line":"paired"});
 el("circle",{cx:X(rho).toFixed(1),cy:Y(r.paired.power).toFixed(1),r:5,fill:"#1d4ed8"});
}
function render(){
 body.replaceChildren();svg.replaceChildren();
 const n=read(F.n),sd=read(F.sd),effect=read(F.effect),rho=read(F.rho),r=analyze(n,sd,effect,rho);
 if(!r){status.textContent=TX.invalid;return;}
 const cells=v=>[v.se<1000?v.se.toFixed(3):v.se.toFixed(1),String(v.df),v.t.toFixed(3),v.half.toFixed(2),pct(v.power)],a=cells(r.paired),b=cells(r.separate);
 TX.rows.forEach((name,i)=>{const tr=document.createElement("tr"),th=document.createElement("th");th.scope="row";th.textContent=name;tr.appendChild(th);
  for(const c of [a[i],b[i]]){const td=document.createElement("td");td.dir="ltr";td.textContent=c;tr.appendChild(td);}body.appendChild(tr);});
 draw(n,sd,effect,rho,r);
 status.textContent=(r.paired.half<r.separate.half?TX.better:TX.worse)(fix(rho,2),a[4],b[4])+TX.even(fix(r.even,2));
}
const load=v=>{for(const k in v)F[k].value=String(v[k]);render();};
for(const k in F)F[k].addEventListener("change",render);
$("esa-pair-zero").addEventListener("click",()=>load({rho:0}));
$("esa-pair-negative").addEventListener("click",()=>load({rho:-0.5}));
$("esa-pair-reset").addEventListener("click",()=>load(DEFAULTS));
render();
})();
