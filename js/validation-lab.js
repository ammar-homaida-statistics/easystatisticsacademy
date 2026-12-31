/* Batch #157: what a validation on new data shows when the population has changed.
   Development: y = 2 + 2x + e, SD(e) = 1, n evenly spaced x on [-1, 1]; a straight line is fitted by least squares.
   New cases: x0 ~ N(d, TAU^2), y0 = 2 + a + (2 + c) x0 + e0, SD(e0) = 1.
   Exact expected squared error: 1 (noise) + (a + c d)^2 + c^2 TAU^2 (change) + 1/n + (d^2 + TAU^2)/Sxx (estimation).
   REPS pairs of a development sample and a validation sample of m cases are simulated; the first pair is drawn.
   Pure math is exposed on window.esaValid before any DOM work. English page only. */
(function(){
"use strict";
const DEFAULTS={n:50,m:50,d:0,a:.5,c:0,seed:157},TAU=.6,REPS=2000;
function rng(seed){let a=seed>>>0;return function(){a=(a+0x6D2B79F5)|0;let t=Math.imul(a^(a>>>15),1|a);t=(t+Math.imul(t^(t>>>7),61|t))^t;return ((t^(t>>>14))>>>0)/4294967296;};}
const num=v=>typeof v==="number"&&Number.isFinite(v),between=(v,lo,hi)=>v>=lo&&v<=hi;
const valid=(n,m,d,a,c,seed)=>[n,m,d,a,c,seed].every(num)&&Number.isInteger(n)&&between(n,10,400)&&Number.isInteger(m)&&between(m,10,1000)&&between(d,-2,2)&&between(a,-3,3)&&between(c,-3,3)&&Number.isInteger(seed)&&between(seed,1,2147483646);
function exact(n,d,a,c){
 const sxx=n*(n+1)/(3*(n-1)),change=(a+c*d)**2+c*c*TAU*TAU,estimation=1/n+(d*d+TAU*TAU)/sxx;
 return {noise:1,change,estimation,total:1+change+estimation,bias:a+c*d,intercept:a-c,slope:1+c/2};
}
const at=(s,p)=>{const h=(s.length-1)*p,i=Math.floor(h);return s[i]+(h-i)*((s[i+1]??s[i])-s[i]);};
function analyze(n,m,d,a,c,seed){
 if(!valid(n,m,d,a,c,seed))return null;
 const u=rng(seed),z=()=>Math.sqrt(-2*Math.log(1-u()))*Math.cos(2*Math.PI*u()),x=Array.from({length:n},(_,i)=>-1+2*i/(n-1)),sxx=x.reduce((s,v)=>s+v*v,0),root=[];
 let total=0,clear=0,first=null;
 for(let r=0;r<REPS;r++){
  let sy=0,sxy=0;for(const v of x){const y=2+2*v+z();sy+=y;sxy+=v*y;}
  const b0=sy/n,b1=sxy/sxx,points=[];let s1=0,s2=0;
  for(let j=0;j<m;j++){const v=d+TAU*z(),y=2+a+(2+c)*v+z(),p=b0+b1*v,e=y-p;s1+=e;s2+=e*e;if(r===0)points.push([p,y]);}
  const mean=s1/m,sd=Math.sqrt((s2-m*mean*mean)/(m-1));total+=s2/m;root.push(Math.sqrt(s2/m));if(Math.abs(mean)>2*sd/Math.sqrt(m))clear++;
  if(r===0){
   const mp=points.reduce((s,q)=>s+q[0],0)/m,my=points.reduce((s,q)=>s+q[1],0)/m,spp=points.reduce((s,q)=>s+(q[0]-mp)**2,0),spy=points.reduce((s,q)=>s+(q[0]-mp)*(q[1]-my),0);
   first={points,mean,rmse:root[0],slope:spy/spp,intercept:my-spy/spp*mp};
  }
 }
 const sorted=root.slice().sort((p,q)=>p-q);
 return {exact:exact(n,d,a,c),mse:total/REPS,low:at(sorted,.05),high:at(sorted,.95),clear:clear/REPS,first,root:sorted};
}
window.esaValid={DEFAULTS,TAU,REPS,valid,exact,analyze};

const box=document.getElementById("esa-valid-lab");
if(!box)return;
const $=id=>document.getElementById(id),NS="http://www.w3.org/2000/svg",E={};
for(const k in DEFAULTS)E[k]=$("esa-valid-"+k);
const status=$("esa-valid-status"),body=$("esa-valid-table"),plot=$("esa-valid-plot"),bars=$("esa-valid-bars");
const read=e=>e.value.trim()===""?NaN:Number(e.value),f=v=>(Math.abs(v)<.0005?0:v).toFixed(3),g=v=>(Math.abs(v)<.005?0:v).toFixed(2).replace("-","\u2212");
function el(svg,tag,attrs,text){const e=document.createElementNS(NS,tag);for(const k in attrs)e.setAttribute(k,attrs[k]);if(text!==undefined)e.textContent=text;svg.appendChild(e);}
function row(head,value){const tr=document.createElement("tr"),th=document.createElement("th"),td=document.createElement("td");th.scope="row";th.textContent=head;td.textContent=value;tr.append(th,td);body.appendChild(tr);}
function drawPlot(q){
 const all=q.first.points.flat(),lo=Math.floor(Math.min(...all)),hi=Math.ceil(Math.max(...all)),X=v=>36+(v-lo)/(hi-lo)*294,Y=v=>196-(v-lo)/(hi-lo)*182,s=Math.max(1,Math.ceil((hi-lo)/5));
 for(let v=lo;v<=hi;v+=s){el(plot,"line",{x1:36,x2:330,y1:Y(v),y2:Y(v),stroke:"#cbd5e1"});el(plot,"text",{x:31,y:Y(v)+4,"text-anchor":"end","font-size":11,fill:"currentColor"},String(v).replace("-","\u2212"));el(plot,"text",{x:X(v),y:211,"text-anchor":"middle","font-size":11,fill:"currentColor"},String(v).replace("-","\u2212"));}
 for(const [p,y] of q.first.points.slice(0,300))el(plot,"circle",{cx:X(p).toFixed(1),cy:Y(y).toFixed(1),r:2.6,fill:"#0f766e","fill-opacity":.6});
 el(plot,"line",{x1:X(lo),x2:X(hi),y1:Y(lo),y2:Y(hi),stroke:"currentColor","stroke-width":1.8});
 const ps=q.first.points.map(t=>t[0]),a=Math.min(...ps),b=Math.max(...ps),line=v=>q.first.intercept+q.first.slope*v;
 el(plot,"line",{x1:X(a).toFixed(1),x2:X(b).toFixed(1),y1:Y(line(a)).toFixed(1),y2:Y(line(b)).toFixed(1),stroke:"#b45309","stroke-width":2.6,"stroke-dasharray":"7 4"});
 el(plot,"text",{x:183,y:227,"text-anchor":"middle","font-size":12,fill:"currentColor"},"predicted (across), observed (up)");
 plot.setAttribute("aria-label","Observed against predicted values in the first validation sample. Calibration line: intercept "+g(q.first.intercept)+", slope "+g(q.first.slope)+".");
}
function drawBars(q){
 const lo=q.root[0],hi=q.root[REPS-1],k=24,w=(hi-lo)/k,count=Array(k).fill(0);for(const v of q.root)count[Math.min(k-1,Math.floor((v-lo)/w))]++;
 const top=Math.max(...count),X=v=>20+(v-lo)/(hi-lo)*304;
 count.forEach((v,i)=>el(bars,"rect",{x:(X(lo+i*w)+.5).toFixed(1),y:(186-v/top*156).toFixed(1),width:(304/k-1).toFixed(1),height:(v/top*156).toFixed(1),fill:"#1d4ed8","fill-opacity":.75}));
 el(bars,"line",{x1:20,x2:324,y1:186,y2:186,stroke:"currentColor"});
 for(let i=0;i<=4;i++){const v=lo+(hi-lo)*i/4;el(bars,"text",{x:X(v),y:203,"text-anchor":i===0?"start":i===4?"end":"middle","font-size":11,fill:"currentColor"},v.toFixed(2));}
 const t=Math.sqrt(q.exact.total),x=Math.max(20,Math.min(324,X(t)));el(bars,"line",{x1:x,x2:x,y1:24,y2:186,stroke:"#b45309","stroke-width":2.4,"stroke-dasharray":"6 4"});
 el(bars,"text",{x:172,y:15,"text-anchor":"middle","font-size":12,fill:"currentColor"},"dashed: root of the expected squared error, "+t.toFixed(2));
 el(bars,"text",{x:172,y:222,"text-anchor":"middle","font-size":12,fill:"currentColor"},"RMSE of one validation");
 bars.setAttribute("aria-label","Histogram of the RMSE of "+REPS+" validations. Ninety percent lie between "+q.low.toFixed(2)+" and "+q.high.toFixed(2)+".");
}
function render(){
 body.replaceChildren();plot.replaceChildren();bars.replaceChildren();
 const q=analyze(read(E.n),read(E.m),read(E.d),read(E.a),read(E.c),read(E.seed));
 if(!q){status.textContent="Enter 10 to 400 development cases, 10 to 1000 new cases, a shift of x from \u22122 to 2, changes of the intercept and the slope from \u22123 to 3 and a whole-number seed from 1 to 2147483646.";return;}
 row("Noise",f(q.exact.noise));row("Change",f(q.exact.change));row("Estimation",f(q.exact.estimation));row("Sum",f(q.exact.total));row("Simulated",f(q.mse));
 drawPlot(q);drawBars(q);
 status.textContent="Expected mean error "+g(q.exact.bias)+"; calibration line without estimation error: "+g(q.exact.intercept)+" + "+g(q.exact.slope)+" \u00d7 prediction. In "+REPS+" simulated validations, 90% of the RMSE values lie between "+q.low.toFixed(2)+" and "+q.high.toFixed(2)+". The mean error is more than two standard errors from 0 in "+(100*q.clear).toFixed(1)+"% of them.";
}
const load=v=>{for(const k in v)E[k].value=String(v[k]);render();};
for(const k in E)E[k].addEventListener("change",render);
$("esa-valid-new").addEventListener("click",()=>{const s=read(E.seed);load({seed:Number.isInteger(s)&&s>=1&&s<2147483646?s+1:1});});
$("esa-valid-reset").addEventListener("click",()=>load(DEFAULTS));
render();
})();
