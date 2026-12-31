---
layout: default
title: "التكرار النسبي والنسبة المئوية"
description: "درس عربي في التكرار النسبي والنسبة المئوية والفرق بين النسبة المئوية والنقطة المئوية، ولماذا تضلّل الأعداد الخام عند اختلاف حجم العيّنة."
permalink: /ar/descriptive/tabular-summaries/relative-frequency-and-percent/
lang: ar
sidebar: false
learning_resource: true
translation_pair: ts-relative-frequency-and-percent
---
<section class="hero hero-section"><div class="hero-card">
<div class="badge-row"><span class="badge">الإحصاء الوصفي</span><span class="badge">الوحدة 2</span><span class="badge">تحليل التكرارات</span><span class="badge">النسب المئوية</span></div>
<h1>التكرار النسبي والنسبة المئوية</h1><p class="lead">لا تكفي الأعداد الخام وحدها غالبًا للتفسير.</p><p class="lead">توحّد التكرارات النسبية والنسب المئوية التكرارات، فتسمح بمقارنة أوضح بين الفئات ومجموعات البيانات حتى عند اختلاف أحجام العيّنات.</p>
<p><a href="/descriptive/tabular-summaries/relative-frequency-and-percent/" lang="en" dir="ltr">English version</a> · <a href="/ar/descriptive/tabular-summaries/frequency-tables/">الدرس السابق: جداول التكرار</a></p>
</div></section>
<section><div class="content-narrow">

<h2>1. لماذا قد تكون التكرارات الخام مضللة؟</h2>
<p>تبيّن جداول التكرار عدد مرات ظهور القيم، لكن الأعداد الخام تعتمد كثيرًا على حجم العيّنة.</p>
<p>مثال:</p>
<div class="table-wrap"><table>
<caption>الطلاب الناجحون في صفين</caption>
<thead>
<tr>
<th scope="col">الصف</th><th scope="col">عدد الطلاب الناجحين</th></tr>
</thead>
<tbody>
<tr>
<td>الصف A</td><td>40</td></tr>
<tr>
<td>الصف B</td><td>80</td></tr>
</tbody>
</table>
</div>
<p>يبدو الصف B أفضل للوهلة الأولى.</p>
<p>لكن لنفترض أن:</p>
<ul class="bullets">
<li>الصف A فيه 50 طالبًا</li>
<li>الصف B فيه 200 طالب</li>
</ul>
<p>عندئذٍ:</p>
<ul class="bullets">
<li>نسبة النجاح في الصف A = <span dir="ltr">80%</span></li>
<li>نسبة النجاح في الصف B = <span dir="ltr">40%</span></li>
</ul>
<p>النظر إلى التكرار النسبي يغيّر التفسير كليًا.</p>
<div class="concept-box"><strong>الفكرة الأساسية:</strong><p>يوحّد التكرار النسبي الأعداد بحسب حجم العيّنة.</p>
</div>
<img src="{{ 'descriptive/images/raw-vs-relative-frequency.png' | relative_url }}" width="1000" height="500" 
     alt="الأعداد الخام مقابل التكرارات النسبية" 
     style="margin-top:15px; max-width:100%; height:auto;">
<p>توحّد التكرارات النسبية الأعداد، فتسمح بمقارنة عادلة بين عيّنات مختلفة الحجم.</p>
<h2>2. ما التكرار النسبي؟</h2>
<p>يصف <strong>التكرار النسبي</strong> نسبة المشاهدات التي تنتمي إلى فئة أو قيمة معيّنة.</p>
<p>يمكن النظر إلى التكرار النسبي على أنه تقدير تجريبي للاحتمال.</p>
<p>الصيغة:</p>
<div class="formula-box">التكرار النسبي = <span class="fraction"> التكرار / العدد الكلي للمشاهدات </span></div>
<p>تقع التكرارات النسبية بين:</p>
<ul class="bullets">
<li>0</li>
<li>1</li>
</ul>
<p>لأنها تمثّل نسبًا.</p>
<img src="{{ 'descriptive/images/frequency-to-relative-frequency.png' | relative_url }}" width="1000" height="450" 
     alt="تحويل التكرارات إلى تكرارات نسبية" 
     style="margin-top:15px; max-width:100%; height:auto;">
<p>يحوّل التكرار النسبي الأعداد الخام إلى نسب من العيّنة الكلية.</p>
<h2>3. مثال حسابي</h2>
<p>لنفترض أننا سألنا 20 طالبًا عن نظام التشغيل المفضل لديهم:</p>
<div class="table-wrap"><table>
<caption>تكرارات أنظمة التشغيل</caption>
<thead>
<tr>
<th scope="col">نظام التشغيل</th><th scope="col">التكرار</th></tr>
</thead>
<tbody>
<tr>
<td>Windows</td><td>12</td></tr>
<tr>
<td>macOS</td><td>5</td></tr>
<tr>
<td>Linux</td><td>3</td></tr>
</tbody>
</table>
</div>
<p>التكرارات النسبية:</p>
<div class="table-wrap"><table>
<caption>التكرارات النسبية لأنظمة التشغيل</caption>
<thead>
<tr>
<th scope="col">نظام التشغيل</th><th scope="col">التكرار النسبي</th></tr>
</thead>
<tbody>
<tr>
<td>Windows</td><td><span dir="ltr" style="white-space:nowrap">12 / 20 = 0.60</span></td></tr>
<tr>
<td>macOS</td><td><span dir="ltr" style="white-space:nowrap">5 / 20 = 0.25</span></td></tr>
<tr>
<td>Linux</td><td><span dir="ltr" style="white-space:nowrap">3 / 20 = 0.15</span></td></tr>
</tbody>
</table>
</div>
<p>مقارنة هذه النسب أسهل من مقارنة الأعداد الخام وحدها.</p>
<h2>4. ما النسبة المئوية؟</h2>
<p>النسب المئوية هي ببساطة تكرارات نسبية معبَّر عنها من 100.</p>
<p>الصيغة:</p>
<div class="formula-box">النسبة المئوية = التكرار النسبي × 100</div>
<p>باستعمال المثال السابق:</p>
<div class="table-wrap"><table>
<caption>النسب المئوية لأنظمة التشغيل</caption>
<thead>
<tr>
<th scope="col">نظام التشغيل</th><th scope="col">النسبة المئوية</th></tr>
</thead>
<tbody>
<tr>
<td>Windows</td><td><span dir="ltr">60%</span></td></tr>
<tr>
<td>macOS</td><td><span dir="ltr">25%</span></td></tr>
<tr>
<td>Linux</td><td><span dir="ltr">15%</span></td></tr>
</tbody>
</table>
</div>
<p>النسب المئوية أسهل على الناس غالبًا في التفسير.</p>
<h2>5. جداول التكرار النسبي</h2>
<p>كثيرًا ما تُوسَّع جداول التكرار لتشمل التكرارات النسبية والنسب المئوية معًا.</p>
<div class="table-wrap"><table>
<caption>التكرار والتكرار النسبي والنسبة المئوية حسب الفئة</caption>
<thead>
<tr>
<th scope="col">الفئة</th><th scope="col">التكرار</th><th scope="col">التكرار النسبي</th><th scope="col">النسبة المئوية</th></tr>
</thead>
<tbody>
<tr>
<td>A</td><td>18</td><td><span dir="ltr">0.36</span></td><td><span dir="ltr">36%</span></td></tr>
<tr>
<td>B</td><td>22</td><td><span dir="ltr">0.44</span></td><td><span dir="ltr">44%</span></td></tr>
<tr>
<td>C</td><td>10</td><td><span dir="ltr">0.20</span></td><td><span dir="ltr">20%</span></td></tr>
</tbody>
</table>
</div>
<p>تعطي هذه الجداول تفسيرًا أغنى من التكرارات الخام وحدها.</p>
<h2>6. متى يساوي مجموع التكرارات النسبية 1؟</h2>
<p>إذا انتمت كل مشاهدة إلى فئة واحدة بالضبط وشملنا جميع الفئات فإن مجموع التكرارات النسبية هو:</p>
<div class="formula-box">مجموع التكرارات النسبية = 1</div>
<p>وبالمثل يكون مجموع النسب المئوية:</p>
<div class="formula-box">مجموع النسب المئوية = <span dir="ltr">100%</span></div>
<p>قد تظهر فروق صغيرة بسبب التقريب.</p>
<p>الانحرافات الطفيفة عن 1 أو <span dir="ltr">100%</span> شائعة في التقارير العملية.</p>
<p>تختلف عن ذلك أسئلة مثل «اختر كل ما ينطبق». فقد يختار الشخص الواحد عدة إجابات، ولذلك قد يزيد مجموع النسب المئوية للأشخاص على <span dir="ltr">100%</span>. وهذا ليس خطأً، لكن ينبغي أن يذكره الجدول.</p>
<div class="concept-box"><strong>فكرة مهمة:</strong><p>تزيل التكرارات النسبية الأثر المباشر لحجم العيّنة، فتصبح المقارنة بين مجموعات البيانات أوضح معنى.</p>
</div>
<h2>7. التكرار النسبي يحسّن المقارنات</h2>
<p>التكرارات النسبية مفيدة خصوصًا عند مقارنة:</p>
<ul class="bullets">
<li>عيّنات مختلفة الحجم</li>
<li>مجتمعات مختلفة</li>
<li>فترات زمنية مختلفة</li>
<li>مجموعات تجريبية مختلفة</li>
</ul>
<p>يزيل التوحيد أثر حجم المجموعة في العدد، لكنه لا يزيل أثر المصادفة. فالنسب المئوية من المجموعات الصغيرة أكثر تقلبًا بكثير. إذا كان المعدل الحقيقي <span dir="ltr">40%</span> فإن عيّنة عشوائية من 10 أشخاص تبتعد عنه بمقدار 10 نقاط مئوية أو أكثر في <span dir="ltr">75%</span> من الحالات، وعيّنة من 100 شخص في <span dir="ltr">5%</span> فقط. اذكر دائمًا أحجام المجموعات بجانب النسب المئوية.</p>
<h2>8. النسبة المئوية والنقاط المئوية</h2>
<p>لنفترض أن نسبة النجاح ارتفعت من <span dir="ltr">40%</span> إلى <span dir="ltr">50%</span>. هناك عبارتان صحيحتان، ولكل منهما معنى مختلف:</p>
<ul class="bullets">
<li>ارتفعت النسبة بمقدار 10 نقاط مئوية <span dir="ltr" style="white-space:nowrap">(50 − 40)</span>.</li>
<li>ارتفعت النسبة بمقدار 25 في المئة <span dir="ltr" style="white-space:nowrap">(10 / 40)</span>.</li>
</ul>
<p>عبارة «ارتفعت النسبة <span dir="ltr">10%</span>» غامضة. استعمل النقاط المئوية للفرق بين نسبتين مئويتين.</p>
<h2>9. التكرار النسبي يرتبط بالاحتمال</h2>
<p>للتكرار النسبي دور مهم في نظرية الاحتمالات أيضًا.</p>
<p>في كثير من الحالات:</p>
<div class="example-box"><p>يمكن تفسير الاحتمال على أنه التكرار النسبي على المدى الطويل.</p>
</div>
<p>تصبح هذه العلاقة أساسية في مقررات الإحصاء والاحتمالات اللاحقة.</p>
<h2>10. أخطاء شائعة</h2>
<p>من الأخطاء الشائعة:</p>
<ul class="bullets">
<li>الخلط بين التكرار والتكرار النسبي</li>
<li>استعمال النسب المئوية من دون ذكر حجم العيّنة</li>
<li>تجاهل أثر التقريب</li>
<li>مقارنة الأعداد الخام لمجموعات غير متساوية الحجم</li>
</ul>
<p>يتطلب التفسير الصحيح فهم الأعداد والنسب معًا.</p>
<h2>11. التكرارات النسبية في كل مكان</h2>
<p>تُستعمل التكرارات النسبية والنسب المئوية باستمرار في:</p>
<ul class="bullets">
<li>تقارير الاستبانات</li>
<li>إحصاءات الصحة العامة</li>
<li>تحليلات الأعمال</li>
<li>نتائج الانتخابات</li>
<li>الدراسات التجريبية</li>
<li>مجموعات بيانات تعلّم الآلة</li>
</ul>
<p>وهي من أكثر الملخصات الوصفية استعمالًا.</p>
<div class="concept-box"><strong>الخلاصة الأساسية:</strong><p>تساعد التكرارات النسبية على تحويل الأعداد الخام إلى توزيعات موحّدة تسهل مقارنتها وتفسيرها وربطها بالاحتمال.</p>
</div>
<img src="{{ 'descriptive/images/percent-visualizations.png' | relative_url }}" width="1000" height="500" 
     alt="عرض النسب المئوية باستعمال الرسوم" 
     style="margin-top:15px; max-width:100%; height:auto;">
<div class="concept-box"><strong>في التطبيق:</strong><p>تتضمن جداول التكرار في SPSS عادةً:</p>
<ul class="bullets">
<li>التكرار</li>
<li>النسبة المئوية</li>
<li>النسبة المئوية الصالحة (Valid Percent)</li>
<li>النسبة المئوية التراكمية</li>
</ul>
<p>يمكن لبرامج الجداول الإلكترونية مثل Excel أن تحسب النسب المئوية بقسمة الأعداد على حجم العيّنة الكلي.</p>
</div>
<h3>مثال بلغة Python</h3>
<p>يحوّل هذا المثال التكرارات إلى نسب مئوية.</p>
<pre dir="ltr" style="text-align:left"><code>counts = [12, 5, 3]

total = sum(counts)

percentages = [x / total * 100 for x in counts]
</code></pre>
<img src="{{ 'descriptive/images/Python_relative-frequency-and-percent.png' | relative_url }}" width="1902" height="158"
     alt="مخرجات Python: النسب المئوية 60 و25 و15"
     style="margin-top:15px; max-width:100%; height:auto;">
<h3>مثال بلغة R</h3>
<p>يحوّل هذا المثال التكرارات إلى نسب.</p>
<pre dir="ltr" style="text-align:left"><code>counts <- c(12, 5, 3)

counts / sum(counts)
</code></pre>
<img src="{{ 'descriptive/images/R_relative-frequency-and-percent.png' | relative_url }}" width="271" height="82"
     alt="مخرجات R: النسب 0.60 و0.25 و0.15"
     style="margin-top:15px; max-width:100%; height:auto;">
<div class="summary-box">
<h2>خلاصة الدرس</h2>
<ul class="bullets">
<li>يقيس التكرار النسبي النسبة لا العدد الخام</li>
<li>النسب المئوية هي تكرارات نسبية مضروبة في 100</li>
<li>توحّد التكرارات النسبية المقارنة بين أحجام العيّنات</li>
<li>مجموع التكرارات النسبية يساوي 1 عندما تنتمي كل مشاهدة إلى فئة واحدة بالضبط</li>
<li>ويكون مجموع النسب المئوية عندئذ <span dir="ltr">100%</span></li>
<li>يرتبط التكرار النسبي ارتباطًا وثيقًا بمفاهيم الاحتمال</li>
<li>يتطلب التفسير النظر إلى الأعداد والنسب معًا</li>
</ul>
</div>

<div class="lesson-nav">
<a class="btn btn-outline" href="/ar/descriptive/tabular-summaries/frequency-tables/">→ السابق: جداول التكرار</a>
<a class="btn" href="/ar/descriptive/tabular-summaries/cumulative-frequency/">التالي: التكرار التراكمي ←</a>
</div>
</div></section>
