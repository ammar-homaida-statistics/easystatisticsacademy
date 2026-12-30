---
layout: default
title: حجم العيّنة للنسبة
description: "شرح عربي لتحديد حجم العيّنة اللازم لتقدير نسبة المجتمع بهامش خطأ محدد ولمقارنة نسبتين بقوة مستهدفة، مع حاسبة تفاعلية ومخطِّط لنسبتين يحسب القوة الدقيقة من التوزيع ذي الحدين."
permalink: /ar/inference/power-sample-size/sample-size-for-proportion/
lang: ar
sidebar: false
math: true
learning_resource: true
translation_pair: sample-size-for-proportion
---
<section class="hero hero-section"><div class="hero-card">
<div class="badge-row"><span class="badge">الاستدلال</span><span class="badge">القوة وحجم العيّنة</span><span class="badge">النسب</span></div>
<h1>حجم العيّنة للنسبة</h1>
{% include lab-noscript.html %}
<p class="lead">تركّز دراسات كثيرة على النسب لا على المتوسطات.</p>
<p class="lead">فاستطلاعات الرأي والمسوح وضبط الجودة ودراسات الصحة العامة واختبارات A/B تتطلب غالبًا تحديد عدد المشاهدات اللازم لتقدير نسب المجتمع أو لاكتشاف الفروق بينها.</p>
<p><a href="/inference/power-sample-size/sample-size-for-proportion/" lang="en" dir="ltr">English version</a> · <a href="/ar/inference/power-sample-size/sample-size-for-mean/">الدرس السابق: حجم العيّنة لتقدير المتوسط واختباره</a></p>
</div></section>
<section><div class="content-narrow">

<h2>1. لماذا تهم النسب؟</h2>
<p>كثير من الأسئلة المهمة تتعلق بنسب مئوية أو احتمالات:</p>
<ul class="bullets">
<li>ما نسبة الناخبين المؤيدين لمرشح ما؟</li>
<li>ما نسبة العملاء الذين يُتمّون عملية شراء؟</li>
<li>ما نسبة المرضى المستجيبين للعلاج؟</li>
<li>ما نسبة المنتجات المعيبة؟</li>
</ul>
<p>والإجابات الدقيقة تتطلب أحجام عيّنات كافية.</p>

<h2>2. التخطيط على أساس الدقة</h2>
<p>لنفترض أننا نريد تقدير نسبة مجتمع \(p\) بهامش خطأ محدد. يصبح السؤال:</p>
<div class="example-box"><p>كم مشاهدة نحتاج لتقدير النسبة بدقة كافية؟</p></div>

<h2>3. تذكير بفترة الثقة</h2>
<p>للعيّنات الكبيرة تأخذ فترة الثقة للنسبة الشكل:</p>
<div dir="ltr">\[\hat p\ \pm\ z_{1-\alpha/2}\sqrt{\frac{\hat p(1-\hat p)}{n}}\]</div>
<p>ومن ثم فهامش الخطأ هو:</p>
<div dir="ltr">\[E\ \approx\ z_{1-\alpha/2}\sqrt{\frac{p_{\mathrm{plan}}(1-p_{\mathrm{plan}})}{n}}\]</div>

<h2>4. حل المعادلة بالنسبة إلى حجم العيّنة</h2>
<p>بإعادة ترتيب صيغة هامش الخطأ نحصل على:</p>
<div dir="ltr">\[n_0=\frac{z_{1-\alpha/2}^{\,2}\,p_{\mathrm{plan}}(1-p_{\mathrm{plan}})}{E^2}\]</div>
<p>وهذه هي صيغة التخطيط التقليدية لهامش خطأ والد للعيّنات الكبيرة عند تقدير نسبة مجتمع واحد. تُختار القيمة التخطيطية <span dir="ltr">p_plan</span> قبل جمع البيانات، وتقدّر الصيغة الدقة، لا حجم العيّنة اللازم لقوة اختبار الفرضيات.</p>

<h2>5. مشكلة النسبة المجهولة</h2>
<p>تتطلب الصيغة قيمة \(p_{\mathrm{plan}}\)، لكن نسبة المجتمع الحقيقية مجهولة عادةً قبل جمع البيانات. لذلك يستخدم الباحثون للحصول على تقدير:</p>
<ul class="bullets">
<li>الدراسات التجريبية (الاستطلاعية)؛</li>
<li>البيانات التاريخية؛</li>
<li>آراء الخبراء.</li>
</ul>

<h2>6. الاختيار المحافظ</h2>
<p>عند غياب أي معلومات، تقوم استراتيجية شائعة على اختيار \(p_{\mathrm{plan}}=0.5\)، لأن:</p>
<div dir="ltr">\[p_{\mathrm{plan}}(1-p_{\mathrm{plan}})\le\frac14\]</div>
<p>وتبلغ هذه الكمية أقصاها عند 0.5. فهذا الاختيار يعظّم عامل التباين في الصيغة التقريبية، فيكون محافظًا بالنسبة إلى النسبة التخطيطية المجهولة. لكنه لا يضمن التغطية الفعلية للفترة، خصوصًا قرب 0 أو 1، ولا يصحّح المعاينة غير العشوائية أو آثار التصميم.</p>

<h2>7. الصيغة المحافظة</h2>
<p>بالتعويض \(p_{\mathrm{plan}}=\tfrac12\) نحصل على:</p>
<div dir="ltr">\[n_0=\frac{z_{1-\alpha/2}^{\,2}}{4E^2}\]</div>
<p>وتُستخدم كثيرًا حسابًا أوليًا لحجم العيّنة في المعاينة العشوائية البسيطة. وقد تحتاج المسوح الحقيقية إلى تصحيح المجتمع المحدود، وتضخيم بسبب العنقدة (أثر التصميم)، وهامش لعدم الاستجابة المتوقع.</p>

<h2>8. مثال حسابي</h2>
<p>لنفترض أننا نريد:</p>
<div class="example-box"><p>مستوى ثقة 95%</p><p>هامش خطأ = 0.03</p></div>
<p>باستخدام \(z_{0.975}\approx1.96\) والافتراض المحافظ \(p_{\mathrm{plan}}=0.5\) نحصل على:</p>
<div dir="ltr">\[n_0=\frac{(1.96)^2(0.5)(0.5)}{(0.03)^2}\approx1067.111,\qquad n=\lceil n_0\rceil=1068\]</div>
<div class="example-box"><p>حجم العيّنة المطلوب = 1068</p></div>

<h2>9. التقريب دائمًا إلى الأعلى</h2>
<div class="concept-box"><strong>قاعدة:</strong><p>قرّب دائمًا قيمة <span dir="ltr">n₀</span> المحسوبة إلى الأعلى، لأن التقريب إلى الأسفل يتجاوز هامش الخطأ المخطط في هذا التقريب. ويبقى خطأ المعاينة الفعلي وعرض الفترة المحققة متغيرَين من عيّنة إلى أخرى.</p></div>

<section id="esa-proportion-calculator" class="esa-proportion-calculator concept-box" aria-labelledby="esa-proportion-calculator-heading">
<h2 id="esa-proportion-calculator-heading">حاسبة تفاعلية لحجم العيّنة للنسبة</h2>
<p>خطّط لفترة ثقة <strong>ثنائية الطرف تقريبية لنسبة مجتمع واحد</strong>. أدخل نسبة تخطيطية وهامش خطأ مطلقًا (مثلًا 0.03 تعني ±3 نقاط مئوية).</p>
<form id="esa-proportion-calculator-form" novalidate>
<div class="esa-proportion-calculator-fields">
<div><label for="esa-sample-confidence">مستوى الثقة</label>
<select id="esa-sample-confidence" name="confidence"><option value="90">90% (z = 1.645)</option><option value="95" selected>95% (z = 1.96)</option><option value="99">99% (z = 2.576)</option></select></div>
<div><label for="esa-sample-margin">هامش الخطأ المستهدف E (بين 0 و1)</label>
<input type="number" inputmode="decimal" id="esa-sample-margin" name="margin" required min="0.000001" max="0.999999" step="any" value="0.03" dir="ltr"></div>
<div><label for="esa-sample-proportion">النسبة المتوقعة p (بين 0 و1)</label>
<input type="number" inputmode="decimal" id="esa-sample-proportion" name="proportion" required min="0.000001" max="0.999999" step="any" value="0.5" disabled dir="ltr"></div>
<div class="esa-proportion-checkbox"><label for="esa-sample-conservative"><input type="checkbox" id="esa-sample-conservative" name="conservative" checked> استخدم القيمة المحافظة <span dir="ltr">p = 0.5</span> عندما تكون النسبة مجهولة</label></div>
</div>
<p class="esa-proportion-formula">صيغة التخطيط: <strong dir="ltr">n = ⌈z² × p(1 − p) / E²⌉</strong>، حيث E نصف العرض المطلوب، وz القيمة الحرجة ثنائية الطرف، ويُقرَّب n دائمًا إلى الأعلى.</p>
<div class="example-box">
<p><strong>الحد الأدنى المطلوب: <output id="esa-sample-result" for="esa-sample-confidence esa-sample-margin esa-sample-proportion esa-sample-conservative" role="status" aria-live="polite" dir="ltr">1,068</output> مشاهدة</strong></p>
<p id="esa-sample-details">يستخدم حساب التخطيط عند ثقة 95% القيمتين <span dir="ltr">p = 0.5</span> و<span dir="ltr">E = 0.03</span>.</p>
<p id="esa-sample-warning"></p>
</div>
<p id="esa-sample-error" role="alert" hidden></p>
</form>
<p class="muted-mini"><strong>الافتراضات والاستثناءات:</strong> هذا حساب تقريبي لدقة فترة والد للعيّنات الكبيرة، لمشاهدات برنولي مستقلة في معاينة عشوائية بسيطة (أو تصميم مماثل). لا يطبّق تصحيح المجتمع المحدود، ولا أثر تصميم المعاينة المركّبة، ولا تضخيمًا لعدم الاستجابة المتوقع، ولا تعديلًا يضمن التغطية أو تعديل ويلسون. وليس حاسبة لقوة اختبار الفرضيات، ولا يضمن أن تحقق أي فترة ثقة فعلية الهامش المختار. وقد تكون تغطية فترة والد ضعيفة قرب <span dir="ltr">p = 0</span> أو <span dir="ltr">p = 1</span>.</p>
</section>
<style>
#esa-proportion-calculator{max-width:100%;min-width:0;overflow-wrap:anywhere}
.esa-proportion-calculator-fields{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px;margin:16px 0}
.esa-proportion-calculator-fields>div{min-width:0}
#esa-proportion-calculator label{display:block;font-weight:650;margin:0 0 7px}
#esa-proportion-calculator input[type="number"],#esa-proportion-calculator select{width:100%;max-width:100%;min-width:0;box-sizing:border-box;border:1px solid var(--border-strong);background:var(--surface);color:var(--text);border-radius:8px;padding:10px;font:inherit}
#esa-proportion-calculator input:focus-visible,#esa-proportion-calculator select:focus-visible{outline:2px solid var(--accent);outline-offset:2px}
#esa-proportion-calculator .esa-proportion-checkbox{align-self:center}
#esa-proportion-calculator .esa-proportion-checkbox label{display:flex;align-items:flex-start;gap:10px;cursor:pointer}
#esa-proportion-calculator input[type="checkbox"]{margin:5px 0 0;flex:0 0 auto;accent-color:var(--brand)}
#esa-proportion-calculator .esa-proportion-formula{overflow-wrap:anywhere}
#esa-sample-error{color:#b42318;font-weight:650}
@media (max-width:600px){.esa-proportion-calculator-fields{grid-template-columns:minmax(0,1fr)}}
</style>
<script>
(function(){
const form=document.getElementById("esa-proportion-calculator-form");if(!form)return;
const confidence=document.getElementById("esa-sample-confidence"),margin=document.getElementById("esa-sample-margin"),proportion=document.getElementById("esa-sample-proportion"),conservative=document.getElementById("esa-sample-conservative");
const result=document.getElementById("esa-sample-result"),details=document.getElementById("esa-sample-details"),warning=document.getElementById("esa-sample-warning"),error=document.getElementById("esa-sample-error");
// The rounded critical values taught in this lesson.
const criticalValues=Object.freeze({"90":1.645,"95":1.96,"99":2.576});
const ltr=t=>{const s=document.createElement("span");s.dir="ltr";s.textContent=t;return s;};
function fail(message){result.textContent="—";details.textContent="";warning.textContent="";error.textContent=message;error.hidden=false;}
function render(){
 proportion.disabled=conservative.checked;
 const z=criticalValues[confidence.value],p=conservative.checked?0.5:Number(proportion.value),e=Number(margin.value);
 if(!z)return fail("اختر مستوى ثقة مدعومًا (90% أو 95% أو 99%).");
 if(!conservative.checked&&(proportion.value.trim()===""||!Number.isFinite(p)||p<=0||p>=1))return fail("أدخل نسبة متوقعة أكبر من 0 وأصغر من 1 تمامًا.");
 if(margin.value.trim()===""||!Number.isFinite(e)||e<=0||e>=1)return fail("أدخل هامش خطأ مطلقًا أكبر من 0 وأصغر من 1 تمامًا.");
 const unrounded=z*z*p*(1-p)/(e*e),n=Math.ceil(unrounded);
 if(!Number.isFinite(unrounded)||!Number.isSafeInteger(n)||n<1)return fail("تتجاوز هذه المدخلات النطاق العددي الموثوق للحاسبة.");
 error.textContent="";error.hidden=true;
 result.textContent=n.toLocaleString("en-US");
 details.replaceChildren(document.createTextNode("ثقة "+confidence.value+"%: "),ltr("z = "+z+", p = "+p+", E = "+e),
  document.createTextNode(". قيمة n قبل التقريب "),ltr(unrounded.toFixed(3)),document.createTextNode("؛ وبالتقريب إلى الأعلى "),ltr(n.toLocaleString("en-US")),document.createTextNode("."));
 warning.textContent=(n*p<10||n*(1-p)<10)?"تنبيه: عدد النجاحات أو الإخفاقات المتوقع أقل من 10 بحسب القيم التخطيطية؛ وقد يكون التقريب الطبيعي لوالد ضعيفًا.":"";
}
form.addEventListener("submit",ev=>{ev.preventDefault();render();});
form.addEventListener("input",render);form.addEventListener("change",render);render();
})();
</script>

<h2>10. أثر هامش الخطأ</h2>
<p>لاحظ أن:</p>
<div dir="ltr">\[n_0\propto\frac{1}{E^2}\]</div>
<p>وكما في حالة المتوسطات، فإن تنصيف هامش الخطأ يضاعف حجم العيّنة المطلوب أربع مرات تقريبًا.</p>

<h2>11. توضيح للدقة</h2>
<div class="table-wrap"><table>
<caption>هامش الخطأ وحجم العيّنة النسبي</caption>
<thead><tr><th scope="col">هامش الخطأ</th><th scope="col">حجم العيّنة النسبي</th></tr></thead>
<tbody>
<tr><td dir="ltr">6%</td><td dir="ltr">1×</td></tr>
<tr><td dir="ltr">3%</td><td dir="ltr">4×</td></tr>
<tr><td dir="ltr">1.5%</td><td dir="ltr">16×</td></tr>
</tbody></table></div>
<p>فكلما خُفض هامش الخطأ إلى النصف أصبح حجم العيّنة المطلوب أربعة أضعاف.</p>

<h2>12. التخطيط لاختبار الفرضيات</h2>
<p>عند اختبار فرضيات حول النسب، يعتمد تحديد حجم العيّنة على:</p>
<ul class="bullets">
<li>القوة المطلوبة؛</li>
<li>مستوى الدلالة؛</li>
<li>حجم الأثر المستهدف؛</li>
<li>النسبة الأساسية (المرجعية).</li>
</ul>

<h2>13. دور حجم الأثر</h2>
<p>لنفترض أن شركة تريد اكتشاف ارتفاع في معدل التحويل:</p>
<div class="example-box"><p>من 10% إلى 11%</p></div>
<p>فهذا أثر أصغر بكثير من:</p>
<div class="example-box"><p>من 10% إلى 20%</p></div>
<p>والآثار الأصغر تتطلب عمومًا عيّنات أكبر لاكتشافها عند ثبات مستوى الدلالة والقوة وتصميم التجربة. والحاسبة السابقة ليست حاسبة قوة؛ أما مخطِّط النسبتين في هذا الدرس فيعالج القوة.</p>

<h2>14. دور النسبة الأساسية</h2>
<p>يعتمد تباين النسب على \(p_{\mathrm{plan}}(1-p_{\mathrm{plan}})\)، ويبلغ أقصاه عند \(p_{\mathrm{plan}}=0.5\) ويتناقص كلما اقتربت النسبة من 0 أو 1. ولذلك يعتمد حجم العيّنة المطلوب أيضًا على النسبة الأساسية المتوقعة.</p>
<p>ويعتمد الاتجاه على طريقة تحديد الأثر المستهدف. الأعداد الآتية هي حجم كل مجموعة عند مقارنة نسبتين (<span dir="ltr" style="white-space:nowrap">α = 0.05</span> ثنائي الطرف، والقوة 0.80، بالصيغة الواردة في القسم التالي).</p>
<ul class="bullets">
<li><strong>فرق ثابت قدره نقطتان مئويتان:</strong> 769 عند نسبة أساسية 1%، و3,841 عند 10%، و9,806 عند 50%.</li>
<li><strong>زيادة نسبية ثابتة قدرها 10%:</strong> 163,095 عند نسبة أساسية 1%، و14,751 عند 10%، و1,565 عند 50%.</li>
</ul>
<p>فالزيادة النسبية بمقدار 10% من 1% ترفع النسبة إلى 1.1% فقط، أي بفرق 0.1 نقطة مئوية. ولذلك تحتاج النتائج النادرة إلى دراسات كبيرة جدًا عندما يكون الهدف تغيرًا نسبيًا.</p>

<h2>15. صيغة لمقارنة نسبتين</h2>
<p>لنفترض أننا نقارن مجموعتين مستقلتين متساويتين في الحجم n باختبار z التجميعي ثنائي الطرف للفرضية <span dir="ltr">H₀: p₁ = p₂</span> (وهو مكافئ لاختبار كاي تربيع لبيرسون دون تصحيح الاستمرارية) عند مستوى α. لبلوغ قوة <span dir="ltr">1 − β</span> عندما تكون النسبتان الحقيقيتان p₁ وp₂، فإن صيغة التخطيط المعتادة بالتقريب الطبيعي لحجم <strong>كل مجموعة</strong> هي:</p>
<div dir="ltr">\[n=\frac{\left[z_{1-\alpha/2}\sqrt{2\bar p\,\bar q}+z_{1-\beta}\sqrt{p_1q_1+p_2q_2}\right]^2}{(p_1-p_2)^2}\]</div>
<p>حيث \(q_i=1-p_i\) و\(\bar p=(p_1+p_2)/2\) و\(\bar q=1-\bar p\). الجذر الأول هو حدّ الخطأ المعياري تحت H₀ (نسبة مشتركة)، والثاني هو حدّه تحت البديل المخطط.</p>

<h2>16. مثال محلول: 10% مقابل 11%</h2>
<p>مع <span dir="ltr">p₁ = 0.10</span> و<span dir="ltr">p₂ = 0.11</span> و<span dir="ltr">α = 0.05</span> (ثنائي الطرف) وقوة 0.80، لدينا \(z_{0.975}=1.95996\) و\(z_{0.80}=0.84162\) و\(\bar p=0.105\):</p>
<div dir="ltr">\[n=\frac{\left[1.95996\sqrt{0.18795}+0.84162\sqrt{0.1879}\right]^2}{0.01^2}\approx14{,}750.8\]</div>
<p>وبالتقريب إلى الأعلى نحصل على <strong>14,751 لكل مجموعة</strong>، أي 29,502 مشاركًا إجمالًا، لاكتشاف زيادة قدرها نقطة مئوية واحدة. أما لمقارنة 10% مقابل 20% فتعطي الصيغة نفسها 199 فقط لكل مجموعة، أي بنسبة تقارب 74. والعامل <span dir="ltr">1/(p₁ − p₂)²</span> وحده يعطي 100. أما بقية الفرق فمصدرها التباين <span dir="ltr">p(1 − p)</span>، وهو أكبر عند 20% منه عند 11%.</p>

<h2>17. هل الصيغة التقريبية دقيقة؟</h2>
<p>تعتمد الصيغة على تقريب طبيعي. ويمكن حساب القوة الدقيقة للتصميم المخطط بجمع احتمالات كل النتائج <span dir="ltr">(x₁, x₂)</span> التي تؤدي إلى الرفض من توزيعَي ذي الحدين. فلمقارنة 10% مقابل 11% بحجم 14,751 لكل مجموعة تبلغ القوة الدقيقة 0.8002، ولمقارنة 10% مقابل 20% بحجم 199 لكل مجموعة تبلغ 0.8088. وقد يقصّر التقريب أحيانًا: فلمقارنة 50% مقابل 60% مع <span dir="ltr">α = 0.01</span> وقوة مستهدفة 0.90 يعطي 735 لكل مجموعة، وقوته الدقيقة 0.8986.</p>
<p>وإذا كان التحليل سيستخدم اختبار كاي تربيع المصحَّح للاستمرارية (تصحيح ييتس)، فإن تصحيح فلايس–تيتون–يوري يكبّر الحجم: \(n_{cc}=\tfrac{n}{4}\bigl(1+\sqrt{1+4/(n\lvert\Delta\rvert)}\bigr)^2\)، حيث n القيمة السابقة قبل التقريب و<span dir="ltr">Δ = p₁ − p₂</span>.</p>

<section class="concept-box" id="esa-tpp-lab" data-locale="ar" aria-labelledby="esa-tpp-heading" style="min-width:0;overflow-wrap:anywhere">
<h2 id="esa-tpp-heading">مخطِّط تفاعلي لحجم العيّنة لمقارنة نسبتين</h2>
<p>خطّط لمجموعتين متساويتين في <strong>اختبار ثنائي الطرف يقارن نسبتين مستقلتين</strong>. يطبّق المخطِّط الصيغة السابقة، ثم يحسب <strong>القوة الدقيقة</strong> لهذا التصميم من توزيعَي ذي الحدين، لترى هل يبلغ التقريب هدفه.</p>
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,150px),1fr));gap:12px">
<label for="esa-tpp-p1">النسبة في المجموعة الأولى p₁<input id="esa-tpp-p1" type="number" min="0.001" max="0.999" step="0.01" value="0.1" dir="ltr" style="width:100%"></label>
<label for="esa-tpp-p2">النسبة في المجموعة الثانية p₂<input id="esa-tpp-p2" type="number" min="0.001" max="0.999" step="0.01" value="0.2" dir="ltr" style="width:100%"></label>
<label for="esa-tpp-alpha">مستوى الدلالة α (ثنائي الطرف)<select id="esa-tpp-alpha" style="width:100%"><option value="0.01">0.01</option><option value="0.05" selected>0.05</option><option value="0.1">0.10</option></select></label>
<label for="esa-tpp-power">القوة المستهدفة<select id="esa-tpp-power" style="width:100%"><option value="0.8" selected>0.80</option><option value="0.9">0.90</option><option value="0.95">0.95</option></select></label>
</div>
<p id="esa-tpp-error" role="alert" hidden></p>
<div id="esa-tpp-results" aria-live="polite">
<p><strong>صيغة التقريب الطبيعي:</strong> n قبل التقريب = <output id="esa-tpp-raw" dir="ltr">—</output>؛ الحجم لكل مجموعة n = <output id="esa-tpp-n" dir="ltr">—</output> (الإجمالي <output id="esa-tpp-total" dir="ltr">—</output>). القوة الدقيقة لاختبار z التجميعي عند هذا الحجم: <output id="esa-tpp-powern" dir="ltr">—</output>.</p>
<p><strong>مع تصحيح الاستمرارية (فلايس–تيتون–يوري):</strong> n قبل التقريب = <output id="esa-tpp-rawcc" dir="ltr">—</output>؛ الحجم لكل مجموعة n = <output id="esa-tpp-ncc" dir="ltr">—</output>. القوة الدقيقة لاختبار ييتس المصحَّح عند هذا الحجم: <output id="esa-tpp-powercc" dir="ltr">—</output>.</p>
<p>معدل الخطأ من النوع الأول الدقيق لاختبار z التجميعي عند الحجم n عندما تساوي النسبتان p₁: <output id="esa-tpp-size" dir="ltr">—</output>.</p>
<p id="esa-tpp-note"></p>
</div>
<button class="btn btn-outline" type="button" id="esa-tpp-reset">إعادة المثال</button>
<p class="muted-mini">الافتراضات: عيّنتان عشوائيتان بسيطتان مستقلتان (أو مجموعتان موزعتان عشوائيًا) متساويتان في الحجم، ونتائج برنولي مستقلة، واختبار ثنائي الطرف. القوة الدقيقة هي احتمال الرفض مجموعًا على كل نتائج ذي الحدين (تُهمَل كتلة ذي الحدين الواقعة على بعد أكثر من عشرة انحرافات معيارية وعشر وحدات من المتوسط؛ وكانت أقل من <span dir="ltr">10⁻²⁰</span> في كل الحالات المفحوصة). ولأن النتائج منفصلة، لا تزداد القوة الدقيقة بسلاسة مع n، وقد يختلف معدل الخطأ من النوع الأول الفعلي عن α. يجب أن تأتي النسب التخطيطية من معرفة موضوعية أو دراسات سابقة، لا من البيانات المراد تحليلها. ولا يغطي المخطِّط التوزيع غير المتساوي للحجم، ولا العنقدة، ولا الاختبارات أحادية الطرف، ولا عدم الاستجابة.</p>
</section>
<script defer src="/js/two-proportion-power.js"></script>

<h2>18. مثال استطلاعات الرأي</h2>
<p>تستهدف استطلاعات الرأي الوطنية غالبًا هامش خطأ قدره نحو ±3%، وهذا يفسر لماذا تجمع استطلاعات كثيرة نحو ألف مستجيب.</p>
<p>ينطبق هذا الهامش على نسبة واحدة. أما هامش <strong>تقدّم</strong> مرشح على آخر في الاستطلاع نفسه فهو نحو ضعف ذلك: <span dir="ltr" style="white-space:nowrap">±6</span> نقاط مئوية عندما تكون النسبتان قريبتين من 50% و<span dir="ltr" style="white-space:nowrap">n = 1,068</span>. ولا يشمل أي من الهامشين الأخطاء الناتجة عن عدم الاستجابة أو عن قائمة ناخبين غير كاملة.</p>

<h2>19. مثال اختبارات A/B</h2>
<p>تتطلب التجارب الإلكترونية كثيرًا آلاف المشاهدات أو حتى ملايينها، لأن الفروق في معدلات التحويل قد تكون صغيرة جدًا؛ واكتشاف الآثار الضئيلة يتطلب أحجام عيّنات كبيرة.</p>

<h2>20. الموازنة بين الدقة والتكلفة</h2>
<p>تحسّن العيّنات الأكبر الدقة والقوة، لكنها تزيد أيضًا:</p>
<ul class="bullets">
<li>التكاليف المالية؛</li>
<li>الوقت اللازم؛</li>
<li>جهد جمع البيانات؛</li>
<li>التعقيد التشغيلي.</li>
</ul>
<p>فتخطيط حجم العيّنة موازنة بين الأهداف الإحصائية والقيود العملية.</p>

<h2>21. البرمجيات الحديثة</h2>
<p>تحسب البرمجيات الإحصائية أحجام العيّنات بسرعة، لكن على الباحث أن يحدد أهداف تصميم ذات معنى. ولا تعالج صيغة الدقة لفترة الثقة حسابات حجم الأثر والقوة لاختبارات الفرضيات.</p>

<h2>22. الصورة الأكبر</h2>
<p>يتبع تخطيط حجم العيّنة للنسب المبادئ نفسها المتبعة للمتوسطات: يحدد الباحث الدقة أو القوة المطلوبة، ثم يحدد عدد المشاهدات اللازم لتحقيقها.</p>
<div class="concept-box"><strong>الرسالة الأساسية:</strong><p>تعتمد حسابات حجم العيّنة للنسب على مستوى الثقة وهامش الخطأ والنسبة الأساسية والقوة المطلوبة. وهوامش الخطأ الأصغر والآثار الأصغر المراد اكتشافها تتطلب عيّنات أكبر بكثير.</p></div>

<h2>23. ماذا بعد؟</h2>
<p>الدقة وقابلية الاكتشاف هدفان مترابطان لكنهما مختلفان في تصميم الدراسة؛ فبعض الدراسات تستهدف فترات ثقة ضيقة، وبعضها يركّز على اكتشاف آثار ذات معنى. يشرح الدرس التالي (بالإنجليزية حاليًا) الفرق بين الدقة وقابلية الاكتشاف وكيف يؤثر كلٌّ منهما في التصميم.</p>

<div class="summary-box">
<h2>خلاصة الدرس</h2>
<ul class="bullets">
<li>يركّز تخطيط حجم العيّنة للنسب غالبًا على فترات الثقة أو على القوة.</li>
<li>تقرّب الصيغة التقليدية هامش خطأ والد المطلوب في المعاينة العشوائية البسيطة.</li>
<li>عندما تكون p مجهولة تعطي <span dir="ltr">p = 0.5</span> تقديرًا محافظًا لحجم العيّنة.</li>
<li>هوامش الخطأ الأصغر تتطلب عيّنات أكبر بكثير.</li>
<li>يعتمد حجم العيّنة المطلوب على النسبة الأساسية وتباينها.</li>
<li>الآثار الأصغر تتطلب عيّنات أكبر لاكتشافها، والقوة الدقيقة قد تختلف عن القيمة المخططة بالتقريب.</li>
<li>تعتمد استطلاعات الرأي واختبارات A/B كثيرًا على حسابات حجم العيّنة للنسب.</li>
<li>التصميم الفعّال يوازن بين الأهداف الإحصائية والقيود العملية.</li>
</ul>
</div>

<div class="lesson-nav">
<a class="btn btn-outline" href="/ar/inference/power-sample-size/sample-size-for-mean/">→ السابق: حجم العيّنة لتقدير المتوسط واختباره</a>
<a class="btn" href="/ar/inference/power-sample-size/precision-vs-detectability/">التالي: الدقة مقابل قابلية الكشف ←</a>
</div>
</div></section>
