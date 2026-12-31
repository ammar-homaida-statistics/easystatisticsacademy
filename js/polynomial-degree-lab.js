/* Batch #134: polynomial regression of mpg on horsepower (Auto MPG, 392 cars, x in 100 hp), degree 1 to 8.
   Data: Quinlan (1993), Auto MPG, UCI Machine Learning Repository, doi 10.24432/C5859H, CC BY 4.0. Format hp:mpg,mpg|...
   Orthogonal polynomials by the three-term recurrence: p(k+1) = (x - a_k) p(k) - b_k p(k-1). Coefficients are c_k = <p_k,y>/<p_k,p_k>,
   so SSE falls by c_k^2 <p_k,p_k>, the t statistic of the highest term is c_k sqrt(<p_k,p_k>)/s, and the variance of the fitted
   mean at x is s^2 times the sum of p_k(x)^2/<p_k,p_k>. AIC = n log(SSE/n) + n(1 + log 2 pi) + 2(degree + 2), as in R.
   Pure math is exposed on window.esaPoly before any DOM work. Arabic labels with data-locale="ar" (batch #160). */
(function(){
"use strict";
const DATA="46:26,26|48:43.1,43.4,44.3|49:29|52:29,31,32.8,44|53:33,33|54:23|58:36,39.1|60:24.5,27,35.1,36.1,38.1|61:32|62:29.8,37.7|63:30.5,34.7,38|64:39|65:29.9,31,31.8,32,34.1,34.4,37,37.2,40.8,46.6|66:36.1|67:26,30,30,31,31,32,32.3,33.8,36.4,38,38,44.6|68:29.5,30,31,31.5,34.1,37|69:26,35,37.3|70:26,29,29,30,32,32.1,33.5,34,34.2,34.5,36,39.4|71:25,27.2,29.5,31.5,31.9|72:15,15,21,22,26.5,32.4|74:31.6,33,36|75:24,24,25,26,26,28,28,29,30.9,31.3,32.2,32.4,33.7,36|76:22,30,30.7,41.5|77:25.4|78:18,23,26,29,30.5,34.3|79:26,28|80:25,26,27.4,28,28.1,30,35.7|81:24,25|82:31|83:23,27,29,33.5|84:26.6,27.2,29,30,32,36|85:17.6,19,19.8,20.2,20.8,21,23.8,31,38|86:21,22,23,27,28|87:21,25|88:18,18,19,19,20,20.2,22.3,23,24.5,25.1,26.4,27,27,27,27,28,34,35,36|89:25.5|90:18,19,19.1,19.4,20,20.2,21,22.5,23.9,24,24.3,26,27,27,28,28,28,28.4,29.8,33.5|91:20|92:24,25,25.8,26,28,37|93:26|94:22|95:17.5,18,19,20,20.5,21.1,22,23,23,24,24,25,25,27.5|96:24,25.5,32|97:18,18,19,22,23,23.9,24,24,27.2|98:18.5,22|100:15,16,16,17,18,18,18,19,19,19,19,20,20,20.5,22,23.7,32.9|102:20|103:20.3|105:16,16,18,18,18,19.2,20.5,20.6,22,23.2,26.6,27.9|107:21|108:19|110:15,16,17,17,17.5,18,18.5,18.6,19.9,20,20.6,21,21.5,21.5,22.4,23.5,24,25|112:18,19,22|113:26|115:21.5,21.6,25,26.8,28.8|116:25.4|120:15.5,16.5,18.1,24.2|122:20|125:17,19.2,23|129:13,17.6|130:13,13,15,17,18|132:32.7|133:16.2|135:18.2|137:14|138:16.5|139:18.1,20.2|140:13,14,16,17,17.5,17.5,19.4|142:15.5|145:13,13,15,15,15.5,17.5,19.2|148:14|149:16|150:11,13,13,13,13,14,14,14,14,14,14,15,15,15,15,15,16,16,16,17,18,18.5|152:14.5|153:14,14|155:13,16.9|158:13|160:12,14|165:13,14,15,17.7|167:12|170:13,13,15,15.5,16|175:13,13,13,14,14|180:11,12,12,16,16.5|190:13,15,15.5|193:9|198:12,15|200:10|208:11|210:11|215:10,13,14|220:14|225:12,14,14|230:16";
const HP=[],MPG=[];for(const g of DATA.split("|")){const [h,v]=g.split(":");for(const m of v.split(",")){HP.push(Number(h));MPG.push(Number(m));}}
const N=HP.length,DEFAULTS={degree:2,hp:100},LO=46,HI=230;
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
const pValue=(t,m)=>ibeta(m/(m+t*t),m/2,0.5);
function critical(m){let lo=1.9,hi=2.1;for(let i=0;i<60;i++){const c=(lo+hi)/2;if(pValue(c,m)>0.05)lo=c;else hi=c;}return (lo+hi)/2;}
function fit(degree){
 if(!Number.isInteger(degree)||degree<1||degree>8)return null;
 const x=HP.map(v=>v/100),A=[],B=[0],norm=[],c=[];let prev=new Array(N).fill(0),cur=new Array(N).fill(1),e=MPG.slice();
 for(let k=0;k<=degree;k++){
  let s=0,q=0,w=0;for(let i=0;i<N;i++){s+=cur[i]*cur[i];q+=cur[i]*e[i];w+=x[i]*cur[i]*cur[i];}
  norm.push(s);c.push(q/s);A.push(w/s);if(k)B.push(s/norm[k-1]);for(let i=0;i<N;i++)e[i]-=c[k]*cur[i];
  const a=A[k],b=B[k],next=cur.map((v,i)=>(x[i]-a)*v-b*prev[i]);prev=cur;cur=next;}
 let sse=0;for(const v of e)sse+=v*v;const m=N-degree-1,s2=sse/m,t=c[degree]*Math.sqrt(norm[degree]/s2);
 return {degree,A,B,norm,c,sse,m,s2,aic:N*Math.log(sse/N)+N*(1+Math.log(2*Math.PI))+2*(degree+2),t,p:pValue(t,m)};
}
/* Fitted mean, its standard error, and the slope per 100 hp at a given horsepower. */
function at(f,hp){
 const x=hp/100;let p0=0,p1=1,d0=0,d1=0,y=0,v=0,s=0;
 for(let k=0;k<=f.degree;k++){y+=f.c[k]*p1;s+=f.c[k]*d1;v+=p1*p1/f.norm[k];
  const p2=(x-f.A[k])*p1-f.B[k]*p0,d2=p1+(x-f.A[k])*d1-f.B[k]*d0;p0=p1;p1=p2;d0=d1;d1=d2;}
 return {y,se:Math.sqrt(f.s2*v),slope:s};
}
const valid=(degree,hp)=>Number.isInteger(degree)&&degree>=1&&degree<=8&&typeof hp==="number"&&Number.isFinite(hp)&&hp>=30&&hp<=300;
function analyze(degree,hp){
 if(!valid(degree,hp))return null;
 const f=fit(degree),r=at(f,hp),q=critical(f.m);return {sse:f.sse,aic:f.aic,t:f.t,p:f.p,m:f.m,y:r.y,se:r.se,lower:r.y-q*r.se,upper:r.y+q*r.se,slope:r.slope,inside:hp>=LO&&hp<=HI};
}
window.esaPoly={DEFAULTS,N,LO,HI,HP,MPG,pValue,critical,fit,at,valid,analyze};

const root=document.getElementById("esa-poly-lab");
if(!root)return;
const $=id=>document.getElementById(id),NS="http://www.w3.org/2000/svg",F={degree:$("esa-poly-degree"),hp:$("esa-poly-hp")};
const status=$("esa-poly-status"),body=$("esa-poly-table"),svg=$("esa-poly-chart");
const num=e=>e.value.trim()===""?NaN:Number(e.value),fix=(v,d)=>v.toFixed(d).replace("-","−"),AR=root.dataset.locale==="ar";
function el(tag,attrs,text){const e=document.createElementNS(NS,tag);for(const k in attrs)e.setAttribute(k,attrs[k]);if(text!==undefined)e.textContent=text;return e;}
function draw(f,hp,r){
 const W=360,L=30,R=12,T=12,B=186,X=v=>L+(v-30)/270*(W-L-R),Y=v=>B-Math.max(-5,Math.min(55,v))/50*(B-T);
 svg.appendChild(el("title",{},AR?"الأميال للغالون مقابل القوة مع المنحنى الملائَم":"Miles per gallon against horsepower with the fitted curve"));
 const clip=el("clipPath",{id:"esa-poly-clip"});clip.appendChild(el("rect",{x:L,y:T,width:W-L-R,height:B-T}));svg.appendChild(clip);
 const g=el("g",{"clip-path":"url(#esa-poly-clip)"});svg.appendChild(g);
 for(const v of [0,10,20,30,40,50]){svg.appendChild(el("line",{x1:L,x2:W-R,y1:Y(v),y2:Y(v),stroke:"currentColor","stroke-opacity":v?".12":".7"}));svg.appendChild(el("text",{x:L-5,y:Y(v)+4,"text-anchor":"end","font-size":11,fill:"currentColor"},v));}
 for(const v of [50,100,150,200,250,300])svg.appendChild(el("text",{x:X(v),y:202,"text-anchor":v===300?"end":"middle","font-size":11,fill:"currentColor"},v));
 HP.forEach((h,i)=>g.appendChild(el("circle",{cx:X(h).toFixed(1),cy:Y(MPG[i]).toFixed(1),r:1.8,fill:"#64748b","fill-opacity":.35})));
 const curve=(a,b)=>Array.from({length:91},(_,i)=>{const h=a+(b-a)*i/90;return X(h).toFixed(1)+","+Y(at(f,h).y).toFixed(1);}).join(" ");
 for(const [a,b,out] of [[30,LO,1],[HI,300,1],[LO,HI,0]])g.appendChild(el("polyline",{points:curve(a,b),fill:"none",stroke:"#c2410c","stroke-width":out?1.6:2.6,"stroke-dasharray":out?"4 3":"none","data-curve":out?"outside":"inside"}));
 g.appendChild(el("line",{x1:X(hp).toFixed(1),x2:X(hp).toFixed(1),y1:T,y2:B,stroke:"#1d4ed8","stroke-width":1.5}));
 g.appendChild(el("circle",{cx:X(hp).toFixed(1),cy:Y(r.y).toFixed(1),r:4,fill:"#1d4ed8","data-point":1}));
}
function render(){
 body.replaceChildren();svg.replaceChildren();
 const d=num(F.degree),hp=num(F.hp),r=analyze(d,hp);
 if(!r){status.textContent=AR?"أدخل درجة من 1 إلى 8 وقوة من 30 إلى 300 حصان.":"Enter a degree from 1 to 8 and a horsepower from 30 to 300.";return;}
 const rows=[["SSE",r.sse.toFixed(1)],["AIC",r.aic.toFixed(1)],["Highest term: t",fix(r.t,2)],["Highest term: p",r.p<0.001?"< 0.001":r.p.toFixed(3)],["Fitted mean mpg",fix(r.y,1)],["95% interval",fix(r.lower,1)+" to "+fix(r.upper,1)],["Slope per 100 hp",fix(r.slope,1)]];
 if(AR)["SSE","AIC","الحد الأعلى: t","الحد الأعلى: p","متوسط الأميال للغالون الملائَم","فترة 95%","الميل لكل 100 حصان"].forEach((v,i)=>{rows[i][0]=v;});
 if(AR)rows[5][1]="["+fix(r.lower,1)+", "+fix(r.upper,1)+"]";
 for(const [a,b] of rows){const tr=document.createElement("tr"),th=document.createElement("th"),td=document.createElement("td");th.scope="row";th.textContent=a;td.textContent=b;if(AR)td.dir="ltr";tr.append(th,td);body.appendChild(tr);}
 draw(fit(d),hp,r);
 if(AR)status.textContent="الدرجة "+d+" عند "+hp+" حصان. "+(r.inside?"تقع هذه القيمة داخل البيانات (من 46 إلى 230 حصانًا).":"تقع هذه القيمة خارج البيانات (من 46 إلى 230 حصانًا): فالنتيجة استقراء خارجي، وتفترض الفترة أن كثيرة الحدود ما زالت صحيحة هناك.");
 else status.textContent="Degree "+d+" at "+hp+" hp. "+(r.inside?"This value lies inside the data (46 to 230 hp).":"This value lies outside the data (46 to 230 hp): the result is an extrapolation, and the interval assumes that the polynomial still holds there.");
}
for(const k in F)F[k].addEventListener("input",render);
const load=v=>{for(const k in v)F[k].value=String(v[k]);render();};
$("esa-poly-edge").addEventListener("click",()=>load({hp:260}));
$("esa-poly-five").addEventListener("click",()=>load({degree:5}));
$("esa-poly-reset").addEventListener("click",()=>load(DEFAULTS));
render();
})();
