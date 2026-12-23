/* Batch #129: boxplot, quartile-method and outlier explorer, moved from the Boxplots page so that both languages share it. */
(() => {
  "use strict";
  const root=document.getElementById("esa-boxplot-lab");if(!root)return;
  const AR=root.dataset.locale==="ar",iso=v=>AR?"\u2066"+v+"\u2069":v;
  const TX=AR?{
    data:"أدخل من 4 إلى 60 قيمة عددية منتهية (القيمة المطلقة لا تزيد على 1,000,000).",
    whiskers:"لا توجد نهايات صالحة للشاربين.",max:"الحد الأقصى 60 مشاهدة؛ احذف واحدة قبل الإضافة.",none:"لا توجد",
    inside:(b,n,p)=>b+" من "+n+" ("+p+"%)",
    label:(n,a,m,c,l,h,o)=>"مخطط صندوقي لعدد "+n+" من القيم. Q1 يساوي "+iso(a)+"، والوسيط "+iso(m)+"، وQ3 يساوي "+iso(c)+"، والشاربان من "+iso(l)+" إلى "+iso(h)+"، وعدد القيم الشاذة المعلَّمة "+o+"."
  }:{
    data:"Enter 4 to 60 finite numerical values (absolute value at most 1,000,000).",
    whiskers:"There are no valid whisker endpoints.",max:"Maximum 60 observations; remove one before adding.",none:"none",
    inside:(b,n,p)=>b+" of "+n+" ("+p+"%)",
    label:(n,a,m,c,l,h,o)=>"Boxplot of "+n+" values. Q1 "+a+", median "+m+", Q3 "+c+", whiskers "+l+" to "+h+", "+o+" flagged outliers."
  };
  const get=id=>root.querySelector("#esa-boxplot-"+id),data=get("data"),method=get("method");
  const ns="http://www.w3.org/2000/svg";
  const make=(name,atts)=>{
    const e=document.createElementNS(ns,name);
    Object.entries(atts).forEach(([k,v])=>e.setAttribute(k,String(v)));
    return e;
  };
  const median=a=>a.length%2?a[(a.length-1)/2]:
    (a[a.length/2-1]+a[a.length/2])/2;
  const fmt=v=>Number.isInteger(v)?String(v):Number(v.toFixed(6)).toString();
  function invalid(msg){
    get("error").hidden=false;get("error").textContent=msg;
    get("figure").setAttribute("hidden","");
    for(const id of ["n","min","q1","median","q3","max","iqr","fences","whiskers","outliers","inside"])
      get(id).textContent="—";
  }
  function render(){
    const input=data.value.trim();
    const fields=input.split(/[\s,;]+/).filter(Boolean);
    const values=fields.map(v=>Number(v));
    if(fields.length<4||fields.length>60||fields.some(v=>v==="")||
       values.some(v=>!Number.isFinite(v)||Math.abs(v)>1000000)){
      invalid(TX.data);
      return;
    }
    values.sort((a,b)=>a-b);
    const n=values.length,k=method.value==="hinges"?Math.ceil(n/2):Math.floor(n/2);
    const at=h=>{const i=Math.floor(h);return i+1<n?values[i]+(h-i)*(values[i+1]-values[i]):values[n-1]};
    const position=p=>method.value==="linear"?at((n-1)*p):at((n+1)*p-1);
    const halves=method.value==="halves"||method.value==="hinges";
    const q2=median(values);
    const q1=halves?median(values.slice(0,k)):position(0.25);
    const q3=halves?median(values.slice(n-k)):position(0.75);
    const box=values.filter(v=>v>=q1-1e-10&&v<=q3+1e-10).length;
    const iqr=q3-q1,lower=q1-1.5*iqr,upper=q3+1.5*iqr;
    const inside=values.filter(v=>v>=lower-1e-10&&v<=upper+1e-10);
    if(!inside.length){invalid(TX.whiskers);return}
    const outliers=values.filter(v=>v<lower-1e-10||v>upper+1e-10);
    const vmin=values[0],vmax=values[n-1],wlo=inside[0],whi=inside[inside.length-1];
    get("error").hidden=true;get("error").textContent="";
    get("figure").removeAttribute("hidden");
    const list={n,min:vmin,q1,median:q2,q3,max:vmax,iqr,
      fences:fmt(lower)+" / "+fmt(upper),whiskers:fmt(wlo)+" / "+fmt(whi),
      outliers:outliers.length?iso(outliers.map(fmt).join(", ")):TX.none,
      inside:TX.inside(box,n,Math.round(100*box/n))};
    for(const [key,val] of Object.entries(list))
      get(key).textContent=typeof val==="number"?fmt(val):String(val);
    const delta=vmax-vmin;
    const margin=delta>0?delta*0.1:1;
    const x=v=>35+430*(v-(vmin-margin))/(delta+2*margin);
    const line=(x1,y1,x2,y2,width=2)=>make("line",{x1,y1,x2,y2,stroke:"#0d9488","stroke-width":width});
    const parts=[
      line(x(wlo),75,x(q1),75),line(x(q3),75,x(whi),75),
      line(x(wlo),57,x(wlo),93),line(x(whi),57,x(whi),93),
      make("rect",{x:x(q1),y:48,width:Math.max(0.8,x(q3)-x(q1)),height:54,
        stroke:"#0d9488","stroke-width":2,fill:"#0d9488","fill-opacity":0.18}),
      line(x(q2),48,x(q2),102,3)
    ];
    outliers.forEach((v,i)=>parts.push(make("circle",{
      cx:x(v),cy:75+(i%3-1)*6,r:5,fill:"#b45309",stroke:"currentColor","stroke-width":0.6
    })));
    get("marks").replaceChildren(...parts);
    get("figure").setAttribute("aria-label",TX.label(n,fmt(q1),fmt(q2),fmt(q3),fmt(wlo),fmt(whi),outliers.length));
  }
  data.addEventListener("input",render);
  method.addEventListener("change",render);
  get("reset").addEventListener("click",()=>{
    data.value="5, 7, 8, 10, 12, 13, 15, 17, 20";method.value="halves";render();
  });
  get("extreme").addEventListener("click",()=>{
    const parts=data.value.trim().split(/[\s,;]+/).filter(Boolean);
    if(parts.length>=60){invalid(TX.max);return;}
    data.value=data.value.trim().replace(/[,\s;]+$/,"")+", 120";render();
  });
  render();
})();
