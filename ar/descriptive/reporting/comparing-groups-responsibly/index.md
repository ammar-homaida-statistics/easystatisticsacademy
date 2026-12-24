---
layout: default
title: "مقارنة المجموعات بمسؤولية"
description: "كيف تقارن بين المجموعات بعدل: المركز والتشتت وحجم العيّنة معًا، والفروق المطلقة والنسبية، والمعدلات الخام والمعيارية، مع مختبر تفاعلي."
permalink: /ar/descriptive/reporting/comparing-groups-responsibly/
lang: ar
sidebar: false
learning_resource: true
translation_pair: rep-comparing-groups-responsibly
math: true
---
<section class="hero hero-section"><div class="hero-card">
<div class="badge-row"><span class="badge">الإحصاء الوصفي</span><span class="badge">الوحدة 7</span><span class="badge">إعداد التقارير</span><span class="badge">المقارنة</span></div>
<h1>مقارنة المجموعات بمسؤولية</h1>
{% include lab-noscript.html %}
<p class="lead">مقارنة المجموعات من أكثر المهام الإحصائية شيوعًا، ومن أسهلها وقوعًا في الخطأ.</p>
<p class="lead">قد تختلف مجموعتان بسبب ما تريد دراسته، أو بسبب اختلاف تركيبهما. يبيّن هذا الدرس كيف توضح للقارئ أيّ الأمرين هو السبب.</p>
<p><a href="/descriptive/reporting/comparing-groups-responsibly/" lang="en" dir="ltr">English version</a> · <a href="/ar/descriptive/reporting/reporting-graphs-properly/">الدرس السابق: عرض الرسوم عرضًا صحيحًا</a></p>
</div></section>
<section>
<div class="content-narrow">
<h2>قارن المتشابه بالمتشابه</h2>
<p>قبل أن تقارن بين مجموعتين تحقق من أربعة أمور:</p>
<ul class="bullets">
<li>هل عُرّف المتغير وقيس بالطريقة نفسها في المجموعتين؟</li>
<li>هل تغطي الأرقام الفترة نفسها؟</li>
<li>هل تستخدم المعدلات أو النسب المئوية النوع نفسه من المقام؟</li>
<li>هل المجموعتان متشابهتان في التركيب، في العمر مثلًا؟</li>
</ul>
<div class="concept-box"><strong>الفكرة الأساسية:</strong><p>المقارنة العادلة تغيّر شيئًا واحدًا في كل مرة. إذا اختلفت المجموعتان أيضًا في شيء آخر مهم فاذكره أو عدّل النتائج بحسبه.</p>
</div>
<h2>اذكر المركز والتشتت وحجم العيّنة معًا</h2>
<p>أجرى صفّان الاختبار نفسه:</p>
<div class="table-wrap" tabindex="0" role="region" aria-label="المتوسط والانحراف المعياري وحجم صفّين">
<table style="display:table;min-width:0;white-space:normal">
<caption>درجات اختبار صفّين</caption>
<thead><tr><th scope="col">الصف</th><th scope="col"><span dir="ltr" style="white-space:nowrap">n</span></th><th scope="col">المتوسط</th><th scope="col">الانحراف المعياري</th></tr></thead>
<tbody>
<tr><th scope="row">أ</th><td><span dir="ltr">40</span></td><td><span dir="ltr">80</span></td><td><span dir="ltr">12</span></td></tr>
<tr><th scope="row">ب</th><td><span dir="ltr">40</span></td><td><span dir="ltr">75</span></td><td><span dir="ltr">6</span></td></tr>
</tbody>
</table>
</div>
<p>متوسط الصف أ أعلى بمقدار 5 نقاط. لكن المتوسطين وحدهما يخفيان حقيقتين:</p>
<ul class="bullets">
<li><strong>يتداخل الصفّان كثيرًا.</strong> إذا كانت الدرجات طبيعية التوزيع تقريبًا، فإن طالبًا عشوائيًا من أ يتفوق على طالب عشوائي من ب في نحو 65% فقط من الأزواج.</li>
<li><strong>في الصف أ أيضًا درجات منخفضة أكثر.</strong> تحت الافتراض نفسه يحصل نحو 4.8% من الصف أ على أقل من 60، مقابل 0.6% فقط من الصف ب.</li>
</ul>
<div class="example-box">
<p><strong>ضعيف:</strong> «كان أداء الصف أ أفضل من أداء الصف ب.»</p>
<p><strong>أفضل:</strong> «كان متوسط درجات الصف أ أعلى من متوسط الصف ب (80 مقابل 75 نقطة، <span dir="ltr" style="white-space:nowrap">n = 40</span> لكل منهما)، لكن تشتت درجاته كان ضعف تشتت الصف ب (الانحراف المعياري 12 مقابل 6).»</p>
</div>
<h2>افحص الشكل قبل اختيار الملخص</h2>
<p>استخدم الملخص نفسه للمجموعتين. إذا كانت إحداهما شديدة الالتواء أو فيها قيم متطرفة فاذكر الوسيط والمدى الربيعي لكلتيهما، أو المتوسط والوسيط معًا. المتوسط ليس خاطئًا في البيانات الملتوية، لكنه يجيب عن سؤال يخص المجاميع لا الشخص المعتاد. وتُظهر المخططات الصندوقية المتجاورة على محور واحد المركز والتشتت والقيم الشاذة دفعة واحدة.</p>
<h2>اذكر الفروق المطلقة والنسبية</h2>
<p>لنفترض أن مضاعفة تحدث لدى 2 من كل 1,000 مريض مع العلاج <span dir="ltr" style="white-space:nowrap">X</span> ولدى 3 من كل 1,000 مع العلاج <span dir="ltr" style="white-space:nowrap">Y</span>.</p>
<ul class="bullets">
<li><strong>الفرق المطلق:</strong> حالة إضافية واحدة (1) لكل 1,000 مريض.</li>
<li><strong>الفرق النسبي:</strong> <span dir="ltr" style="white-space:nowrap">3 / 2 = 1.5</span>، أي أن المعدل أعلى بنسبة 50%.</li>
</ul>
<p>العبارتان صحيحتان. لكن «أعلى بنسبة 50%» وحدها تبدو مقلقة وتخفي مدى ندرة الحدث. اذكر الاثنين مع المعدلين نفسيهما. وميّز بين النسبة المئوية والنقاط المئوية: الارتفاع من 20% إلى 25% يساوي 5 نقاط مئوية، أو 25% بالقياس النسبي.</p>
<h2>الأعداد ليست معدلات</h2>
<p>سجّلت المنطقة أ في سنة واحدة 72 حالة من مرض ما، وسجّلت المنطقة ب 128 حالة. في كل منطقة 10,000 شخص، فالمعدلان الخامان 7.2 و12.8 لكل 1,000. عندما يتساوى عدد السكان تتفق الأعداد والمعدلات. وعندما لا يتساوى لا تصح المقارنة إلا بالمعدلات.</p>
<p>تبدو المنطقة ب أسوأ. لنقسم الآن المنطقتين بحسب العمر:</p>
<div class="table-wrap" tabindex="0" role="region" aria-label="الأشخاص والحالات والمعدلات لكل 1,000 في منطقتين بحسب العمر">
<table style="display:table;min-width:0;white-space:normal">
<caption>الحالات / الأشخاص (المعدل لكل 1,000)</caption>
<thead><tr><th scope="col">العمر</th><th scope="col">المنطقة أ</th><th scope="col">المنطقة ب</th></tr></thead>
<tbody>
<tr><th scope="row">أقل من 65</th><td><span dir="ltr">24 / 8,000 (3.0)</span></td><td><span dir="ltr">8 / 4,000 (2.0)</span></td></tr>
<tr><th scope="row">65 فأكثر</th><td><span dir="ltr">48 / 2,000 (24.0)</span></td><td><span dir="ltr">120 / 6,000 (20.0)</span></td></tr>
<tr><th scope="row">جميع الأعمار</th><td><span dir="ltr">72 / 10,000 (7.2)</span></td><td><span dir="ltr">128 / 10,000 (12.8)</span></td></tr>
</tbody>
</table>
</div>
<p>المعدل أعلى في المنطقة أ في الفئتين العمريتين <strong>كلتيهما</strong>. والمعدل الخام أعلى في المنطقة ب فقط لأن 60% من سكانها في سن 65 فأكثر، مقابل 20% في المنطقة أ، والمرض أكثر شيوعًا بكثير في هذا العمر. هذا الانعكاس مثال على مفارقة سيمبسون.</p>
<h2>المعدلات المعيارية</h2>
<p>يسأل التقييس المباشر: كم سيكون كل معدل لو كان للمنطقتين التركيب العمري نفسه؟ اختر مجتمعًا معياريًا واحدًا، ورجّح المعدلات الخاصة بكل عمر بحصص هذا المجتمع. المعدل المعياري يساوي:</p>
<div class="esa-math-ltr">\[
\sum_g w_g\, r_g
\]</div>
<p>هنا <span dir="ltr" style="white-space:nowrap">r<sub>g</sub></span> هو المعدل في الفئة العمرية <span dir="ltr" style="white-space:nowrap">g</span>، و<span dir="ltr" style="white-space:nowrap">w<sub>g</sub></span> هي حصة تلك الفئة في المجتمع المعياري. إذا كانت المنطقتان معًا هما المعيار، فإن 60% أقل من 65 و40% في سن 65 فأكثر:</p>
<ul class="bullets">
<li>المنطقة أ: <span dir="ltr" style="white-space:nowrap">0.6 × 3 + 0.4 × 24 = 11.4</span> لكل 1,000</li>
<li>المنطقة ب: <span dir="ltr" style="white-space:nowrap">0.6 × 2 + 0.4 × 20 = 9.2</span> لكل 1,000</li>
</ul>
<p>أصبحت المنطقة أ الآن أعلى، بما يتفق مع الفئتين العمريتين. وهناك ثلاثة حدود مهمة:</p>
<ul class="bullets">
<li>المعدل المعياري عدد مصطنع. استخدمه لمقارنة المجموعات، لا لذكر عدد الحالات في المنطقة.</li>
<li>تعتمد قيمته على المعيار، لذلك اذكر المجتمع المعياري دائمًا.</li>
<li>يعدّل فقط بحسب المتغيرات التي استخدمتها. وقد تظل المنطقتان مختلفتين في أمور أخرى.</li>
</ul>
<div class="concept-box" id="esa-rates-lab" data-locale="ar" aria-labelledby="esa-rates-title" style="min-width:0;overflow-wrap:anywhere">
<h3 id="esa-rates-title">مستكشف تفاعلي: المعدلات الخام والمعيارية</h3>
<p>غيّر الأعداد أو المجتمع المعياري. جميع المعدلات لكل 1,000 شخص.</p>
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(230px,100%),1fr));gap:1rem">
<fieldset style="min-width:0;margin:0"><legend>المنطقة أ</legend>
<label style="display:block;margin:.4rem 0">الأشخاص دون 65<input dir="ltr" id="esa-rates-a-yn" type="number" min="1" max="1000000" step="1" value="8000" style="display:block;width:100%;max-width:150px"></label>
<label style="display:block;margin:.4rem 0">الحالات دون 65<input dir="ltr" id="esa-rates-a-yc" type="number" min="0" max="1000000" step="1" value="24" style="display:block;width:100%;max-width:150px"></label>
<label style="display:block;margin:.4rem 0">الأشخاص في سن 65 فأكثر<input dir="ltr" id="esa-rates-a-on" type="number" min="1" max="1000000" step="1" value="2000" style="display:block;width:100%;max-width:150px"></label>
<label style="display:block;margin:.4rem 0">الحالات في سن 65 فأكثر<input dir="ltr" id="esa-rates-a-oc" type="number" min="0" max="1000000" step="1" value="48" style="display:block;width:100%;max-width:150px"></label>
</fieldset>
<fieldset style="min-width:0;margin:0"><legend>المنطقة ب</legend>
<label style="display:block;margin:.4rem 0">الأشخاص دون 65<input dir="ltr" id="esa-rates-b-yn" type="number" min="1" max="1000000" step="1" value="4000" style="display:block;width:100%;max-width:150px"></label>
<label style="display:block;margin:.4rem 0">الحالات دون 65<input dir="ltr" id="esa-rates-b-yc" type="number" min="0" max="1000000" step="1" value="8" style="display:block;width:100%;max-width:150px"></label>
<label style="display:block;margin:.4rem 0">الأشخاص في سن 65 فأكثر<input dir="ltr" id="esa-rates-b-on" type="number" min="1" max="1000000" step="1" value="6000" style="display:block;width:100%;max-width:150px"></label>
<label style="display:block;margin:.4rem 0">الحالات في سن 65 فأكثر<input dir="ltr" id="esa-rates-b-oc" type="number" min="0" max="1000000" step="1" value="120" style="display:block;width:100%;max-width:150px"></label>
</fieldset>
</div>
<div style="display:flex;flex-wrap:wrap;gap:1rem;align-items:end;margin-top:1rem">
<label style="flex:1 1 200px">حصة من هم في سن 65 فأكثر في المجتمع المعياري (%)<input dir="ltr" id="esa-rates-share" type="number" min="0" max="100" step="5" value="40" style="width:100%;max-width:130px"></label>
<button type="button" class="btn" id="esa-rates-cross">حمّل معدلات متقاطعة</button>
<button type="button" class="btn btn-outline" id="esa-rates-reset">إعادة الضبط</button>
</div>
<p id="esa-rates-status" role="status" aria-live="polite"></p>
<div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="المعدلات لكل 1,000 شخص في المنطقتين">
<table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
<caption>المعدلات لكل 1,000 شخص</caption>
<thead><tr><th scope="col">المعدل</th><th scope="col">المنطقة أ</th><th scope="col">المنطقة ب</th></tr></thead>
<tbody id="esa-rates-table"></tbody>
</table>
</div>
<figure style="margin:0;max-width:420px">
<svg id="esa-rates-chart" viewBox="0 0 360 230" role="img" aria-label="المعدل المعياري في المنطقتين بحسب حصة كبار السن" style="width:100%;height:auto"></svg>
<figcaption>الخط الأزرق المتصل: المنطقة أ. الخط البرتقالي المتقطع: المنطقة ب. النقاط: المعدلات المعيارية عند الحصة التي اخترتها. المربعات: المعدلات الخام، كل منها عند حصة كبار السن في منطقته.</figcaption>
</figure>
<p><strong>جرّب:</strong></p>
<ul class="bullets">
<li>غيّر الحصة من 40 إلى 10 ثم إلى 90. تتغير المعدلات كثيرًا، لكن المنطقة أ تبقى أعلى لأنها أعلى في الفئتين العمريتين.</li>
<li>حمّل المعدلات المتقاطعة. تصبح المنطقة أ أعلى دون سن 65 وأقل من سن 65 فأكثر، فيتقاطع الخطان ويحدد اختيار المعيار الترتيب. في هذه الحالة اذكر المعدلات الخاصة بكل عمر.</li>
</ul>
</div>
<script src="/js/rate-standardization-lab.js" defer></script>
<h2>المجموعات الصغيرة أكثر تقلبًا</h2>
<p>تتغير النسبة المئوية في مجموعة صغيرة كثيرًا بالمصادفة. إذا كان المعدل الحقيقي 10%، فإن عيّنات من 20 شخصًا تعطي خطأً معياريًا قدره 6.7 نقطة مئوية، وتعطي عيّنات من 2,000 شخص 0.67. لذلك تعود أعلى المعدلات وأدناها في أي ترتيب غالبًا إلى أصغر المجموعات. اعرض أحجام المجموعات، وكن حذرًا مع الترتيبات.</p>
<h2>اختر كلمات تناسب الدليل</h2>
<div class="table-wrap" tabindex="0" role="region" aria-label="صياغات ينبغي تجنبها وصياغات أفضل">
<table style="display:table;min-width:0;white-space:normal">
<caption>صياغة المقارنات بين المجموعات</caption>
<thead><tr><th scope="col">تجنب</th><th scope="col">الأفضل</th></tr></thead>
<tbody>
<tr><td>«أعلى بشكل هائل»</td><td>«أعلى بمقدار 5 نقاط (80 مقابل 75)»</td></tr>
<tr><td>«مختلف بدلالة» دون اختبار</td><td>«مختلف في هذه العيّنة»</td></tr>
<tr><td>«رفع البرنامج الدرجات»</td><td>«كانت الدرجات أعلى في مجموعة البرنامج»</td></tr>
<tr><td>«ضعف الخطر»</td><td>«2 مقابل 1 لكل 1,000»</td></tr>
</tbody>
</table>
</div>
<p>يعتمد كون الفرق كبيرًا على السياق. قد تكون خمس نقاط مهمة في امتحان من 100 نقطة، ولا تعني شيئًا على مقياس تختلف فيه درجات الشخص نفسه عشر نقاط من يوم إلى آخر.</p>
<h2>ارسم المقارنات بأمانة</h2>
<ul class="bullets">
<li>استخدم المحور والمقياس نفسيهما لجميع المجموعات.</li>
<li>ابدأ مخططات الأعمدة من الصفر.</li>
<li>اكتب أحجام المجموعات على الرسم أو في التعليق.</li>
</ul>
<div class="concept-box"><strong>قائمة تحقق قبل نشر المقارنة:</strong><p>التعريف نفسه والفترة نفسها والمقام نفسه. المركز والتشتت و<span dir="ltr" style="white-space:nowrap">n</span> لكل مجموعة. الفرق المطلق والنسبي. فحص التركيب أو تقييسه مع ذكر المعيار. لا كلمات سببية دون تصميم يدعمها.</p>
</div>
<p><small>المرجع: <span dir="ltr">Curtin, L. R., &amp; Klein, R. J. (1995). Direct standardization (age-adjusted death rates). <em>Statistical Notes</em>, no. 6, revised. National Center for Health Statistics.</span></small></p>
<div class="summary-box">
<h2>خلاصة الدرس</h2>
<ul class="bullets">
<li>قارن كميات لها التعريف نفسه والفترة نفسها والمقام نفسه</li>
<li>اذكر المركز والتشتت وحجم العيّنة لكل مجموعة</li>
<li>اذكر الفروق المطلقة والنسبية معًا</li>
<li>يخلط المعدل الخام بين الخطر في كل مجموعة فرعية وتركيب المجموعة</li>
<li>تتيح المعدلات المعيارية مقارنة عادلة، لكنها تعتمد على المعيار المختار</li>
<li>إذا تقاطعت معدلات المجموعات الفرعية فاذكرها منفصلة</li>
<li>لا يُظهر الفرق بين المجموعات سببه</li>
</ul>
</div>
<div class="lesson-nav">
<a class="btn btn-outline" href="/ar/descriptive/reporting/reporting-graphs-properly/">→ السابق: عرض الرسوم عرضًا صحيحًا</a>
<a class="btn" href="/ar/descriptive/reporting/association-not-causation/">التالي: الارتباط ليس سببية ←</a>
</div>
</div>
</section>
