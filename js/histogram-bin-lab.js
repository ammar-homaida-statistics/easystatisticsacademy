/* Batch #129: histogram and bin-width explorer, moved from the Histograms page so that both languages share it. */
(function(){
  "use strict";
  const root=document.getElementById("esa-histogram-lab");if(!root)return;
  const AR=root.dataset.locale==="ar",iso=v=>AR?"\u2066"+v+"\u2069":v;
  const TX=AR?{
    data:"أدخل من 2 إلى 100 قيمة عددية منتهية تفصل بينها فواصل، بين "+iso("−1,000,000")+" و1,000,000، وعددًا صحيحًا من الفترات من 2 إلى 12.",
    width:"طول الفترة غير صالح؛ عدّل البيانات.",
    bin:(i,f)=>"الفترة "+i+"، التكرار "+f,
    label:(n,b,f)=>"مدرّج تكراري لعدد "+n+" من المشاهدات في "+b+" فترات متساوية الطول؛ التكرارات: "+f+"."
  }:{
    data:"Provide 2–100 comma-separated finite values between −1,000,000 and 1,000,000, and 2–12 integer bins.",
    width:"Invalid bin width; adjust the data.",
    bin:(i,f)=>"Bin "+i+" frequency "+f,
    label:(n,b,f)=>"Histogram of "+n+" observations in "+b+" equal-width bins; frequencies: "+f+"."
  };
  const get=id=>root.querySelector("#esa-histogram-"+id);
  const sample="42, 48, 54, 56, 59, 61, 62, 63, 67, 69, 70, 72, 73, 75, 78, 79, 82, 84, 87, 93";
  const input=get("data"),binInput=get("bins"),chart=get("chart"),err=get("error");
  const ns="http://www.w3.org/2000/svg";
  function svgElement(tag,attributes,content){
    const e=document.createElementNS(ns,tag);
    Object.entries(attributes).forEach(([k,v])=>e.setAttribute(k,String(v)));
    if(content!==undefined)e.textContent=String(content);
    return e;
  }
  function invalid(reason){
    err.hidden=false;err.textContent=reason;chart.setAttribute("hidden","");
    ["n","width","sum"].forEach(k=>get(k).textContent="—");
    get("frequency-table").replaceChildren();
  }
  function update(){
    const tokens=input.value.split(",").map(s=>s.trim());
    const nums=tokens.map(s=>s===""?NaN:Number(s)),bins=Number(binInput.value);
    if(tokens.length<2||tokens.length>100||nums.some(v=>!Number.isFinite(v)||Math.abs(v)>1000000)||
       binInput.value.trim()===""||!Number.isInteger(bins)||bins<2||bins>12){
      invalid(TX.data);
      return;
    }
    let min=Math.min(...nums),max=Math.max(...nums);
    if(min===max){min-=0.5;max+=0.5;}
    const width=(max-min)/bins;
    if(!Number.isFinite(width)||width<=0){invalid(TX.width);return;}
    const frequencies=Array(bins).fill(0);
    nums.forEach(value=>{
      const position=Math.min(bins-1,Math.max(0,Math.floor((value-min)/width)));
      frequencies[position]++;
    });
    const sum=frequencies.reduce((a,b)=>a+b,0);
    err.hidden=true;err.textContent="";chart.removeAttribute("hidden");
    get("n").textContent=String(nums.length);get("width").textContent=width.toFixed(4);
    get("sum").textContent=String(sum);
    const marks=[],rows=[],w=380/bins,maxFrequency=Math.max(1,...frequencies);
    for(let i=0;i<bins;i++){
      const lower=min+i*width,upper=i===bins-1?max:min+(i+1)*width;
      const h=185*frequencies[i]/maxFrequency;
      const bar=svgElement("rect",{x:45+i*w,y:218-h,width:w,height:h,fill:"#0d9488",stroke:"currentColor","stroke-width":0.4});
      bar.appendChild(svgElement("title",{},TX.bin(i+1,frequencies[i])));
      marks.push(bar);
      const row=document.createElement("tr"),head=document.createElement("th"),cell=document.createElement("td");
      head.scope="row";head.dir="ltr";head.textContent="["+lower.toFixed(3)+", "+upper.toFixed(3)+(i===bins-1?"]":")");
      cell.textContent=String(frequencies[i]);row.append(head,cell);rows.push(row);
    }
    marks.push(svgElement("text",{x:45,y:244,fill:"currentColor","font-size":11},min.toFixed(2)));
    marks.push(svgElement("text",{x:425,y:244,fill:"currentColor","font-size":11,"text-anchor":"end"},max.toFixed(2)));
    get("bars").replaceChildren(...marks);
    get("frequency-table").replaceChildren(...rows);
    chart.setAttribute("aria-label",TX.label(nums.length,bins,frequencies.join(", ")));
  }
  input.addEventListener("input",update);binInput.addEventListener("input",update);
  get("reset").addEventListener("click",()=>{input.value=sample;binInput.value="5";update()});
  update();
})();
