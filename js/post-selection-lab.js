/* Batch #121: what happens to p-values and 95% confidence intervals when the data also choose the predictor?
   Data: k independent standard normal candidates, Y = beta * X1 + e, e standard normal. Candidates 2..k are unrelated to Y.
   Every reported result is a simple regression of Y on one candidate, with its ordinary t interval:
     fixed   X1, chosen before seeing the data
     same    the candidate with the largest |t|, reported from the same data
     split   the candidate with the largest |t| in the first half, reported from the second half
   The target is the true slope of the reported candidate: beta for X1 and 0 for the others.
   If beta = 0 the k t statistics are independent, so the "same" interval covers 0 with probability 0.95^k exactly.
   Pure math is exposed on window.esaPostSelection before any DOM work. Bilingual-ready:
   a page may set data-locale="ar" on #esa-sel-lab and reuse the same element IDs. */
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
function lgamma(x){
 const c=[76.18009172947146,-86.50532032941677,24.01409824083091,-1.231739572450155,0.1208650973866179e-2,-0.5395239384953e-5];
 let y=x,t=x+5.5,s=1.000000000190015;t-=(x+0.5)*Math.log(t);for(const v of c)s+=v/++y;return -t+Math.log(2.5066282746310005*s/x);
}
function betacf(a,b,x){
 const tiny=1e-300;let c=1,d=1-(a+b)*x/(a+1);if(Math.abs(d)<tiny)d=tiny;d=1/d;let h=d;
 for(let m=1;m<=300;m++){
  const m2=2*m;let q=m*(b-m)*x/((a-1+m2)*(a+m2));
  d=1+q*d;if(Math.abs(d)<tiny)d=tiny;c=1+q/c;if(Math.abs(c)<tiny)c=tiny;d=1/d;h*=d*c;
  q=-(a+m)*(a+b+m)*x/((a+m2)*(a+1+m2));
  d=1+q*d;if(Math.abs(d)<tiny)d=tiny;c=1+q/c;if(Math.abs(c)<tiny)c=tiny;d=1/d;const e=d*c;h*=e;
  if(Math.abs(e-1)<1e-15)break;
 }
 return h;
}
function betai(a,b,x){
 if(x<=0)return 0;if(x>=1)return 1;
 const f=Math.exp(lgamma(a+b)-lgamma(a)-lgamma(b)+a*Math.log(x)+b*Math.log(1-x));
 return x<(a+1)/(a+b+2)?f*betacf(a,b,x)/a:1-f*betacf(b,a,1-x)/b;
}
// Two-sided 5% critical value of the t distribution.
function tcrit(df){
 let lo=0,hi=20;
 for(let i=0;i<80;i++){const m=(lo+hi)/2;if(betai(df/2,0.5,df/(df+m*m))>0.05)lo=m;else hi=m;}
 return (lo+hi)/2;
}
const REPS=2000,SHOWN=40,DEFAULTS={k:10,beta:0,n:50,seed:121};
function valid(k,beta,n,seed){
 return Number.isInteger(k)&&k>=1&&k<=20&&Number.isFinite(beta)&&beta>=0&&beta<=1&&Number.isInteger(n)&&n>=20&&n<=100&&n%2===0&&Number.isInteger(seed)&&seed>=1&&seed<=999999;
}
// Simple regression of y on x with an intercept, using rows from..to-1.
function fit(x,y,from,to){
 const n=to-from;let mx=0,my=0;for(let i=from;i<to;i++){mx+=x[i];my+=y[i];}mx/=n;my/=n;
 let xx=0,xy=0,yy=0;for(let i=from;i<to;i++){const p=x[i]-mx,q=y[i]-my;xx+=p*p;xy+=p*q;yy+=q*q;}
 const b=xy/xx;return {b,se:Math.sqrt((yy-b*xy)/(n-2)/xx)};
}
function strongest(X,y,from,to){
 let best=0,top=-1;for(let j=0;j<X.length;j++){const f=fit(X[j],y,from,to),t=Math.abs(f.b/f.se);if(t>top){top=t;best=j;}}return best;
}
function theory(k){return {significant:1-Math.pow(0.95,k),coverage:Math.pow(0.95,k)};}
function analyze(k,beta,n,seed,reps){
 if(!valid(k,beta,n,seed))return null;
 const R=reps||REPS,z=normalStream(seed),h=n/2,t1=tcrit(n-2),t2=tcrit(h-2),out={},lines=[];
 for(const key of ["fixed","same","split"])out[key]={cover:0,significant:0,size:0,first:0};
 for(let r=0;r<R;r++){
  const X=[],y=[];for(let j=0;j<k;j++){const c=[];for(let i=0;i<n;i++)c.push(z());X.push(c);}
  for(let i=0;i<n;i++)y.push(beta*X[0][i]+z());
  const s=strongest(X,y,0,n),q=strongest(X,y,0,h);
  for(const [key,j,f,t] of [["fixed",0,fit(X[0],y,0,n),t1],["same",s,fit(X[s],y,0,n),t1],["split",q,fit(X[q],y,h,n),t2]]){
   const target=j===0?beta:0,o=out[key];
   if(Math.abs(f.b-target)<=t*f.se)o.cover++;if(Math.abs(f.b)>t*f.se)o.significant++;o.size+=Math.abs(f.b);if(j===0)o.first++;
   if(key==="same"&&r<SHOWN)lines.push([f.b-t*f.se-target,f.b+t*f.se-target]);
  }
 }
 for(const key in out)for(const m in out[key])out[key][m]/=R;
 return {reps:R,lines,...out};
}
window.esaPostSelection={mulberry32,normalStream,tcrit,valid,fit,strongest,theory,analyze,DEFAULTS,REPS};

const root=document.getElementById("esa-sel-lab");
if(!root)return;
const AR=root.dataset.locale==="ar";
const TX=AR?{
 invalid:"أدخل عددًا صحيحًا من المتنبئات المرشحة بين 1 و20، وميلًا بين 0 و1، وn عددًا زوجيًا بين 20 و100، وبذرة صحيحة من 1 إلى 999999.",
 rows:["الفترة تحوي الميل الحقيقي","p < 0.05","متوسط حجم الميل المُبلَّغ","اختير X₁"],
 chart:"أول 40 فترة ثقة بعد الاختيار من البيانات نفسها",
 status:(c,m)=>"تم التحديث: بعد الاختيار من البيانات نفسها تحوي فترات 95% الميل الحقيقي في "+c+" من العيّنات. ومن أول 40 فترة أخطأته "+m+"."
}:{
 invalid:"Enter a whole number of candidates from 1 to 20, a slope from 0 to 1, an even n from 20 to 100 and a whole-number seed from 1 to 999999.",
 rows:["Interval contains the true slope","p < 0.05","Average size of the reported slope","X₁ chosen"],
 chart:"First 40 confidence intervals after choosing on the same data",
 status:(c,m)=>"Updated: after choosing on the same data, the 95% intervals contain the true slope in "+c+" of samples. Of the first 40 intervals, "+m+" miss it."
};
const $=id=>document.getElementById(id);
const kIn=$("esa-sel-k"),bIn=$("esa-sel-beta"),nIn=$("esa-sel-n"),seedIn=$("esa-sel-seed"),status=$("esa-sel-status"),body=$("esa-sel-table"),svg=$("esa-sel-chart");
const NS="http://www.w3.org/2000/svg",pct=v=>(100*v).toFixed(1)+"%";
function el(tag,attrs,text){const e=document.createElementNS(NS,tag);for(const k in attrs)e.setAttribute(k,attrs[k]);if(text!==undefined)e.textContent=text;return e;}
function draw(lines){
 const W=360,H=230,T=8,B=26,top=Math.max(...lines.flat().map(Math.abs))*1.05,X=v=>W/2+v*(W/2-10)/top,step=(H-T-B)/lines.length;let missed=0;
 svg.appendChild(el("title",{},TX.chart));
 lines.forEach(([lo,hi],i)=>{const miss=lo>0||hi<0,y=T+(i+.5)*step;if(miss)missed++;
  svg.appendChild(el("line",{x1:X(lo).toFixed(1),x2:X(hi).toFixed(1),y1:y.toFixed(1),y2:y.toFixed(1),stroke:miss?"#b45309":"#2563eb","stroke-width":miss?"3.4":"1.4","data-miss":miss?"1":"0"}));});
 svg.appendChild(el("line",{x1:W/2,x2:W/2,y1:T,y2:H-B,stroke:"currentColor","stroke-width":"1.4"}));
 for(const v of [-top/1.05,0,top/1.05])svg.appendChild(el("text",{x:X(v*.9).toFixed(1),y:H-8,"text-anchor":"middle","font-size":"11",fill:"currentColor"},(v*.9).toFixed(2).replace("-","−").replace(/^−(0\.00)$/,"$1")));
 return missed;
}
function render(){
 const inputs=[kIn,bIn,nIn,seedIn];body.replaceChildren();svg.replaceChildren();
 const s=inputs.every(e=>e.value.trim())?analyze(...inputs.map(e=>Number(e.value))):null;
 if(!s){status.textContent=TX.invalid;return;}
 [["cover",pct],["significant",pct],["size",v=>v.toFixed(3)],["first",pct]].forEach(([m,f],i)=>{
  const tr=document.createElement("tr"),th=document.createElement("th");th.scope="row";th.textContent=TX.rows[i];if(AR)th.dir="rtl";tr.appendChild(th);
  for(const key of ["fixed","same","split"]){const td=document.createElement("td");td.textContent=f(s[key][m]);tr.appendChild(td);}body.appendChild(tr);});
 status.textContent=TX.status(pct(s.same.cover),String(draw(s.lines)));
}
[kIn,bIn,nIn,seedIn].forEach(e=>e.addEventListener("change",render));
$("esa-sel-new").addEventListener("click",()=>{seedIn.value=String(1+((Number(seedIn.value)||0)%999999));render();});
$("esa-sel-reset").addEventListener("click",()=>{kIn.value=String(DEFAULTS.k);bIn.value=String(DEFAULTS.beta);nIn.value=String(DEFAULTS.n);seedIn.value=String(DEFAULTS.seed);render();});
render();
})();
