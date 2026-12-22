/* Batch #118: normal Q-Q plot lab for regression residuals.
   Model: y_i = b0 + b1 x_i + error_i at n evenly spaced x values (x_i = i). Internally studentized residuals
   r_i = e_i / (s sqrt(1 - h_ii)) do not depend on b0, b1 or the error scale, so the errors are used as y directly.
   Error shapes (all with mean 0 and SD 1 before fitting):
     normal   z
     skewed   exponential(1) - 1
     heavy    Student t, 3 df, divided by sqrt(3); t3 = z0 / sqrt((z1^2 + z2^2 + z3^2)/3)
     light    uniform on (-sqrt(3), sqrt(3))
   Plotting positions are those of R's ppoints/qqnorm: (i - a)/(n + 1 - 2a), a = 3/8 if n <= 10, else 1/2.
   Simulation band: B = 1000 samples with normal errors go through the same fit; the band is the pointwise
   2.5% and 97.5% (type-7) quantile of each ordered studentized residual.
   Q-Q correlation: Pearson correlation of the ordered residuals with the normal quantiles; its simulated
   p-value is (1 + #{simulated correlation <= observed}) / (B + 1).
   Streams: mulberry32(seed) for the sample, mulberry32(seed + 500000) for the band. Pure math is exposed on
   window.esaQQ before any DOM work. A page may set data-locale="ar" on #esa-qq-lab and reuse the element IDs. */
(function(){
"use strict";
const SHAPES=["normal","skewed","heavy","light"],MINN=10,MAXN=300,B=1000;
function mulberry32(seed){
 let a=seed>>>0;
 return function(){a=(a+0x6D2B79F5)>>>0;let t=a;t=Math.imul(t^(t>>>15),t|1);t^=t+Math.imul(t^(t>>>7),t|61);return((t^(t>>>14))>>>0)/4294967296;};
}
function streams(seed){
 const u=mulberry32(seed);let spare=null;
 const pos=()=>{let a;do{a=u();}while(a<=0);return a;};
 const z=()=>{if(spare!==null){const s=spare;spare=null;return s;}const r=Math.sqrt(-2*Math.log(pos())),b=2*Math.PI*u();spare=r*Math.sin(b);return r*Math.cos(b);};
 return {pos,z};
}
function errors(shape,n,st){
 const e=[];
 for(let i=0;i<n;i++){
  if(shape==="skewed")e.push(-Math.log(st.pos())-1);
  else if(shape==="heavy"){const z0=st.z(),a=st.z(),b=st.z(),c=st.z();e.push(z0/Math.sqrt(a*a+b*b+c*c));}
  else if(shape==="light")e.push(Math.sqrt(3)*(2*st.pos()-1));
  else e.push(st.z());
 }
 return e;
}
// Standard normal CDF: series for |z| < 3, Lentz continued fraction for the tail beyond.
function normalCDF(z){
 const a=Math.abs(z),d=Math.exp(-a*a/2)/Math.sqrt(2*Math.PI);let up;
 if(a<3){let t=a,s=a;for(let k=1;k<200;k++){t*=a*a/(2*k+1);s+=t;if(t<s*1e-17)break;}up=.5-d*s;}
 else{let f=0;for(let k=60;k>0;k--)f=k/(a+f);up=d/(a+f);}
 return z>0?1-up:up;
}
function normalQuantile(p){
 if(!(p>0&&p<1))return NaN;
 if(p>.5)return -normalQuantile(1-p);
 let lo=-12,hi=0;for(let i=0;i<80;i++){const m=(lo+hi)/2;if(normalCDF(m)<p)lo=m;else hi=m;}
 return (lo+hi)/2;
}
function normalScores(n){
 const a=n<=10?3/8:1/2,q=[];
 for(let i=1;i<=n;i++)q.push(normalQuantile((i-a)/(n+1-2*a)));
 return q;
}
// Sorted internally studentized residuals of a straight-line fit at x = 1, ..., n.
function studentized(y){
 const n=y.length,mx=(n+1)/2,sxx=n*(n*n-1)/12;let my=0,sxy=0;
 for(const v of y)my+=v/n;
 for(let i=0;i<n;i++)sxy+=(i+1-mx)*(y[i]-my);
 const b=sxy/sxx,e=y.map((v,i)=>v-my-b*(i+1-mx));let sse=0;for(const v of e)sse+=v*v;
 const s=Math.sqrt(sse/(n-2));
 return e.map((v,i)=>v/(s*Math.sqrt(1-1/n-(i+1-mx)*(i+1-mx)/sxx))).sort((p,q)=>p-q);
}
function correlation(a,b){
 const n=a.length;let ma=0,mb=0,sab=0,saa=0,sbb=0;
 for(let i=0;i<n;i++){ma+=a[i]/n;mb+=b[i]/n;}
 for(let i=0;i<n;i++){const u=a[i]-ma,v=b[i]-mb;sab+=u*v;saa+=u*u;sbb+=v*v;}
 return sab/Math.sqrt(saa*sbb);
}
function type7(sorted,p){const h=(sorted.length-1)*p,k=Math.floor(h);return k+1<sorted.length?sorted[k]+(h-k)*(sorted[k+1]-sorted[k]):sorted[k];}
function reference(n,seed,reps){
 const st=streams(seed+500000),q=normalScores(n),cols=Array.from({length:n},()=>new Float64Array(reps)),corr=new Float64Array(reps);
 for(let r=0;r<reps;r++){const v=studentized(errors("normal",n,st));corr[r]=correlation(v,q);for(let i=0;i<n;i++)cols[i][r]=v[i];}
 const lo=[],hi=[];
 for(const c of cols){c.sort();lo.push(type7(c,.025));hi.push(type7(c,.975));}
 return {q,lo,hi,corr};
}
function valid(shape,n,seed){return SHAPES.includes(shape)&&Number.isInteger(n)&&n>=MINN&&n<=MAXN&&Number.isInteger(seed)&&seed>=1&&seed<=999999;}
function compare(shape,n,seed,ref){
 const r=studentized(errors(shape,n,streams(seed))),corr=correlation(r,ref.q);let below=0,outside=0;
 for(const c of ref.corr)if(c<=corr)below++;
 for(let i=0;i<n;i++)if(r[i]<ref.lo[i]||r[i]>ref.hi[i])outside++;
 return {r,corr,p:(1+below)/(ref.corr.length+1),outside};
}
function analyze(shape,n,seed,reps){
 if(!valid(shape,n,seed))return null;
 const ref=reference(n,seed,reps||B),c=compare(shape,n,seed,ref);
 return {shape,n,seed,q:ref.q,lo:ref.lo,hi:ref.hi,r:c.r,corr:c.corr,p:c.p,outside:c.outside};
}
const DEFAULTS={shape:"normal",n:30,seed:118};
window.esaQQ={normalCDF,normalQuantile,normalScores,studentized,correlation,errors,streams,reference,compare,valid,analyze,DEFAULTS,SHAPES,MINN,MAXN,B};

const root=document.getElementById("esa-qq-lab");
if(!root)return;
const AR=root.dataset.locale==="ar";
const TX=AR?{
 invalid:"أدخل n عددًا صحيحًا بين 10 و300، والبذرة عددًا صحيحًا من 1 إلى 999999.",
 shape:{normal:"أخطاء طبيعية",skewed:"أخطاء ملتوية نحو اليمين",heavy:"أخطاء ثقيلة الذيول",light:"أخطاء خفيفة الذيول"},
 chart:"مخطط Q–Q الطبيعي للبواقي",xAxis:"المئين الطبيعي",yAxis:"البقية المعيارية",
 rows:["النقاط خارج النطاق","أصغر بقية معيارية","أكبر بقية معيارية","ارتباط Q–Q","القيمة الاحتمالية بالمحاكاة"],of:" من ",
 updated:(r,p)=>"تم التحديث: "+TX.shape[r.shape]+"، n = "+r.n+". عدد النقاط خارج نطاق المحاكاة "+r.outside+" من "+r.n+"؛ ارتباط Q–Q يساوي "+r.corr.toFixed(4)+"، والقيمة الاحتمالية بالمحاكاة "+p+"."
}:{
 invalid:"Enter a whole-number n from 10 to 300 and a whole-number seed from 1 to 999999.",
 shape:{normal:"Normal errors",skewed:"Right-skewed errors",heavy:"Heavy-tailed errors",light:"Light-tailed errors"},
 chart:"Normal Q–Q plot of the residuals",xAxis:"normal quantile",yAxis:"studentized residual",
 rows:["Points outside the band","Smallest studentized residual","Largest studentized residual","Q–Q correlation","Simulated p-value"],of:" of ",
 updated:(r,p)=>"Updated: "+TX.shape[r.shape]+", n = "+r.n+". "+r.outside+" of "+r.n+" points lie outside the simulation band; Q–Q correlation "+r.corr.toFixed(4)+", simulated p-value "+p+"."
};
const $=id=>document.getElementById(id);
const shIn=$("esa-qq-shape"),nIn=$("esa-qq-n"),sIn=$("esa-qq-seed"),status=$("esa-qq-status"),svg=$("esa-qq-chart"),stats=$("esa-qq-stats");
const NS="http://www.w3.org/2000/svg";
function el(tag,attrs,text){const e=document.createElementNS(NS,tag);for(const k in attrs)e.setAttribute(k,attrs[k]);if(text!==undefined)e.textContent=text;return e;}
function draw(r){
 svg.replaceChildren();
 const W=360,H=260,L=40,Rm=10,Tp=10,Bm=36,n=r.n,qm=r.q[n-1]*1.05;
 const ylo=Math.min(r.r[0],r.lo[0],-qm)-.1,yhi=Math.max(r.r[n-1],r.hi[n-1],qm)+.1;
 const X=v=>L+(v+qm)*(W-L-Rm)/(2*qm),Y=v=>Tp+(yhi-v)*(H-Tp-Bm)/(yhi-ylo),P=(a,i)=>X(r.q[i]).toFixed(1)+","+Y(a[i]).toFixed(1);
 const idx=r.q.map((_,i)=>i);
 svg.appendChild(el("title",{},TX.chart));
 svg.appendChild(el("polygon",{points:idx.map(i=>P(r.hi,i)).concat(idx.slice().reverse().map(i=>P(r.lo,i))).join(" "),fill:"currentColor","fill-opacity":".13",stroke:"none"}));
 svg.appendChild(el("line",{x1:L,y1:Tp,x2:L,y2:H-Bm,stroke:"currentColor","stroke-opacity":".4"}));
 svg.appendChild(el("line",{x1:L,y1:H-Bm,x2:W-Rm,y2:H-Bm,stroke:"currentColor","stroke-opacity":".4"}));
 svg.appendChild(el("line",{x1:X(-qm),y1:Y(-qm),x2:X(qm),y2:Y(qm),stroke:"currentColor","stroke-dasharray":"5 4","stroke-opacity":".8"}));
 for(let v=Math.ceil(ylo);v<=yhi;v+=(yhi-ylo>9?2:1))svg.appendChild(el("text",{x:L-5,y:Y(v)+4,"text-anchor":"end","font-size":"11",fill:"currentColor"},String(v).replace("-","−")));
 for(let v=Math.ceil(-qm);v<=qm;v++)svg.appendChild(el("text",{x:X(v),y:H-Bm+14,"text-anchor":"middle","font-size":"11",fill:"currentColor"},String(v||0).replace("-","−")));
 svg.appendChild(el("text",{x:(L+W-Rm)/2,y:H-5,"text-anchor":"middle","font-size":"11",fill:"currentColor"},TX.xAxis));
 svg.appendChild(el("text",{x:11,y:(Tp+H-Bm)/2,"text-anchor":"middle","font-size":"11",fill:"currentColor",transform:"rotate(-90 11 "+((Tp+H-Bm)/2)+")"},TX.yAxis));
 idx.forEach(i=>{
  const out=r.r[i]<r.lo[i]||r.r[i]>r.hi[i],x=X(r.q[i]),y=Y(r.r[i]);
  // Shape as well as colour marks the points outside the band.
  svg.appendChild(out?el("path",{d:"M"+x.toFixed(1)+" "+(y-4.5).toFixed(1)+"l4.5 4.5l-4.5 4.5l-4.5 -4.5z",fill:"#b91c1c",class:"esa-qq-out"}):el("circle",{cx:x.toFixed(1),cy:y.toFixed(1),r:"2.6",fill:"#2563eb","fill-opacity":".75"}));
 });
}
function render(){
 const n=Number(nIn.value),seed=Number(sIn.value),r=[nIn,sIn].every(e=>e.value.trim())?analyze(shIn.value,n,seed):null;
 stats.replaceChildren();
 if(!r){svg.replaceChildren();status.textContent=TX.invalid;return;}
 const p=r.p<.0015?"0.001":r.p.toFixed(3);
 [r.outside+TX.of+r.n,r.r[0].toFixed(2).replace("-","−"),r.r[n-1].toFixed(2),r.corr.toFixed(4),p].forEach((v,i)=>{
  const tr=document.createElement("tr"),th=document.createElement("th"),td=document.createElement("td");
  th.setAttribute("scope","row");th.textContent=TX.rows[i];td.textContent=v;if(AR){th.dir="rtl";if(i===0)td.dir="rtl";}tr.append(th,td);stats.appendChild(tr);
 });
 draw(r);
 svg.setAttribute("aria-label",TX.chart+": "+TX.shape[r.shape]+", n = "+r.n+", "+TX.rows[0]+": "+r.outside);
 status.textContent=TX.updated(r,p);
}
[shIn,nIn,sIn].forEach(e=>e.addEventListener("change",render));
$("esa-qq-run").addEventListener("click",render);
$("esa-qq-new").addEventListener("click",()=>{sIn.value=String(1+((Number(sIn.value)||0)%999999));render();});
$("esa-qq-reset").addEventListener("click",()=>{shIn.value=DEFAULTS.shape;nIn.value=String(DEFAULTS.n);sIn.value=String(DEFAULTS.seed);render();});
render();
})();
