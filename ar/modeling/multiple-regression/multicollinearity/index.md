---
layout: default
title: "التعددية الخطية في الانحدار"
description: "درس عربي في التعددية الخطية: لماذا تضعف المتنبئات المتداخلة استقرار المعاملات، وعامل تضخم التباين VIF، وانحدار ريدج، مع مستكشفين تفاعليين."
permalink: /ar/modeling/multiple-regression/multicollinearity/
lang: ar
sidebar: false
learning_resource: true
translation_pair: mr-multicollinearity
math: true
---
<section class="hero hero-section"><div class="hero-card">
<div class="badge-row"><span class="badge">النمذجة</span><span class="badge">الوحدة 3</span><span class="badge">الانحدار المتعدد</span><span class="badge">التعددية الخطية</span></div>
<h1>التعددية الخطية</h1>
{% include lab-noscript.html %}
<p class="lead">لا تشترط المربعات الصغرى في المتنبئات إلا شرطًا واحدًا: ألا يكون أي متنبئ تركيبة خطية تامة من المتنبئات الأخرى.</p>
<p class="lead">وحين تقترب المتنبئات من تركيبة كهذه تظل ملاءمة النموذج ممكنة، لكن الفصل بين آثارها يصبح صعبًا. وتُعرف هذه المشكلة بالتعددية الخطية (multicollinearity).</p>
<p><a href="/modeling/multiple-regression/multicollinearity/" lang="en" dir="ltr">English version</a> · <a href="/ar/modeling/multiple-regression/coefficients/">الدرس السابق: المعاملات</a></p>
</div></section>
<section><div class="content-narrow">


<h2>1. ما التعددية الخطية؟</h2>
<p>تحدث التعددية الخطية حين يمكن التنبؤ بأحد المتنبئات تنبؤًا جيدًا من المتنبئات الأخرى بمعادلة خطية. وأبسط حالاتها متنبئان شديدا الارتباط، لكنها قد تشمل ثلاثة متنبئات أو أكثر.</p>
<p>وكلما زاد تداخل المتنبئات صعب على النموذج أن يحدد أي متغير هو المسؤول عن تغيرات النتيجة.</p>
<div class="concept-box"><strong>الفكرة الأساسية:</strong><p>تحدث التعددية الخطية حين تحمل المتنبئات معلومات متداخلة، فتصبح تقديرات المعاملات المنفردة أقل استقرارًا وأصعب تفسيرًا.</p></div>

<h2>2. مثال بسيط</h2>
<p>لنفترض أن نموذجًا يتضمن:</p>
<ul class="bullets">
<li>الطول مقيسًا بالبوصة؛</li>
<li>الطول مقيسًا بالسنتيمتر.</li>
</ul>
<p>هذان المتغيران يحملان المعلومات نفسها تقريبًا.</p>
<p>ولا يستطيع نموذج الانحدار أن يحدد مقدار الأثر الذي ينسبه إلى كل متنبئ. وهذه هي الحالة القصوى، وتسمى التعددية الخطية التامة.</p>

<h2>3. مثال أكثر واقعية</h2>
<p>لنفكر في التنبؤ بالراتب باستعمال:</p>
<ul class="bullets">
<li>العمر؛</li>
<li>سنوات الخبرة العملية.</li>
</ul>
<p>كثيرًا ما يكون هذان المتنبئان شديدي الارتباط لأن الأكبر سنًا يملكون عادةً خبرة أطول.</p>
<p>وقد يسبب هذا التداخل صعوبات في التفسير.</p>

<h2>4. لماذا تحدث التعددية الخطية؟</h2>
<p>التعددية الخطية شائعة لأن كثيرًا من المتغيرات الواقعية مترابطة بطبيعتها.</p>
<p>ومن أمثلتها:</p>
<ul class="bullets">
<li>الدخل والثروة؛</li>
<li>العمر والخبرة؛</li>
<li>القنوات الإعلانية ذات الميزانيات المشتركة؛</li>
<li>مساحة المنزل وعدد غرف النوم.</li>
</ul>
<p>وكثيرًا ما يتعذر تجنب العلاقات القوية بين المتنبئات.</p>

<h2>5. المشكلة الجوهرية</h2>
<p>يقدّر الانحدار المعاملات بفصل الإسهام الخاص بكل متنبئ.</p>
<p>وحين تتداخل المتنبئات بشدة يصعب تحديد هذه الإسهامات الخاصة.</p>
<p>فيبدأ النموذج بالتعثر في نسبة الأثر إلى مصدره.</p>
<div class="concept-box"><strong>فكرة رئيسة:</strong><p>لا تجعل التعددية الخطية التنبؤ مستحيلًا، لكنها تجعل تفسير المعاملات أصعب.</p></div>

<h2>6. الآثار في المعاملات</h2>
<p>قد تؤدي التعددية الخطية الشديدة إلى:</p>
<ul class="bullets">
<li>تقديرات غير مستقرة للمعاملات؛</li>
<li>إشارات غير متوقعة للمعاملات؛</li>
<li>أخطاء معيارية كبيرة؛</li>
<li>فترات ثقة واسعة.</li>
</ul>
<p>وقد تسبب تغيرات صغيرة في البيانات تغيرات كبيرة في تقديرات المعاملات.</p>

<h2>7. مثال على عدم الاستقرار</h2>
<p>تخيّل متنبئين يكادان يتطابقان.</p>
<p>يبقى المعاملان الحقيقيان كما هما، لكن تقديريهما يتغيران من عيّنة إلى أخرى. فقد تعطي عيّنة:</p>
<div class="example-box"><p dir="ltr" style="text-align:right">b₁ = 10, b₂ = 2</p></div>
<p>وقد تعطي عيّنة أخرى:</p>
<div class="example-box"><p dir="ltr" style="text-align:right">b₁ = 4, b₂ = 8</p></div>
<p>ومع أن التنبؤات الإجمالية تبقى متشابهة، يتغير المعاملان تغيرًا كبيرًا.</p>

<h2>8. التنبؤ مقابل التفسير</h2>
<p>من الفروق المهمة أن التعددية الخطية تؤثر في التفسير أكثر من تأثيرها في التنبؤ.</p>
<div class="table-wrap" tabindex="0" role="region" aria-label="أثر التعددية الخطية في التنبؤ والمعاملات والتفسير">
<table style="display:table;min-width:0;white-space:normal">
<caption>آثار التعددية الخطية في التنبؤ وفي التفسير</caption>
<thead><tr><th scope="col">الجانب</th><th scope="col">أثر التعددية الخطية</th></tr></thead>
<tbody>
<tr><td>دقة التنبؤ</td><td>تأثر طفيف في الغالب</td></tr>
<tr><td>استقرار المعاملات</td><td>قد يتأثر بشدة</td></tr>
<tr><td>قابلية التفسير</td><td>تقل في الغالب</td></tr>
</tbody>
</table>
</div>
<p>قد يتنبأ النموذج جيدًا حتى حين لا يكون تفسير معاملاته موثوقًا.</p>
<p>ولا يصح ذلك إلا للمشاهدات الجديدة التي تتبع النمط نفسه بين المتنبئات. خذ متنبئين معياريين ارتباطهما 0.95. إن الخطأ المعياري لجزء الميل من التنبؤ، أي <span dir="ltr" style="white-space:nowrap">b₁x₁ + b₂x₂</span>، أكبر بمقدار 6.2 مرة عند النقطة <span dir="ltr">(1, −1)</span> منه عند <span dir="ltr">(1, 1)</span>، لأن البيانات تكاد تخلو من حالات يكون فيها أحد المتنبئين مرتفعًا والآخر منخفضًا.</p>

<h2>9. التعددية الخطية التامة</h2>
<p>تحدث الحالة القصوى حين يكون أحد المتنبئات تركيبة خطية تامة من المتنبئات الأخرى، وربما من عدة متنبئات معًا.</p>
<p>ومن أمثلتها:</p>
<ul class="bullets">
<li>إدخال الطول بالبوصة وبالسنتيمتر معًا؛</li>
<li>إدخال الدرجة الكلية وجميع مكوناتها في الوقت نفسه.</li>
</ul>
<p>وفي هذه الحالات لا يستطيع نموذج الانحدار تقدير معاملات وحيدة.</p>

<h2>10. كشف التعددية الخطية</h2>
<p>كثيرًا ما يبحث المحلل عن علامات تحذير مثل:</p>
<ul class="bullets">
<li>ارتباطات قوية بين المتنبئات؛</li>
<li>إشارات غير متوقعة للمعاملات؛</li>
<li>أخطاء معيارية كبيرة؛</li>
<li>تقديرات غير مستقرة للمعاملات.</li>
</ul>
<p>وتوحي هذه القرائن بتداخل كبير بين المتنبئات.</p>
<p>وقد لا تكشف الارتباطات الثنائية المشكلة. لنفترض أن X₁ وX₂ وX₃ غير مترابطة وتباين كل منها 1، وأن <span dir="ltr" style="white-space:nowrap">X₄ = X₁ + X₂ + X₃</span> مضافًا إليه ضجيج مستقل تباينه 0.1. لا يتجاوز أي ارتباط بين متنبئين 0.57. ومع ذلك فإن VIF، المعرَّف أدناه، يساوي 11 لكل من X₁ وX₂ وX₃، ويساوي 31 لـ X₄.</p>

<h2>11. عامل تضخم التباين (VIF)</h2>
<section class="example-box" id="esa-vif-lab" aria-labelledby="esa-vif-title" style="min-width:0;overflow-wrap:anywhere">
<h2 id="esa-vif-title">مستكشف تفاعلي للتعددية الخطية وVIF</h2>
<p>هذا <strong>تصميم نظري بمتنبئين</strong>، لا بيانات ملائَمة. نفترض حدًا ثابتًا، و50 مشاهدة، ومجموع مربعات ممركزًا للمتنبئ <span dir="ltr">Sxx₁ = 40</span>، وتباين أخطاء ثابتًا <span dir="ltr">σ² = 4</span>، وارتباطًا بين المتنبئين قدره ρ. وتبقى الكميات كلها ثابتة ما عدا ρ.</p>
<p>تحت هذه الافتراضات <span dir="ltr">VIF₁ = 1/(1 − ρ²)</span>، والخطأ المعياري لمعامل المربعات الصغرى للمتنبئ 1 هو <span dir="ltr">σ/√[Sxx₁(1 − ρ²)]</span>. ويعزل هذا أثر تضخم التباين وحده، ولا يُظهر تحسن التنبؤات خارج العيّنة أو تراجعها.</p>
<label for="esa-vif-rho">الارتباط بين X₁ وX₂:
<output id="esa-vif-correlation">0.00</output>
</label>
<input id="esa-vif-rho" type="range" min="-1" max="1" step="0.01" value="0"
style="width:100%;max-width:540px;display:block;margin:0;box-sizing:border-box" aria-describedby="esa-vif-instructions">
<p class="muted-mini" id="esa-vif-instructions">استعمل مفتاحي السهمين الأيمن والأيسر لتغيير الارتباط. والطرفان <span dir="ltr">−1</span> و<span dir="ltr">+1</span> يمثلان التعددية الخطية التامة.</p>
<svg id="esa-vif-figure" role="img" aria-label="VIF النظري مقابل الارتباط بين المتنبئين"
viewBox="0 0 500 220" style="max-width:590px;width:100%;height:auto;display:block">
<line x1="45" y1="176" x2="470" y2="176" stroke="currentColor"></line>
<line x1="45" y1="18" x2="45" y2="176" stroke="currentColor"></line>
<text x="250" y="213" text-anchor="middle" fill="currentColor" font-size="13">الارتباط ρ (من −1 إلى 1)</text>
<text x="48" y="15" fill="currentColor" font-size="12">VIF (مقتطع عند 20)</text>
<text x="45" y="193" fill="currentColor" font-size="12">−1</text>
<text x="257" y="193" fill="currentColor" font-size="12">0</text>
<text x="470" y="193" text-anchor="end" fill="currentColor" font-size="12">1</text>
<path id="esa-vif-curve" fill="none" stroke="#0d9488" stroke-width="2.4"></path>
<line id="esa-vif-guide" x1="257.5" x2="257.5" y1="176" y2="168"
stroke="#b45309" stroke-width="2" stroke-dasharray="4 3"></line>
<circle id="esa-vif-dot" cx="257.5" cy="168" r="5" fill="#b45309"></circle>
</svg>
<div role="status" aria-live="polite" aria-atomic="true">
<p>VIF₁ = <output id="esa-vif-value">1.0000</output>،
والخطأ المعياري لـ β̂₁ وفق النموذج = <output id="esa-vif-se">0.3162</output>.</p>
<p>ومن دون تعددية خطية يساوي الخطأ المعياري <output id="esa-vif-reference">0.3162</output>.
وعامل تضخم الخطأ المعياري = <output id="esa-vif-factor">1.0000</output>.</p>
<p>هامش 95% توضيحي في النموذج الطبيعي (1.96 × الخطأ المعياري) =
<output id="esa-vif-margin">0.6198</output>.</p>
<p id="esa-vif-message">حين لا يرتبط المتنبئان يساوي VIF واحدًا.</p>
</div>
<button type="button" class="btn btn-outline" id="esa-vif-reset">إعادة ضبط الارتباط</button>
<p class="muted-mini">عند <span dir="ltr">|ρ| = 1</span> تفقد مصفوفة التصميم رتبتها الكاملة، فلا يمكن تقدير معاملي المربعات الصغرى تقديرًا وحيدًا. وحين <span dir="ltr">|ρ| &lt; 1</span> يعني VIF الأكبر تباينًا أكبر للمعامل بشرط ثبات σ² وSxx₁ وبقية افتراضات التصميم. وأي حد فاصل لـ VIF قاعدة تشخيصية تقريبية، لا اختبار عام لجودة النموذج.</p>
</section>
<script>
(() => {
"use strict";
const root=document.getElementById("esa-vif-lab");
if(!root)return;
const find=s=>root.querySelector("#esa-vif-"+s);
const control=find("rho"),base=2/Math.sqrt(40);
const px=r=>45+(r+1)*425/2;
const py=v=>176-8*Math.min(19,Math.max(0,v-1));
let curve="";
for(let i=1;i<200;i++){
const r=-1+i/100;
curve+=(i===1?"M":" L")+px(r).toFixed(2)+" "+py(1/(1-r*r)).toFixed(2);
}
find("curve").setAttribute("d",curve);
function render(){
const rho=Number(control.value);
const factor=1/Math.sqrt(1-rho*rho);
const vif=factor*factor;
const se=base*factor;
const perfect=Math.abs(rho)===1;
find("correlation").textContent=rho.toFixed(2);
find("value").textContent=perfect?"غير معرَّف (رتبة ناقصة)":vif.toFixed(4);
find("se").textContent=perfect?"غير معرَّف":se.toFixed(4);
find("reference").textContent=base.toFixed(4);
find("factor").textContent=perfect?"غير معرَّف":factor.toFixed(4);
find("margin").textContent=perfect?"غير معرَّف":(1.96*se).toFixed(4);
find("message").textContent=perfect?
"تعددية خطية تامة: لا يمكن تحديد أي من المعاملين منفردًا ولا خطئه المعياري.":
Math.abs(rho)<1e-10?"حين لا يرتبط المتنبئان يساوي VIF واحدًا.":
"في هذا التصميم الثابت يضخّم الارتباط عدم اليقين في المعامل. والهامش توضيحي، وليس فترة ثقة من بيانات ملائَمة.";
const y=perfect?18:py(vif),x=px(rho);
find("guide").setAttribute("x1",x);
find("guide").setAttribute("x2",x);
find("guide").setAttribute("y2",y);
find("dot").setAttribute("cx",x);
find("dot").setAttribute("cy",y);
find("figure").setAttribute("aria-label","منحنى VIF النظري لمتنبئين. الارتباط "+rho.toFixed(2)+
"، وVIF "+(perfect?"غير معرَّف عند التعددية التامة":vif.toFixed(4))+
"، والقيم فوق 20 مقتطعة في الرسم.");
}
control.addEventListener("input",render);
find("reset").addEventListener("click",()=>{control.value="0";render()});
render();
})();
</script>
<p>من أشيع أدوات التشخيص عامل تضخم التباين (VIF).</p>
<p>لأي عدد من المتنبئات، اجعل \(X_j\) متغير النتيجة في انحدار على المتنبئات الأخرى كلها، وسمِّ معامل التحديد الناتج \(R_j^2\). عندئذ:</p>
<div class="esa-math-ltr">
\[\mathrm{VIF}_j=\frac{1}{1-R_j^2}\]
</div>
<p>وVIF هو العامل الذي يكبر به تباين \(b_j\) مقارنةً بما كان سيكون عليه لو لم يرتبط \(X_j\) بالمتنبئات الأخرى. أما الخطأ المعياري فيكبر بالجذر التربيعي: قيمة VIF تساوي 9 تضاعفه ثلاث مرات. ومع متنبئين يكون \(R_j^2=\rho^2\)، ومنه الصيغة المستعملة في المستكشف.</p>
<p>وتدل قيم VIF الأكبر عمومًا على تعددية خطية أشد.</p>

<h2>12. التعامل مع التعددية الخطية</h2>
<p>توجد عدة طرائق لتخفيف مشكلات التعددية الخطية:</p>
<ul class="bullets">
<li>حذف المتنبئات المكررة؛</li>
<li>دمج المتغيرات المترابطة؛</li>
<li>جمع بيانات أكثر؛</li>
<li>استعمال طريقة تقليص مثل انحدار ريدج.</li>
</ul>
<p>ويعتمد الحل الأفضل على هدف التحليل. وحذف متنبئ ينتمي إلى النموذج يستبدل بالتباين تحيزًا، فليس إصلاحًا بلا ثمن.</p>

<h2>13. انحدار ريدج: قبول قدر من التحيز</h2>
<p>يضيف انحدار ريدج ثابتًا موجبًا k إلى قطر X′X قبل حساب المعاملات (Hoerl and Kennard, 1970):</p>
<div class="esa-math-ltr">
\[b(k)=(X^\top X+kI)^{-1}X^\top y\]
</div>
<p>يقلّص هذا التقديرات فتصبح متحيزة، لكن تباينها ينخفض. وقد أثبت هورل وكينارد أن قيمة ما k &gt; 0 تعطي دائمًا مجموع متوسط مربع خطأ (MSE = التباين + مربع التحيز) أصغر من المربعات الصغرى. والمشكلة أن أفضل k تعتمد على المعاملات وتباين الأخطاء، وهي غير معروفة.</p>
<div class="concept-box" id="esa-ridge-lab" data-locale="ar" aria-labelledby="esa-ridge-title" style="min-width:0;overflow-wrap:anywhere">
<h3 id="esa-ridge-title">مستكشف تفاعلي: ريدج مقابل المربعات الصغرى</h3>
<p>متنبئان ارتباطهما ρ، ممركزان ومحوَّلان إلى طول يساوي الوحدة، وy ممركز أيضًا. تختار المعاملين الحقيقيين والانحراف المعياري للأخطاء σ وثابت ريدج k. يعرض الجدول القيم الدقيقة، ويتحقق صفه الأخير من MSE باستعمال 2,000 عيّنة محاكاة.</p>
<div style="display:flex;flex-wrap:wrap;gap:1rem;align-items:end">
<label style="flex:1 1 110px">الارتباط ρ
<input id="esa-ridge-rho" type="number" min="-0.99" max="0.99" step="0.01" value="0.95" dir="ltr" style="width:100%;max-width:130px"></label>
<label style="flex:1 1 110px">β₁ الحقيقي
<input id="esa-ridge-b1" type="number" min="-10" max="10" step="0.5" value="3" dir="ltr" style="width:100%;max-width:130px"></label>
<label style="flex:1 1 110px">β₂ الحقيقي
<input id="esa-ridge-b2" type="number" min="-10" max="10" step="0.5" value="2" dir="ltr" style="width:100%;max-width:130px"></label>
<label style="flex:1 1 110px">الانحراف المعياري للأخطاء σ
<input id="esa-ridge-sigma" type="number" min="0.1" max="5" step="0.1" value="1" dir="ltr" style="width:100%;max-width:130px"></label>
<label style="flex:1 1 110px">البذرة
<input id="esa-ridge-seed" type="number" min="1" max="999999" step="1" value="119" dir="ltr" style="width:100%;max-width:130px"></label>
<label style="flex:1 1 100%">ثابت ريدج k: <output id="esa-ridge-kvalue" for="esa-ridge-k">0.10</output>
<input id="esa-ridge-k" type="range" min="0" max="1" step="0.01" value="0.1" style="display:block;width:100%;max-width:420px;margin:0;box-sizing:border-box"></label>
<button type="button" class="btn" id="esa-ridge-new">بذرة جديدة</button>
<button type="button" class="btn btn-outline" id="esa-ridge-reset">إعادة الضبط</button>
</div>
<p id="esa-ridge-status" role="status" aria-live="polite"></p>
<div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="النتائج الدقيقة للمربعات الصغرى وريدج">
<table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
<caption>التحيز والتباين مجموعين على المعاملين</caption>
<thead><tr><th scope="col">الكمية</th><th scope="col">المربعات الصغرى</th><th scope="col">ريدج</th></tr></thead>
<tbody id="esa-ridge-table" dir="ltr"></tbody>
</table>
</div>
<figure style="margin:0;max-width:420px">
<svg id="esa-ridge-chart" viewBox="0 0 360 230" role="img" aria-label="مربع التحيز ومجموع التباين ومتوسط مربع الخطأ مقابل k" style="width:100%;height:auto"></svg>
<figcaption>الخط المتصل: MSE. الخط الأزرق المتقطع: مجموع التباين. الخط البرتقالي المنقّط: مربع التحيز. النقطة الحمراء عند قيمة k التي اخترتها، والمثلث الأخضر عند أفضل k. وقد تُقتطع من الأعلى القيم الكبيرة قرب <span dir="ltr" style="white-space:nowrap">k = 0</span>.</figcaption>
</figure>
<p><strong>الإعدادات الافتراضية</strong> (<span dir="ltr" style="white-space:nowrap">ρ = 0.95</span>، و<span dir="ltr">β = (3, 2)</span>، و<span dir="ltr" style="white-space:nowrap">σ = 1</span>، و<span dir="ltr" style="white-space:nowrap">k = 0.10</span>): ينخفض MSE من 20.513 إلى 2.938. ويهبط التباين من 20.513 إلى 2.686 مقابل مربع تحيز قدره 0.252. وأفضل قيمة ممكنة لـ k هي 0.367، وعندها MSE يساوي 1.352.</p>
<p><strong>وقد يكون ريدج أسوأ.</strong> اجعل <span dir="ltr">β = (3, −3)</span> و<span dir="ltr" style="white-space:nowrap">σ = 0.5</span> مع بقاء <span dir="ltr" style="white-space:nowrap">k = 0.10</span>. يرتفع MSE من 5.128 إلى 8.672، لأن ريدج يقلّص أكثر ما يقلّص في الاتجاه الذي يقع فيه الأثر الحقيقي بالضبط. وأفضل k هنا نحو 0.014 فقط، وعندها MSE يساوي 4.039.</p>
</div>
<script src="/js/ridge-lab.js" defer></script>
<h3>استعمال ريدج في الممارسة</h3>
<ul class="bullets">
<li>مركِز المتنبئات ووحّد مقاييسها أولًا، فالجزاء يعتمد على وحداتها؛</li>
<li>اختر k من البيانات، بالتحقق المتقاطع مثلًا. ولا تنطبق الضمانة السابقة على k المقدَّر؛</li>
<li>لا تحسب اختبارات t المعتادة ولا فترات الثقة المعتادة من تقديرات ريدج، فهي تهمل التحيز؛</li>
<li>تحقق من تعريف الجزاء في برنامجك. فعلى سبيل المثال لا توحّد Ridge في scikit-learn مقاييس المتنبئات نيابةً عنك.</li>
</ul>
<p><small>المرجع: <span dir="ltr">Hoerl, A. E., &amp; Kennard, R. W. (1970). Ridge regression: Biased estimation for nonorthogonal problems. <em>Technometrics</em>, 12(1), 55–67.</span></small></p>

<h2>14. متى تكون التعددية الخطية مقبولة؟</h2>
<p>لا تحتاج كل حالة تعددية خطية إلى معالجة.</p>
<p>فإذا كان التنبؤ هو الهدف الأول وكانت الحالات الجديدة شبيهة بالقديمة فقد تكون مقبولة. وهي غير ضارة أيضًا حين تقتصر على متغيرات ضبط لا تفسّر معاملاتها.</p>
<p>أما إذا كان تفسير المعاملات هو الهدف الأول فيلزم حذر أكبر.</p>

<h2>15. اعتقاد خاطئ شائع</h2>
<p>يظن كثير من الطلاب أن التعددية الخطية تُبطل نموذج الانحدار.</p>
<p>وليس ذلك صحيحًا بالضرورة.</p>
<p>فقد يظل النموذج يقدم تنبؤات ورؤى مفيدة.</p>
<p>والسؤال الأهم هو هل يمكن تفسير المعاملات تفسيرًا موثوقًا.</p>
<div class="concept-box"><strong>تمييز مهم:</strong><p>تؤثر التعددية الخطية أساسًا في المعاملات المنفردة. أما التنبؤات فتتضرر أقل بكثير ما دامت المشاهدات الجديدة تحافظ على العلاقات نفسها بين المتنبئات.</p></div>

<h2>16. التعددية الخطية والآثار المعدَّلة</h2>
<p>يحاول الانحدار المتعدد تقدير الآثار المعدَّلة بفصل تأثير المتنبئات بعضها عن بعض.</p>
<p>وتجعل التعددية الخطية هذا الفصل أصعب لأن المتنبئات تحمل معلومات متداخلة.</p>
<p>وكلما زاد التداخل صعب عزل الآثار المنفردة.</p>

<h2>17. الصورة الأشمل</h2>
<p>يفصل الانحدار المتعدد الآثار على أفضل وجه حين تقدم المتنبئات معلومات متمايزة.</p>
<p>وحين تصبح المتنبئات شديدة الارتباط تصبح تقديرات المعاملات أقل استقرارًا وأصعب تفسيرًا.</p>
<p>وفهم التعددية الخطية يساعد المحلل على تقييم هل يمكن الوثوق بتقديرات المعاملات وتفسيرها تفسيرًا ذا معنى.</p>
<div class="concept-box"><strong>الرسالة الأساسية:</strong><p>تحدث التعددية الخطية حين يكاد أحد المتنبئات يكون تركيبة خطية من المتنبئات الأخرى. وهي تؤثر أساسًا في استقرار المعاملات وتفسيرها، فيصعب تحديد الإسهام الخاص بكل متنبئ.</p></div>

<h2>18. ما التالي؟</h2>
<p>كانت المتنبئات حتى الآن متغيرات عددية كلها.</p>
<p>غير أن كثيرًا من المتنبئات المهمة فئوية، مثل الجنس والمنطقة ومجموعة المعالجة ونوع المنتج.</p>
<p>ويقدّم الدرس التالي المتغيرات الصورية، ويشرح كيف تدخل المعلومات الفئوية في نماذج الانحدار.</p>

<div class="summary-box">
<h2>خلاصات الدرس</h2>
<ul class="bullets">
<li>تحدث التعددية الخطية حين يكاد أحد المتنبئات يكون تركيبة خطية من المتنبئات الأخرى؛</li>
<li>يجعل تداخل المتنبئات عزل الآثار المنفردة أصعب؛</li>
<li>قد تنتج التعددية الخطية تقديرات غير مستقرة للمعاملات؛</li>
<li>الأخطاء المعيارية الكبيرة عرض شائع لها؛</li>
<li>تمنع التعددية الخطية التامة تقدير المعاملات؛</li>
<li>يكشف VIF تداخلًا بين عدة متنبئات قد لا تكشفه الارتباطات الثنائية؛</li>
<li>قد يبقى التنبؤ دقيقًا حتى حين يصعب التفسير؛</li>
<li>تضيع هذه الدقة حين تخالف البيانات الجديدة النمط القائم بين المتنبئات؛</li>
<li>يقبل انحدار ريدج بعض التحيز مقابل تباين أقل، لكن أفضل k غير معروفة في الممارسة.</li>
</ul>
</div>

<div class="lesson-nav">
<a class="btn btn-outline" href="/ar/modeling/multiple-regression/coefficients/">→ السابق: المعاملات</a>
<a class="btn" href="/ar/modeling/multiple-regression/dummy-variables/">التالي: المتغيرات الصورية ←</a>
</div>
</div></section>
