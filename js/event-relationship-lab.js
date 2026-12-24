/* Independence versus disjointness explorer. Shared by the English and Arabic lessons since Batch #132
   (moved unchanged in behavior from the English page). A page may set data-locale="ar" on #esa-basics-event-lab. */
(function () {
"use strict";
  const root=document.getElementById("esa-basics-event-lab");
  if (!root) return;
  const TX=root.dataset.locale==="ar"?{
    both:"A و B معًا",a:"A فقط",b:"B فقط",neither:"لا هذا ولا ذاك",regions:"أربع مناطق لا تتداخل: ",sep:"، ",
    ind:v=>"الاستقلال: "+(v?"نعم":"لا"),dis:v=>"التنافي: "+(v?"نعم":"لا"),
    verdict:["يجتمع الاستقلال والتنافي هنا لأن احتمال أحد الحدثين على الأقل صفر.","الحدثان مستقلان لكنهما غير متنافيين.","الحدثان متنافيان لكنهما غير مستقلين.","الحدثان غير مستقلين وغير متنافيين."]
  }:{
    both:"Both A and B",a:"A only",b:"B only",neither:"Neither",regions:"Four mutually exclusive regions: ",sep:", ",
    ind:v=>"Independent: "+(v?"Yes":"No"),dis:v=>"Disjoint: "+(v?"Yes":"No"),
    verdict:["Both independence and a disjoint event model are possible because at least one event has zero probability.","The events are independent but not mutually exclusive.","The events are mutually exclusive but not independent.","The events are neither independent nor mutually exclusive."]
  };
  const field=id=>root.querySelector("#"+id);
  const a=field("esa-basics-p-a"),b=field("esa-basics-p-b"),both=field("esa-basics-p-ab");
  const round=v=>Math.round(v*100)/100;
  const display=(id,v,precision=2)=>{field(id).textContent=v.toFixed(precision);};
  function update() {
    const pa=round(Number(a.value)),pb=round(Number(b.value));
    const lower=round(Math.max(0,pa+pb-1));
    const upper=round(Math.min(pa,pb));
    const pab=round(Math.max(lower,Math.min(upper,Number(both.value))));
    both.min=lower.toFixed(2);both.max=upper.toFixed(2);both.value=pab.toFixed(2);
    const regions={
      both:pab,a:round(pa-pab),b:round(pb-pab),
      neither:round(Math.max(0,1-pa-pb+pab))
    };
    display("esa-basics-p-a-value",pa);display("esa-basics-p-b-value",pb);
    display("esa-basics-p-ab-value",pab);display("esa-basics-overlap-min",lower);
    display("esa-basics-overlap-max",upper);
    const names=["both","a","b","neither"].map(key=>[key,TX[key]]);
    const cells={both:"esa-basics-both",a:"esa-basics-only-a",b:"esa-basics-only-b",neither:"esa-basics-neither"};
    const bars={both:"esa-basics-bar-both",a:"esa-basics-bar-only-a",
                b:"esa-basics-bar-only-b",neither:"esa-basics-bar-neither"};
    names.forEach(([key])=>{
      display(cells[key],regions[key]);
      field(bars[key]).style.width=(regions[key]*100).toFixed(0)+"%";
    });
    field("esa-basics-region-bars").setAttribute("aria-label",
      TX.regions+names.map(([key,name])=>name+" "+regions[key].toFixed(2)).join(TX.sep));
    const product=pa*pb;
    const independent=Math.abs(pab-product)<1e-9;
    const disjoint=Math.abs(pab)<1e-9;
    display("esa-basics-product",product,4);display("esa-basics-joint",pab,4);
    field("esa-basics-independent").textContent=TX.ind(independent);
    field("esa-basics-disjoint").textContent=TX.dis(disjoint);
    field("esa-basics-verdict").textContent=TX.verdict[independent&&disjoint?0:independent?1:disjoint?2:3];
  }
  function preset(pa,pb,pab) {
    a.value=pa.toFixed(2);b.value=pb.toFixed(2);
    // Refresh the feasible overlap bounds before assigning the requested
    // overlap: native range inputs clamp assignments using their old bounds.
    update();
    both.value=pab.toFixed(2);
    update();
  }
  [a,b,both].forEach(input=>input.addEventListener("input",update));
  field("esa-basics-preset-independent").addEventListener("click",()=>preset(.5,.5,.25));
  field("esa-basics-preset-disjoint").addEventListener("click",()=>preset(.3,.4,0));
  field("esa-basics-preset-both").addEventListener("click",()=>preset(0,.4,0));
  field("esa-basics-preset-neither").addEventListener("click",()=>preset(.5,.5,.10));
  update();
})();
