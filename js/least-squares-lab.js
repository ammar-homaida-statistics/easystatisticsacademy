/* Least-squares explorer: five editable points, the fitted line and a comparison line.
   Batch #123 moved it unchanged from the Least Squares page and added Arabic labels:
   a page may set data-locale="ar" on #esa-ols-explorer and reuse the same element IDs. */
(function () {
  "use strict";
  const root=document.getElementById("esa-ols-explorer");
  if(!root) return;
  const AR=root.dataset.locale==="ar";
  const TX=AR?{
    fix:"صحّح المدخلات لملاءمة خط الانحدار.",range:"أدخل قيمًا بين \u2066−100\u2069 و100 في كل حقل.",
    same:"يلزم وجود قيمتين مختلفتين بوضوح على الأقل لـ x؛ فالميل غير معرَّف حين تتطابق قيم x أو تكاد.",
    none:"غير معرَّف",best:"لخط المربعات الصغرى أصغر RSS ممكن داخل العيّنة بين الخطوط ذات الحد الثابت والميل.",
    flat:"قيم النتيجة ثابتة، فمعامل التحديد R² غير معرَّف لأن TSS = 0.",
    label:(a,b,r,c)=>"خمس نقاط مشاهدة مع خط المربعات الصغرى وخط المقارنة وفجوات البواقي. الحد الثابت الملائَم "+a+" والميل "+b+" وRSS "+r+" وRSS لخط المقارنة "+c+"."
  }:{
    fix:"Correct the inputs to fit a regression line.",range:"Enter finite values between −100 and 100 in every field.",
    same:"At least two clearly different x values are required; slope is undefined for identical or nearly identical x values.",
    none:"undefined",best:"OLS has the smallest possible in-sample RSS among intercept-and-slope lines.",
    flat:"The outcomes are constant, so R² is undefined because TSS = 0.",
    label:(a,b,r,c)=>"Five observed data points with OLS fitted line, alternative line and residual gaps. Fitted intercept "+a+", slope "+b+", RSS "+r+", comparison RSS "+c+"."
  };
  const get=id=>root.querySelector("#esa-ols-"+id);
  const xs=[1,2,3,4,5].map(i=>get("x"+i)),ys=[1,2,3,4,5].map(i=>get("y"+i));
  const altIntercept=get("alt-intercept"),altSlope=get("alt-slope"),err=get("error"),chart=get("chart");
  const outputs=["b0","b1","rss","alt-rss","r2",...Array.from({length:5},(_,i)=>["fit"+(i+1),"res"+(i+1),"sq"+(i+1)]).flat()];
  const svgNS="http://www.w3.org/2000/svg";
  function element(name,attributes) {
    const node=document.createElementNS(svgNS,name);
    Object.entries(attributes).forEach(([key,value])=>node.setAttribute(key,String(value)));
    return node;
  }
  function invalid(message){
    err.hidden=false;err.textContent=message;chart.setAttribute("hidden","");
    outputs.forEach(key=>get(key).textContent="—");
    get("fit-explanation").textContent=TX.fix;
  }
  function number(input) {
    return input.value.trim()===""?NaN:Number(input.value);
  }
  function update(){
    const x=xs.map(number),y=ys.map(number);
    const a=number(altIntercept),b=number(altSlope);
    if([...x,...y,a,b].some(v=>!Number.isFinite(v)||Math.abs(v)>100)) {
      invalid(TX.range);
      return;
    }
    const n=x.length, xbar=x.reduce((s,v)=>s+v,0)/n,ybar=y.reduce((s,v)=>s+v,0)/n;
    const sxx=x.reduce((s,v)=>s+(v-xbar)**2,0);
    if(sxx<=1e-10){
      invalid(TX.same);
      return;
    }
    const slope=x.reduce((s,v,i)=>s+(v-xbar)*(y[i]-ybar),0)/sxx;
    const intercept=ybar-slope*xbar;
    const fitted=x.map(v=>intercept+slope*v),residuals=y.map((v,i)=>v-fitted[i]);
    const rss=residuals.reduce((s,v)=>s+v*v,0);
    const altRSS=x.reduce((s,v,i)=>s+(y[i]-a-b*v)**2,0);
    const tss=y.reduce((s,v)=>s+(v-ybar)**2,0);
    const r2=tss<=1e-10?NaN:Math.max(0,Math.min(1,1-rss/tss));
    err.hidden=true;err.textContent="";chart.removeAttribute("hidden");
    get("b0").textContent=intercept.toFixed(4);
    get("b1").textContent=slope.toFixed(4);
    get("rss").textContent=rss.toFixed(4);
    get("alt-rss").textContent=altRSS.toFixed(4);
    get("r2").textContent=Number.isFinite(r2)?r2.toFixed(4):TX.none;
    get("fit-explanation").textContent=Number.isFinite(r2)?TX.best:TX.flat;
    for(let i=0;i<n;i++){
      get("fit"+(i+1)).textContent=fitted[i].toFixed(3);
      get("res"+(i+1)).textContent=residuals[i].toFixed(3);
      get("sq"+(i+1)).textContent=(residuals[i]**2).toFixed(3);
    }
    const xMin=Math.min(...x),xMax=Math.max(...x);
    const rawY=[...y,...fitted,...x.map(v=>a+b*v)];
    let yMin=Math.min(...rawY),yMax=Math.max(...rawY);
    const xPad=Math.max((xMax-xMin)*0.1,0.2),yPad=Math.max((yMax-yMin)*0.12,0.4);
    const left=xMin-xPad,right=xMax+xPad;
    yMin-=yPad;yMax+=yPad;
    const X=v=>44+(v-left)/(right-left)*366;
    const Y=v=>222-(v-yMin)/(yMax-yMin)*195;
    const marks=[];
    marks.push(element("line",{x1:X(left),x2:X(right),y1:Y(intercept+slope*left),y2:Y(intercept+slope*right),
                               stroke:"#0d9488","stroke-width":3}));
    marks.push(element("line",{x1:X(left),x2:X(right),y1:Y(a+b*left),y2:Y(a+b*right),
                               stroke:"#64748b","stroke-dasharray":"7 5","stroke-width":2}));
    for(let i=0;i<n;i++){
      marks.push(element("line",{x1:X(x[i]),x2:X(x[i]),y1:Y(y[i]),y2:Y(fitted[i]),stroke:"#0d9488","stroke-width":1.5}));
      const point=element("circle",{cx:X(x[i]),cy:Y(y[i]),r:4.5,fill:"#0d9488",stroke:"currentColor","stroke-width":0.5});
      marks.push(point);
    }
    get("plot").replaceChildren(...marks);
    chart.setAttribute("aria-label",TX.label(intercept.toFixed(3),slope.toFixed(3),rss.toFixed(3),altRSS.toFixed(3)));
  }
  [...xs,...ys,altIntercept,altSlope].forEach(input=>input.addEventListener("input",update));
  function preset(values) {
    values.forEach(([x,y],i)=>{xs[i].value=String(x);ys[i].value=String(y)});
    altIntercept.value="1";altSlope.value="1";update();
  }
  get("reset").addEventListener("click",()=>preset([[1,2],[2,4],[3,5],[4,4],[5,5]]));
  get("outlier").addEventListener("click",()=>preset([[1,2],[2,4],[3,5],[4,4],[5,16]]));
  update();
})();
