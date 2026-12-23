/* Batch #129: probability and likelihood in the binomial model, S successes in n trials.
   Probability: P(S = s; p) as a function of s with p fixed. Its values add up to 1.
   Likelihood:  L(p) = P(S = x; p) as a function of p with x fixed. The area under it is 1 / (n + 1), not 1.
     log-likelihood without the constant: x log p + (n - x) log(1 - p), with 0 log 0 = 0
     score: x / p - (n - x) / (1 - p), MLE: x / n (on the boundary when x = 0 or x = n).
   Pure math is exposed on window.esaLik before any DOM work. Bilingual-ready:
   a page may set data-locale="ar" on #esa-lik-lab and reuse the same element IDs. */
(function(){
"use strict";
const DEFAULTS={n:10,x:7,p:0.5};
const logFact=(()=>{const c=[0];return k=>{for(let i=c.length;i<=k;i++)c.push(c[i-1]+Math.log(i));return c[k];};})();
const part=(k,q)=>k===0?0:k*Math.log(q); // 0 log 0 = 0, and k log 0 = -Infinity for k > 0
function valid(n,x,p){return Number.isInteger(n)&&n>=1&&n<=200&&Number.isInteger(x)&&x>=0&&x<=n&&Number.isFinite(p)&&p>=0&&p<=1;}
function loglik(n,x,p){return part(x,p)+part(n-x,1-p);}
function pmf(n,s,p){return Math.exp(logFact(n)-logFact(s)-logFact(n-s)+loglik(n,s,p));}
function relative(n,x,p){return Math.exp(loglik(n,x,p)-loglik(n,x,x/n));}
function score(n,x,p){
 if((p===0&&x>0)||(p===1&&x<n))return null; // the likelihood is 0 there and its logarithm has no slope
 return (x===0?0:x/p)-(x===n?0:(n-x)/(1-p));
}
function analyze(n,x,p){
 if(!valid(n,x,p))return null;
 return {prob:pmf(n,x,p),relative:relative(n,x,p),loglik:loglik(n,x,p),score:score(n,x,p),mle:x/n,boundary:x===0||x===n,area:1/(n+1),probs:Array.from({length:n+1},(_,s)=>pmf(n,s,p))};
}
window.esaLik={DEFAULTS,valid,loglik,pmf,relative,score,analyze};

const root=document.getElementById("esa-lik-lab");
if(!root)return;
const AR=root.dataset.locale==="ar",iso=v=>AR?"\u2066"+v+"\u2069":v;
const TX=AR?{
 invalid:"أدخل عددًا صحيحًا من المحاولات من 1 إلى 200، وعددًا صحيحًا من النجاحات من 0 إلى n.",
 prob:"احتمال العدد المشاهد",rel:"الإمكان النسبي",ll:"لوغاريتم الإمكان",score:"دالة النقاط",none:"غير معرَّفة",
 pc:"احتمال كل عدد ممكن من النجاحات",lc:"الإمكان النسبي بحسب p",
 sum:(a)=>"مجموع الاحتمالات على كل الأعداد الممكنة 1. أما المساحة تحت دالة الإمكان فهي "+iso(a)+".",
 inner:(m)=>" تقدير الإمكان الأعظم هو "+iso(m)+".",
 edge:(m,s)=>" تقدير الإمكان الأعظم هو "+iso(m)+"، وهو على الحد، ودالة النقاط هناك "+iso(s)+" وليست صفرًا."
}:{
 invalid:"Enter a whole number of trials from 1 to 200 and a whole number of successes from 0 to n.",
 prob:"Probability of the observed count",rel:"Relative likelihood",ll:"Log-likelihood",score:"Score",none:"not defined",
 pc:"Probability of every possible number of successes",lc:"Relative likelihood by p",
 sum:(a)=>"The probabilities of all possible counts add up to 1. The area under the likelihood is "+a+".",
 inner:(m)=>" The MLE is "+m+".",
 edge:(m,s)=>" The MLE is "+m+". It lies on the boundary, where the score is "+s+", not 0."
};
const $=id=>document.getElementById(id),NS="http://www.w3.org/2000/svg";
const F={n:$("esa-lik-n"),x:$("esa-lik-x"),p:$("esa-lik-p")};
const out=$("esa-lik-value"),status=$("esa-lik-status"),body=$("esa-lik-table"),bars=$("esa-lik-prob"),curve=$("esa-lik-curve");
const fmt=(v,d)=>v===-Infinity?"−∞":(v<0&&Number(Math.abs(v).toFixed(d))!==0?"−":"")+Math.abs(v).toFixed(d);
const small=v=>v>0&&v<0.00005?"< 0.0001":v.toFixed(4);
function el(tag,attrs,text){const e=document.createElementNS(NS,tag);for(const k in attrs)e.setAttribute(k,attrs[k]);if(text!==undefined)e.textContent=text;return e;}
const W=360,H=200,L=44,R=12,T=12,B=36,Y=(v,top)=>H-B-v*(H-T-B)/top;
function frame(svg,title,top,label,ticks,xOf,yText){
 svg.replaceChildren(el("title",{},title));
 svg.appendChild(el("line",{x1:L,y1:T,x2:L,y2:H-B,stroke:"currentColor","stroke-opacity":".4"}));
 svg.appendChild(el("line",{x1:L,y1:H-B,x2:W-R,y2:H-B,stroke:"currentColor","stroke-opacity":".4"}));
 for(const v of ticks)svg.appendChild(el("text",{x:xOf(v).toFixed(1),y:H-B+14,"text-anchor":"middle","font-size":"11",fill:"currentColor"},String(v)));
 for(const v of [0,top])svg.appendChild(el("text",{x:L-4,y:(Y(v,top)+4).toFixed(1),"text-anchor":"end","font-size":"11",fill:"currentColor"},yText(v)));
 svg.appendChild(el("text",{x:(L+W-R)/2,y:H-5,"text-anchor":"middle","font-size":"11",fill:"currentColor"},label));
}
function draw(n,x,p,r){
 const step=(W-L-R)/(n+1),X=s=>L+(s+0.5)*step,top=Math.max(...r.probs);
 frame(bars,TX.pc,top,"s",n===1?[0,1]:[0,Math.round(n/2),n],X,v=>v===0?"0":v.toFixed(3));
 r.probs.forEach((v,s)=>bars.appendChild(el("rect",{x:(X(s)-0.4*step).toFixed(2),y:Y(v,top).toFixed(2),width:(0.8*step).toFixed(2),height:Math.max(0,H-B-Y(v,top)).toFixed(2),fill:s===x?"#b45309":"#2563eb","fill-opacity":s===x?"1":".55","data-count":s})));
 const Q=v=>L+v*(W-L-R);let d="";
 frame(curve,TX.lc,1,"p",[0,0.5,1],Q,String);
 for(let i=0;i<=400;i++)d+=(i?"L":"M")+Q(i/400).toFixed(1)+" "+Y(relative(n,x,i/400),1).toFixed(1);
 curve.appendChild(el("line",{x1:Q(r.mle).toFixed(1),x2:Q(r.mle).toFixed(1),y1:T,y2:H-B,stroke:"#64748b","stroke-width":"1.6","stroke-dasharray":"5 4","data-mle":r.mle}));
 curve.appendChild(el("path",{d,fill:"none",stroke:"#2563eb","stroke-width":"2.2"}));
 curve.appendChild(el("circle",{cx:Q(p).toFixed(1),cy:Y(r.relative,1).toFixed(1),r:"4.5",fill:"#b45309","data-p":p}));
}
const num=e=>e.value.trim()===""?NaN:Number(e.value);
function render(){
 const p=num(F.p),n=num(F.n),x=num(F.x),r=analyze(n,x,p);
 out.textContent=p.toFixed(2);body.replaceChildren();
 if(!r){bars.replaceChildren();curve.replaceChildren();status.textContent=TX.invalid;return;}
 for(const [name,v] of [[TX.prob,small(r.prob)],[TX.rel,small(r.relative)],[TX.ll,fmt(r.loglik,3)],[TX.score,r.score===null?TX.none:fmt(r.score,2)]]){
  const tr=document.createElement("tr"),th=document.createElement("th"),td=document.createElement("td");
  th.scope="row";th.textContent=name;td.textContent=v;if(r.score!==null||v!==TX.none)td.dir="ltr";tr.append(th,td);body.appendChild(tr);
 }
 draw(n,x,p,r);
 status.textContent=TX.sum(r.area.toFixed(4))+(r.boundary?TX.edge(r.mle.toFixed(3),fmt(score(n,x,r.mle),0)):TX.inner(r.mle.toFixed(3)));
}
for(const k in F)F[k].addEventListener(k==="p"?"input":"change",render);
$("esa-lik-reset").addEventListener("click",()=>{for(const k in F)F[k].value=String(DEFAULTS[k]);render();});
render();
})();
