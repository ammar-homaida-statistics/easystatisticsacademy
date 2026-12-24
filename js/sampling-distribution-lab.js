/* Batch #132: the exact sampling distribution of a mean, and sample means drawn from it.
   Population values 1 to 6 with probabilities p. The sum of n independent values has the n-fold convolution of p,
   so the distribution of the mean is exact (no normal approximation). Its mean is mu and its SD is sigma/sqrt(n).
   Pure math is exposed on window.esaSampDist before any DOM work. Bilingual-ready:
   a page may set data-locale="ar" on #esa-sdist-lab and reuse the same element IDs. */
(function(){
"use strict";
const DEFAULTS={pop:"skewed",n:5,m:5,seed:132};
const POPS={skewed:[0.40,0.25,0.15,0.10,0.06,0.04],flat:[1/6,1/6,1/6,1/6,1/6,1/6],ends:[0.35,0.10,0.05,0.05,0.10,0.35]};
function rng(seed){let a=seed>>>0;return function(){a=(a+0x6D2B79F5)|0;let t=Math.imul(a^(a>>>15),1|a);t=(t+Math.imul(t^(t>>>7),61|t))^t;return ((t^(t>>>14))>>>0)/4294967296;};}
function valid(pop,n,m,seed){return Object.prototype.hasOwnProperty.call(POPS,pop)&&Number.isInteger(n)&&n>=1&&n<=30&&Number.isInteger(m)&&m>=1&&m<=20000&&Number.isInteger(seed)&&seed>=1&&seed<=2147483646;}
/* Index i of the result is the probability that the sum equals n + i, i = 0 ... 5n. */
function exact(pop,n){let d=[1];for(let j=0;j<n;j++){const e=new Array(d.length+5).fill(0);d.forEach((q,i)=>POPS[pop].forEach((p,v)=>{e[i+v]+=q*p;}));d=e;}return d;}
const summary=(w,n)=>{let mu=0,s=0;w.forEach((q,i)=>{mu+=q*(n+i)/n;});w.forEach((q,i)=>{s+=q*((n+i)/n-mu)**2;});return {mean:mu,sd:Math.sqrt(s)};};
/* Compared on the scale of sums, |S - n mu| <= n/2, with a tolerance for rounding. */
const near=(w,n,mu)=>w.reduce((t,q,i)=>t+(Math.abs(n+i-n*mu)<=n/2+1e-9?q:0),0);
function analyze(pop,n,m,seed){
 if(!valid(pop,n,m,seed))return null;
 const p=exact(pop,n),r=rng(seed),cut=[];let c=0;for(const v of POPS[pop]){c+=v;cut.push(c);}cut[5]=1;
 const count=new Array(5*n+1).fill(0);
 for(let j=0;j<m;j++){let i=0;for(let k=0;k<n;k++){const u=r();let v=0;while(u>=cut[v])v++;i+=v;}count[i]++;}
 const q=count.map(v=>v/m),ex=summary(p,n),dr=summary(q,n);
 return {p,q,values:p.map((_,i)=>(n+i)/n),exact:{mean:ex.mean,sd:ex.sd,near:near(p,n,ex.mean)},drawn:{mean:dr.mean,sd:m>1?dr.sd*Math.sqrt(m/(m-1)):null,near:near(q,n,ex.mean)}};
}
window.esaSampDist={DEFAULTS,POPS,valid,exact,analyze};

const root=document.getElementById("esa-sdist-lab");
if(!root)return;
const AR=root.dataset.locale==="ar",iso=v=>AR?"\u2066"+v+"\u2069":String(v);
const TX=AR?{
 invalid:"أدخل حجم عيّنة صحيحًا من 1 إلى 30، وعدد عيّنات صحيحًا من 1 إلى 20000، وبذرة صحيحة من 1 إلى 2147483646.",
 rows:["المتوسط","الانحراف المعياري (الخطأ المعياري)","ضمن 0.5 من μ"],chart:"التوزيع الدقيق لمتوسط العيّنة والمتوسطات المسحوبة",
 few:m=>"سُحبت "+iso(m)+" من العيّنات. هذه سحوبات من توزيع المعاينة، وليست التوزيع نفسه.",
 many:m=>"سُحبت "+iso(m)+" من العيّنات. تقترب النسب المسحوبة من الاحتمالات الدقيقة، ولم يتغير التوزيع الدقيق."
}:{
 invalid:"Enter a whole-number sample size from 1 to 30, a whole number of samples from 1 to 20000 and a whole-number seed from 1 to 2147483646.",
 rows:["Mean","Standard deviation (standard error)","Within 0.5 of μ"],chart:"Exact distribution of the sample mean and the drawn sample means",
 few:m=>"Samples drawn: "+m+". These are draws from the sampling distribution, not the distribution itself.",
 many:m=>"Samples drawn: "+m+". The drawn shares are close to the exact probabilities, and the exact distribution has not changed."
};
const $=id=>document.getElementById(id),NS="http://www.w3.org/2000/svg",F={pop:$("esa-sdist-pop"),n:$("esa-sdist-n"),m:$("esa-sdist-m"),seed:$("esa-sdist-seed")};
const status=$("esa-sdist-status"),body=$("esa-sdist-table"),svg=$("esa-sdist-chart");
const num=e=>e.value.trim()===""?NaN:Number(e.value),pct=v=>(100*v).toFixed(1)+"%";
function el(tag,attrs,text){const e=document.createElementNS(NS,tag);for(const k in attrs)e.setAttribute(k,attrs[k]);if(text!==undefined)e.textContent=text;return e;}
function draw(r,n){
 const W=360,L=16,R=16,B=188,T=10,top=Math.max(...r.p,...r.q),X=v=>L+(v-0.7)/(6.3-0.7)*(W-L-R),Y=v=>B-v/top*(B-T),w=Math.max(1,(X(2)-X(1))/n*0.7);
 svg.appendChild(el("title",{},TX.chart));
 r.values.forEach((v,i)=>{if(r.p[i]/top>0.002)svg.appendChild(el("rect",{x:(X(v)-w/2).toFixed(2),y:Y(r.p[i]).toFixed(2),width:w.toFixed(2),height:(B-Y(r.p[i])).toFixed(2),fill:"#93c5fd",stroke:"#1d4ed8","stroke-width":n>12?0:0.6,"data-bar":1}));});
 r.values.forEach((v,i)=>{if(r.q[i]>0)svg.appendChild(el("circle",{cx:X(v).toFixed(2),cy:Y(r.q[i]).toFixed(2),r:n>12?2:3,fill:"#9a3412","data-dot":1}));});
 svg.appendChild(el("line",{x1:L,x2:W-R,y1:B,y2:B,stroke:"currentColor"}));
 for(let v=1;v<=6;v++)svg.appendChild(el("text",{x:X(v).toFixed(1),y:206,"text-anchor":"middle","font-size":12,fill:"currentColor"},v));
}
function render(){
 body.replaceChildren();svg.replaceChildren();
 const n=num(F.n),m=num(F.m),r=analyze(F.pop.value,n,m,num(F.seed));
 if(!r){status.textContent=TX.invalid;return;}
 const vals=[[r.exact.mean.toFixed(3),r.drawn.mean.toFixed(3)],[r.exact.sd.toFixed(3),r.drawn.sd===null?"—":r.drawn.sd.toFixed(3)],[pct(r.exact.near),pct(r.drawn.near)]];
 TX.rows.forEach((name,i)=>{const tr=document.createElement("tr"),th=document.createElement("th");th.scope="row";th.textContent=name;tr.appendChild(th);
  for(const v of vals[i]){const td=document.createElement("td");td.dir="ltr";td.textContent=v;tr.appendChild(td);}body.appendChild(tr);});
 draw(r,n);status.textContent=(m<1000?TX.few:TX.many)(m.toLocaleString("en-US"));
}
const load=v=>{for(const k in v)F[k].value=String(v[k]);render();};
for(const k in F)F[k].addEventListener("change",render);
$("esa-sdist-hundred").addEventListener("click",()=>load({m:100}));
$("esa-sdist-many").addEventListener("click",()=>load({m:10000}));
$("esa-sdist-new").addEventListener("click",()=>{const s=num(F.seed);load({seed:Number.isInteger(s)&&s>=1&&s<2147483646?s+1:1});});
$("esa-sdist-reset").addEventListener("click",()=>load(DEFAULTS));
render();
})();
