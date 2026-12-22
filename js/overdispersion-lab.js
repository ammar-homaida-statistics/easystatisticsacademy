/* Batch #122: Poisson regression when counts vary more than the Poisson distribution allows.
   Two groups of n counts with means mu and mu * ratio and variance phi * mean in both groups. phi = 1 is Poisson;
   phi > 1 is negative binomial with size mean / (phi - 1). Model: log E(Y) = b0 + b1 * group, so b1 is the log rate
   ratio, estimated by log(mean2 / mean1). Two 95% intervals for b1:
     Poisson   b1 +- 1.959964 * SE,               SE = sqrt(1 / total1 + 1 / total2)
     adjusted  b1 +- t(2n - 2) * SE * sqrt(phiHat), phiHat = Pearson chi-square / (2n - 2), as in quasi-Poisson
   In large samples the Poisson interval covers b1 with probability 2 * Phi(1.959964 / sqrt(phi)) - 1.
   Pure math is exposed on window.esaOver before any DOM work. Bilingual-ready:
   a page may set data-locale="ar" on #esa-over-lab and reuse the same element IDs. */
(function(){
"use strict";
function mulberry32(seed){
 let a=seed>>>0;
 return function(){a=(a+0x6D2B79F5)>>>0;let t=a;t=Math.imul(t^(t>>>15),t|1);t^=t+Math.imul(t^(t>>>7),t|61);return((t^(t>>>14))>>>0)/4294967296;};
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
const Z=1.959963984540054,REPS=2000,SHOWN=40,DEFAULTS={mu:4,ratio:1,phi:2,n:50,seed:122};
function valid(mu,ratio,phi,n,seed){
 return Number.isFinite(mu)&&mu>=2&&mu<=20&&Number.isFinite(ratio)&&ratio>=0.5&&ratio<=2&&Number.isFinite(phi)&&phi>=1&&phi<=5&&Number.isInteger(n)&&n>=20&&n<=200&&Number.isInteger(seed)&&seed>=1&&seed<=999999;
}
// Cumulative probabilities 0, 1, 2, ... up to 1 - 1e-12 for a count with the given mean and variance phi * mean.
function cdf(mean,phi){
 const k=phi>1?mean/(phi-1):0,q=(phi-1)/phi,out=[];let p=phi>1?Math.exp(-k*Math.log(phi)):Math.exp(-mean),s=0;
 for(let y=0;y<5000;y++){s+=p;out.push(s);if(s>1-1e-12&&y>mean)break;p*=phi>1?q*(k+y)/(y+1):mean/(y+1);}
 return out;
}
function draw1(table,u){let lo=0,hi=table.length-1;while(lo<hi){const m=(lo+hi)>>1;if(table[m]>u)hi=m;else lo=m+1;}return lo;}
// Closed-form Poisson fit for two groups; null if a group has no events.
function fit(a,b){
 const n=a.length,m=b.length,s=a.reduce((p,v)=>p+v,0),t=b.reduce((p,v)=>p+v,0);if(!s||!t)return null;
 const x=s/n,y=t/m,chi=a.reduce((p,v)=>p+(v-x)*(v-x)/x,0)+b.reduce((p,v)=>p+(v-y)*(v-y)/y,0);
 return {b1:Math.log(y/x),se:Math.sqrt(1/s+1/t),phi:chi/(n+m-2)};
}
// P(|Z| < z) for a standard normal Z, by Simpson's rule.
function central(z){const N=2000,h=z/N,f=v=>Math.exp(-v*v/2);let s=f(0)+f(z);for(let i=1;i<N;i++)s+=(i%2?4:2)*f(i*h);return 2*s*h/3/Math.sqrt(2*Math.PI);}
function theory(phi){return central(Z/Math.sqrt(phi));}
function analyze(mu,ratio,phi,n,seed,reps){
 if(!valid(mu,ratio,phi,n,seed))return null;
 const R=reps||REPS,u=mulberry32(seed),A=cdf(mu,phi),B=cdf(mu*ratio,phi),target=Math.log(ratio),t=tcrit(2*n-2),lines=[];
 const out={poisson:{cover:0,significant:0,se:0},adjusted:{cover:0,significant:0,se:0}};let sum=0,sq=0,ph=0;
 for(let r=0;r<R;r++){
  let f=null;while(!f){const a=[],b=[];for(let i=0;i<n;i++)a.push(draw1(A,u()));for(let i=0;i<n;i++)b.push(draw1(B,u()));f=fit(a,b);} // a sample without events is drawn again
  const d=f.b1-target;sum+=d;sq+=d*d;ph+=f.phi/R;
  for(const [key,se,c] of [["poisson",f.se,Z],["adjusted",f.se*Math.sqrt(f.phi),t]]){
   const o=out[key];if(Math.abs(d)<=c*se)o.cover++;if(Math.abs(f.b1)>c*se)o.significant++;o.se+=se;
   if(key==="poisson"&&r<SHOWN)lines.push([d-c*se,d+c*se]);
  }
 }
 for(const key in out)for(const m in out[key])out[key][m]/=R;
 return {reps:R,lines,phi:ph,sd:Math.sqrt((sq-sum*sum/R)/(R-1)),...out};
}
window.esaOver={mulberry32,tcrit,valid,cdf,draw1,fit,theory,analyze,DEFAULTS,REPS};

const root=document.getElementById("esa-over-lab");
if(!root)return;
const AR=root.dataset.locale==="ar";
const TX=AR?{
 invalid:"أدخل متوسطًا بين 2 و20، ونسبة معدلات بين 0.5 و2، ونسبة التباين إلى المتوسط بين 1 و5، وn عددًا صحيحًا بين 20 و200، وبذرة صحيحة من 1 إلى 999999.",
 rows:["الفترة تحوي القيمة الحقيقية","p < 0.05","متوسط الخطأ المعياري","الانحراف المعياري الفعلي لـ b₁"],
 chart:"أول 40 فترة ثقة بواسونية",
 status:(c,a,t,m,p)=>"تم التحديث: تحوي فترات بواسون القيمة الحقيقية في "+c+" من العيّنات (الصيغة للعيّنات الكبيرة: "+t+")، والفترات المعدَّلة في "+a+". متوسط نسبة التشتت المقدَّرة "+p+". ومن أول 40 فترة بواسونية أخطأت "+m+"."
}:{
 invalid:"Enter a mean from 2 to 20, a rate ratio from 0.5 to 2, a variance-to-mean ratio from 1 to 5, a whole-number n from 20 to 200 and a whole-number seed from 1 to 999999.",
 rows:["Interval contains the true value","p < 0.05","Average standard error","Actual SD of b₁"],
 chart:"First 40 Poisson confidence intervals",
 status:(c,a,t,m,p)=>"Updated: the Poisson intervals contain the true value in "+c+" of samples (large-sample formula: "+t+"), the adjusted intervals in "+a+". The average estimated dispersion is "+p+". Of the first 40 Poisson intervals, "+m+" miss."
};
const $=id=>document.getElementById(id);
const mIn=$("esa-over-mu"),rIn=$("esa-over-ratio"),pIn=$("esa-over-phi"),nIn=$("esa-over-n"),seedIn=$("esa-over-seed"),status=$("esa-over-status"),body=$("esa-over-table"),svg=$("esa-over-chart");
const NS="http://www.w3.org/2000/svg",pct=v=>(100*v).toFixed(1)+"%";
function el(tag,attrs,text){const e=document.createElementNS(NS,tag);for(const k in attrs)e.setAttribute(k,attrs[k]);if(text!==undefined)e.textContent=text;return e;}
function draw(lines){
 const W=360,H=230,T=8,B=26,top=Math.max(...lines.flat().map(Math.abs))*1.05,X=v=>W/2+v*(W/2-10)/top,step=(H-T-B)/lines.length;let missed=0;
 svg.appendChild(el("title",{},TX.chart));
 lines.forEach(([lo,hi],i)=>{const miss=lo>0||hi<0,y=T+(i+.5)*step;if(miss)missed++;
  svg.appendChild(el("line",{x1:X(lo).toFixed(1),x2:X(hi).toFixed(1),y1:y.toFixed(1),y2:y.toFixed(1),stroke:miss?"#b45309":"#2563eb","stroke-width":miss?"3.4":"1.4","data-miss":miss?"1":"0"}));});
 svg.appendChild(el("line",{x1:W/2,x2:W/2,y1:T,y2:H-B,stroke:"currentColor","stroke-width":"1.4"}));
 for(const v of [-.9*top,0,.9*top])svg.appendChild(el("text",{x:X(v).toFixed(1),y:H-8,"text-anchor":"middle","font-size":"11",fill:"currentColor"},v.toFixed(2).replace("-","−").replace(/^−(0\.00)$/,"$1")));
 return missed;
}
function render(){
 const inputs=[mIn,rIn,pIn,nIn,seedIn];body.replaceChildren();svg.replaceChildren();
 const s=inputs.every(e=>e.value.trim())?analyze(...inputs.map(e=>Number(e.value))):null;
 if(!s){status.textContent=TX.invalid;return;}
 [[o=>pct(o.cover)],[o=>pct(o.significant)],[o=>o.se.toFixed(3)],[()=>s.sd.toFixed(3)]].forEach(([f],i)=>{
  const tr=document.createElement("tr"),th=document.createElement("th");th.scope="row";th.textContent=TX.rows[i];if(AR)th.dir="rtl";tr.appendChild(th);
  for(const o of [s.poisson,s.adjusted]){const td=document.createElement("td");td.textContent=f(o);tr.appendChild(td);}body.appendChild(tr);});
 status.textContent=TX.status(pct(s.poisson.cover),pct(s.adjusted.cover),pct(theory(Number(pIn.value))),String(draw(s.lines)),s.phi.toFixed(2));
}
[mIn,rIn,pIn,nIn,seedIn].forEach(e=>e.addEventListener("change",render));
$("esa-over-new").addEventListener("click",()=>{seedIn.value=String(1+((Number(seedIn.value)||0)%999999));render();});
$("esa-over-reset").addEventListener("click",()=>{mIn.value=String(DEFAULTS.mu);rIn.value=String(DEFAULTS.ratio);pIn.value=String(DEFAULTS.phi);nIn.value=String(DEFAULTS.n);seedIn.value=String(DEFAULTS.seed);render();});
render();
})();
