/* Batch #137: weighted least squares for a simple regression slope when the weights are right, wrong or missing.
   n equally spaced x from 1 to 5, mean 1 + 2x, normal errors with variance proportional to x^g (average variance 1), weights x^-a.
   Exact: slope = sum c_i y_i, SD = sqrt(sum c_i^2 v_i), usual SE = sqrt(E(s^2)/Sw), Sw = sum w_i (x_i - xw)^2.
   Coverage of the 95% intervals: 4000 simulated samples, with the usual and with the HC3 standard error.
   Pure math is exposed on window.esaWeights before any DOM work. Bilingual through data-locale="ar" on #esa-wls-lab. */
(function(){
"use strict";
const DEFAULTS={g:2,a:4,n:40,seed:137},REPS=4000;
function rng(seed){let a=seed>>>0;return function(){a=(a+0x6D2B79F5)|0;let t=Math.imul(a^(a>>>15),1|a);t=(t+Math.imul(t^(t>>>7),61|t))^t;return ((t^(t>>>14))>>>0)/4294967296;};}
const num=v=>typeof v==="number"&&Number.isFinite(v);
const valid=(g,a,n,seed)=>num(g)&&g>=0&&g<=4&&num(a)&&a>=0&&a<=4&&Number.isInteger(n)&&n>=10&&n<=200&&Number.isInteger(seed)&&seed>=1&&seed<=2147483646;
function lgamma(z){const c=[76.18009172947146,-86.50532032941677,24.01409824083091,-1.231739572450155,.001208650973866179,-.000005395239384953];let y=z,t=z+5.5;t-=(z+.5)*Math.log(t);let s=1.000000000190015;for(const v of c)s+=v/++y;return -t+Math.log(2.5066282746310005*s/z);}
/* 97.5% point of the t distribution: Simpson's rule for the density and bisection. */
function tcrit(df){const k=Math.exp(lgamma((df+1)/2)-lgamma(df/2))/Math.sqrt(df*Math.PI),f=x=>k*Math.pow(1+x*x/df,-(df+1)/2);let a=1.9,b=2.6;
 for(let i=0;i<40;i++){const m=(a+b)/2,N=200,h=m/N;let s=f(0)+f(m);for(let j=1;j<N;j++)s+=f(j*h)*(j%2?4:2);if(s*h/3<.475)a=m;else b=m;}return (a+b)/2;}
function data(g,n){const x=Array.from({length:n},(_,i)=>1+4*i/(n-1)),raw=x.map(v=>Math.pow(v,g)),mean=raw.reduce((s,v)=>s+v,0)/n;return {x,v:raw.map(r=>r/mean)};}
function method(x,a){
 const w=x.map(v=>Math.pow(v,-a)),W=w.reduce((s,v)=>s+v,0),xw=x.reduce((s,v,i)=>s+w[i]*v,0)/W,S=x.reduce((s,v,i)=>s+w[i]*(v-xw)**2,0);
 return {w,W,xw,S,c:x.map((v,i)=>w[i]*(v-xw)/S),h:x.map((v,i)=>w[i]*(1/W+(v-xw)**2/S))};
}
function exact(g,a,n){
 const d=data(g,n),m=method(d.x,a);let variance=0,rss=0;
 for(let i=0;i<n;i++){variance+=m.c[i]**2*d.v[i];let r=d.v[i]*(1-2*m.h[i]);for(let j=0;j<n;j++)r+=(m.w[j]*(1/m.W+(d.x[i]-m.xw)*(d.x[j]-m.xw)/m.S))**2*d.v[j];rss+=m.w[i]*r;}
 return {sd:Math.sqrt(variance),se:Math.sqrt(rss/(n-2)/m.S)};
}
/* All methods see the same samples. */
function simulate(g,powers,n,seed){
 const d=data(g,n),r=rng(seed),t=tcrit(n-2),ms=powers.map(a=>method(d.x,a)),hit=ms.map(()=>({usual:0,hc3:0})),y=new Array(n);
 for(let q=0;q<REPS;q++){
  for(let i=0;i<n;i++)y[i]=1+2*d.x[i]+Math.sqrt(-2*Math.log(1-r())*d.v[i])*Math.cos(2*Math.PI*r());
  ms.forEach((m,k)=>{let b=0,my=0;for(let i=0;i<n;i++){b+=m.c[i]*y[i];my+=m.w[i]*y[i];}my/=m.W;
   let rss=0,hc=0;for(let i=0;i<n;i++){const e=y[i]-my-b*(d.x[i]-m.xw);rss+=m.w[i]*e*e;hc+=(m.c[i]*e/(1-m.h[i]))**2;}
   const off=Math.abs(b-2);if(off<=t*Math.sqrt(rss/(n-2)/m.S))hit[k].usual++;if(off<=t*Math.sqrt(hc))hit[k].hc3++;});
 }
 return hit.map(v=>({usual:v.usual/REPS,hc3:v.hc3/REPS}));
}
function analyze(g,a,n,seed){
 if(!valid(g,a,n,seed))return null;
 const powers={none:0,yours:a,correct:g},keys=Object.keys(powers),cover=simulate(g,keys.map(k=>powers[k]),n,seed),out={};
 keys.forEach((k,i)=>{out[k]=Object.assign({power:powers[k]},exact(g,powers[k],n),{cover:cover[i]});});
 return out;
}
window.esaWeights={DEFAULTS,REPS,valid,tcrit,data,method,exact,analyze};

const root=document.getElementById("esa-wls-lab");
if(!root)return;
const $=id=>document.getElementById(id),NS="http://www.w3.org/2000/svg",E={g:$("esa-wls-g"),a:$("esa-wls-a"),n:$("esa-wls-n"),seed:$("esa-wls-seed")};
const status=$("esa-wls-status"),body=$("esa-wls-table"),svg=$("esa-wls-chart"),AR=root.dataset.locale==="ar",iso=v=>"\u2066"+v+"\u2069",NAMES=AR?{none:"من دون أوزان",yours:"أوزانك",correct:"الأوزان الصحيحة"}:{none:"No weights",yours:"Your weights",correct:"Correct weights"};
const read=e=>e.value.trim()===""?NaN:Number(e.value),pct=v=>(100*v).toFixed(1)+"%";
function el(tag,attrs,text){const e=document.createElementNS(NS,tag);for(const k in attrs)e.setAttribute(k,attrs[k]);if(text!==undefined)e.textContent=text;svg.appendChild(e);}
/* True SD of the slope for every weight power from 0 to 4. */
function draw(g,a,n){
 const pts=Array.from({length:41},(_,i)=>[i/10,exact(g,i/10,n).sd]),hi=Math.max(...pts.map(p=>p[1])),X=v=>46+v*72,Y=v=>168-v/(hi*1.1)*150,sd=exact(g,a,n).sd,best=exact(g,g,n).sd;
 svg.setAttribute("aria-label",AR?"الانحراف المعياري الحقيقي للميل لأسس الأوزان من 0 إلى 4. أصغر قيمة عند "+g+" وهي "+best.toFixed(3)+"؛ والأس الذي اخترته "+a+" يعطي "+sd.toFixed(3)+".":"True standard deviation of the slope for weight powers from 0 to 4. Smallest at "+g+" with "+best.toFixed(3)+"; your power "+a+" gives "+sd.toFixed(3)+".");
 el("line",{x1:46,x2:334,y1:168,y2:168,stroke:"currentColor"});el("line",{x1:46,x2:46,y1:10,y2:168,stroke:"currentColor"});
 for(let p=0;p<=4;p++)el("text",{x:X(p),y:184,"text-anchor":"middle","font-size":11,fill:"currentColor"},String(p));
 el("text",{x:40,y:172,"text-anchor":"end","font-size":11,fill:"currentColor"},"0");el("text",{x:40,y:Y(hi)+4,"text-anchor":"end","font-size":11,fill:"currentColor"},hi.toFixed(2));
 el("text",{x:190,y:202,"text-anchor":"middle","font-size":12,fill:"currentColor"},AR?"أس الأوزان a":"power a of the weights");
 el("polyline",{points:pts.map(p=>X(p[0]).toFixed(1)+","+Y(p[1]).toFixed(1)).join(" "),fill:"none",stroke:"#0f766e","stroke-width":2.5});
 el("circle",{cx:X(g),cy:Y(best),r:5,fill:"#0f766e","data-dot":"correct"});el("circle",{cx:X(a),cy:Y(sd),r:7,fill:"none",stroke:"#c2410c","stroke-width":3,"data-dot":"yours"});
}
function render(){
 body.replaceChildren();svg.replaceChildren();
 const g=read(E.g),a=read(E.a),n=read(E.n),r=analyze(g,a,n,read(E.seed));
 if(!r){status.textContent=AR?"أدخل أسين من 0 إلى 4، وعددًا صحيحًا من المشاهدات من 10 إلى 200، وبذرة صحيحة من 1 إلى 2147483646.":"Enter powers from 0 to 4, a whole number of observations from 10 to 200 and a whole-number seed from 1 to 2147483646.";return;}
 for(const k in NAMES){const tr=document.createElement("tr"),th=document.createElement("th");th.scope="row";th.textContent=NAMES[k];tr.appendChild(th);
  for(const c of [r[k].sd.toFixed(3),r[k].se.toFixed(3),pct(r[k].cover.usual),pct(r[k].cover.hc3)]){const td=document.createElement("td");td.textContent=c;tr.appendChild(td);}body.appendChild(tr);}
 draw(g,a,n);
 const gain=100*((r.yours.sd/r.none.sd)**2-1);
 status.textContent=AR?"مقارنةً بعدم وجود أوزان، "+(Math.abs(gain)<.5?"لا تكاد أوزانك تغيّر تباين الميل.":(gain<0?"تُنقص":"تزيد")+" أوزانك تباين الميل بنسبة "+Math.abs(gain).toFixed(0)+"%."):"Compared with no weights, your weights "+(Math.abs(gain)<.5?"leave the variance of the slope almost unchanged.":(gain<0?"reduce":"increase")+" the variance of the slope by "+Math.abs(gain).toFixed(0)+"%.");
}
const load=v=>{for(const k in v)E[k].value=String(v[k]);render();};
for(const k in E)E[k].addEventListener("change",render);
$("esa-wls-new").addEventListener("click",()=>{const s=read(E.seed);load({seed:Number.isInteger(s)&&s>=1&&s<2147483646?s+1:1});});
$("esa-wls-reset").addEventListener("click",()=>load(DEFAULTS));
render();
})();
