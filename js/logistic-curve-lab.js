/* Logistic curve explorer: probability, odds and a classification threshold for chosen coefficients.
   Batch #123 moved it unchanged from the Logistic Regression page and added Arabic labels:
   a page may set data-locale="ar" on #esa-logistic-lab and reuse the same element IDs. */
(function () {
  "use strict";
  const root=document.getElementById("esa-logistic-lab");if(!root)return;
  const AR=root.dataset.locale==="ar";
  const TX=AR?{
    invalid:"أدخل حدًا ثابتًا وميلًا بين \u2066−10\u2069 و10، وقيمة x بين \u2066−8\u2069 و8، وعتبة بين 0 و1.",yes:"1 (إيجابي)",no:"0 (سلبي)",
    label:(x,p,o,t,c)=>"النموذج اللوجستي: عند x = "+x+" الاحتمال "+p+" والأرجحية "+o+" والعتبة "+t+"، والتصنيف "+(c?"إيجابي":"سلبي")+"."
  }:{
    invalid:"Enter finite intercept and slope between −10 and 10, x from −8 to 8, and threshold from 0 to 1.",yes:"1 (positive)",no:"0 (negative)",
    label:(x,p,o,t,c)=>"Logistic model: at x "+x+", probability "+p+", odds "+o+", threshold "+t+", classified "+(c?"positive":"negative")+"."
  };
  const get=id=>root.querySelector("#esa-logistic-"+id);
  const inputs=["b0","b1","x","threshold"].map(get);
  const logistic=z=>z>=0?1/(1+Math.exp(-z)):Math.exp(z)/(1+Math.exp(z));
  const X=v=>44+(v+8)*370/16,Y=p=>210-188*p;
  function update(){
    const values=inputs.map(i=>i.value.trim()===""?NaN:Number(i.value));
    const [b0,b1,x,t]=values;
    if(!values.every(Number.isFinite)||Math.abs(b0)>10||Math.abs(b1)>10||x< -8||x>8||t<0||t>1){
      get("error").textContent=TX.invalid;
      get("error").hidden=false;get("chart").setAttribute("hidden","");
      ["eta","prob","odds","or","class"].forEach(k=>get(k).textContent="—");
      return;
    }
    const eta=b0+b1*x,p=logistic(eta),odds=Math.exp(eta),OR=Math.exp(b1);
    get("error").hidden=true;get("error").textContent="";get("chart").removeAttribute("hidden");
    get("eta").textContent=eta.toFixed(6);get("prob").textContent=p.toFixed(6);
    get("odds").textContent=odds>=1000000||odds<0.00001?odds.toExponential(4):odds.toFixed(6);
    get("or").textContent=OR.toFixed(6);get("class").textContent=p>=t?TX.yes:TX.no;
    let d="";
    for(let i=0;i<=160;i++){
      const xx=-8+i/10;
      d+=(i?" L ":"M ")+X(xx).toFixed(2)+" "+Y(logistic(b0+b1*xx)).toFixed(2);
    }
    get("curve").setAttribute("d",d);
    get("threshold-line").setAttribute("y1",Y(t));get("threshold-line").setAttribute("y2",Y(t));
    get("selected-line").setAttribute("x1",X(x));get("selected-line").setAttribute("x2",X(x));
    get("selected-line").setAttribute("y1",Y(p));get("selected-line").setAttribute("y2",210);
    get("selected-dot").setAttribute("cx",X(x));get("selected-dot").setAttribute("cy",Y(p));
    get("chart").setAttribute("aria-label",TX.label(x,p.toFixed(6),odds.toPrecision(5),t,p>=t));
  }
  inputs.forEach(i=>{i.addEventListener("input",update);i.addEventListener("change",update)});
  get("reset").addEventListener("click",()=>{
    [-2,1,2,0.5].forEach((v,i)=>inputs[i].value=String(v));update();
  });
  update();
})();
