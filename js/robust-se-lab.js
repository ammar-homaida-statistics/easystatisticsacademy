/* Batch #117: classical versus heteroscedasticity-robust standard errors for the slope of a
   simple linear regression. True model: y_i = 1 + 0.5 x_i + sigma(x_i) z_i, z_i standard normal.
   Fixed designs on (0, 10], i = 1..n:
     even    x_i = 10 (i - 0.5) / n
     skewed  exponential quantiles q_i = -ln(1 - (i - 0.5)/n), rescaled so the largest is 10
   Error SD patterns:
     constant 1;  funnel 0.2 + 0.25x;  ends 0.4 + 0.4|x - 5|;  middle 2.4 - 0.4|x - 5|
   Standard errors of b1, with d_i = x_i - mean(x), Sxx = sum d_i^2, h_i = 1/n + d_i^2/Sxx:
     classical sqrt(s^2 / Sxx), s^2 = SSE/(n - 2)
     HC0       sqrt(sum d_i^2 e_i^2) / Sxx
     HC3       sqrt(sum d_i^2 e_i^2 / (1 - h_i)^2) / Sxx
   Every 95% interval is b1 +/- t(0.975, n - 2) * SE. The exact SD of b1 for the fixed design is
   sqrt(sum d_i^2 sigma_i^2) / Sxx. The simulation refits 2,000 samples from one Box-Muller stream
   seeded with the user's seed; the first of them is the data set shown in the chart.
   Pure math is exposed on window.esaRobustSE before any DOM work. Bilingual-ready:
   a page may set data-locale="ar" on #esa-rse-lab and reuse the same element IDs. */
(function(){
"use strict";
function mulberry32(seed){
 let a=seed>>>0;
 return function(){a=(a+0x6D2B79F5)>>>0;let t=a;t=Math.imul(t^(t>>>15),t|1);t^=t+Math.imul(t^(t>>>7),t|61);return((t^(t>>>14))>>>0)/4294967296;};
}
function normalStream(seed){
 const u=mulberry32(seed);let spare=null;
 return function(){
  if(spare!==null){const s=spare;spare=null;return s;}
  let a;do{a=u();}while(a<=0);const b=u(),r=Math.sqrt(-2*Math.log(a));
  spare=r*Math.sin(2*Math.PI*b);return r*Math.cos(2*Math.PI*b);
 };
}
const PATTERNS=["constant","funnel","ends","middle"],DESIGNS=["even","skewed"],TYPES=["classical","hc0","hc3"];
const B0=1,B1=0.5,MINN=10,MAXN=300,REPS=2000;
function design(kind,n){
 const x=[];
 for(let i=1;i<=n;i++){const p=(i-0.5)/n;x.push(kind==="skewed"?-Math.log(1-p):10*p);}
 if(kind==="skewed"){const m=x[n-1];return x.map(v=>10*v/m);}
 return x;
}
function sigma(pattern,x){
 if(pattern==="funnel")return 0.2+0.25*x;
 if(pattern==="ends")return 0.4+0.4*Math.abs(x-5);
 if(pattern==="middle")return 2.4-0.4*Math.abs(x-5);
 return 1;
}
// Least squares with the three standard errors of the slope; null if x has no spread or n < 3.
function fit(x,y){
 const n=x.length;if(n<3||y.length!==n)return null;
 let mx=0,my=0;for(let i=0;i<n;i++){mx+=x[i];my+=y[i];}mx/=n;my/=n;
 let sxx=0,sxy=0;for(let i=0;i<n;i++){const d=x[i]-mx;sxx+=d*d;sxy+=d*(y[i]-my);}
 if(!(sxx>0))return null;
 const b1=sxy/sxx,b0=my-b1*mx;let sse=0,m0=0,m3=0;
 for(let i=0;i<n;i++){
  const d=x[i]-mx,e=y[i]-b0-b1*x[i],h=1/n+d*d/sxx,w=d*d*e*e;
  sse+=e*e;m0+=w;m3+=w/((1-h)*(1-h));
 }
 return {b0,b1,s:Math.sqrt(sse/(n-2)),se:{classical:Math.sqrt(sse/(n-2)/sxx),hc0:Math.sqrt(m0)/sxx,hc3:Math.sqrt(m3)/sxx}};
}
function trueSD(x,pattern){
 const m=x.reduce((s,v)=>s+v,0)/x.length;let sxx=0,v=0;
 for(const xi of x){const d=xi-m,s=sigma(pattern,xi);sxx+=d*d;v+=d*d*s*s;}
 return Math.sqrt(v)/sxx;
}
function lgamma(z){
 const c=[76.18009172947146,-86.50532032941677,24.01409824083091,-1.231739572450155,0.1208650973866179e-2,-0.5395239384953e-5];
 let y=z,s=1.000000000190015;const t=z+5.5-(z+0.5)*Math.log(z+5.5);
 for(const k of c)s+=k/++y;
 return -t+Math.log(2.5066282746310005*s/z);
}
// Regularized incomplete beta by the Lentz continued fraction.
function betai(a,b,x){
 if(x<=0)return 0;if(x>=1)return 1;
 if(x>(a+1)/(a+b+2))return 1-betai(b,a,1-x);
 const T=1e-300,front=Math.exp(lgamma(a+b)-lgamma(a)-lgamma(b)+a*Math.log(x)+b*Math.log(1-x))/a;
 let c=1,d=1-(a+b)*x/(a+1);if(Math.abs(d)<T)d=T;d=1/d;let h=d;
 for(let m=1;m<500;m++){
  let k=m*(b-m)*x/((a+2*m-1)*(a+2*m));d=1+k*d;if(Math.abs(d)<T)d=T;c=1+k/c;if(Math.abs(c)<T)c=T;d=1/d;h*=d*c;
  k=-(a+m)*(a+b+m)*x/((a+2*m)*(a+2*m+1));d=1+k*d;if(Math.abs(d)<T)d=T;c=1+k/c;if(Math.abs(c)<T)c=T;d=1/d;
  const del=d*c;h*=del;if(Math.abs(del-1)<1e-15)break;
 }
 return front*h;
}
// Two-sided 95% critical value of Student's t by bisection.
function tcrit(df){
 let lo=0,hi=20;
 for(let i=0;i<80;i++){const m=(lo+hi)/2;if(betai(df/2,0.5,df/(df+m*m))>0.05)lo=m;else hi=m;}
 return (lo+hi)/2;
}
function valid(pattern,kind,n,seed){
 return PATTERNS.includes(pattern)&&DESIGNS.includes(kind)&&Number.isInteger(n)&&n>=MINN&&n<=MAXN&&Number.isInteger(seed)&&seed>=1&&seed<=999999;
}
function analyze(pattern,kind,n,seed,reps){
 if(!valid(pattern,kind,n,seed))return null;
 const R=reps||REPS,x=design(kind,n),sd=x.map(v=>sigma(pattern,v)),z=normalStream(seed),crit=tcrit(n-2);
 const cover={classical:0,hc0:0,hc3:0},sum={classical:0,hc0:0,hc3:0};let first=null,m=0,q=0;
 for(let r=0;r<R;r++){
  const y=x.map((v,i)=>B0+B1*v+sd[i]*z()),f=fit(x,y);
  if(r===0)first={y,fit:f};
  const d=f.b1-m;m+=d/(r+1);q+=d*(f.b1-m);
  for(const k of TYPES){sum[k]+=f.se[k];if(Math.abs(f.b1-B1)<=crit*f.se[k])cover[k]++;}
 }
 const sim={};for(const k of TYPES)sim[k]={avg:sum[k]/R,coverage:cover[k]/R};
 return {pattern,kind,n,seed,reps:R,x,first,crit,trueSD:trueSD(x,pattern),meanB1:m,sdB1:Math.sqrt(q/(R-1)),sim};
}
const DEFAULTS={pattern:"ends",kind:"even",n:50,seed:117};
window.esaRobustSE={mulberry32,normalStream,design,sigma,fit,trueSD,tcrit,valid,analyze,DEFAULTS,PATTERNS,DESIGNS,TYPES,MINN,MAXN,REPS,B0,B1};

const root=document.getElementById("esa-rse-lab");
if(!root)return;
const AR=root.dataset.locale==="ar";
const TX=AR?{
 invalid:"أدخل n عددًا صحيحًا بين 10 و300، والبذرة عددًا صحيحًا من 1 إلى 999999.",
 types:{classical:"الكلاسيكي",hc0:"HC0",hc3:"HC3"},chart:"العيّنة الأولى وخط الانحدار الملائَم",xAxis:"x",yAxis:"y",
 updated:r=>"تم التحديث: الانحراف المعياري الحقيقي للميل "+r.trueSD.toFixed(4)+". تغطية فترات 95%: الكلاسيكي "+pct(r,"classical")+"، وHC0 "+pct(r,"hc0")+"، وHC3 "+pct(r,"hc3")+"."
}:{
 invalid:"Enter a whole-number n from 10 to 300 and a whole-number seed from 1 to 999999.",
 types:{classical:"Classical",hc0:"HC0",hc3:"HC3"},chart:"First simulated sample and its fitted line",xAxis:"x",yAxis:"y",
 updated:r=>"Updated: true SD of the slope "+r.trueSD.toFixed(4)+". Coverage of the 95% intervals: classical "+pct(r,"classical")+", HC0 "+pct(r,"hc0")+", HC3 "+pct(r,"hc3")+"."
};
function pct(r,k){return (100*r.sim[k].coverage).toFixed(1)+"%";}
const $=id=>document.getElementById(id);
const pIn=$("esa-rse-pattern"),dIn=$("esa-rse-design"),nIn=$("esa-rse-n"),sIn=$("esa-rse-seed"),status=$("esa-rse-status"),svg=$("esa-rse-chart"),simBody=$("esa-rse-sim"),oneBody=$("esa-rse-one");
const NS="http://www.w3.org/2000/svg";
function el(tag,attrs,text){const e=document.createElementNS(NS,tag);for(const k in attrs)e.setAttribute(k,attrs[k]);if(text!==undefined)e.textContent=text;return e;}
function row(body,head,vals){const tr=document.createElement("tr"),th=document.createElement("th");th.scope="row";th.textContent=head;tr.appendChild(th);for(const v of vals){const td=document.createElement("td");td.textContent=v;tr.appendChild(td);}body.appendChild(tr);}
function draw(r){
 svg.replaceChildren();
 const W=360,H=220,L=40,Rm=10,Tp=10,B=34,y=r.first.y,f=r.first.fit,ends=[0,10].map(v=>f.b0+f.b1*v);
 const lo=Math.min(...y,...ends),hi=Math.max(...y,...ends),X=v=>L+v*(W-L-Rm)/10,Y=v=>Tp+(hi-v)*(H-Tp-B)/((hi-lo)||1);
 svg.appendChild(el("title",{},TX.chart));
 svg.appendChild(el("line",{x1:L,y1:Tp,x2:L,y2:H-B,stroke:"currentColor","stroke-opacity":".4"}));
 svg.appendChild(el("line",{x1:L,y1:H-B,x2:W-Rm,y2:H-B,stroke:"currentColor","stroke-opacity":".4"}));
 [lo,hi].forEach(v=>svg.appendChild(el("text",{x:L-4,y:Y(v)+4,"text-anchor":"end","font-size":"10",fill:"currentColor"},v.toFixed(1))));
 [0,5,10].forEach(v=>svg.appendChild(el("text",{x:X(v),y:H-B+14,"text-anchor":"middle","font-size":"10",fill:"currentColor"},String(v))));
 svg.appendChild(el("text",{x:(L+W-Rm)/2,y:H-3,"text-anchor":"middle","font-size":"10",fill:"currentColor"},TX.xAxis));
 svg.appendChild(el("text",{x:10,y:(Tp+H-B)/2,"text-anchor":"middle","font-size":"10",fill:"currentColor"},TX.yAxis));
 r.x.forEach((v,i)=>svg.appendChild(el("circle",{cx:X(v).toFixed(1),cy:Y(y[i]).toFixed(1),r:"2.6",fill:"#2563eb","fill-opacity":".65"})));
 svg.appendChild(el("line",{x1:X(0),y1:Y(ends[0]).toFixed(1),x2:X(10),y2:Y(ends[1]).toFixed(1),stroke:"currentColor","stroke-width":"2.5"}));
}
function render(){
 const r=[nIn,sIn].every(e=>e.value.trim())?analyze(pIn.value,dIn.value,Number(nIn.value),Number(sIn.value)):null;
 svg.replaceChildren();simBody.replaceChildren();oneBody.replaceChildren();
 if(!r){status.textContent=TX.invalid;return;}
 for(const k of TYPES){
  row(simBody,TX.types[k],[r.sim[k].avg.toFixed(4),(r.sim[k].avg/r.trueSD).toFixed(3),pct(r,k)]);
  const f=r.first.fit,m=r.crit*f.se[k];row(oneBody,TX.types[k],[f.se[k].toFixed(4),(f.b1-m).toFixed(3)+" … "+(f.b1+m).toFixed(3)]);
 }
 draw(r);status.textContent=TX.updated(r);
}
[pIn,dIn,nIn,sIn].forEach(e=>e.addEventListener("change",render));
$("esa-rse-run").addEventListener("click",render);
$("esa-rse-new").addEventListener("click",()=>{sIn.value=String(1+((Number(sIn.value)||0)%999999));render();});
$("esa-rse-reset").addEventListener("click",()=>{pIn.value=DEFAULTS.pattern;dIn.value=DEFAULTS.kind;nIn.value=String(DEFAULTS.n);sIn.value=String(DEFAULTS.seed);render();});
render();
})();
