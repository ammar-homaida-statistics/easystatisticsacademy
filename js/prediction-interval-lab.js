/* Batch #120: 95% confidence interval for the mean response and 95% prediction interval for one new
   observation in simple linear regression. Data: n values of x equally spaced from 1 to 12,
   y = 50 + 4x + sigma * e, where e has mean 0 and SD 1 and is normal or right-skewed (exponential minus 1).
   With h0 = 1/n + (x0 - xbar)^2 / Sxx and s^2 = SSE/(n - 2):
     mean response    yhat0 +/- t s sqrt(h0)
     new observation  yhat0 +/- t s sqrt(1 + h0),   t = 97.5% point of t(n - 2)
   The simulation draws complete samples, refits the line and checks both intervals against the true
   mean and against one new outcome at x0. Pure math is exposed on window.esaPI before any DOM work.
   Bilingual-ready: a page may set data-locale="ar" on #esa-pi-lab and reuse the same element IDs. */
(function(){
"use strict";
function mulberry32(seed){
 let a=seed>>>0;
 return function(){a=(a+0x6D2B79F5)>>>0;let t=a;t=Math.imul(t^(t>>>15),t|1);t^=t+Math.imul(t^(t>>>7),t|61);return((t^(t>>>14))>>>0)/4294967296;};
}
function errorStream(shape,seed){
 const u=mulberry32(seed);let spare=null;
 const open=()=>{let a;do{a=u();}while(a<=0);return a;};
 if(shape==="skewed")return ()=>-Math.log(open())-1;
 return function(){
  if(spare!==null){const s=spare;spare=null;return s;}
  const r=Math.sqrt(-2*Math.log(open())),b=u();
  spare=r*Math.sin(2*Math.PI*b);return r*Math.cos(2*Math.PI*b);
 };
}
function lgamma(x){
 const c=[76.18009172947146,-86.50532032941677,24.01409824083091,-1.231739572450155,0.1208650973866179e-2,-0.5395239384953e-5];
 let y=x,t=x+5.5,s=1.000000000190015;t-=(x+0.5)*Math.log(t);for(const v of c)s+=v/++y;
 return -t+Math.log(2.5066282746310005*s/x);
}
function betacf(a,b,x){
 const E=1e-300;let c=1,d=1-(a+b)*x/(a+1);if(Math.abs(d)<E)d=E;d=1/d;let h=d;
 for(let m=1;m<=500;m++){
  let v=m*(b-m)*x/((a+2*m-1)*(a+2*m));d=1+v*d;if(Math.abs(d)<E)d=E;c=1+v/c;if(Math.abs(c)<E)c=E;d=1/d;h*=d*c;
  v=-(a+m)*(a+b+m)*x/((a+2*m)*(a+2*m+1));d=1+v*d;if(Math.abs(d)<E)d=E;c=1+v/c;if(Math.abs(c)<E)c=E;d=1/d;const q=d*c;h*=q;if(Math.abs(q-1)<1e-15)break;
 }
 return h;
}
function betai(a,b,x){
 if(x<=0)return 0;if(x>=1)return 1;
 const f=Math.exp(lgamma(a+b)-lgamma(a)-lgamma(b)+a*Math.log(x)+b*Math.log(1-x));
 return x<(a+1)/(a+b+2)?f*betacf(a,b,x)/a:1-f*betacf(b,a,1-x)/b;
}
function tcrit(df){let lo=0,hi=20;for(let i=0;i<80;i++){const m=(lo+hi)/2;if(betai(df/2,0.5,df/(df+m*m))>0.05)lo=m;else hi=m;}return (lo+hi)/2;}
const B0=50,B1=4,XMIN=1,XMAX=12,REPS=2000,MINN=5,MAXN=200,SHAPES=["normal","skewed"];
const DEFAULTS={n:12,sigma:4,x0:10,shape:"normal",seed:120};
function valid(n,sigma,x0,shape,seed){
 return Number.isInteger(n)&&n>=MINN&&n<=MAXN&&Number.isFinite(sigma)&&sigma>=0.5&&sigma<=15&&Number.isFinite(x0)&&x0>=0&&x0<=20&&SHAPES.includes(shape)&&Number.isInteger(seed)&&seed>=1&&seed<=999999;
}
function design(n){return Array.from({length:n},(_,i)=>XMIN+(XMAX-XMIN)*i/(n-1));}
function fit(x,y){
 const n=x.length;let mx=0,my=0;for(let i=0;i<n;i++){mx+=x[i];my+=y[i];}mx/=n;my/=n;
 let sxx=0,sxy=0;for(let i=0;i<n;i++){sxx+=(x[i]-mx)**2;sxy+=(x[i]-mx)*(y[i]-my);}
 const b1=sxy/sxx,b0=my-b1*mx;let sse=0;for(let i=0;i<n;i++)sse+=(y[i]-b0-b1*x[i])**2;
 return {n,b0,b1,s:Math.sqrt(sse/(n-2)),mx,sxx,t:tcrit(n-2)};
}
function interval(f,x0){
 const y=f.b0+f.b1*x0,h=1/f.n+(x0-f.mx)**2/f.sxx,c=f.t*f.s*Math.sqrt(h),p=f.t*f.s*Math.sqrt(1+h);
 return {fit:y,h,ci:[y-c,y+c],pi:[y-p,y+p]};
}
function analyze(n,sigma,x0,shape,seed,reps){
 if(!valid(n,sigma,x0,shape,seed))return null;
 const R=reps||REPS,x=design(n),e=errorStream(shape,seed),mu=B0+B1*x0,t=tcrit(n-2);
 let mx=0,sxx=0;for(const v of x)mx+=v/n;for(const v of x)sxx+=(v-mx)**2;
 const h=1/n+(x0-mx)**2/sxx;let first=null,ci=0,above=0,below=0;
 for(let r=0;r<R;r++){
  const y=x.map(v=>B0+B1*v+sigma*e());let my=0,sxy=0,sse=0;for(const v of y)my+=v/n;
  for(let i=0;i<n;i++)sxy+=(x[i]-mx)*(y[i]-my);const b=sxy/sxx;
  for(let i=0;i<n;i++)sse+=(y[i]-my-b*(x[i]-mx))**2;
  const s=Math.sqrt(sse/(n-2)),f=my+b*(x0-mx),yNew=mu+sigma*e(),w=t*s*Math.sqrt(1+h);
  if(r===0)first={x,y};
  if(Math.abs(f-mu)<=t*s*Math.sqrt(h))ci++;
  if(yNew>f+w)above++;else if(yNew<f-w)below++;
 }
 const line=fit(first.x,first.y);
 return {n,sigma,x0,shape,seed,reps:R,x:first.x,y:first.y,line,at:interval(line,x0),coverage:{ci:ci/R,pi:1-(above+below)/R,above:above/R,below:below/R}};
}
window.esaPI={mulberry32,errorStream,tcrit,valid,design,fit,interval,analyze,DEFAULTS,REPS,B0,B1,XMIN,XMAX};

const root=document.getElementById("esa-pi-lab");
if(!root)return;
const AR=root.dataset.locale==="ar";
const TX=AR?{
 invalid:"أدخل n عددًا صحيحًا بين 5 و200، وσ بين 0.5 و15، وبذرة صحيحة من 1 إلى 999999.",
 rows:["القيمة المتنبأ بها","فترة الثقة 95% للمتوسط","فترة التنبؤ 95%","تغطية فترة الثقة","تغطية فترة التنبؤ","نتائج جديدة فوق فترة التنبؤ","نتائج جديدة تحت فترة التنبؤ"],to:" إلى ",
 chart:"البيانات والخط الملائَم ونطاقا الثقة والتنبؤ",xAxis:"ساعات الدراسة x",
 updated:(c,p)=>"تم التحديث: نصف عرض فترة الثقة "+c+" ونصف عرض فترة التنبؤ "+p+".",
 outside:" تقع x₀ خارج البيانات (1 إلى 12)، والفترتان تفترضان أن الخط يستمر هناك."
}:{
 invalid:"Enter a whole-number n from 5 to 200, σ from 0.5 to 15 and a whole-number seed from 1 to 999999.",
 rows:["Predicted value","95% confidence interval for the mean","95% prediction interval","Coverage, confidence interval","Coverage, prediction interval","New outcomes above the prediction interval","New outcomes below the prediction interval"],to:" to ",
 chart:"Data, fitted line, confidence band and prediction band",xAxis:"study hours x",
 updated:(c,p)=>"Updated: the confidence interval has half-width "+c+" and the prediction interval "+p+".",
 outside:" x₀ is outside the data (1 to 12), and both intervals assume that the line continues there."
};
const $=id=>document.getElementById(id);
const nIn=$("esa-pi-n"),sIn=$("esa-pi-sigma"),xIn=$("esa-pi-x0"),xOut=$("esa-pi-xvalue"),shape=$("esa-pi-shape"),seedIn=$("esa-pi-seed"),status=$("esa-pi-status"),body=$("esa-pi-table"),svg=$("esa-pi-chart");
const NS="http://www.w3.org/2000/svg";
const num=(v,d)=>v.toFixed(d).replace("-","−"),pct=v=>(100*v).toFixed(1)+"%";
function el(tag,attrs,text){const e=document.createElementNS(NS,tag);for(const k in attrs)e.setAttribute(k,attrs[k]);if(text!==undefined)e.textContent=text;return e;}
function draw(r){
 const W=360,H=250,L=38,Rm=8,T=10,B=36,X=v=>L+v*(W-L-Rm)/20,grid=Array.from({length:41},(_,i)=>i/2),q=grid.map(v=>interval(r.line,v));
 const lo=Math.min(...r.y,...q.map(v=>v.pi[0])),hi=Math.max(...r.y,...q.map(v=>v.pi[1])),Y=v=>H-B-(v-lo)*(H-T-B)/(hi-lo);
 const band=k=>"M"+grid.map((v,i)=>X(v).toFixed(1)+" "+Y(q[i][k][1]).toFixed(1)).join(" L")+" L"+grid.map((v,i)=>X(v).toFixed(1)+" "+Y(q[i][k][0]).toFixed(1)).reverse().join(" L")+" Z";
 svg.replaceChildren();svg.appendChild(el("title",{},TX.chart));
 svg.appendChild(el("path",{d:band("pi"),fill:"#2563eb","fill-opacity":".12",stroke:"#2563eb","stroke-dasharray":"5 4","data-series":"pi"}));
 svg.appendChild(el("path",{d:band("ci"),fill:"#b45309","fill-opacity":".3",stroke:"#b45309","data-series":"ci"}));
 svg.appendChild(el("path",{d:"M"+X(0)+" "+Y(q[0].fit).toFixed(1)+" L"+X(20)+" "+Y(q[40].fit).toFixed(1),stroke:"currentColor","stroke-width":"1.6",fill:"none","data-series":"line"}));
 r.x.forEach((v,i)=>svg.appendChild(el("circle",{cx:X(v).toFixed(1),cy:Y(r.y[i]).toFixed(1),r:r.n>60?"1.6":"2.6",fill:"currentColor"})));
 for(const v of [XMIN,XMAX])svg.appendChild(el("line",{x1:X(v),x2:X(v),y1:T,y2:H-B,stroke:"currentColor","stroke-opacity":".25","stroke-dasharray":"2 3"}));
 svg.appendChild(el("line",{x1:X(r.x0),x2:X(r.x0),y1:Y(r.at.pi[1]),y2:Y(r.at.pi[0]),stroke:"#b91c1c","stroke-width":"2.4","data-series":"x0"}));
 svg.appendChild(el("line",{x1:L,y1:H-B,x2:W-Rm,y2:H-B,stroke:"currentColor","stroke-opacity":".4"}));
 [0,5,10,15,20].forEach(v=>svg.appendChild(el("text",{x:X(v),y:H-B+14,"text-anchor":v===20?"end":"middle","font-size":"11",fill:"currentColor"},String(v))));
 [lo,(lo+hi)/2,hi].forEach((v,i)=>svg.appendChild(el("text",{x:L-4,y:Y(v)+(i===2?8:0),"text-anchor":"end","font-size":"11",fill:"currentColor"},num(v,0))));
 svg.appendChild(el("text",{x:(L+W-Rm)/2,y:H-5,"text-anchor":"middle","font-size":"11",fill:"currentColor"},TX.xAxis));
}
function render(){
 const inputs=[nIn,sIn,seedIn];xOut.textContent=Number(xIn.value).toFixed(1);body.replaceChildren();svg.replaceChildren();
 const r=inputs.every(e=>e.value.trim())?analyze(Number(nIn.value),Number(sIn.value),Number(xIn.value),shape.value,Number(seedIn.value)):null;
 if(!r){status.textContent=TX.invalid;return;}
 const a=r.at,c=r.coverage,range=v=>num(v[0],2)+TX.to+num(v[1],2);
 [num(a.fit,2),range(a.ci),range(a.pi),pct(c.ci),pct(c.pi),pct(c.above),pct(c.below)].forEach((v,i)=>{const tr=document.createElement("tr"),th=document.createElement("th"),td=document.createElement("td");th.scope="row";th.textContent=TX.rows[i];if(AR){th.dir="rtl";if(i===1||i===2)td.dir="rtl";}td.textContent=v;tr.append(th,td);body.appendChild(tr);});
 draw(r);status.textContent=TX.updated(num(a.ci[1]-a.fit,2),num(a.pi[1]-a.fit,2))+(r.x0<XMIN||r.x0>XMAX?TX.outside:"");
}
[nIn,sIn,shape,seedIn].forEach(e=>e.addEventListener("change",render));
xIn.addEventListener("input",render);
$("esa-pi-new").addEventListener("click",()=>{seedIn.value=String(1+((Number(seedIn.value)||0)%999999));render();});
$("esa-pi-reset").addEventListener("click",()=>{nIn.value=String(DEFAULTS.n);sIn.value=String(DEFAULTS.sigma);xIn.value=String(DEFAULTS.x0);shape.value=DEFAULTS.shape;seedIn.value=String(DEFAULTS.seed);render();});
render();
})();
