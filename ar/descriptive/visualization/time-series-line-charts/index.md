---
layout: default
title: "السلاسل الزمنية والمخططات الخطية"
description: "درس عربي في السلاسل الزمنية والمخططات الخطية: الاتجاه العام والموسمية والدورات والتغيرات المفاجئة وأخطاء التفسير الشائعة."
permalink: /ar/descriptive/visualization/time-series-line-charts/
lang: ar
sidebar: false
learning_resource: true
translation_pair: vis-time-series-line-charts
---
<section class="hero hero-section"><div class="hero-card">
<div class="badge-row"><span class="badge">الإحصاء الوصفي</span><span class="badge">الوحدة 3</span><span class="badge">التمثيل البياني</span><span class="badge">السلاسل الزمنية</span></div>
<h1>السلاسل الزمنية والمخططات الخطية</h1>
<p class="lead">تُجمع مجموعات بيانات كثيرة عبر الزمن.</p>
<p class="lead">سواء تعلق الأمر بالمبيعات أو أسعار الأسهم أو درجات الحرارة أو نمو السكان أو زيارات المواقع، يحتاج الإحصائيون غالبًا إلى فهم كيف تتغير القيم عبر الزمن. والمخططات الخطية هي الأداة الأولى لهذا الغرض.</p>
<p><a href="/descriptive/visualization/time-series-line-charts/" lang="en" dir="ltr">English version</a> · <a href="/ar/descriptive/visualization/scatterplots/">الدرس السابق: مخططات الانتشار</a></p>
</div></section>
<section><div class="content-narrow">
<h2>ما بيانات السلاسل الزمنية؟</h2>
<p><strong>السلسلة الزمنية</strong> متتالية من المشاهدات المسجَّلة عبر الزمن.</p>
<p>من الأمثلة:</p>
<ul class="bullets">
<li>أسعار الأسهم اليومية</li>
<li>المبيعات الشهرية</li>
<li>تقديرات السكان السنوية</li>
<li>درجات الحرارة كل ساعة</li>
<li>زيارات الموقع الأسبوعية</li>
</ul>
<p>السمة المميزة هي أن ترتيب المشاهدات مهم.</p>
<div class="concept-box">
<strong>الفكرة الأساسية:</strong>
<p>بيانات السلاسل الزمنية مرتبة بحسب الزمن، وهذا الترتيب يحمل معلومات مهمة.</p>
</div>
<h2>لماذا يهمّ الزمن؟</h2>
<p>في مجموعات بيانات كثيرة لا يهمّ تسلسل المشاهدات.</p>
<p>أما في السلاسل الزمنية فالترتيب أساسي.</p>
<p>تؤدي إعادة ترتيب المشاهدات إلى ضياع معلومات قيّمة عن التغير والتطور.</p>
<h2>ما المخطط الخطي؟</h2>
<p>يعرض <strong>المخطط الخطي</strong> المشاهدات نقاطًا تصل بينها خطوط.</p>
<p>يمثّل المحور الأفقي الزمن عادةً، ويمثّل المحور الرأسي المتغير المقيس.</p>
<p>يساعد وصل النقاط على كشف الاتجاهات والأنماط.</p>
<h2>مثال بسيط</h2>
<p>انظر إلى المبيعات الشهرية لمشروع صغير.</p>
<p>يوحي الصعود بأن المبيعات تزداد عبر الزمن.</p>
<img src="{{ 'descriptive/images/monthly-sales-line-chart.png' | relative_url }}" width="900" height="500"
alt="مخطط خطي للمبيعات الشهرية"
style="margin-top:15px; max-width:100%; height:auto;">
<h2>لماذا تنجح المخططات الخطية؟</h2>
<p>يبرز الخط المتصل الانتقال من فترة إلى التي تليها.</p>
<p>يستطيع القراء أن يحددوا بسرعة:</p>
<ul class="bullets">
<li>النمو</li>
<li>التراجع</li>
<li>التقلبات</li>
<li>نقاط التحول</li>
</ul>
<p>وهذا يجعل المخططات الخطية مثالية للبيانات الزمنية.</p>
<h2>التعرف على الاتجاهات</h2>
<img src="{{ 'descriptive/images/types-of-trends.png' | relative_url }}" width="1200" height="400"
alt="اتجاهات صاعدة وهابطة ومستقرة"
style="margin-top:15px; max-width:100%; height:auto;">
<p>من الأهداف الرئيسية للمخطط الخطي تحديد الاتجاهات.</p>
<p><strong>الاتجاه العام</strong> هو مسار التغير على المدى الطويل.</p>
<p>قد تكون الاتجاهات:</p>
<ul class="bullets">
<li>صاعدة</li>
<li>هابطة</li>
<li>مستقرة</li>
</ul>
<p>كثيرًا ما تعطي الاتجاهات معلومات قيّمة لاتخاذ القرار.</p>
<h2>التقلبات القصيرة الأمد</h2>
<img src="{{ 'descriptive/images/trend-vs-noise.png' | relative_url }}" width="900" height="500"
alt="اتجاه مع تقلبات قصيرة الأمد"
style="margin-top:15px; max-width:100%; height:auto;">
<p>ليس كل تغير جزءًا من اتجاه عام.</p>
<p>كثيرًا ما تحتوي السلاسل الزمنية على تباين قصير الأمد سببه:</p>
<ul class="bullets">
<li>التباين العشوائي</li>
<li>أحداث مؤقتة</li>
<li>ضجيج القياس</li>
</ul>
<p>يميّز الإحصائيون هذه التقلبات من الأنماط الطويلة الأمد.</p>
<h2>الموسمية</h2>
<img src="{{ 'descriptive/images/seasonal-pattern.png' | relative_url }}" width="900" height="500"
alt="نمط موسمي في سلسلة زمنية"
style="margin-top:15px; max-width:100%; height:auto;">
<div class="example-box">
<strong>مثال:</strong>
<p>كثيرًا ما تزداد مبيعات التجزئة كل ديسمبر بسبب التسوق للعطلات. ويتكرر هذا النمط كل عام، وهو مثال على الموسمية.</p>
</div>
<p>تُظهر بعض السلاسل الزمنية أنماطًا متكررة.</p>
<p>تسمى هذه التأثيرات المتكررة <strong>موسمية</strong>.</p>
<p>من الأمثلة:</p>
<ul class="bullets">
<li>ارتفاع التسوق في العطلات</li>
<li>زيادة السياحة في الصيف</li>
<li>الطلب على الكهرباء في الشتاء</li>
<li>دورات الطقس الشهرية</li>
</ul>
<p>كثيرًا ما تسهّل المخططات الخطية كشف السلوك الموسمي.</p>
<h2>الدورات</h2>
<img src="{{ 'descriptive/images/cyclical-pattern.png' | relative_url }}" width="900" height="500"
alt="نمط دوري في سلسلة زمنية"
style="margin-top:15px; max-width:100%; height:auto;">
<p>تشبه الدورات الموسمية، لكنها تحدث على فترات أطول وأقل انتظامًا.</p>
<p>من الأمثلة:</p>
<ul class="bullets">
<li>دورات الأعمال</li>
<li>دورات سوق الإسكان</li>
<li>فترات التوسع والركود الاقتصادي</li>
</ul>
<p>الدورات مهمة غالبًا في الاقتصاد والمالية.</p>
<h2>التغيرات المفاجئة</h2>
<img src="{{ 'descriptive/images/sudden-change-series.png' | relative_url }}" width="900" height="500"
alt="تغير مفاجئ في سلسلة زمنية"
style="margin-top:15px; max-width:100%; height:auto;">
<p>تساعد رسوم السلاسل الزمنية على تحديد الأحداث غير المعتادة.</p>
<p>من الأمثلة:</p>
<ul class="bullets">
<li>انهيارات الأسواق</li>
<li>أعطال المعدات</li>
<li>تغيرات السياسات</li>
<li>الكوارث الطبيعية</li>
</ul>
<p>تظهر هذه الأحداث غالبًا قفزاتٍ أو انخفاضاتٍ مفاجئة.</p>
<h2>مقارنة عدة سلاسل زمنية</h2>
<img src="{{ 'descriptive/images/multiple-time-series.png' | relative_url }}" width="900" height="500"
alt="عدة سلاسل زمنية في رسم واحد"
style="margin-top:15px; max-width:100%; height:auto;">
<p>تُرصد أحيانًا عدة متغيرات عبر الزمن.</p>
<p>أمثلة:</p>
<ul class="bullets">
<li>الإيرادات والمصروفات</li>
<li>أسعار عدة أسهم</li>
<li>السكان في عدة مناطق</li>
</ul>
<p>يمكن عرض عدة خطوط على الرسم نفسه لمقارنة السلوك.</p>
<h2>المخططات الخطية ومخططات الأعمدة</h2>
<img src="{{ 'descriptive/images/line-chart-vs-bar-chart.png' | relative_url }}" width="1000" height="500"
alt="مخطط خطي مقارنًا بمخطط أعمدة"
style="margin-top:15px; max-width:100%; height:auto;">
<div class="table-wrap">
<table>
<caption>مقارنة المخططات الخطية ومخططات الأعمدة</caption>
<thead>
<tr>
<th scope="col">المخطط الخطي</th>
<th scope="col">مخطط الأعمدة</th>
</tr>
</thead>
<tbody>
<tr>
<td>بيانات زمنية</td>
<td>بيانات فئوية</td>
</tr>
<tr>
<td>يُظهر التغير عبر الزمن</td>
<td>يقارن الفئات</td>
</tr>
<tr>
<td>يبرز الاتجاهات</td>
<td>يبرز الفروق</td>
</tr>
<tr>
<td>الترتيب أساسي</td>
<td>الترتيب مرن غالبًا</td>
</tr>
</tbody>
</table>
</div>
<h2>تفسير رسم السلسلة الزمنية</h2>
<div class="concept-box">
<strong>عند قراءة مخطط خطي، ابحث عن:</strong>
<ul class="bullets">
<li>الاتجاه العام</li>
<li>الموسمية</li>
<li>الدورات</li>
<li>القيم الشاذة أو التغيرات المفاجئة</li>
</ul>
</div>
<p>عند فحص مخطط خطي، اسأل:</p>
<ul class="bullets">
<li>هل يوجد اتجاه عام؟</li>
<li>هل توجد أنماط متكررة؟</li>
<li>هل توجد تغيرات مفاجئة؟</li>
<li>هل يزداد التشتت أم ينقص؟</li>
<li>هل توجد مشاهدات غير معتادة؟</li>
</ul>
<p>تساعد هذه الأسئلة على كشف معلومات ذات معنى.</p>
<h2>خطأ شائع: تجاهل المقياس الزمني</h2>
<p>ينبغي تفسير الفترات الزمنية بعناية.</p>
<p>قد تعطي البيانات الشهرية والربع سنوية والسنوية أنماطًا مختلفة جدًا.</p>
<p>تحقق دائمًا مما تمثّله كل نقطة زمنية.</p>
<h2>خطأ شائع: افتراض استمرار الاتجاه إلى الأبد</h2>
<p>لا يضمن الاتجاه المشاهد السلوك المستقبلي.</p>
<p>يمكن للاتجاهات أن:</p>
<ul class="bullets">
<li>تتباطأ</li>
<li>تنعكس</li>
<li>تختفي</li>
</ul>
<p>لا يمكن للأنماط المرئية وحدها أن تتنبأ بالمستقبل بيقين.</p>
<h2>لماذا تهمّ السلاسل الزمنية؟</h2>
<p>يؤدي تحليل السلاسل الزمنية دورًا كبيرًا في:</p>
<ul class="bullets">
<li>الاقتصاد</li>
<li>المالية</li>
<li>تحليلات الأعمال</li>
<li>التنبؤ بالطقس</li>
<li>الهندسة</li>
<li>الصحة العامة</li>
</ul>
<p>فهم التغير عبر الزمن من أهم أهداف الإحصاء التطبيقي.</p>
<h2>التطبيق في SPSS</h2>
<div class="example-box">
<p>لإنشاء مخطط خطي في SPSS:</p>
<ol>
<li>انقر <strong dir="ltr">Graphs → Chart Builder</strong></li>
<li>اختر <strong dir="ltr">Line</strong></li>
<li>اختر مخططًا خطيًا بسيطًا (<span dir="ltr">Simple Line</span>)</li>
<li>ضع متغير الزمن على المحور <span dir="ltr">X</span></li>
<li>ضع المتغير المقيس على المحور <span dir="ltr">Y</span></li>
<li>انقر <strong dir="ltr">OK</strong></li>
</ol>
<p>ينشئ SPSS مخططًا خطيًا يُظهر كيف يتغير المتغير عبر الزمن.</p>
</div>
<div style="flex:1; min-width:min(300px, 100%);">
<img src="{{ 'descriptive/images/spss_line_chart_output.png' | relative_url }}" width="1155" height="667"
alt="مخرجات SPSS: مخطط خطي"
style="width:100%; height:auto;">
<p style="text-align:center;">مخطط خطي يُظهر التغير عبر الزمن</p>
</div>
<h3>مثال في Python</h3>
<p>ينشئ هذا المثال مخططًا خطيًا للمبيعات الشهرية.</p>
<pre dir="ltr" style="text-align:left"><code>import matplotlib.pyplot as plt

sales = [100,120,145,160,185,210]

plt.plot(sales, marker="o")

plt.ylabel("Sales")

plt.show()
</code></pre>
<h3>مثال في R</h3>
<p>ينشئ هذا المثال مخططًا خطيًا للمبيعات الشهرية.</p>
<pre dir="ltr" style="text-align:left"><code>sales <- c(100,120,145,160,185,210)

plot(sales,
     type = "b",
     pch = 19,
     ylab = "Sales")
</code></pre>
<div class="summary-box">
<h2>خلاصة الدرس</h2>
<ul class="bullets">
<li>تتكون بيانات السلاسل الزمنية من مشاهدات جُمعت عبر الزمن</li>
<li>المخططات الخطية هي الرسم الأول لبيانات السلاسل الزمنية</li>
<li>تكشف المخططات الخطية الاتجاهات والتقلبات ونقاط التحول</li>
<li>تعني الموسمية أنماطًا متكررة عبر الزمن</li>
<li>تحدث الدورات على فترات أطول وأقل انتظامًا</li>
<li>تساعد رسوم السلاسل الزمنية على تحديد الأحداث والتغيرات غير المعتادة</li>
<li>فهم الأنماط الزمنية مهارة إحصائية أساسية</li>
</ul>
</div>
<div class="lesson-nav">
<a class="btn btn-outline" href="/ar/descriptive/visualization/scatterplots/">→ السابق: مخططات الانتشار</a>
<a class="btn" href="/ar/descriptive/visualization/misleading-graphs/">التالي: الرسوم المضللة ←</a>
</div>
</div></section>
