/* Batch #133: reference group and centring in the model mpg ~ weight * region (Auto MPG, 392 cars, weight in 1000 lb).
   The model has one line per region. Its estimates are the least-squares lines of the regions (Theorem 2.10.1), so every
   coefficient for any reference group and centre c follows from the group summaries:
   value of a line at c: a + b c, variance s^2 (1/n + (c - mean)^2/Sxx); slope: variance s^2/Sxx; regions are independent.
   s^2 is the pooled residual variance on 386 degrees of freedom. The fitted lines never change.
   Pure math is exposed on window.esaRefCenter before any DOM work. Arabic labels with data-locale="ar" (batch #160). */
(function(){
"use strict";
const DF=386,SSE=6982.7557316,S2=SSE/DF;
const GROUPS={
 USA:{n:245,mean:3.3724897959,sxx:154.3486312,a:43.14846852,b:-6.85398638,lo:1.8,hi:5.14},
 Europe:{n:68,mean:2.4334705882,sxx:16.2060189,a:44.27321542,b:-6.85041123,lo:1.825,hi:3.82},
 Japan:{n:79,mean:2.2212278481,sxx:8.0120419,a:54.26015006,b:-10.71907917,lo:1.613,hi:2.93}};
const DEFAULTS={ref:"USA",center:0},MEAN=2.978;
function gammaln(x){const c=[76.18009172947146,-86.50532032941677,24.01409824083091,-1.231739572450155,0.001208650973866179,-0.000005395239384953];let y=x,t=x+5.5;t-=(x+0.5)*Math.log(t);let s=1.000000000190015;for(const v of c)s+=v/++y;return -t+Math.log(2.5066282746310005*s/x);}
/* Regularized incomplete beta by continued fraction (Lentz). */
function ibeta(x,a,b){
 if(x<=0)return 0;if(x>=1)return 1;if(x>(a+1)/(a+b+2))return 1-ibeta(1-x,b,a);
 const tiny=1e-300;let c=1,d=1-(a+b)*x/(a+1);d=1/(Math.abs(d)<tiny?tiny:d);let h=d;
 for(let m=1;m<500;m++){let k=m*(b-m)*x/((a+2*m-1)*(a+2*m));
  d=1+k*d;c=1+k/c;d=1/(Math.abs(d)<tiny?tiny:d);if(Math.abs(c)<tiny)c=tiny;h*=d*c;
  k=-(a+m)*(a+b+m)*x/((a+2*m)*(a+2*m+1));d=1+k*d;c=1+k/c;d=1/(Math.abs(d)<tiny?tiny:d);if(Math.abs(c)<tiny)c=tiny;const e=d*c;h*=e;if(Math.abs(e-1)<1e-15)break;}
 return Math.exp(gammaln(a+b)-gammaln(a)-gammaln(b)+a*Math.log(x)+b*Math.log1p(-x))*h/a;
}
const pValue=t=>ibeta(DF/(DF+t*t),DF/2,0.5);
function valid(ref,c){return Object.prototype.hasOwnProperty.call(GROUPS,ref)&&typeof c==="number"&&Number.isFinite(c)&&c>=0&&c<=6;}
function analyze(ref,c){
 if(!valid(ref,c))return null;
 const at=g=>g.a+g.b*c,va=g=>S2*(1/g.n+(c-g.mean)**2/g.sxx),vs=g=>S2/g.sxx,R=GROUPS[ref],rows=[["value",ref,at(R),va(R)],["slope",ref,R.b,vs(R)]];
 for(const k in GROUPS)if(k!==ref)rows.push(["value-difference",k,at(GROUPS[k])-at(R),va(GROUPS[k])+va(R)]);
 for(const k in GROUPS)if(k!==ref)rows.push(["slope-difference",k,GROUPS[k].b-R.b,vs(GROUPS[k])+vs(R)]);
 return rows.map(([kind,group,est,v])=>{const se=Math.sqrt(v),t=est/se;return {kind,group,est,se,t,p:pValue(t)};});
}
window.esaRefCenter={GROUPS,DEFAULTS,MEAN,DF,SSE,pValue,valid,analyze};

const root=document.getElementById("esa-refc-lab");
if(!root)return;
const $=id=>document.getElementById(id),NS="http://www.w3.org/2000/svg",F={ref:$("esa-refc-ref"),center:$("esa-refc-center")};
const status=$("esa-refc-status"),body=$("esa-refc-table"),svg=$("esa-refc-chart"),COLOR={USA:"#1d4ed8",Europe:"#0d9488",Japan:"#c2410c"},DASH={USA:"none",Europe:"7 4",Japan:"2 3"};
const fix=(v,d)=>v.toFixed(d).replace("-","−");
const AR=root.dataset.locale==="ar",iso=v=>"\u2066"+v+"\u2069",NAME={USA:"الولايات المتحدة",Europe:"أوروبا",Japan:"اليابان"},region=k=>AR?NAME[k]:k;
function el(tag,attrs,text){const e=document.createElementNS(NS,tag);for(const k in attrs)e.setAttribute(k,attrs[k]);if(text!==undefined)e.textContent=text;return e;}
function draw(c){
 const W=360,L=30,R=12,T=12,B=178,X=v=>L+v/6*(W-L-R),Y=v=>B-v/60*(B-T);
 svg.appendChild(el("title",{},AR?"ثلاثة خطوط ملائَمة والمركز المختار":"Three fitted lines and the chosen centre"));
 for(const v of [0,20,40,60]){svg.appendChild(el("line",{x1:L,x2:W-R,y1:Y(v),y2:Y(v),stroke:"currentColor","stroke-opacity":v?".15":".7"}));svg.appendChild(el("text",{x:L-5,y:Y(v)+4,"text-anchor":"end","font-size":11,fill:"currentColor"},v));}
 for(let v=0;v<=6;v++)svg.appendChild(el("text",{x:X(v),y:194,"text-anchor":"middle","font-size":11,fill:"currentColor"},v));
 for(const k in GROUPS){const g=GROUPS[k],line=(a,b,o)=>svg.appendChild(el("line",{x1:X(a).toFixed(1),x2:X(b).toFixed(1),y1:Y(g.a+g.b*a).toFixed(1),y2:Y(g.a+g.b*b).toFixed(1),stroke:COLOR[k],"stroke-width":o?1:2.5,"stroke-opacity":o?.45:1,"stroke-dasharray":DASH[k],"data-line":o?"extended":k}));
  line(0,Math.min(6,-g.a/g.b),true);line(g.lo,g.hi,false);}
 svg.appendChild(el("line",{x1:X(c).toFixed(1),x2:X(c).toFixed(1),y1:T,y2:B,stroke:"#9a3412","stroke-width":2,"data-center":1}));
}
function render(){
 body.replaceChildren();svg.replaceChildren();
 const ref=F.ref.value,c=F.center.value.trim()===""?NaN:Number(F.center.value),r=analyze(ref,c);
 if(!r){status.textContent=AR?"أدخل مركزًا من 0 إلى 6 (آلاف الأرطال).":"Enter a centre from 0 to 6 (thousand pounds).";return;}
 const at=c===0?"weight 0":"weight "+c,name=AR?{value:()=>"الحد الثابت: "+region(ref)+" عند الوزن "+c,slope:()=>"ميل "+region(ref),"value-difference":g=>region(g)+" ناقص "+region(ref)+" عند الوزن "+c,"slope-difference":g=>"ميل "+region(g)+" ناقص ميل "+region(ref)}:{value:()=>"Intercept: "+ref+" at "+at,slope:()=>"Slope for "+ref,"value-difference":g=>g+" − "+ref+" at "+at,"slope-difference":g=>"Slope "+g+" − "+ref};
 for(const v of r){const tr=document.createElement("tr"),th=document.createElement("th");th.scope="row";th.textContent=name[v.kind](v.group);tr.appendChild(th);
  for(const x of [fix(v.est,2),v.se.toFixed(2),v.p<0.001?"< 0.001":v.p.toFixed(3)]){const td=document.createElement("td");td.textContent=x;if(AR)td.dir="ltr";tr.appendChild(td);}body.appendChild(tr);}
 draw(c);const out=Object.keys(GROUPS).filter(k=>c<GROUPS[k].lo||c>GROUPS[k].hi);
 if(AR)status.textContent="الخطوط الملائَمة و"+iso("SSE = 6982.76")+" و"+iso("σ̂ = 4.25")+" هي نفسها لكل اختيار. "+(out.length?"يقع المركز خارج الأوزان المشاهدة في: "+out.map(region).join("، ")+". والمقارنات بهذه السيارات عند المركز استقراء خارجي.":"في المناطق الثلاث جميعها سيارات بهذا الوزن تقريبًا.");
 else status.textContent="Fitted lines, SSE = 6982.76 and σ̂ = 4.25 are the same for every choice. "+(out.length?"Outside the observed weights of: "+out.join(", ")+". Comparisons with these cars at the centre are extrapolations.":"All three regions have cars around this weight.");
}
F.ref.addEventListener("change",render);F.center.addEventListener("input",render);
const set=(ref,c)=>{F.ref.value=ref;F.center.value=String(c);render();};
$("esa-refc-mean").addEventListener("click",()=>set(F.ref.value,MEAN));
$("esa-refc-light").addEventListener("click",()=>set(F.ref.value,2.2));
$("esa-refc-reset").addEventListener("click",()=>set(DEFAULTS.ref,DEFAULTS.center));
render();
})();
