/* Batch #133: a decision from an estimate, by expected net benefit and by p < 0.05.
   Uncertainty about the true effect is a normal distribution with mean m and SD s:
   without outside information m = estimate and s = SE; with a skeptical prior N(0, tau^2),
   m = estimate * tau^2/(tau^2 + SE^2) and s^2 = tau^2 SE^2/(tau^2 + SE^2).
   Net benefit per person = value * effect - cost, which is zero at the break-even effect cost/value.
   With u = |m - breakEven|/s, the chosen option is the worse one with probability Phi(-u), and the
   expected loss from this uncertainty is value * s * (phi(u) - u * Phi(-u)).
   Pure math is exposed on window.esaDecision before any DOM work. */
(function(){
"use strict";
const DEFAULTS={est:5.1,se:2.06,cost:30,value:10,prior:"none"};
const PRIORS={none:Infinity,skeptical:4};
const PRESETS={study:DEFAULTS,notsig:{est:4,se:2.5,cost:30,value:10,prior:"none"},sig:{est:1,se:0.3,cost:30,value:10,prior:"none"}};
const pdf=z=>Math.exp(-z*z/2)/Math.sqrt(2*Math.PI);
/* Upper tail: series for small z, continued fraction for large z. */
function upper(z){
 if(z<0)return 1-upper(-z);
 if(z<3){let t=z,s=z;for(let k=1;k<200;k++){t*=z*z/(2*k+1);s+=t;if(t<1e-17*s)break;}return 0.5-pdf(z)*s;}
 let f=0;for(let k=120;k>0;k--)f=k/(z+f);return pdf(z)/(z+f);
}
function valid(p){
 const ok=(v,a,b)=>typeof v==="number"&&Number.isFinite(v)&&v>=a&&v<=b;
 return ok(p.est,-1000,1000)&&ok(p.se,0.01,1000)&&ok(p.cost,0,1e6)&&ok(p.value,0.01,1e6)&&Object.prototype.hasOwnProperty.call(PRIORS,p.prior);
}
function analyze(p){
 if(!valid(p))return null;
 const tau=PRIORS[p.prior],w=tau===Infinity?1:tau*tau/(tau*tau+p.se*p.se),m=w*p.est,s=Math.sqrt(w)*p.se;
 const be=p.cost/p.value,net=p.value*m-p.cost,u=Math.abs(m-be)/s;
 return {p:2*upper(Math.abs(p.est/p.se)),mean:m,sd:s,breakEven:be,net,adopt:net>0,below:upper((m-be)/s),wrong:upper(u),loss:p.value*s*Math.max(0,pdf(u)-u*upper(u))};
}
window.esaDecision={DEFAULTS,PRIORS,PRESETS,upper,valid,analyze};

const root=document.getElementById("esa-dec-lab");
if(!root)return;
const $=id=>document.getElementById(id),NS="http://www.w3.org/2000/svg",F={};
for(const k in DEFAULTS)F[k]=$("esa-dec-"+k);
const status=$("esa-dec-status"),body=$("esa-dec-table"),svg=$("esa-dec-chart");
const num=e=>e.value.trim()===""?NaN:Number(e.value),fix=(v,d)=>v.toFixed(d).replace("-","−"),pct=v=>v<0.0005?"< 0.1%":v>0.9995?"> 99.9%":(100*v).toFixed(1)+"%";
function el(tag,attrs,text){const e=document.createElementNS(NS,tag);for(const k in attrs)e.setAttribute(k,attrs[k]);if(text!==undefined)e.textContent=text;return e;}
function draw(r){
 const W=360,L=14,R=14,T=12,B=148,lo=Math.min(r.mean-3.6*r.sd,r.breakEven-0.6*r.sd,-0.3*r.sd),hi=Math.max(r.mean+3.6*r.sd,r.breakEven+0.6*r.sd,0.3*r.sd);
 const X=v=>L+(v-lo)/(hi-lo)*(W-L-R),Y=v=>B-v*(B-T),f=x=>Math.exp(-(((x-r.mean)/r.sd)**2)/2);
 const pts=(a,b)=>Array.from({length:161},(_,i)=>{const x=a+(b-a)*i/160;return X(x).toFixed(1)+" "+Y(f(x)).toFixed(1);}).join("L");
 svg.appendChild(el("title",{},"Uncertainty about the true effect, with the break-even effect"));
 svg.appendChild(el("path",{d:"M"+X(lo).toFixed(1)+" "+B+"L"+pts(lo,r.breakEven)+"L"+X(r.breakEven).toFixed(1)+" "+B+"Z",fill:"#c2410c","fill-opacity":".35"}));
 svg.appendChild(el("path",{d:"M"+pts(lo,hi),fill:"none",stroke:"currentColor","stroke-width":2}));
 svg.appendChild(el("line",{x1:L,x2:W-R,y1:B,y2:B,stroke:"currentColor"}));
 svg.appendChild(el("line",{x1:X(r.breakEven).toFixed(1),x2:X(r.breakEven).toFixed(1),y1:T,y2:B,stroke:"#9a3412","stroke-width":2}));
 svg.appendChild(el("line",{x1:X(0).toFixed(1),x2:X(0).toFixed(1),y1:T,y2:B,stroke:"currentColor","stroke-dasharray":"4 3","stroke-opacity":".7"}));
 const near=Math.abs(X(r.breakEven)-X(0))<34,mid=v=>Math.min(W-52,Math.max(52,X(v))).toFixed(1);
 svg.appendChild(el("text",{x:Math.min(W-14,Math.max(14,X(0))).toFixed(1),y:164,"text-anchor":"middle","font-size":12,fill:"currentColor"},"0"));
 svg.appendChild(el("text",{x:mid(r.breakEven),y:near?180:164,"text-anchor":"middle","font-size":12,fill:"#9a3412"},"break-even "+fix(r.breakEven,1)));
}
function render(){
 body.replaceChildren();svg.replaceChildren();
 const p={prior:F.prior.value};for(const k of ["est","se","cost","value"])p[k]=num(F[k]);
 const r=analyze(p);
 if(!r){status.textContent="Enter an estimate from −1000 to 1000, a standard error from 0.01 to 1000, a cost of 0 or more and a value per unit of 0.01 or more.";return;}
 const rows=[["Break-even effect",fix(r.breakEven,2)],["Expected effect",fix(r.mean,2)],["Expected net benefit per person",fix(r.net,2)],["Chance that the true effect is below break-even",pct(r.below)],["Expected loss from the uncertainty, per person",fix(r.loss,2)],["p-value (two-sided, normal)",r.p<0.001?"< 0.001":r.p.toFixed(3)]];
 for(const [a,b] of rows){const tr=document.createElement("tr"),th=document.createElement("th"),td=document.createElement("td");th.scope="row";th.textContent=a;td.textContent=b;tr.append(th,td);body.appendChild(tr);}
 const sig=r.p<0.05&&p.est>0;
 status.textContent="Expected net benefit: "+(r.adopt?"adopt":"do not adopt")+". Rule p < 0.05: "+(sig?"adopt":"do not adopt")+". "+(sig===r.adopt?"The two rules agree here.":"The two rules disagree here.");
 draw(r);
}
const load=v=>{for(const k in v)F[k].value=String(v[k]);render();};
for(const k in F)F[k].addEventListener(k==="prior"?"change":"input",render);
$("esa-dec-notsig").addEventListener("click",()=>load(PRESETS.notsig));
$("esa-dec-sig").addEventListener("click",()=>load(PRESETS.sig));
$("esa-dec-reset").addEventListener("click",()=>load(DEFAULTS));
render();
})();
