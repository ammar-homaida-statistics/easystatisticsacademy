/* Batch #154: squared bias and variance of polynomial fits of degree 0 to 8, averaged over n evenly spaced points on [-1, 1].
   True mean m(x): "line" 2x, "bend" 3/(x + 1.5), "wave" 2 sin 3x. Independent errors with variance sigma^2.
   Exact: with an orthonormal basis Q of the powers up to degree d, bias^2 = |m - QQ'm|^2 / n and variance = sigma^2 (d + 1) / n;
   the expected mean squared residual is bias^2 + sigma^2 (1 - (d + 1) / n).
   The chosen degree is also simulated with REPS new samples; the first SHOWN fitted curves are drawn.
   Pure math is exposed on window.esaDegree before any DOM work. English page only. */
(function(){
"use strict";
const DEFAULTS={curve:"bend",n:30,s:1,d:1,seed:154},MAX=8,REPS=2000,SHOWN=15,GRID=61;
const CURVES={line:x=>2*x,bend:x=>3/(x+1.5),wave:x=>2*Math.sin(3*x)};
function rng(seed){let a=seed>>>0;return function(){a=(a+0x6D2B79F5)|0;let t=Math.imul(a^(a>>>15),1|a);t=(t+Math.imul(t^(t>>>7),61|t))^t;return ((t^(t>>>14))>>>0)/4294967296;};}
const num=v=>typeof v==="number"&&Number.isFinite(v);
const valid=(curve,n,s,d,seed)=>Object.prototype.hasOwnProperty.call(CURVES,curve)&&[n,s,d,seed].every(num)&&Number.isInteger(n)&&n>=10&&n<=400&&s>=.1&&s<=10&&Number.isInteger(d)&&d>=0&&d<=MAX&&Number.isInteger(seed)&&seed>=1&&seed<=2147483646;
const dot=(a,b,n)=>{let s=0;for(let i=0;i<n;i++)s+=a[i]*b[i];return s;};
/* Orthonormal columns at the first n points; the points after them (the drawing grid) go through the same steps. */
function basis(x,n){
 const q=[];
 for(let j=0;j<=MAX;j++){
  const v=j===0?x.map(()=>1):x.map((t,i)=>t*q[j-1][i]);
  for(let pass=0;pass<2;pass++)for(const u of q){const c=dot(u,v,n);for(let i=0;i<v.length;i++)v[i]-=c*u[i];}
  const r=Math.sqrt(dot(v,v,n));q.push(v.map(t=>t/r));
 }
 return q;
}
function analyze(curve,n,s,d,seed){
 if(!valid(curve,n,s,d,seed))return null;
 const f=CURVES[curve],grid=Array.from({length:GRID},(_,i)=>-1+2*i/(GRID-1)),x=Array.from({length:n},(_,i)=>-1+2*i/(n-1)),q=basis(x.concat(grid),n),m=x.map(f);
 const rest=m.slice(),rows=[];
 for(let j=0;j<=MAX;j++){
  const c=dot(q[j],rest,n);for(let i=0;i<n;i++)rest[i]-=c*q[j][i];
  const bias=dot(rest,rest,n)/n,variance=s*s*(j+1)/n;rows.push({bias,variance,sum:bias+variance,train:bias+s*s*(1-(j+1)/n)});
 }
 let best=0;rows.forEach((r,j)=>{if(r.sum<rows[best].sum-1e-12)best=j;});
 const u=rng(seed),normal=()=>Math.sqrt(-2*Math.log(1-u()))*Math.cos(2*Math.PI*u()),k=d+1,c0=q.slice(0,k).map(v=>dot(v,m,n)),mean=Array(k).fill(0),fits=[];
 let spread=0,y=Array(n);
 for(let r=0;r<REPS;r++){
  for(let i=0;i<n;i++)y[i]=s*normal();
  const c=c0.map((v,j)=>v+dot(q[j],y,n));
  for(let j=0;j<k;j++){mean[j]+=c[j]/REPS;spread+=(c[j]-c0[j])**2/REPS;}
  if(r<SHOWN)fits.push(grid.map((_,g)=>{let v=0;for(let j=0;j<k;j++)v+=c[j]*q[j][n+g];return v;}));
 }
 let off=0;for(let j=0;j<k;j++)off+=(mean[j]-c0[j])**2;
 return {rows,best,sim:{bias:rows[d].bias+off/n,variance:(spread-off)/n},grid,truth:grid.map(f),fits,average:grid.map((_,g)=>c0.reduce((a,v,j)=>a+v*q[j][n+g],0))};
}
window.esaDegree={DEFAULTS,MAX,REPS,SHOWN,valid,basis,analyze};

const root=document.getElementById("esa-degree-lab");
if(!root)return;
const $=id=>document.getElementById(id),NS="http://www.w3.org/2000/svg",E={curve:$("esa-degree-curve"),n:$("esa-degree-n"),s:$("esa-degree-s"),d:$("esa-degree-d"),seed:$("esa-degree-seed")};
const status=$("esa-degree-status"),body=$("esa-degree-table"),bars=$("esa-degree-bars"),lines=$("esa-degree-lines");
const read=e=>e.value.trim()===""?NaN:Number(e.value),fmt=v=>v<.0005?"0.000":v.toFixed(3);
function el(svg,tag,attrs,text){const e=document.createElementNS(NS,tag);for(const k in attrs)e.setAttribute(k,attrs[k]);if(text!==undefined)e.textContent=text;svg.appendChild(e);}
function row(head,cells){const tr=document.createElement("tr"),th=document.createElement("th");th.scope="row";th.textContent=head;tr.appendChild(th);for(const c of cells){const td=document.createElement("td");td.textContent=c;tr.appendChild(td);}body.appendChild(tr);}
function drawBars(q,d){
 const top=Math.max(3*q.rows[q.best].sum,1.15*q.rows[MAX].sum),X=j=>40+j*33,Y=v=>190-Math.min(v,top)/top*160;
 bars.setAttribute("aria-label","Squared bias plus variance for degrees 0 to 8. The sum is smallest at degree "+q.best+".");
 for(const v of [0,top/2,top]){el(bars,"line",{x1:36,x2:338,y1:Y(v),y2:Y(v),stroke:"#cbd5e1"});el(bars,"text",{x:32,y:Y(v)+4,"text-anchor":"end","font-size":11,fill:"currentColor"},v.toFixed(top<1?2:1));}
 q.rows.forEach((r,j)=>{
  const a=Y(r.variance),b=Y(r.sum);
  el(bars,"rect",{x:X(j)+4,y:a.toFixed(1),width:24,height:(190-a).toFixed(1),fill:"#f59e0b"});
  el(bars,"rect",{x:X(j)+4,y:b.toFixed(1),width:24,height:(a-b).toFixed(1),fill:"#1d4ed8"});
  if(r.sum>top)el(bars,"text",{x:X(j)+16,y:26,"text-anchor":"middle","font-size":12,fill:"currentColor"},"\u2191");
  if(j===d)el(bars,"rect",{x:X(j)+1,y:28,width:30,height:164,fill:"none",stroke:"currentColor","stroke-dasharray":"4 3"});
  el(bars,"text",{x:X(j)+16,y:207,"text-anchor":"middle","font-size":12,"font-weight":j===q.best?700:400,fill:"currentColor"},j+(j===q.best?"*":""));
 });
 el(bars,"text",{x:188,y:226,"text-anchor":"middle","font-size":12,fill:"currentColor"},"degree (* smallest sum)");
 [["#1d4ed8","squared bias",60],["#f59e0b","variance",180]].forEach(([c,t,x])=>{el(bars,"rect",{x,y:4,width:10,height:10,fill:c});el(bars,"text",{x:x+14,y:13,"font-size":12,fill:"currentColor"},t);});
}
function drawLines(q,d){
 const lo0=Math.min(...q.truth),hi0=Math.max(...q.truth),pad=.35*(hi0-lo0),lo=lo0-pad,hi=hi0+pad,X=t=>10+(t+1)*160,Y=v=>205-(v-lo)/(hi-lo)*180;
 const path=v=>q.grid.map((t,i)=>(i?"L":"M")+X(t).toFixed(1)+" "+Math.max(-50,Math.min(300,Y(v[i]))).toFixed(1)).join("");
 lines.setAttribute("aria-label",SHOWN+" fitted curves of degree "+d+" from new samples, their long-run average and the true curve.");
 for(const f of q.fits)el(lines,"path",{d:path(f),fill:"none",stroke:"#f59e0b","stroke-opacity":.55,"stroke-width":1.2});
 el(lines,"path",{d:path(q.truth),fill:"none",stroke:"currentColor","stroke-width":2.6});
 el(lines,"path",{d:path(q.average),fill:"none",stroke:"#1d4ed8","stroke-width":2.6,"stroke-dasharray":"7 4"});
}
function render(){
 body.replaceChildren();bars.replaceChildren();lines.replaceChildren();
 const d=read(E.d),q=analyze(E.curve.value,read(E.n),read(E.s),d,read(E.seed));
 if(!q){status.textContent="Enter 10 to 400 points, an error standard deviation from 0.1 to 10, a degree from 0 to 8 and a whole-number seed from 1 to 2147483646.";return;}
 q.rows.forEach((r,j)=>row(j===q.best?j+" (best)":String(j),[r.bias,r.variance,r.sum,r.train].map(fmt)));
 drawBars(q,d);drawLines(q,d);
 const r=q.rows[d];
 status.textContent="Degree "+d+": squared bias "+fmt(r.bias)+", variance "+fmt(r.variance)+", sum "+fmt(r.sum)+". In "+REPS+" simulated samples: "+fmt(q.sim.bias)+" and "+fmt(q.sim.variance)+". The sum is smallest at degree "+q.best+" ("+fmt(q.rows[q.best].sum)+").";
}
const load=v=>{for(const k in v)E[k].value=String(v[k]);render();};
for(const k in E)E[k].addEventListener("change",render);
$("esa-degree-new").addEventListener("click",()=>{const s=read(E.seed);load({seed:Number.isInteger(s)&&s>=1&&s<2147483646?s+1:1});});
$("esa-degree-reset").addEventListener("click",()=>load(DEFAULTS));
render();
})();
