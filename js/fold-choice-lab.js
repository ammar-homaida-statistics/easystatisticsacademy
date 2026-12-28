/* Batch #150: which model size does cross-validation choose, with one split, with many splits and by leaving out single cases?
   Six independent N(0, 1) predictors enter in a fixed order. True slopes: 0.5, 0.3, b, 0, 0, 0; error variance 1; intercept 0.
   Every data set is generated and every fold is really left out. With the Cholesky factor R of the cross-products X'X of the
   training cases and z = R^-T X'y, the model with the first m predictors predicts a case x by sum_{j <= m} w[j] z[j], w = R^-T x,
   so one factorization serves all seven nested models.
   Error of a chosen model: expected squared error for a new case, 1 + b0^2 + sum (estimate - slope)^2.
   Pure math is exposed on window.esaFolds before any DOM work. English page only. */
(function(){
"use strict";
const DEFAULTS={n:100,b:0,k:2,seed:150},REPS=400,SPLITS=20,P=6,Q=P+1,NAMES=["loo","once","many"];
function rng(seed){let a=seed>>>0;return function(){a=(a+0x6D2B79F5)|0;let t=Math.imul(a^(a>>>15),1|a);t=(t+Math.imul(t^(t>>>7),61|t))^t;return ((t^(t>>>14))>>>0)/4294967296;};}
const valid=(n,b,k,seed)=>[n,b,k,seed].every(v=>typeof v==="number"&&Number.isFinite(v))&&Number.isInteger(n)&&n>=30&&n<=300&&b>=0&&b<=1&&Number.isInteger(k)&&k>=2&&k<=10&&Number.isInteger(seed)&&seed>=1&&seed<=2147483646;
const slopes=b=>[0,.5,.3,b,0,0,0];
const lowest=v=>{let m=0;for(let i=1;i<v.length;i++)if(v[i]<v[m])m=i;return m;};
/* Cross-products of the cases in idx: G[i*8+j] for columns 0..6 of X and column 7 = y. */
function gram(X,y,idx){
 const G=new Float64Array(64);
 for(const i of idx){const o=i*Q;for(let a=0;a<Q;a++){const v=X[o+a],r=a*8;for(let c=0;c<=a;c++)G[r+c]+=v*X[o+c];G[56+a]+=y[i]*v;}}
 return G;
}
/* Lower Cholesky factor of the 7 x 7 block, with z in row 7. */
function factor(G){
 const L=new Float64Array(64);
 for(let i=0;i<8;i++)for(let j=0;j<=Math.min(i,Q-1);j++){let s=G[i*8+j];for(let c=0;c<j;c++)s-=L[i*8+c]*L[j*8+c];L[i*8+j]=i===j?Math.sqrt(s):s/L[j*8+j];}
 return L;
}
/* Add the squared errors of the cases in idx to out[m], m = 0..6 predictors. */
function test(L,X,y,idx,out){
 const w=new Float64Array(Q);
 for(const i of idx){let e=y[i];for(let j=0;j<Q;j++){let s=X[i*Q+j];for(let c=0;c<j;c++)s-=L[j*8+c]*w[c];w[j]=s/L[j*8+j];e-=w[j]*L[56+j];out[j]+=e*e;}}
}
/* Mean squared error of the left-out cases for each model; fold[i] is the number of the fold of case i. */
function cv(X,y,fold){
 const n=y.length,sets=[],out=Array(Q).fill(0),all=gram(X,y,y.map((_,i)=>i));
 fold.forEach((f,i)=>(sets[f]=sets[f]||[]).push(i));
 for(const s of sets){const G=gram(X,y,s);for(let i=0;i<64;i++)G[i]=all[i]-G[i];test(factor(G),X,y,s,out);}
 return out.map(v=>v/n);
}
/* Expected squared error for a new case of each fitted model. */
function risk(X,y,beta){
 const L=factor(gram(X,y,y.map((_,i)=>i))),out=[];
 for(let m=0;m<Q;m++){const b=Array(Q).fill(0);for(let i=m;i>=0;i--){let s=L[56+i];for(let c=i+1;c<=m;c++)s-=L[c*8+i]*b[c];b[i]=s/L[i*8+i];}
  out.push(1+b.reduce((a,v,j)=>a+(v-beta[j])**2,0));}
 return out;
}
function analyze(n,b,k,seed){
 if(!valid(n,b,k,seed))return null;
 const u=rng(seed),normal=()=>Math.sqrt(-2*Math.log(1-u()))*Math.cos(2*Math.PI*u()),beta=slopes(b),share={},error={};
 let full=0;
 for(const m of NAMES){share[m]=Array(Q).fill(0);error[m]=0;}
 const single=Array.from({length:n},(_,i)=>i),fold=single.map(i=>i%k);
 for(let r=0;r<REPS;r++){
  const X=new Float64Array(n*Q),y=Array(n);
  for(let i=0;i<n;i++){let m=0;X[i*Q]=1;for(let j=1;j<Q;j++){X[i*Q+j]=normal();m+=beta[j]*X[i*Q+j];}y[i]=m+normal();}
  const sum=Array(Q).fill(0),pick={loo:lowest(cv(X,y,single))};
  for(let s=0;s<SPLITS;s++){
   for(let i=n-1;i>0;i--){const j=Math.floor(u()*(i+1)),t=fold[i];fold[i]=fold[j];fold[j]=t;}
   const v=cv(X,y,fold);if(s===0)pick.once=lowest(v);for(let m=0;m<Q;m++)sum[m]+=v[m];
  }
  pick.many=lowest(sum);
  const e=risk(X,y,beta);full+=e[P]/REPS;
  for(const m of NAMES){share[m][pick[m]]+=1/REPS;error[m]+=e[pick[m]]/REPS;}
 }
 return {truth:b>0?3:2,share,error,full};
}
window.esaFolds={DEFAULTS,REPS,SPLITS,valid,cv,risk,analyze};

const root=document.getElementById("esa-fold-lab");
if(!root)return;
const $=id=>document.getElementById(id),NS="http://www.w3.org/2000/svg",E={n:$("esa-fold-n"),b:$("esa-fold-b"),k:$("esa-fold-k"),seed:$("esa-fold-seed")};
const status=$("esa-fold-status"),body=$("esa-fold-table"),svg=$("esa-fold-chart"),COLOR={loo:"#64748b",once:"#1d4ed8",many:"#b45309"};
const read=e=>e.value.trim()===""?NaN:Number(e.value),pct=v=>(100*v).toFixed(1)+"%";
function el(tag,attrs,text){const e=document.createElementNS(NS,tag);for(const k in attrs)e.setAttribute(k,attrs[k]);if(text!==undefined)e.textContent=text;svg.appendChild(e);}
function row(head,cells){const tr=document.createElement("tr"),th=document.createElement("th");th.scope="row";th.textContent=head;tr.appendChild(th);for(const c of cells){const td=document.createElement("td");td.textContent=c;tr.appendChild(td);}body.appendChild(tr);}
function draw(q,k){
 const X=m=>44+m*42,Y=v=>200-v*170,LABEL={loo:"one case",once:k+" folds once",many:k+" folds, 20\u00d7"};
 svg.setAttribute("aria-label","Share of "+REPS+" studies in which each method chooses 0 to 6 predictors. The true model has "+q.truth+". Leaving out one case finds it in "+pct(q.share.loo[q.truth])+", "+k+" folds once in "+pct(q.share.once[q.truth])+", "+k+" folds with 20 splits in "+pct(q.share.many[q.truth])+".");
 for(const v of [0,.5,1]){el("line",{x1:40,x2:336,y1:Y(v),y2:Y(v),stroke:"#cbd5e1"});el("text",{x:35,y:Y(v)+4,"text-anchor":"end","font-size":11,fill:"currentColor"},100*v+"%");}
 el("rect",{x:X(q.truth)-2,y:24,width:40,height:178,fill:"none",stroke:"currentColor","stroke-dasharray":"4 3"});
 for(let m=0;m<=P;m++){NAMES.forEach((c,i)=>{const v=q.share[c][m];el("rect",{x:X(m)+2+i*11,y:Y(v).toFixed(1),width:10,height:(200-Y(v)).toFixed(1),fill:COLOR[c]});});el("text",{x:X(m)+18,y:216,"text-anchor":"middle","font-size":12,fill:"currentColor"},String(m));}
 el("text",{x:188,y:234,"text-anchor":"middle","font-size":12,fill:"currentColor"},"number of predictors chosen");
 NAMES.forEach((c,i)=>{const x=[40,124,226][i];el("rect",{x,y:6,width:10,height:10,fill:COLOR[c]});el("text",{x:x+14,y:15,"font-size":12,fill:"currentColor"},LABEL[c]);});
}
function render(){
 body.replaceChildren();svg.replaceChildren();
 const k=read(E.k),q=analyze(read(E.n),read(E.b),k,read(E.seed));
 if(!q){status.textContent="Enter a whole number of cases from 30 to 300, a third slope from 0 to 1, 2 to 10 folds and a whole-number seed from 1 to 2147483646.";return;}
 for(let m=0;m<=P;m++)row(m===q.truth?m+" (true)":String(m),NAMES.map(c=>pct(q.share[c][m])));
 row("Average error",NAMES.map(c=>q.error[c].toFixed(3)));
 draw(q,k);
 const t=q.truth;
 status.textContent="The true model has "+t+" predictors. It is chosen in "+pct(q.share.loo[t])+" of the studies by leaving out one case, in "+pct(q.share.once[t])+" with "+k+" folds and one split, and in "+pct(q.share.many[t])+" with "+k+" folds and 20 splits. Average error for new cases if all six predictors are always used: "+q.full.toFixed(3)+".";
}
const load=v=>{for(const k in v)E[k].value=String(v[k]);render();};
for(const k in E)E[k].addEventListener("change",render);
$("esa-fold-new").addEventListener("click",()=>{const s=read(E.seed);load({seed:Number.isInteger(s)&&s>=1&&s<2147483646?s+1:1});});
$("esa-fold-reset").addEventListener("click",()=>load(DEFAULTS));
render();
})();
