/* Batch #134: shapes of the Beta(a, b) density and P(X <= c).
   Shape: a = b = 1 constant; a, b > 1 one peak at (a-1)/(a+b-2); a, b < 1 U-shaped; otherwise monotone:
   falling when a <= 1 <= b, rising when a >= 1 >= b. The density is unbounded at 0 when a < 1 and at 1 when b < 1.
   Pure math is exposed on window.esaBeta before any DOM work. Bilingual:
   a page may set data-locale="ar" on #esa-beta-lab and reuse the same element IDs. */
(function(){
"use strict";
const DEFAULTS={a:2,b:5,c:0.5};
const PRESETS={flat:{a:1,b:1},right:{a:2,b:5},left:{a:5,b:2},peak:{a:20,b:20},u:{a:0.5,b:0.5},j:{a:0.5,b:3}};
/* Lanczos approximation (g = 7, 9 terms), relative error near 1e-15 for x >= 0.1. */
const G=[0.99999999999980993,676.5203681218851,-1259.1392167224028,771.32342877765313,-176.61502916214059,12.507343278686905,-0.13857109526572012,9.9843695780195716e-6,1.5056327351493116e-7];
function gammaln(x){
 if(x<0.5)return Math.log(Math.PI/Math.sin(Math.PI*x))-gammaln(1-x);
 x-=1;let s=G[0];for(let i=1;i<9;i++)s+=G[i]/(x+i);const t=x+7.5;return 0.5*Math.log(2*Math.PI)+(x+0.5)*Math.log(t)-t+Math.log(s);
}
const lbeta=(a,b)=>gammaln(a)+gammaln(b)-gammaln(a+b);
/* Regularized incomplete beta by continued fraction (Lentz). */
function cdf(x,a,b){
 if(x<=0)return 0;if(x>=1)return 1;if(x>(a+1)/(a+b+2))return 1-cdf(1-x,b,a);
 const tiny=1e-300;let c=1,d=1-(a+b)*x/(a+1);d=1/(Math.abs(d)<tiny?tiny:d);let h=d;
 for(let m=1;m<1000;m++){let k=m*(b-m)*x/((a+2*m-1)*(a+2*m));
  d=1+k*d;c=1+k/c;d=1/(Math.abs(d)<tiny?tiny:d);if(Math.abs(c)<tiny)c=tiny;h*=d*c;
  k=-(a+m)*(a+b+m)*x/((a+2*m)*(a+2*m+1));d=1+k*d;c=1+k/c;d=1/(Math.abs(d)<tiny?tiny:d);if(Math.abs(c)<tiny)c=tiny;const e=d*c;h*=e;if(Math.abs(e-1)<1e-15)break;}
 return Math.exp(a*Math.log(x)+b*Math.log1p(-x)-lbeta(a,b))*h/a;
}
const pdf=(x,a,b)=>Math.exp((a-1)*Math.log(x)+(b-1)*Math.log1p(-x)-lbeta(a,b));
const valid=(a,b,c)=>[a,b,c].every(v=>typeof v==="number"&&Number.isFinite(v))&&a>=0.1&&a<=200&&b>=0.1&&b<=200&&c>=0&&c<=1;
function shape(a,b){
 if(a===1&&b===1)return "flat";
 if(a>1&&b>1)return a===b?"peak":a<b?"right":"left";
 if(a<1&&b<1)return "u";
 return a<=1&&b>=1?"falling":"rising";
}
function analyze(a,b,c){
 if(!valid(a,b,c))return null;
 const s=shape(a,b),n=a+b;
 return {shape:s,mean:a/n,sd:Math.sqrt(a*b/(n*n*(n+1))),mode:a>1&&b>1?(a-1)/(n-2):null,below:cdf(c,a,b),above:cdf(1-c,b,a)};
}
window.esaBeta={DEFAULTS,PRESETS,gammaln,cdf,pdf,valid,shape,analyze};

const root=document.getElementById("esa-beta-lab");
if(!root)return;
const AR=root.dataset.locale==="ar",iso=v=>AR?"\u2066"+v+"\u2069":String(v);
const TX=AR?{
 invalid:"أدخل قيمتين لـ "+iso("α")+" و"+iso("β")+" من 0.1 إلى 200، وقيمة لـ "+iso("c")+" من 0 إلى 1.",
 rows:["المتوسط","الانحراف المعياري","القمة",iso("P(X ≤ c)"),iso("P(X > c)")],none:"لا توجد قمة داخلية",
 shape:{flat:"الكثافة ثابتة: هذا هو التوزيع المنتظم على الفترة من 0 إلى 1.",peak:"قمة واحدة، والشكل متماثل حول 0.5.",right:"قمة واحدة، والذيل الأطول نحو اليمين.",left:"قمة واحدة، والذيل الأطول نحو اليسار.",
  u:"شكل حرف "+iso("U")+": ترتفع الكثافة بلا حد عند الطرفين.",falling:"تتناقص الكثافة من 0 إلى 1.",rising:"تتزايد الكثافة من 0 إلى 1."},
 zero:" وترتفع بلا حد قرب الصفر.",one:" وترتفع بلا حد قرب الواحد.",chart:(a,b)=>"كثافة بيتا للمعلمتين "+iso(a)+" و"+iso(b)
}:{
 invalid:"Enter α and β from 0.1 to 200 and c from 0 to 1.",
 rows:["Mean","Standard deviation","Peak","P(X ≤ c)","P(X > c)"],none:"no interior peak",
 shape:{flat:"The density is constant: this is the uniform distribution on (0, 1).",peak:"One peak, symmetric around 0.5.",right:"One peak, with the longer tail on the right.",left:"One peak, with the longer tail on the left.",
  u:"U-shaped: the density rises without limit at both ends.",falling:"The density falls from 0 to 1.",rising:"The density rises from 0 to 1."},
 zero:" It is unbounded near 0.",one:" It is unbounded near 1.",chart:(a,b)=>"Density of Beta("+a+", "+b+")"
};
const $=id=>document.getElementById(id),NS="http://www.w3.org/2000/svg",F={a:$("esa-beta-a"),b:$("esa-beta-b"),c:$("esa-beta-c")};
const status=$("esa-beta-status"),body=$("esa-beta-table"),svg=$("esa-beta-chart"),num=e=>e.value.trim()===""?NaN:Number(e.value);
function el(tag,attrs,text){const e=document.createElementNS(NS,tag);for(const k in attrs)e.setAttribute(k,attrs[k]);if(text!==undefined)e.textContent=text;return e;}
function draw(a,b,c){
 const W=360,L=34,R=12,T=14,B=176,N=400,xs=Array.from({length:N+1},(_,i)=>Math.min(1-1e-6,Math.max(1e-6,i/N))),ys=xs.map(x=>pdf(x,a,b));
 const inner=ys.filter((_,i)=>xs[i]>=0.02&&xs[i]<=0.98),top=Math.max(a<1||b<1?Math.max(...inner):Math.max(...ys),1.2)*1.08;
 const X=v=>L+v*(W-L-R),Y=v=>B-Math.min(v,top)/top*(B-T),pt=(x,y)=>X(x).toFixed(1)+","+Y(y).toFixed(1);
 svg.setAttribute("aria-label",TX.chart(a,b));
 const left=xs.map((x,i)=>[x,ys[i]]).filter(p=>p[0]<c);
 if(c>0){left.push([c,pdf(Math.min(1-1e-6,Math.max(1e-6,c)),a,b)]);svg.appendChild(el("polygon",{points:X(0)+","+B+" "+left.map(p=>pt(p[0],p[1])).join(" ")+" "+X(c).toFixed(1)+","+B,fill:"#93c5fd","fill-opacity":.6}));}
 svg.appendChild(el("polyline",{points:xs.map((x,i)=>pt(x,ys[i])).join(" "),fill:"none",stroke:"#1d4ed8","stroke-width":2.5}));
 svg.appendChild(el("line",{x1:L,x2:W-R,y1:B,y2:B,stroke:"currentColor","stroke-opacity":.7}));
 svg.appendChild(el("line",{x1:X(c),x2:X(c),y1:T,y2:B,stroke:"#9a3412","stroke-width":2,"stroke-dasharray":"5 3"}));
 for(const v of [0,.25,.5,.75,1])svg.appendChild(el("text",{x:X(v),y:193,"text-anchor":"middle","font-size":11,fill:"currentColor"},v));
 const step=[.5,1,2,5,10,20,50].find(s=>top/s<=5)||100;
 for(let v=0;v<=top;v+=step)svg.appendChild(el("text",{x:L-5,y:Y(v)+4,"text-anchor":"end","font-size":11,fill:"currentColor"},v));
}
function render(){
 body.replaceChildren();svg.replaceChildren();
 const a=num(F.a),b=num(F.b),c=num(F.c),r=analyze(a,b,c);
 if(!r){status.textContent=TX.invalid;return;}
 const v=[r.mean.toFixed(3),r.sd.toFixed(3),r.mode===null?null:r.mode.toFixed(3),r.below.toFixed(4),r.above.toFixed(4)];
 v.forEach((x,i)=>{const tr=document.createElement("tr"),th=document.createElement("th"),td=document.createElement("td");th.scope="row";th.textContent=TX.rows[i];
  if(x===null)td.textContent=TX.none;else{td.dir="ltr";td.textContent=x;}tr.append(th,td);body.appendChild(tr);});
 draw(a,b,c);status.textContent=TX.shape[r.shape]+(r.shape==="falling"&&a<1?TX.zero:r.shape==="rising"&&b<1?TX.one:"");
}
const load=v=>{for(const k in v)F[k].value=String(v[k]);render();};
for(const k in F)F[k].addEventListener("input",render);
for(const k in PRESETS)$("esa-beta-"+k).addEventListener("click",()=>load(PRESETS[k]));
$("esa-beta-reset").addEventListener("click",()=>load(DEFAULTS));
render();
})();
