/* Batch #134: random assignment compared with self-selection.
   Half of the population has a hidden habit H that adds GAIN = 10 to the outcome; noise SD = 5; the program adds "effect".
   Random: n/2 people per group. Own choice: people with the habit join with probability 0.8, others with 0.2.
   Expected estimate: effect (random), effect + 10(0.8 - 0.2) = effect + 6 (own choice).
   Random: SD of the difference in habit shares = 1/sqrt(n); SD of the estimate = sqrt(200/n).
   Pure math is exposed on window.esaAssign before any DOM work. Bilingual:
   a page may set data-locale="ar" on #esa-assign-lab and reuse the same element IDs. */
(function(){
"use strict";
const DEFAULTS={n:40,effect:2,seed:134},GAIN=10,NOISE=5,JOIN=0.8,REPS=2000;
function rng(seed){let a=seed>>>0;return function(){a=(a+0x6D2B79F5)|0;let t=Math.imul(a^(a>>>15),1|a);t=(t+Math.imul(t^(t>>>7),61|t))^t;return ((t^(t>>>14))>>>0)/4294967296;};}
const valid=(n,effect,seed)=>Number.isInteger(n)&&n>=20&&n<=1000&&n%2===0&&typeof effect==="number"&&Number.isFinite(effect)&&Math.abs(effect)<=10&&Number.isInteger(seed)&&seed>=1&&seed<=2147483646;
const theory=(n,effect)=>({random:{mean:effect,sd:Math.sqrt(4*(GAIN*GAIN/4+NOISE*NOISE)/n),gapSd:1/Math.sqrt(n)},choice:{mean:effect+GAIN*(2*JOIN-1)}});
/* One study: group sizes, people with the habit in each group, and the difference in mean outcomes.
   The mean of the noise in a group of m people is drawn directly from its normal distribution, SD = NOISE/sqrt(m). */
function study(design,n,effect,r){
 const z=()=>Math.sqrt(-2*Math.log(1-r()))*Math.cos(2*Math.PI*r());let m1,m0,h1,h0;
 do{m1=m0=h1=h0=0;
  for(let i=0;i<n;i++){const h=r()<0.5,t=design==="random"?i<n/2:r()<(h?JOIN:1-JOIN);if(t){m1++;if(h)h1++;}else{m0++;if(h)h0++;}}
 }while(!m1||!m0);
 const p1=h1/m1,p0=h0/m0;return {p1,p0,est:effect+GAIN*(p1-p0)+NOISE*(z()/Math.sqrt(m1)-z()/Math.sqrt(m0))};
}
function analyze(n,effect,seed){
 if(!valid(n,effect,seed))return null;
 const out={};
 for(const design of ["random","choice"]){
  const r=rng(seed+(design==="random"?0:7919)),est=new Array(REPS);let first,s=0,q=0,gap=0,far=0;
  for(let i=0;i<REPS;i++){const v=study(design,n,effect,r);if(!i)first=v;est[i]=v.est;s+=v.est;gap+=v.p1-v.p0;if(Math.abs(v.p1-v.p0)>=0.1-1e-9)far++;}
  const mean=s/REPS;for(const e of est)q+=(e-mean)**2;
  out[design]={first,mean,sd:Math.sqrt(q/(REPS-1)),gap:gap/REPS,far:far/REPS,est};
 }
 return out;
}
window.esaAssign={DEFAULTS,GAIN,NOISE,JOIN,REPS,valid,theory,analyze};

const root=document.getElementById("esa-assign-lab");
if(!root)return;
const AR=root.dataset.locale==="ar",iso=v=>AR?"\u2066"+v+"\u2069":String(v);
const TX=AR?{
 invalid:"أدخل عددًا زوجيًا من الأشخاص من 20 إلى 1000، وأثرًا من "+iso("−10")+" إلى 10، وبذرة صحيحة من 1 إلى 2147483646.",
 rows:["دراسة واحدة: لديهم العادة، مجموعة البرنامج","دراسة واحدة: لديهم العادة، مجموعة المقارنة","دراسة واحدة: الأثر المقدَّر","2000 دراسة: متوسط التقدير","2000 دراسة: الانحراف المعياري للتقدير","2000 دراسة: فرق العادة 10 نقاط مئوية أو أكثر"],
 chart:"التقديرات من 2000 دراسة لكل تصميم، مع خط عند الأثر الحقيقي",random:"توزيع عشوائي",choice:"اختيار شخصي",
 status:(e,a,b,f)=>"الأثر الحقيقي: "+iso(e)+". متوسط التقدير مع التوزيع العشوائي: "+iso(a)+"، ومع الاختيار الشخصي: "+iso(b)+". ومع التوزيع العشوائي اختلفت المجموعتان في العادة بمقدار 10 نقاط مئوية أو أكثر في "+iso(f)+" من الدراسات."
}:{
 invalid:"Enter an even number of people from 20 to 1000, an effect from −10 to 10 and a whole-number seed from 1 to 2147483646.",
 rows:["One study: habit, program group","One study: habit, comparison group","One study: estimated effect","2000 studies: average estimate","2000 studies: SD of the estimate","2000 studies: habit differs by 10 points or more"],
 chart:"Estimates from 2000 studies per design, with a line at the true effect",random:"Random",choice:"Own choice",
 status:(e,a,b,f)=>"True effect: "+e+". Average estimate with random assignment: "+a+"; with own choice: "+b+". With random assignment the groups still differed in the habit by 10 percentage points or more in "+f+" of the studies."
};
const $=id=>document.getElementById(id),NS="http://www.w3.org/2000/svg",F={n:$("esa-assign-n"),effect:$("esa-assign-effect"),seed:$("esa-assign-seed")};
const status=$("esa-assign-status"),body=$("esa-assign-table"),svg=$("esa-assign-chart");
const num=e=>e.value.trim()===""?NaN:Number(e.value),fix=(v,d)=>{const s=v.toFixed(d);return Number(s)===0?(0).toFixed(d):s.replace("-","−");},pct=v=>(100*v).toFixed(0)+"%",pct1=v=>(100*v).toFixed(1)+"%";
function el(tag,attrs,text){const e=document.createElementNS(NS,tag);for(const k in attrs)e.setAttribute(k,attrs[k]);if(text!==undefined)e.textContent=text;return e;}
function draw(r,effect){
 const W=360,L=12,R=12,K=40,all=r.random.est.concat(r.choice.est);let lo=effect,hi=effect;for(const v of all){if(v<lo)lo=v;if(v>hi)hi=v;}
 const pad=(hi-lo)*.03;lo-=pad;hi+=pad;const X=v=>L+(v-lo)/(hi-lo)*(W-L-R);svg.setAttribute("aria-label",TX.chart);
 const bins={};let top=0;for(const d of ["random","choice"]){const c=new Array(K).fill(0);for(const v of r[d].est)c[Math.min(K-1,Math.floor((v-lo)/(hi-lo)*K))]++;bins[d]=c;top=Math.max(top,...c);}
 [["random",100,"#1d4ed8"],["choice",200,"#c2410c"]].forEach(([d,base,color])=>{
  bins[d].forEach((c,i)=>{if(c)svg.appendChild(el("rect",{x:(X(lo)+(W-L-R)*i/K).toFixed(1),y:(base-c/top*72).toFixed(1),width:((W-L-R)/K-.6).toFixed(1),height:(c/top*72).toFixed(1),fill:color,"data-bar":d}));});
  svg.appendChild(el("line",{x1:L,x2:W-R,y1:base,y2:base,stroke:"currentColor","stroke-opacity":.6}));
  svg.appendChild(el("text",{x:L,y:base-80,"font-size":13,"font-weight":700,fill:"currentColor",direction:"ltr","text-anchor":"start"},TX[d]));});
 svg.appendChild(el("line",{x1:X(effect).toFixed(1),x2:X(effect).toFixed(1),y1:26,y2:204,stroke:"#0f172a","stroke-width":2,"stroke-dasharray":"5 3","data-true":1}));
 const step=[.5,1,2,5,10].find(s=>(hi-lo)/s<=8)||20;for(let v=Math.ceil(lo/step)*step;v<=hi;v+=step)svg.appendChild(el("text",{x:X(v).toFixed(1),y:218,"text-anchor":"middle","font-size":11,fill:"currentColor"},String(Math.round(v*10)/10).replace("-","−")));
}
function render(){
 body.replaceChildren();svg.replaceChildren();
 const effect=num(F.effect),r=analyze(num(F.n),effect,num(F.seed));
 if(!r){status.textContent=TX.invalid;return;}
 const cells=v=>[pct(v.first.p1),pct(v.first.p0),fix(v.first.est,1),fix(v.mean,1),v.sd.toFixed(1),pct1(v.far)],a=cells(r.random),b=cells(r.choice);
 TX.rows.forEach((name,i)=>{const tr=document.createElement("tr"),th=document.createElement("th");th.scope="row";th.textContent=name;tr.appendChild(th);
  for(const c of [a[i],b[i]]){const td=document.createElement("td");td.dir="ltr";td.textContent=c;tr.appendChild(td);}body.appendChild(tr);});
 draw(r,effect);status.textContent=TX.status(fix(effect,Number.isInteger(effect)?0:1),a[3],b[3],a[5]);
}
const load=v=>{for(const k in v)F[k].value=String(v[k]);render();};
for(const k in F)F[k].addEventListener("change",render);
$("esa-assign-large").addEventListener("click",()=>load({n:1000}));
$("esa-assign-new").addEventListener("click",()=>{const s=num(F.seed);load({seed:Number.isInteger(s)&&s>=1&&s<2147483646?s+1:1});});
$("esa-assign-reset").addEventListener("click",()=>load(DEFAULTS));
render();
})();
