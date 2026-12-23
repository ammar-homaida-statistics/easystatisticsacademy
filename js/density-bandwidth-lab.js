/* Batch #125: how the bandwidth shapes a kernel density estimate.
   A sample is drawn from a known density, so the estimate can be compared with the truth.
   Estimate: f(x) = (1/(n h)) * sum K((x - x_i)/h) with the normal kernel K.
   Rule of thumb (R's default bw.nrd0): h0 = 0.9 * min(SD, IQR/1.34) * n^(-1/5), quartiles of type 7.
   The lab uses h = multiplier * h0. "Misplaced area" is half the integral of |estimate - truth|: 0 for a perfect
   curve, 1 for no overlap. It bounds the error in the proportion of any interval.
   Pure math is exposed on window.esaDensity before any DOM work. Bilingual-ready:
   a page may set data-locale="ar" on #esa-kde-lab and reuse the same element IDs. */
(function(){
"use strict";
function mulberry32(seed){
 let a=seed>>>0;
 return function(){a=(a+0x6D2B79F5)>>>0;let t=a;t=Math.imul(t^(t>>>15),t|1);t^=t+Math.imul(t^(t>>>7),t|61);return((t^(t>>>14))>>>0)/4294967296;};
}
const C=1/Math.sqrt(2*Math.PI),phi=z=>C*Math.exp(-z*z/2),DEFAULTS={shape:"groups",n:200,mult:1,seed:125};
const SHAPES={
 normal:{range:[30,110],pdf:x=>phi((x-70)/10)/10,draw:(u,z)=>70+10*z()},
 groups:{range:[25,110],pdf:x=>(phi((x-55)/6)+phi((x-80)/6))/12,draw:(u,z)=>(u()<0.5?55:80)+6*z()},
 waiting:{range:[-15,65],pdf:x=>x<0?0:Math.exp(-x/10)/10,draw:u=>-10*Math.log(1-u())}
};
function valid(shape,n,mult,seed){
 return Object.prototype.hasOwnProperty.call(SHAPES,shape)&&Number.isInteger(n)&&n>=20&&n<=1000&&Number.isFinite(mult)&&mult>=0.1&&mult<=5&&Number.isInteger(seed)&&seed>=1&&seed<=999999;
}
function sample(shape,n,seed){
 const u=mulberry32(seed),z=()=>{let a;do{a=u();}while(a<=0);return Math.sqrt(-2*Math.log(a))*Math.cos(2*Math.PI*u());};
 return Array.from({length:n},()=>SHAPES[shape].draw(u,z)).sort((a,b)=>a-b);
}
function quantile(s,p){const h=(s.length-1)*p,i=Math.floor(h);return s[i]+(h-i)*((s[i+1]===undefined?s[i]:s[i+1])-s[i]);}
function ruleOfThumb(s){
 const n=s.length,m=s.reduce((a,b)=>a+b,0)/n,sd=Math.sqrt(s.reduce((a,b)=>a+(b-m)**2,0)/(n-1)),iqr=(quantile(s,0.75)-quantile(s,0.25))/1.34;
 return 0.9*(Math.min(sd,iqr)||sd||1)*Math.pow(n,-0.2);
}
function kde(s,h,x){let t=0;for(const v of s){const z=(x-v)/h;if(z<9&&z>-9)t+=Math.exp(-z*z/2);}return t*C/(s.length*h);}
// Peaks of the curve that reach at least 1% of its highest point.
function peaks(y){const top=Math.max(...y);let k=0;for(let i=1;i<y.length-1;i++)if(y[i]>y[i-1]&&y[i]>=y[i+1]&&y[i]>=0.01*top)k++;return k;}
function analyze(shape,n,mult,seed){
 if(!valid(shape,n,mult,seed))return null;
 const s=sample(shape,n,seed),h0=ruleOfThumb(s),h=mult*h0,pdf=SHAPES[shape].pdf,[r0,r1]=SHAPES[shape].range;
 const lo=Math.min(r0,s[0]-5*h),b=Math.max(r1,s[n-1]+5*h),d=(b-lo)/Math.min(6000,Math.max(1200,Math.ceil((b-lo)/(h/6)))),y=[];
 const a=Math.floor(lo/d)*d,m=Math.ceil((b-a)/d);  // zero lies on a cell border, where the waiting-time density jumps
 let area=0,gap=0,below=0;
 for(let i=0;i<m;i++){const x=a+(i+0.5)*d,f=kde(s,h,x);y.push(f);area+=f*d;gap+=Math.abs(f-pdf(x))*d/2;if(x<0)below+=f*d;}
 return {h0,h,peaks:peaks(y),area,misplaced:gap,below:shape==="waiting"?below:null,sample:s};
}
window.esaDensity={mulberry32,SHAPES,DEFAULTS,valid,sample,quantile,ruleOfThumb,kde,peaks,analyze};

const root=document.getElementById("esa-kde-lab");
if(!root)return;
const AR=root.dataset.locale==="ar",iso=v=>AR?"\u2066"+v+"\u2069":v;
const TX=AR?{
 invalid:"أدخل n عددًا صحيحًا بين 20 و1000، ومضاعِفًا بين 0.1 و5، وبذرة صحيحة من 1 إلى 999999.",
 rows:["عرض النطاق h","عدد القمم في المنحنى","المساحة الكلية تحت المنحنى","المساحة في غير موضعها"],below:"المساحة تحت الصفر",
 chart:"تقدير الكثافة والكثافة الحقيقية",
 truth:{normal:1,groups:2,waiting:1},
 status:(h,p,t,g)=>"تم التحديث: عرض النطاق "+iso(h)+". قمم المنحنى المقدَّر: "+iso(p)+"، وقمم الكثافة الحقيقية: "+iso(t)+". المساحة في غير موضعها "+iso(g)+"."
}:{
 invalid:"Enter a whole-number n from 20 to 1000, a multiplier from 0.1 to 5 and a whole-number seed from 1 to 999999.",
 rows:["Bandwidth h","Peaks in the curve","Total area under the curve","Misplaced area"],below:"Area below zero",
 chart:"Density estimate and true density",
 truth:{normal:1,groups:2,waiting:1},
 status:(h,p,t,g)=>"Updated: bandwidth "+h+". Peaks in the estimated curve: "+p+", in the true density: "+t+". Misplaced area: "+g+"."
};
const $=id=>document.getElementById(id);
const shapeIn=$("esa-kde-shape"),nIn=$("esa-kde-n"),mIn=$("esa-kde-mult"),seedIn=$("esa-kde-seed"),status=$("esa-kde-status"),body=$("esa-kde-table"),svg=$("esa-kde-chart");
const NS="http://www.w3.org/2000/svg",pct=v=>(100*v).toFixed(1)+"%";
function el(tag,attrs,text){const e=document.createElementNS(NS,tag);for(const k in attrs)e.setAttribute(k,attrs[k]);if(text!==undefined)e.textContent=text;return e;}
function draw(shape,d){
 const W=360,H=230,L=12,R=12,T=12,B=40,[a,b]=SHAPES[shape].range,pdf=SHAPES[shape].pdf,N=480,est=[],tru=[];
 for(let i=0;i<=N;i++){const x=a+(b-a)*i/N;est.push([x,kde(d.sample,d.h,x)]);tru.push([x,pdf(x)]);}
 const top=1.06*Math.max(...est.map(p=>p[1]),...tru.map(p=>p[1])),X=v=>L+(v-a)*(W-L-R)/(b-a),Y=v=>H-B-v*(H-T-B)/top;
 const path=p=>p.map((q,i)=>(i?"L":"M")+X(q[0]).toFixed(1)+" "+Y(q[1]).toFixed(1)).join("");
 svg.appendChild(el("title",{},TX.chart));
 svg.appendChild(el("line",{x1:L,y1:H-B,x2:W-R,y2:H-B,stroke:"currentColor","stroke-opacity":".4"}));
 for(let v=Math.ceil(a/20)*20;v<=b;v+=20)svg.appendChild(el("text",{x:X(v).toFixed(1),y:H-8,"text-anchor":"middle","font-size":"11",fill:"currentColor"},String(v).replace("-","−")));
 for(const v of d.sample)if(v>=a&&v<=b)svg.appendChild(el("line",{x1:X(v).toFixed(1),x2:X(v).toFixed(1),y1:H-B+4,y2:H-B+12,stroke:"currentColor","stroke-opacity":".35"}));
 svg.appendChild(el("path",{d:path(tru),fill:"none",stroke:"#b45309","stroke-width":"2.4","stroke-dasharray":"7 4","data-series":"truth"}));
 svg.appendChild(el("path",{d:path(est),fill:"none",stroke:"#2563eb","stroke-width":"2.4","data-series":"estimate"}));
}
function render(){
 body.replaceChildren();svg.replaceChildren();
 const shape=shapeIn.value,n=Number(nIn.value),mult=Number(mIn.value),seed=Number(seedIn.value);
 const d=[nIn,mIn,seedIn].every(e=>e.value.trim())?analyze(shape,n,mult,seed):null;
 if(!d){status.textContent=TX.invalid;return;}
 const cells=[[TX.rows[0],d.h.toFixed(2)],[TX.rows[1],String(d.peaks)],[TX.rows[2],d.area.toFixed(3)],[TX.rows[3],pct(d.misplaced)]];
 if(d.below!==null)cells.push([TX.below,pct(d.below)]);
 for(const [label,value] of cells){
  const tr=document.createElement("tr"),th=document.createElement("th"),td=document.createElement("td");
  th.scope="row";th.textContent=label;if(AR)th.dir="rtl";td.textContent=value;tr.append(th,td);body.appendChild(tr);
 }
 draw(shape,d);
 status.textContent=TX.status(d.h.toFixed(2),d.peaks,TX.truth[shape],pct(d.misplaced));
}
[shapeIn,nIn,mIn,seedIn].forEach(e=>e.addEventListener("change",render));
$("esa-kde-new").addEventListener("click",()=>{seedIn.value=String(1+((Number(seedIn.value)||0)%999999));render();});
$("esa-kde-reset").addEventListener("click",()=>{shapeIn.value=DEFAULTS.shape;nIn.value=String(DEFAULTS.n);mIn.value=String(DEFAULTS.mult);seedIn.value=String(DEFAULTS.seed);render();});
render();
})();
