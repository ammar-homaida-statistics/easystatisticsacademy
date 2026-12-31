---
layout: default
title: "المخططات الصندوقية"
seo_title: "المخططات الصندوقية: قراءة الربيعات والقيم الشاذة"
description: "درس عربي في المخططات الصندوقية: ملخص الأعداد الخمسة وطرق حساب الربيعات وسياجات توكي للقيم الشاذة، مع مستكشف تفاعلي."
permalink: /ar/descriptive/visualization/boxplots/
lang: ar
sidebar: false
learning_resource: true
translation_pair: vis-boxplots
---
<section class="hero hero-section"><div class="hero-card">
<div class="badge-row"><span class="badge">الإحصاء الوصفي</span><span class="badge">الوحدة 3</span><span class="badge">التمثيل البياني</span><span class="badge">بيانات عددية</span></div>
<h1>المخططات الصندوقية</h1>
{% include lab-noscript.html %}
<p class="lead">تُظهر المدرّجات التكرارية الشكل العام للتوزيع.</p>
<p class="lead">تقدّم المخططات الصندوقية ملخصًا موجزًا للتوزيع ببضعة أعداد أساسية فقط. وهي مفيدة خصوصًا لمقارنة المجموعات وكشف القيم الشاذة وفهم تشتت البيانات.</p>
<p><a href="/descriptive/visualization/boxplots/" lang="en" dir="ltr">English version</a> · <a href="/ar/descriptive/visualization/density-curves/">الدرس السابق: منحنيات الكثافة</a></p>
</div></section>
<section><div class="content-narrow">
<h2>ما المخطط الصندوقي؟</h2>
<p><strong>المخطط الصندوقي</strong> (ويسمى أيضًا مخطط الصندوق والشاربين) ملخص بياني لتوزيع عددي.</p>
<p>بدل عرض كل المشاهدات، يلخّص البيانات بإحصاءات وصفية أساسية.</p>
<div class="concept-box">
<strong>الفكرة الأساسية:</strong>
<p>يضغط المخطط الصندوقي توزيعًا كاملًا في ملخص مرئي صغير.</p>
</div>
<div class="concept-box">
<strong>ملاحظة مهمة:</strong>
<p>تلخّص المخططات الصندوقية التوزيعات ببضعة أعداد فقط، فهي أوجز بكثير من المدرّجات التكرارية.</p>
</div>
<img src="{{ 'descriptive/images/boxplot-anatomy.png' | relative_url }}" width="900" height="350"
alt="أجزاء المخطط الصندوقي"
style="margin-top:15px; max-width:100%; height:auto;">
<h2>ملخص الأعداد الخمسة</h2>
<p>تُبنى المخططات الصندوقية من <strong>ملخص الأعداد الخمسة</strong>.</p>
<p>تصف هذه القيم موضع البيانات وتشتتها.</p>
<div class="table-wrap">
<table>
<caption>الأعداد في ملخص الأعداد الخمسة</caption>
<thead>
<tr>
<th scope="col">الإحصاءة</th>
<th scope="col">الوصف</th>
</tr>
</thead>
<tbody>
<tr>
<td>الحد الأدنى</td>
<td>أصغر مشاهدة</td>
</tr>
<tr>
<td>Q1</td>
<td>الربيع الأول (المئين 25)</td>
</tr>
<tr>
<td>الوسيط</td>
<td>المئين 50</td>
</tr>
<tr>
<td>Q3</td>
<td>الربيع الثالث (المئين 75)</td>
</tr>
<tr>
<td>الحد الأعلى</td>
<td>أكبر مشاهدة</td>
</tr>
</tbody>
</table>
</div>
<img src="{{ 'descriptive/images/five-number-summary-boxplot.png' | relative_url }}" width="900" height="350"
alt="ملخص الأعداد الخمسة في مخطط صندوقي"
style="margin-top:15px; max-width:100%; height:auto;">
<h2>فهم الربيعات</h2>
<p>تقسم الربيعات البيانات المرتبة إلى أربعة أجزاء متساوية الحجم تقريبًا.</p>
<ul class="bullets">
<li>يقع نحو 25% من المشاهدات دون Q1</li>
<li>يقع نحو 50% منها دون الوسيط</li>
<li>يقع نحو 75% منها دون Q3</li>
</ul>
<p>تساعد هذه القيم على وصف مواضع تركّز المشاهدات.</p>
<p>لا تكون هذه الحصص مضبوطة إلا في حالات خاصة. فقد تختلف بوضوح في عيّنة صغيرة، كما أن القيم المساوية لربيع تغيّر العدد. لذلك تضم الفترة من Q1 إلى Q3 النصف الأوسط من البيانات تقريبًا، لا 50% بالضبط دائمًا.</p>
<h2>مثال عددي</h2>
<p>انظر إلى البيانات المرتبة:</p>
<div class="example-box">
<p><span dir="ltr">5, 7, 8, 10, 12, 13, 15, 17, 20</span></p>
</div>
<p>ملخص الأعداد الخمسة هو:</p>
<div class="table-wrap">
<table>
<caption>ملخص الأعداد الخمسة للمثال</caption>
<thead>
<tr>
<th scope="col">الحد الأدنى</th>
<th scope="col">Q1</th>
<th scope="col">الوسيط</th>
<th scope="col">Q3</th>
<th scope="col">الحد الأعلى</th>
</tr>
</thead>
<tbody>
<tr>
<td>5</td>
<td>7.5</td>
<td>12</td>
<td>16</td>
<td>20</td>
</tr>
</tbody>
</table>
</div>
<p>يعرض المخطط الصندوقي هذه القيم الخمس بصريًا.</p>
<p>هنا تقع 5 من القيم التسع (9) بين Q1 وQ3، أي 56%، وتقع 2 من 9 دون Q1، أي 22%. ومع تسع مشاهدات لا يمكن لأي فترة أن تضم نصفها بالضبط.</p>
<h2>تعتمد الربيعات على الطريقة</h2>
<p>لا يوجد تعريف وحيد لربيع العيّنة. وقد قارن هيندمان وفان (1996) الصيغ المستعملة في البرامج الإحصائية. وللقيم التسع أعلاه تعطي أربع طرق شائعة صندوقين مختلفين:</p>
<div class="table-wrap" tabindex="0" role="region" aria-label="الربيعات والسياج الأعلى للقيم التسع بأربع طرق">
<table style="display:table;min-width:0;white-space:normal">
<caption>ربيعات القيم التسع نفسها</caption>
<thead><tr><th scope="col">الطريقة</th><th scope="col">Q1</th><th scope="col">Q3</th><th scope="col">السياج الأعلى</th></tr></thead>
<tbody>
<tr><th scope="row">نصفان دون الوسيط</th><td>7.5</td><td>16</td><td>28.75</td></tr>
<tr><th scope="row">نصفان مع الوسيط (المفصلات)</th><td>8</td><td>15</td><td>25.5</td></tr>
<tr><th scope="row">الاستكمال الخطي</th><td>8</td><td>15</td><td>25.5</td></tr>
<tr><th scope="row">الموضع <span dir="ltr">(n + 1)p</span></th><td>7.5</td><td>16</td><td>28.75</td></tr>
</tbody>
</table>
</div>
<p>يستعمل هذا الدرس الطريقة الأولى، وهي شائعة في الكتب الدراسية. وترسم الدالة <code dir="ltr">boxplot()</code> في R المفصلات. والاستكمال الخطي هو الخيار الافتراضي في <code dir="ltr">numpy.percentile</code> في Python وفي <code dir="ltr">quantile()</code> في R. وتتقلص الفروق بين الطرق مع زيادة حجم العيّنة، لكنها قد تحدد في عيّنة صغيرة هل تُعلَّم قيمة ما أم لا. اذكر الطريقة عندما تهمّ القيم المضبوطة للربيعات.</p>
<p><small><span dir="ltr" lang="en">Hyndman, R. J., &amp; Fan, Y. (1996). Sample quantiles in statistical packages. <em>The American Statistician</em>, 50(4), 361–365.</span></small></p>
<section class="example-box" id="esa-boxplot-lab" aria-labelledby="esa-boxplot-title" data-locale="ar">
<h2 id="esa-boxplot-title">مستكشف تفاعلي: المخطط الصندوقي والقيم الشاذة</h2>
<p>أدخل من 4 إلى 60 مشاهدة عددية تفصل بينها فواصل أو مسافات أو أسطر جديدة. تُحسب الربيعات افتراضيًا بأخذ <strong>وسيط كل نصف، مع استبعاد الوسيط العام عندما يكون n فرديًا</strong>. ويمتد الشاربان إلى أبعد المشاهدات داخل السياجين عند <span dir="ltr">1.5 × IQR</span>، وتُرسم القيم المعلَّمة منفردة.</p>
<label for="esa-boxplot-data"><strong>البيانات المشاهدة</strong></label>
<textarea dir="ltr" id="esa-boxplot-data" rows="3" style="box-sizing:border-box;width:100%;max-width:590px;font:inherit"
spellcheck="false">5, 7, 8, 10, 12, 13, 15, 17, 20</textarea>
<p><label for="esa-boxplot-method"><strong>طريقة حساب الربيعات</strong></label><br>
<select id="esa-boxplot-method" style="width:100%;max-width:340px;font:inherit">
<option value="halves" selected>نصفان دون الوسيط</option>
<option value="hinges">نصفان مع الوسيط (المفصلات)</option>
<option value="linear">الاستكمال الخطي</option>
<option value="weibull">الموضع (n + 1)p</option>
</select></p>
<p id="esa-boxplot-error" role="alert" hidden></p>
<svg dir="ltr" id="esa-boxplot-figure" role="img" aria-label="مخطط صندوقي يُظهر الربيعات والشاربين والقيم الشاذة"
viewBox="0 0 500 180" style="display:block;width:100%;max-width:590px;height:auto">
<line x1="35" x2="465" y1="143" y2="143" stroke="currentColor"></line>
<g id="esa-boxplot-marks"></g>
<text x="35" y="165" fill="currentColor" font-size="12">الحد الأدنى</text>
<text x="465" y="165" text-anchor="end" fill="currentColor" font-size="12">الحد الأعلى</text>
</svg>
<div role="status" aria-live="polite" aria-atomic="true">
<p><span dir="ltr">n</span> = <output id="esa-boxplot-n">9</output>؛ الأدنى = <output id="esa-boxplot-min">5</output>؛ Q1 = <output id="esa-boxplot-q1">7.5</output>؛ الوسيط = <output id="esa-boxplot-median">12</output>؛ Q3 = <output id="esa-boxplot-q3">16</output>؛ الأعلى = <output id="esa-boxplot-max">20</output>.</p>
<p>المدى الربيعي = <output id="esa-boxplot-iqr">8.5</output>؛ السياج الأدنى / الأعلى = <output id="esa-boxplot-fences" dir="ltr">−5.25 / 28.75</output>.</p>
<p>طرفا الشاربين = <output id="esa-boxplot-whiskers" dir="ltr">5 / 20</output>؛ القيم الشاذة المعلَّمة = <output id="esa-boxplot-outliers">لا توجد</output>.</p>
<p>المشاهدات من Q1 إلى Q3 = <output id="esa-boxplot-inside">5 من 9 (56%)</output>.</p>
</div>
<div style="display:flex;flex-wrap:wrap;gap:10px">
<button id="esa-boxplot-reset" type="button" class="btn btn-outline">إعادة ضبط المثال</button>
<button id="esa-boxplot-extreme" type="button" class="btn btn-outline">أضف مشاهدة متطرفة (120)</button>
</div>
<p class="muted-mini">تُعلِّم سياجات توكي المشاهدات التي قد تكون غير معتادة، ولا تثبت وجود خطأ ولا تبرر الحذف التلقائي. وطرفا الشاربين <em>ليسا</em> بالضرورة أصغر قيمة وأكبر قيمة في البيانات.</p>
<p><strong>جرّب ما يلي:</strong> غيّر القيمة الأخيرة من 20 إلى 27 وبدّل الطريقة. تُعلِّم المفصلات والاستكمال الخطي القيمة 27، ولا تُعلِّمها الطريقتان الأخريان.</p>
</section>
<script src="/js/boxplot-quartile-lab.js" defer></script>
<style>
#esa-boxplot-lab[hidden],#esa-boxplot-lab [hidden]{display:none!important}
#esa-boxplot-lab button{max-width:100%;white-space:normal}
#esa-boxplot-lab p{overflow-wrap:anywhere}
@media print{#esa-boxplot-lab textarea,#esa-boxplot-lab button{display:none}}
</style>
<h2>الصندوق</h2>
<p>يمتد الصندوق نفسه من:</p>
<ul class="bullets">
<li>Q1 (الطرف الأيسر)</li>
<li>Q3 (الطرف الأيمن)</li>
</ul>
<p>تضم هذه المنطقة نحو 50% من المشاهدات، وهي المشاهدات الوسطى.</p>
<p>يعكس عرض الصندوق تشتت الجزء الأوسط من البيانات.</p>
<h2>خط الوسيط</h2>
<p>يشير خط داخل الصندوق إلى الوسيط.</p>
<p>يقع نحو نصف المشاهدات على كل جانب من هذا الخط.</p>
<p>قد يكشف موضعه عدم تماثل التوزيع.</p>
<h2>الشاربان</h2>
<p>يسمى الخطان الممتدان من الصندوق شاربين.</p>
<p>يصلان الصندوق بالمشاهدات الواقعة خارج 50% الوسطى.</p>
<p>يساعد الشاربان على إظهار المدى العام للبيانات.</p>
<p>في كثير من المخططات الصندوقية يمتد الشاربان إلى أبعد المشاهدات غير الشاذة فقط، لا إلى أصغر قيمة وأكبر قيمة.</p>
<h2>المدى الربيعي (IQR)</h2>
<p>من أهم المقاييس في المخطط الصندوقي <strong>المدى الربيعي</strong>.</p>
<p>يقيس المدى الربيعي المسافة بين الربيعين الأول والثالث، فيعبّر عن تشتت نحو 50% من المشاهدات، وهي الوسطى.</p>
<p>وهو مقاوم للقيم المتطرفة وواسع الاستعمال في الإحصاء.</p>
<h2>كشف القيم الشاذة</h2>
<img src="{{ 'descriptive/images/boxplot-outlier-example.png' | relative_url }}" width="900" height="350"
alt="مخطط صندوقي يُظهر قيمة شاذة"
style="margin-top:15px; max-width:100%; height:auto;">
<p>تشتهر المخططات الصندوقية بتحديد القيم الشاذة.</p>
<p>تعدّ قاعدة شائعة المشاهدات قيمًا شاذة محتملة إذا وقعت دون السياج الأدنى (الصيغة الأولى) أو فوق السياج الأعلى (الصيغة الثانية):</p>
<div class="esa-math-ltr">\[
Q_1 - 1.5 \times \text{IQR}
\]</div>
<div class="esa-math-ltr">\[
Q_3 + 1.5 \times \text{IQR}
\]</div>
<p>للقيم التسع أعلاه <span dir="ltr">IQR = 16 − 7.5 = 8.5</span>، فيكون السياجان <span dir="ltr">7.5 − 1.5 × 8.5 = −5.25</span> و<span dir="ltr">16 + 1.5 × 8.5 = 28.75</span>. ولا تقع أي مشاهدة خارجهما، فلا تُعلَّم أي منها.</p>
<p>تُعلَّم المشاهدات الواقعة خارج هذه الحدود عادةً قيمًا شاذة محتملة.</p>
<p>وكثيرًا ما تُعرض هذه المشاهدات نقاطًا منفردة.</p>
<p>وكثيرًا ما تكون النقطة المعلَّمة قيمة عادية. ففي عيّنات محاكاة من توزيع طبيعي، وبطريقة حساب الربيعات في هذا الدرس، عُلّمت نقطة واحدة على الأقل في نحو 37% من العيّنات عندما كانت <span dir="ltr" style="white-space:nowrap">n = 50</span>، وفي نحو 52% منها عندما كانت <span dir="ltr" style="white-space:nowrap">n = 100</span>. وفي توزيع شديد الالتواء نحو اليمين (التوزيع الأسي) مع <span dir="ltr" style="white-space:nowrap">n = 50</span> بلغت النسبة نحو 90%.</p>
<h2>ما الذي تكشفه المخططات الصندوقية؟</h2>
<p>تعطي المخططات الصندوقية معلومات عن:</p>
<ul class="bullets">
<li>المركز</li>
<li>التشتت</li>
<li>الالتواء</li>
<li>القيم الشاذة</li>
<li>التباين</li>
</ul>
<p>تُعرض كل هذه المعلومات في شكل موجز.</p>
<h2>التعرف على الالتواء</h2>
<img src="{{ 'descriptive/images/symmetric-vs-skewed-boxplots.png' | relative_url }}" width="1000" height="500"
alt="مخططات صندوقية متماثلة وملتوية"
style="margin-top:15px; max-width:100%; height:auto;">
<p>قد يوحي المخطط الصندوقي بالالتواء عندما:</p>
<ul class="bullets">
<li>لا يكون الوسيط في منتصف الصندوق</li>
<li>يكون أحد الشاربين أطول من الآخر بوضوح</li>
<li>تظهر القيم الشاذة في جانب واحد غالبًا</li>
</ul>
<p>تساعد هذه السمات على تحديد التوزيعات غير المتماثلة.</p>
<h2>مقارنة المجموعات</h2>
<img src="{{ 'descriptive/images/group-comparison-boxplots.png' | relative_url }}" width="900" height="500"
alt="مقارنة المجموعات بالمخططات الصندوقية"
style="margin-top:15px; max-width:100%; height:auto;">
<p>من أكبر مزايا المخططات الصندوقية مقارنة عدة توزيعات في الوقت نفسه.</p>
<p>أمثلة على التطبيقات:</p>
<ul class="bullets">
<li>درجات الامتحان بين الصفوف</li>
<li>الدخل بين المناطق</li>
<li>أزمنة التعافي بين العلاجات</li>
<li>المبيعات بين المتاجر</li>
</ul>
<p>يمكن لعدة مخططات صندوقية أن تكشف الفروق بسرعة.</p>
<p>مقارنة عدة مخططات صندوقية جنبًا إلى جنب أسهل غالبًا من مقارنة عدة مدرّجات تكرارية.</p>
<h2>المخططات الصندوقية والمدرّجات التكرارية</h2>
<div class="table-wrap">
<table>
<caption>مقارنة المخططات الصندوقية والمدرّجات التكرارية</caption>
<thead>
<tr>
<th scope="col">المخطط الصندوقي</th>
<th scope="col">المدرّج التكراري</th>
</tr>
</thead>
<tbody>
<tr>
<td>ملخص موجز</td>
<td>شكل مفصّل</td>
</tr>
<tr>
<td>ملخص الأعداد الخمسة</td>
<td>تكرارات التوزيع</td>
</tr>
<tr>
<td>جيد للمقارنة</td>
<td>جيد لتحليل الشكل</td>
</tr>
<tr>
<td>يبرز القيم الشاذة</td>
<td>يُظهر التجمعات والقمم</td>
</tr>
</tbody>
</table>
</div>
<p>يكمّل الرسمان بعضهما بعضًا.</p>
<h2>المدرّج التكراري والمخطط الصندوقي معًا</h2>
<img src="{{ 'descriptive/images/histogram-vs-boxplot.png' | relative_url }}" width="1000" height="500"
alt="مقارنة بين مدرّج تكراري ومخطط صندوقي"
style="margin-top:15px; max-width:100%; height:auto;">
<p>كثيرًا ما يفحص المحلّلون مدرّجًا تكراريًا ومخططًا صندوقيًا لمجموعة البيانات نفسها.</p>
<p>يكشف المدرّج التكراري الشكل المفصّل، ويقدّم المخطط الصندوقي ملخصًا موجزًا.</p>
<h2>حدود المخططات الصندوقية</h2>
<p>لا تُظهر المخططات الصندوقية كل سمات التوزيع.</p>
<p>فقد تخفي مثلًا:</p>
<ul class="bullets">
<li>القمم المتعددة</li>
<li>الشكل المفصّل للتوزيع</li>
<li>التجمعات الصغيرة</li>
</ul>
<p>كثيرًا ما تعطي المدرّجات التكرارية تفصيلًا أكبر، وتعطي المخططات الصندوقية بساطة أكبر.</p>
<h2>لماذا المخططات الصندوقية مهمة؟</h2>
<p>تُستعمل المخططات الصندوقية على نطاق واسع لأنها:</p>
<ul class="bullets">
<li>تلخّص البيانات بكفاءة</li>
<li>تتعامل جيدًا مع البيانات الكبيرة</li>
<li>تدعم مقارنة المجموعات</li>
<li>تبرز القيم الشاذة</li>
<li>ترتبط مباشرة بالإحصاء الوصفي</li>
</ul>
<p>وهي أداة معتادة في الإحصاء وعلم البيانات.</p>
<div class="concept-box">
<strong>الخلاصة الأساسية:</strong>
<p>تلخّص المخططات الصندوقية المركز والتشتت والقيم الشاذة المحتملة في شكل مرئي موجز، فهي مفيدة خصوصًا لمقارنة المجموعات.</p>
</div>
<h2>إنشاء المخططات الصندوقية في SPSS</h2>
<ul class="bullets">
<li><span dir="ltr">Graphs → Chart Builder</span></li>
<li>اختر <span dir="ltr">Boxplot</span></li>
<li>حدّد المتغير العددي</li>
<li>يحدد SPSS القيم الشاذة المحتملة تلقائيًا</li>
</ul>
<div style="flex:1; min-width:min(300px, 100%);">
<img src="{{ '/descriptive/images/spss_boxplot_output.png' | relative_url }}" width="1211" height="822"
alt="مخرجات SPSS: مخطط صندوقي"
style="width:100%; height:auto;">
<p style="text-align:center;">مخطط صندوقي يُظهر التشتت وقيمة شاذة محتملة</p>
</div>
<p>تُستعمل المخططات الصندوقية عادةً أداة فحص أولي في التحليل الاستكشافي للبيانات.</p>
<h3>مثال في Python</h3>
<p>ينشئ هذا المثال مخططًا صندوقيًا لبيانات عددية.</p>
<pre dir="ltr" style="text-align:left"><code>import matplotlib.pyplot as plt

scores = [55,58,60,62,65,67,68,70,
          72,74,75,77,80,82,85,
          88,90,92,95,120]

plt.boxplot(scores)

plt.show()
</code></pre>
<h3>مثال في R</h3>
<p>ينشئ هذا المثال مخططًا صندوقيًا لبيانات عددية.</p>
<pre dir="ltr" style="text-align:left"><code>scores <- c(55,58,60,62,65,67,68,70,
            72,74,75,77,80,82,85,
            88,90,92,95,120)

boxplot(scores)
</code></pre>
<div class="summary-box">
<h2>خلاصة الدرس</h2>
<ul class="bullets">
<li>تلخّص المخططات الصندوقية التوزيعات بملخص الأعداد الخمسة</li>
<li>يضم الصندوق نحو 50% من المشاهدات، وهي الوسطى</li>
<li>تستعمل البرامج طرقًا مختلفة لحساب الربيعات، فقد تعطي العيّنات الصغيرة صناديق مختلفة</li>
<li>يظهر الوسيط داخل الصندوق</li>
<li>يقيس المدى الربيعي تشتت الجزء الأوسط</li>
<li>المخططات الصندوقية مفيدة لتحديد القيم الشاذة</li>
<li>وهي ممتازة لمقارنة عدة مجموعات</li>
<li>تكمّل المخططات الصندوقية المدرّجات التكرارية ولا تحلّ محلّها</li>
</ul>
</div>
<div class="lesson-nav">
<a class="btn btn-outline" href="/ar/descriptive/visualization/density-curves/">→ السابق: منحنيات الكثافة</a>
<a class="btn" href="/ar/descriptive/visualization/scatterplots/">التالي: مخططات الانتشار ←</a>
</div>
</div></section>
