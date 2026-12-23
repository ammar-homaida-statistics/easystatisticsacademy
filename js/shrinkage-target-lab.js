/* Batch #127: shrinking a sample mean toward a fixed target: T = w * mean + (1 - w) * target.
   With v = sigma^2 / n and d = theta - target:
     bias = -(1 - w) d,   variance = w^2 v,   MSE = w^2 v + (1 - w)^2 d^2.
   The MSE is smallest at w = d^2 / (d^2 + v). For 0 <= w < 1, T beats the sample mean (MSE v)
   exactly when w > (d^2 - v) / (d^2 + v).
   Pure math is exposed on window.esaShrink before any DOM work. Bilingual-ready:
   a page may set data-locale="ar" on #esa-shrink-lab and reuse the same element IDs. */
(function(){
"use strict";
function mulberry32(seed){
 let a=seed>>>0;
 return function(){a=(a+0x6D2B79F5)>>>0;let t=a;t=Math.imul(t^(t>>>15),t|1);t^=t+Math.imul(t^(t>>>7),t|61);return((t^(t>>>14))>>>0)/4294967296;};
}
const REPS=4000,DEFAULTS={theta:1,target:0,sigma:2,n:10,w:0.8,seed:127};
function normal(seed){
 const u=mulberry32(seed);let spare=null;
 return ()=>{if(spare!==null){const s=spare;spare=null;return s;}let a;do{a=u();}while(a<=0);const r=Math.sqrt(-2*Math.log(a)),b=2*Math.PI*u();spare=r*Math.sin(b);return r*Math.cos(b);};
}
const within=(v,lo,hi)=>Number.isFinite(v)&&v>=lo&&v<=hi;
function valid(theta,target,sigma,n,w){return within(theta,-10,10)&&within(target,-10,10)&&within(sigma,0.1,10)&&Number.isInteger(n)&&within(n,1,1000)&&within(w,0,1);}
function theory(theta,target,sigma,n,w){
 if(!valid(theta,target,sigma,n,w))return null;
 const v=sigma*sigma/n,d=theta-target,bias=w===1||d===0?0:-(1-w)*d,variance=w*w*v;
 return {v,d,bias,variance,mse:variance+bias*bias,best:d*d/(d*d+v),bestMse:d*d*v/(d*d+v),limit:Math.max(0,(d*d-v)/(d*d+v))};
}
function analyze(theta,target,sigma,n,w,seed,reps){
 const t=theory(theta,target,sigma,n,w);
 if(!t||!Number.isInteger(seed)||seed<1||seed>999999)return null;
 const R=reps||REPS,z=normal(seed),se=Math.sqrt(t.v),s=[0,0],q=[0,0];let closer=0;
 for(let r=0;r<R;r++){
  const m=theta+se*z(),e=[m-theta,w*m+(1-w)*target-theta];
  for(let j=0;j<2;j++){s[j]+=e[j];q[j]+=e[j]*e[j];}
  if(Math.abs(e[1])<Math.abs(e[0]))closer++;
 }
 return {...t,reps:R,closer:closer/R,mean:{bias:s[0]/R,mse:q[0]/R},shrunk:{bias:s[1]/R,mse:q[1]/R}};
}
window.esaShrink={DEFAULTS,REPS,normal,theory,analyze};

const root=document.getElementById("esa-shrink-lab");
if(!root)return;
const AR=root.dataset.locale==="ar",iso=v=>AR?"\u2066"+v+"\u2069":v;
const TX=AR?{
 invalid:"أدخل متوسطًا وهدفًا من "+iso("−10")+" إلى 10، وانحرافًا معياريًا من 0.1 إلى 10، وحجم عيّنة صحيحًا من 1 إلى 1000، وبذرة صحيحة من 1 إلى 999999.",
 mean:"متوسط العيّنة",shrunk:"التقدير المقلَّص",chart:"متوسط مربع الخطأ بحسب الوزن",
 wins:"التقليص أفضل هنا: ",loses:"التقليص أسوأ هنا: ",ties:"المقدِّران متساويان هنا: ",
 msg:(a,b,w,m)=>"متوسط مربع الخطأ "+iso(a)+" مقابل "+iso(b)+" لمتوسط العيّنة. أفضل وزن هو "+iso(w)+"، ويعطي "+iso(m)+"."
}:{
 invalid:"Enter a mean and a target from −10 to 10, a standard deviation from 0.1 to 10, a whole-number sample size from 1 to 1000 and a whole-number seed from 1 to 999999.",
 mean:"Sample mean",shrunk:"Shrunken estimate",chart:"Mean squared error by weight",
 wins:"Shrinkage is better here: ",loses:"Shrinkage is worse here: ",ties:"The two estimators are equal here: ",
 msg:(a,b,w,m)=>"MSE "+a+" against "+b+" for the sample mean. The best weight is "+w+", with MSE "+m+"."
};
const $=id=>document.getElementById(id),NS="http://www.w3.org/2000/svg";
const F={theta:$("esa-shrink-theta"),target:$("esa-shrink-target"),sigma:$("esa-shrink-sigma"),n:$("esa-shrink-n"),w:$("esa-shrink-w"),seed:$("esa-shrink-seed")};
const out=$("esa-shrink-weight"),status=$("esa-shrink-status"),body=$("esa-shrink-table"),svg=$("esa-shrink-chart");
const fmt=v=>{const s=Math.abs(v).toFixed(3);return (v<0&&Number(s)!==0?"−":"")+s;};
function el(tag,attrs,text){const e=document.createElementNS(NS,tag);for(const k in attrs)e.setAttribute(k,attrs[k]);if(text!==undefined)e.textContent=text;return e;}
function draw(t,w){
 const W=360,H=230,L=46,R=12,T=12,B=38,top=1.1*Math.max(t.v,Math.min(t.d*t.d,3*t.v));
 const X=x=>L+x*(W-L-R),Y=y=>H-B-y*(H-T-B)/top,xs=Array.from({length:201},(_,i)=>i/200);
 const curve=(f,c,dash,key)=>{let d="",pen=false;for(const x of xs){const y=f(x);if(y>top){pen=false;continue;}d+=(pen?"L":"M")+X(x).toFixed(1)+" "+Y(y).toFixed(1);pen=true;}
  const a={d,fill:"none",stroke:c,"stroke-width":"2.2","data-curve":key};if(dash)a["stroke-dasharray"]=dash;svg.appendChild(el("path",a));};
 svg.appendChild(el("title",{},TX.chart));
 svg.appendChild(el("line",{x1:L,y1:T,x2:L,y2:H-B,stroke:"currentColor","stroke-opacity":".4"}));
 svg.appendChild(el("line",{x1:L,y1:H-B,x2:W-R,y2:H-B,stroke:"currentColor","stroke-opacity":".4"}));
 for(const v of [0,0.5,1])svg.appendChild(el("text",{x:X(v).toFixed(1),y:H-B+14,"text-anchor":v===1?"end":"middle","font-size":"11",fill:"currentColor"},String(v)));
 for(const v of [0,t.v])svg.appendChild(el("text",{x:L-4,y:(Y(v)+4).toFixed(1),"text-anchor":"end","font-size":"11",fill:"currentColor"},v.toFixed(3)));
 svg.appendChild(el("text",{x:(L+W-R)/2,y:H-6,"text-anchor":"middle","font-size":"11",fill:"currentColor"},"w"));
 svg.appendChild(el("line",{x1:L,x2:W-R,y1:Y(t.v).toFixed(1),y2:Y(t.v).toFixed(1),stroke:"#64748b","stroke-width":"1.6","stroke-dasharray":"5 4","data-mean":""}));
 curve(x=>x*x*t.v,"#0f766e","2 4","variance");
 curve(x=>(1-x)*(1-x)*t.d*t.d,"#b45309","7 4","bias");
 curve(x=>x*x*t.v+(1-x)*(1-x)*t.d*t.d,"#2563eb","","mse");
 if(t.mse<=top)svg.appendChild(el("circle",{cx:X(w).toFixed(1),cy:Y(t.mse).toFixed(1),r:"4.5",fill:"#2563eb","data-weight":w}));
}
const num=e=>e.value.trim()===""?NaN:Number(e.value);
function render(){
 body.replaceChildren();svg.replaceChildren();
 const w=num(F.w);out.textContent=w.toFixed(2);
 const t=analyze(num(F.theta),num(F.target),num(F.sigma),num(F.n),w,num(F.seed));
 if(!t){status.textContent=TX.invalid;return;}
 for(const [name,b,m,sim] of [[TX.mean,0,t.v,t.mean],[TX.shrunk,t.bias,t.mse,t.shrunk]]){
  const tr=document.createElement("tr"),th=document.createElement("th");th.scope="row";th.textContent=name;tr.appendChild(th);
  for(const [a,c] of [[b,sim.bias],[m,sim.mse]]){const td=document.createElement("td");td.dir="ltr";td.textContent=fmt(a)+" ("+fmt(c)+")";tr.appendChild(td);}
  body.appendChild(tr);
 }
 draw(t,w);
 const same=Math.abs(t.mse-t.v)<=1e-12*t.v;
 status.textContent=(same?TX.ties:t.mse<t.v?TX.wins:TX.loses)+TX.msg(fmt(t.mse),fmt(t.v),t.best.toFixed(3),fmt(t.bestMse));
}
for(const k in F)F[k].addEventListener(k==="w"?"input":"change",render);
$("esa-shrink-new").addEventListener("click",()=>{const s=Number(F.seed.value);F.seed.value=String(Number.isInteger(s)&&s>=1&&s<999999?s+1:1);render();});
$("esa-shrink-reset").addEventListener("click",()=>{for(const k in F)F[k].value=String(DEFAULTS[k]);render();});
render();
})();
