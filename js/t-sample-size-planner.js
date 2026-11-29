/* Batch #106: sample-size planner for a one-sample (or paired-difference) Student t test.
   Exact power uses the noncentral t distribution (Lenth 1989, Applied Statistics algorithm AS 243);
   the normal (z) planning formula and Guenther's (1981) correction are shown for comparison.
   Pure math is exposed on window.esaTSampleSize before any DOM work, for independent benchmarks. */
(function(){
"use strict";
// Cephes-style rational approximation for erfc (accurate in the tails), as in z-test-power-curve.js.
const T=[9.60497373987051638749,90.0260197203842689217,2232.00534594684319226,7003.32514112805075473,55592.3013010394962768];
const U=[33.5617141647503099647,521.357949780152679795,4594.32382970980127987,22629.0000613890934246,49267.3942608635921086];
const P=[2.46196981473530512524e-10,.564189564831068821977,7.46321056442269912687,48.6371970985681366614,196.520832956077098242,526.445194995477358631,934.52852717195760754,1027.55188689515710272,557.535335369399327526];
const Q=[13.2281951154744992508,86.7072140885989742329,354.937778887819891062,975.708501743205489753,1823.90916687909736289,2246.33760818710981792,1656.66309194161350182,557.535340817727675546];
const R=[.564189583547755073984,1.27536670759978104416,5.01905042251180477414,6.16021097993053585195,7.40974269950448939160,2.97886665372100240670];
const S=[2.26052863220117276590,9.39603524938001434673,12.0489539808096656605,17.0814450747565897222,9.60896809063285878198,3.36907645100081516050];
function polevl(x,a){let y=a[0];for(let i=1;i<a.length;i++)y=y*x+a[i];return y;}
function p1evl(x,a){let y=x+a[0];for(let i=1;i<a.length;i++)y=y*x+a[i];return y;}
function erfc(x){
 if(x<0)return 2-erfc(-x);
 if(x<1)return 1-x*polevl(x*x,T)/p1evl(x*x,U);
 if(x>27)return 0;
 return Math.exp(-x*x)*(x<8?polevl(x,P)/p1evl(x,Q):polevl(x,R)/p1evl(x,S));
}
function normalCDF(z){return z<0?0.5*erfc(-z/Math.SQRT2):1-0.5*erfc(z/Math.SQRT2);}
function normalQuantile(p){
 if(!(p>0&&p<1))return NaN;
 let lo=-12,hi=12;for(let i=0;i<90;i++){const m=(lo+hi)/2;if(normalCDF(m)<p)lo=m;else hi=m;}
 return (lo+hi)/2;
}
// Lanczos log-gamma and Lentz continued fraction for the regularized incomplete beta (as in Batch #78).
const G=[0.99999999999980993,676.5203681218851,-1259.1392167224028,771.32342877765313,-176.61502916214059,12.507343278686905,-0.13857109526572012,9.984369578019572e-6,1.5056327351493116e-7];
function logGamma(z){
 if(z<.5)return Math.log(Math.PI)-Math.log(Math.sin(Math.PI*z))-logGamma(1-z);
 z-=1;let a=G[0];for(let i=1;i<G.length;i++)a+=G[i]/(z+i);
 const t=z+7.5;return .5*Math.log(2*Math.PI)+(z+.5)*Math.log(t)-t+Math.log(a);
}
function betaFraction(a,b,x){
 const TINY=1e-300,EPS=4e-15;let qab=a+b,qap=a+1,qam=a-1,c=1,d=1-qab*x/qap;
 if(Math.abs(d)<TINY)d=TINY;d=1/d;let h=d;
 for(let m=1;m<=2000;m++){
  const m2=2*m;let aa=m*(b-m)*x/((qam+m2)*(a+m2));
  d=1+aa*d;if(Math.abs(d)<TINY)d=TINY;c=1+aa/c;if(Math.abs(c)<TINY)c=TINY;d=1/d;h*=d*c;
  aa=-(a+m)*(qab+m)*x/((a+m2)*(qap+m2));
  d=1+aa*d;if(Math.abs(d)<TINY)d=TINY;c=1+aa/c;if(Math.abs(c)<TINY)c=TINY;d=1/d;
  const del=d*c;h*=del;if(Math.abs(del-1)<EPS)break;
 }
 return h;
}
function betaInc(x,a,b){
 if(x<=0)return 0;if(x>=1)return 1;
 const bt=Math.exp(logGamma(a+b)-logGamma(a)-logGamma(b)+a*Math.log(x)+b*Math.log1p(-x));
 return x<(a+1)/(a+b+2)?bt*betaFraction(a,b,x)/a:1-bt*betaFraction(b,a,1-x)/b;
}
function tCDF(t,df){
 if(t===0)return .5;
 const half=.5*betaInc(df/(df+t*t),df/2,.5);return t>0?1-half:half;
}
function tQuantile(p,df){
 if(!(p>0&&p<1))return NaN;if(p===.5)return 0;if(p<.5)return -tQuantile(1-p,df);
 let lo=0,hi=2;while(tCDF(hi,df)<p)hi*=2;
 for(let i=0;i<90;i++){const m=(lo+hi)/2;if(tCDF(m,df)<p)lo=m;else hi=m;}
 return (lo+hi)/2;
}
// AS 243: P(T <= t) for T ~ noncentral t(df, delta).
function nctCDF(t,df,delta){
 const ERRMAX=1e-13,ITRMAX=5000;
 let negdel=false,tt=t,del=delta;
 if(t<0){negdel=true;tt=-t;del=-delta;}
 let tnc=0;const x=tt*tt/(tt*tt+df);
 if(x>0){
  const lambda=del*del;let p=.5*Math.exp(-.5*lambda),q=Math.sqrt(2/Math.PI)*p*del,s=-.5*Math.expm1(-.5*lambda); // s = 1/2 - p without cancellation
  let a=.5;const b=.5*df,rxb=Math.pow(1-x,b);
  const albeta=.5*Math.log(Math.PI)+logGamma(b)-logGamma(.5+b);
  let xodd=betaInc(x,a,b),godd=2*rxb*Math.exp(a*Math.log(x)-albeta),xeven=1-rxb,geven=b*x*rxb;
  tnc=p*xodd+q*xeven;
  for(let j=1;j<=ITRMAX;j++){
   a+=1;xodd-=godd;xeven-=geven;godd*=x*(a+b-1)/a;geven*=x*(a+b-.5)/(a+.5);
   p*=lambda/(2*j);q*=lambda/(2*j+1);s-=p;tnc+=p*xodd+q*xeven;
   if(2*s*(xodd-godd)<=ERRMAX)break;
  }
 }
 tnc+=normalCDF(-del);
 if(negdel)tnc=1-tnc;
 return Math.min(1,Math.max(0,tnc));
}
const ALPHAS=[0.01,0.05,0.1],POWERS=[0.8,0.9,0.95],MAXN=20000;
function valid(d,alpha,target,sides){
 return Number.isFinite(d)&&d>=0.05&&d<=3&&ALPHAS.includes(alpha)&&POWERS.includes(target)&&(sides===1||sides===2);
}
// Exact power of the level-alpha t test of H0: mu = mu0 with n observations and standardized effect d = (mu - mu0)/sigma > 0.
// One-sided tests are in the direction of the effect.
function tPower(d,n,alpha,sides){
 const df=n-1,c=tQuantile(1-alpha/sides,df),ncp=d*Math.sqrt(n);
 const upper=1-nctCDF(c,df,ncp);
 return sides===2?upper+nctCDF(-c,df,ncp):upper;
}
function zPower(d,n,alpha,sides){
 const c=normalQuantile(1-alpha/sides),ncp=d*Math.sqrt(n);
 return sides===2?normalCDF(ncp-c)+normalCDF(-ncp-c):normalCDF(ncp-c);
}
function plan(d,alpha,target,sides){
 if(!valid(d,alpha,target,sides))return null;
 const za=normalQuantile(1-alpha/sides),zb=normalQuantile(target),raw=((za+zb)/d)**2;
 const nZ=Math.max(2,Math.ceil(raw-1e-9)),nG=Math.max(2,Math.ceil(raw+za*za/2-1e-9));
 if(tPower(d,MAXN,alpha,sides)<target)return null;
 let lo=1,hi=MAXN; // invariant: power(lo) < target (n = 1 is impossible), power(hi) >= target
 if(tPower(d,2,alpha,sides)>=target)hi=2;
 while(hi-lo>1){const m=Math.floor((lo+hi)/2);if(tPower(d,m,alpha,sides)>=target)hi=m;else lo=m;}
 const nT=hi;
 return {d,alpha,target,sides,za,zb,raw,nZ,nG,nT,df:nT-1,critical:tQuantile(1-alpha/sides,nT-1),
  powerT:tPower(d,nT,alpha,sides),powerBelow:nT>2?tPower(d,nT-1,alpha,sides):null,
  powerAtZ:tPower(d,nZ,alpha,sides),powerAtG:tPower(d,nG,alpha,sides)};
}
window.esaTSampleSize={normalCDF,normalQuantile,tCDF,tQuantile,nctCDF,tPower,zPower,plan};

const root=document.getElementById("esa-tss-lab");if(!root)return;
const AR=root.dataset.locale==="ar";
const TX=AR?{
 error:"أدخل حجم أثر معياريًا d بين 0.05 و3، واختر α والقدرة المستهدفة ونوع الاختبار من القوائم.",
 title:"القدرة الدقيقة لاختبار t والقدرة التقريبية لاختبار z مقابل حجم العيّنة",
 desc:"الخط المتصل: القدرة الدقيقة لاختبار t؛ الخط المتقطع: تقريب z؛ الخط الأفقي: القدرة المستهدفة؛ النقطة: أصغر n كافٍ.",
 target:"الهدف",legendT:"t الدقيقة",legendZ:"تقريب z",
 aria:(n,p,t)=>"منحنى القدرة. أصغر حجم عيّنة يحقق القدرة المستهدفة "+t+" هو n = "+n+" بقدرة دقيقة "+p+".",
 short:(n,p)=>"تحذير: عند n = "+n+" (صيغة z) تبلغ القدرة الدقيقة "+p+" فقط، أي أقل من الهدف.",
 ok:n=>"صيغة z تعطي هنا عددًا كافيًا (n = "+n+")."
}:{
 error:"Enter a standardized effect d between 0.05 and 3, and choose α, the target power and the test type from the lists.",
 title:"Exact t-test power and z-approximation power versus sample size",
 desc:"Solid: exact noncentral-t power; dashed: normal approximation; horizontal line: target power; dot: smallest adequate n.",
 target:"target",legendT:"exact t",legendZ:"z approx.",
 aria:(n,p,t)=>"Power curve. The smallest sample size reaching target power "+t+" is n = "+n+", with exact power "+p+".",
 short:(n,p)=>"Warning: at the z-formula size n = "+n+" the exact t-test power is only "+p+", below the target.",
 ok:n=>"Here the z formula already gives an adequate size (n = "+n+")."
};
const get=k=>root.querySelector("#esa-tss-"+k),ids=["d","alpha","power","sides"];
const NS="http://www.w3.org/2000/svg";
function node(tag,attrs={},txt){const e=document.createElementNS(NS,tag);Object.entries(attrs).forEach(([k,v])=>e.setAttribute(k,String(v)));if(txt!==undefined)e.textContent=String(txt);return e;}
function render(){
 const raw=get("d").value.trim();
 const r=plan(raw===""?NaN:Number(raw),Number(get("alpha").value),Number(get("power").value),Number(get("sides").value));
 const error=get("error"),results=get("results"),chart=get("chart");
 error.hidden=!!r;results.hidden=!r;chart.style.display=r?"block":"none";get("d").setAttribute("aria-invalid",r?"false":"true");
 if(!r){error.textContent=TX.error;return;}
 get("nt").textContent=r.nT;get("nz").textContent=r.nZ;get("ng").textContent=r.nG;
 get("raw").textContent=r.raw.toFixed(3);get("critical").textContent=r.critical.toFixed(4);
 get("powert").textContent=r.powerT.toFixed(4);get("powerz").textContent=r.powerAtZ.toFixed(4);
 get("below").textContent=r.powerBelow===null?"—":r.powerBelow.toFixed(4);
 get("note").textContent=r.powerAtZ<r.target?TX.short(r.nZ,r.powerAtZ.toFixed(4)):TX.ok(r.nZ);
 const maxN=Math.max(10,Math.ceil(r.nT*1.8)),sx=n=>50+530*(n-2)/(maxN-2),sy=p=>200-160*p;
 const tp=[],zp=[];
 for(let i=0;i<=60;i++){const n=Math.max(2,Math.round(2+(maxN-2)*i/60));tp.push(sx(n).toFixed(1)+","+sy(tPower(r.d,n,r.alpha,r.sides)).toFixed(1));zp.push(sx(n).toFixed(1)+","+sy(zPower(r.d,n,r.alpha,r.sides)).toFixed(1));}
 chart.replaceChildren(node("title",{},TX.title),node("desc",{},TX.desc),
  node("line",{x1:50,x2:580,y1:200,y2:200,stroke:"currentColor"}),node("line",{x1:50,x2:50,y1:40,y2:200,stroke:"currentColor"}),
  node("line",{x1:50,x2:580,y1:sy(r.target),y2:sy(r.target),stroke:"#64748b","stroke-dasharray":"5 5"}),
  node("text",{x:55,y:sy(r.target)-5,fill:"currentColor","font-size":11},TX.target+" "+r.target.toFixed(2)),
  node("polyline",{points:zp.join(" "),fill:"none",stroke:"#b45309","stroke-width":2,"stroke-dasharray":"7 5"}),
  node("polyline",{points:tp.join(" "),fill:"none",stroke:"#0f766e","stroke-width":3}),
  node("circle",{cx:sx(r.nT),cy:sy(r.powerT),r:6,fill:"#0f766e",stroke:"currentColor"}),
  node("text",{x:50,y:222,fill:"currentColor","font-size":12},"n = 2"),
  node("text",{x:580,y:222,fill:"currentColor","font-size":12,"text-anchor":"end"},"n = "+maxN),
  node("text",{x:44,y:204,fill:"currentColor","font-size":11,"text-anchor":"end"},"0"),
  node("text",{x:44,y:44,fill:"currentColor","font-size":11,"text-anchor":"end"},"1"),
  node("line",{x1:380,x2:410,y1:24,y2:24,stroke:"#0f766e","stroke-width":3}),node("text",{x:415,y:28,fill:"currentColor","font-size":11},TX.legendT),
  node("line",{x1:480,x2:510,y1:24,y2:24,stroke:"#b45309","stroke-width":2,"stroke-dasharray":"7 5"}),node("text",{x:515,y:28,fill:"currentColor","font-size":11},TX.legendZ));
 chart.setAttribute("aria-label",TX.aria(r.nT,r.powerT.toFixed(4),r.target.toFixed(2)));
}
get("d").addEventListener("input",render);["alpha","power","sides"].forEach(k=>get(k).addEventListener("change",render));
get("reset").addEventListener("click",()=>{get("d").value="0.5";get("alpha").value="0.05";get("power").value="0.8";get("sides").value="2";render();});
render();
})();
