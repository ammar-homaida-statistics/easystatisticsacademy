/* Batch #130: reading a mean difference with its confidence interval and a smallest important difference M.
   Two independent groups of n, equal variances, common SD s:
     SE = s sqrt(2/n), df = 2n - 2, 95% CI = difference +/- t(0.975) SE.
   Conclusion, checked in this order:
     large        the whole 95% CI lies at or beyond M in one direction;
     small        the 90% CI lies strictly inside (-M, M) (two one-sided tests at 5%, Schuirmann 1987);
     unsure       the 95% CI excludes 0, but does not settle the size;
     inconclusive none of these.
   Pure math is exposed on window.esaEffect before any DOM work. Bilingual-ready:
   a page may set data-locale="ar" on #esa-effect-lab and reuse the same element IDs. */
(function(){
"use strict";
const DEFAULTS={diff:4,sd:10,n:50,margin:2};
const EXAMPLES={large:{diff:4,sd:10,n:200,margin:2},small:{diff:1,sd:10,n:5000,margin:2},wide:{diff:8,sd:20,n:10,margin:2}};
function lgamma(z){const g=[676.5203681218851,-1259.1392167224028,771.32342877765313,-176.61502916214059,12.507343278686905,-0.13857109526572012,9.9843695780195716e-6,1.5056327351493116e-7];
 let x=0.99999999999980993;z-=1;for(let i=0;i<8;i++)x+=g[i]/(z+i+1);const t=z+7.5;return 0.5*Math.log(2*Math.PI)+(z+0.5)*Math.log(t)-t+Math.log(x);}
function betacf(a,b,x){const tiny=1e-300;let c=1,d=1-(a+b)*x/(a+1);d=1/(Math.abs(d)<tiny?tiny:d);let h=d;
 for(let m=1;m<5000;m++){const m2=2*m;let aa=m*(b-m)*x/((a+m2-1)*(a+m2));d=1+aa*d;d=1/(Math.abs(d)<tiny?tiny:d);c=1+aa/c;if(Math.abs(c)<tiny)c=tiny;h*=d*c;
  aa=-(a+m)*(a+b+m)*x/((a+m2)*(a+m2+1));d=1+aa*d;d=1/(Math.abs(d)<tiny?tiny:d);c=1+aa/c;if(Math.abs(c)<tiny)c=tiny;const e=d*c;h*=e;if(Math.abs(e-1)<1e-14)break;}
 return h;}
/* Two-sided tail P(|T| > t) for df degrees of freedom. */
function twoSided(t,df){t=Math.abs(t);if(t===0)return 1;const a=df/2,b=0.5,x=df/(df+t*t),y=t*t/(df+t*t);
 const f=Math.exp(lgamma(a+b)-lgamma(a)-lgamma(b)+a*Math.log(x)+b*Math.log(y));
 return x<(a+1)/(a+b+2)?f*betacf(a,b,x)/a:1-f*betacf(b,a,y)/b;}
function critical(alpha,df){let lo=0,hi=20;while(twoSided(hi,df)>alpha)hi*=2;for(let i=0;i<80;i++){const m=(lo+hi)/2;if(twoSided(m,df)>alpha)lo=m;else hi=m;}return (lo+hi)/2;}
const within=(v,lo,hi)=>Number.isFinite(v)&&v>=lo&&v<=hi;
function valid(diff,sd,n,margin){return within(diff,-1000,1000)&&within(sd,0.01,1000)&&Number.isInteger(n)&&within(n,2,100000)&&within(margin,0.001,1000);}
function analyze(diff,sd,n,margin){
 if(!valid(diff,sd,n,margin))return null;
 const df=2*n-2,se=sd*Math.sqrt(2/n),t=diff/se,c95=critical(0.05,df)*se,c90=critical(0.10,df)*se;
 const ci=[diff-c95,diff+c95],ci90=[diff-c90,diff+c90],p=twoSided(t,df),d=diff/sd;
 const large=ci[0]>=margin||ci[1]<=-margin,small=ci90[0]>-margin&&ci90[1]<margin,significant=ci[0]>0||ci[1]<0;
 return {df,se,t,p,d,g:d*(1-3/(4*df-1)),ci,ci90,significant,verdict:large?"large":small?"small":significant?"unsure":"inconclusive"};
}
window.esaEffect={DEFAULTS,EXAMPLES,twoSided,critical,valid,analyze};

const root=document.getElementById("esa-effect-lab");
if(!root)return;
const AR=root.dataset.locale==="ar",iso=v=>AR?"\u2066"+v+"\u2069":v;
const TX=AR?{
 invalid:"أدخل فرقًا من "+iso("−1000")+" إلى 1000، وانحرافًا معياريًا من 0.01 إلى 1000، وحجمًا صحيحًا لكل مجموعة من 2 إلى 100,000، وأصغر فرق مهم من 0.001 إلى 1000.",
 rows:["فترة الثقة 95%","فترة الثقة 90%","القيمة الاحتمالية","حجم الأثر d"],to:" إلى ",chart:"فترتا الثقة مع منطقة الفروق الصغيرة",
 large:"كبير بما يكفي: تقع فترة 95% كلها عند أصغر فرق مهم أو بعده.",
 small:s=>"أصغر من أن يهمّ: تقع فترة 90% كلها داخل المنطقة الصغيرة."+(s?" والفرق دالّ إحصائيًا مع ذلك.":" هذا دليل على غياب فرق مهم، وليس مجرد غياب للدلالة."),
 unsure:"يوجد فرق، لكن حجمه غير محسوم: تستبعد فترة 95% الصفر، وتشمل قيمًا صغيرة وأخرى مهمة.",
 inconclusive:"غير حاسم: تشمل فترة 95% الصفر، ولا يمكن استبعاد الفروق المهمة."
}:{
 invalid:"Enter a difference from −1000 to 1000, a standard deviation from 0.01 to 1000, a whole-number group size from 2 to 100,000 and a smallest important difference from 0.001 to 1000.",
 rows:["95% interval","90% interval","p-value","Effect size d"],to:" to ",chart:"Both intervals and the zone of small differences",
 large:"Large enough: the whole 95% interval lies at or beyond the smallest important difference.",
 small:s=>"Too small to matter: the whole 90% interval lies inside the small zone."+(s?" The difference is still statistically significant.":" This is evidence against an important difference, not just a missing significant result."),
 unsure:"There is a difference, but its size is open: the 95% interval excludes 0 and contains both small and important values.",
 inconclusive:"Inconclusive: the 95% interval contains 0, and important differences cannot be ruled out."
};
const $=id=>document.getElementById(id),NS="http://www.w3.org/2000/svg";
const F={diff:$("esa-effect-diff"),sd:$("esa-effect-sd"),n:$("esa-effect-n"),margin:$("esa-effect-margin")};
const status=$("esa-effect-status"),body=$("esa-effect-table"),svg=$("esa-effect-chart");
const num=e=>e.value.trim()===""?NaN:Number(e.value);
const fmt=v=>{const s=Math.abs(v).toFixed(2);return (v<0&&Number(s)!==0?"−":"")+s;};
const pf=p=>p<0.001?"<0.001":p.toFixed(3);
function el(tag,attrs,text){const e=document.createElementNS(NS,tag);for(const k in attrs)e.setAttribute(k,attrs[k]);if(text!==undefined)e.textContent=text;return e;}
function draw(r,diff,M){
 const W=360,H=150,L=14,R=14,lim=1.12*Math.max(M,Math.abs(r.ci[0]),Math.abs(r.ci[1])),X=v=>L+(v+lim)/(2*lim)*(W-L-R);
 svg.appendChild(el("title",{},TX.chart));
 svg.appendChild(el("rect",{x:X(-M).toFixed(1),width:(X(M)-X(-M)).toFixed(1),y:12,height:96,fill:"#64748b","fill-opacity":".18","data-zone":""}));
 svg.appendChild(el("line",{x1:X(0).toFixed(1),x2:X(0).toFixed(1),y1:12,y2:108,stroke:"currentColor","stroke-dasharray":"4 4"}));
 for(const [ci,y,c,w,k] of [[r.ci,42,"#2563eb",3,"95"],[r.ci90,80,"#0f766e",6,"90"]]){
  svg.appendChild(el("line",{x1:X(ci[0]).toFixed(1),x2:X(ci[1]).toFixed(1),y1:y,y2:y,stroke:c,"stroke-width":w,"data-ci":k}));
  svg.appendChild(el("circle",{cx:X(diff).toFixed(1),cy:y,r:"5",fill:c}));
  svg.appendChild(el("text",{x:X(diff).toFixed(1),y:y-10,"text-anchor":"middle","font-size":"11",fill:"currentColor"},k+"%"));
 }
 svg.appendChild(el("line",{x1:L,x2:W-R,y1:112,y2:112,stroke:"currentColor","stroke-opacity":".4"}));
 const tick=(v,y)=>svg.appendChild(el("text",{x:X(v).toFixed(1),y,"text-anchor":"middle","font-size":"11",fill:"currentColor"},v===0?"0":(v<0?"−":"")+String(Math.abs(v))));
 tick(0,126);tick(-M,142);tick(M,142);
}
function render(){
 body.replaceChildren();svg.replaceChildren();
 const diff=num(F.diff),M=num(F.margin),r=analyze(diff,num(F.sd),num(F.n),M);
 if(!r){status.textContent=TX.invalid;return;}
 const values=[fmt(r.ci[0])+TX.to+fmt(r.ci[1]),fmt(r.ci90[0])+TX.to+fmt(r.ci90[1]),pf(r.p),fmt(r.d)];
 TX.rows.forEach((name,i)=>{const tr=document.createElement("tr"),th=document.createElement("th"),td=document.createElement("td");th.scope="row";th.textContent=name;td.dir=AR&&i<2?"rtl":"ltr";td.textContent=values[i];tr.append(th,td);body.appendChild(tr);});
 draw(r,diff,M);
 status.textContent=r.verdict==="small"?TX.small(r.significant):TX[r.verdict];
}
const load=v=>{for(const k in F)F[k].value=String(v[k]);render();};
for(const k in F)F[k].addEventListener("change",render);
for(const k in EXAMPLES)$("esa-effect-"+k).addEventListener("click",()=>load(EXAMPLES[k]));
$("esa-effect-reset").addEventListener("click",()=>load(DEFAULTS));
render();
})();
