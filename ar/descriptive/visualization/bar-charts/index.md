---
layout: default
title: "مخططات الأعمدة"
seo_title: "مخططات الأعمدة: استخدامها وتصميمها"
description: "درس عربي في مخططات الأعمدة: متى تُستعمل، وكيف تُرتَّب وتُفسَّر، والفرق بينها وبين المدرّج التكراري، وخطأ المحور المقطوع."
permalink: /ar/descriptive/visualization/bar-charts/
lang: ar
sidebar: false
learning_resource: true
translation_pair: vis-bar-charts
---
<section class="hero hero-section"><div class="hero-card">
<div class="badge-row"><span class="badge">الإحصاء الوصفي</span><span class="badge">الوحدة 3</span><span class="badge">التمثيل البياني</span><span class="badge">بيانات فئوية</span></div>
<h1>مخططات الأعمدة</h1>
<p class="lead">مخططات الأعمدة من أكثر الرسوم الإحصائية شيوعًا وفائدة.</p>
<p class="lead">صُممت لمقارنة الفئات، فتسهل رؤية الفروق في التكرار أو النسبة المئوية أو غيرهما من القيم الملخّصة.</p>
<p><a href="/descriptive/visualization/bar-charts/" lang="en" dir="ltr">English version</a> · <a href="/ar/descriptive/visualization/matching-graph-to-variable-type/">الدرس السابق: مطابقة الرسم لنوع المتغير</a></p>
</div></section>
<section><div class="content-narrow">
<h2>ما مخطط الأعمدة؟</h2>
<p>يعرض <strong>مخطط الأعمدة</strong> الفئات بأعمدة مستطيلة.</p>
<p>يمثّل طول كل عمود أو ارتفاعه:</p>
<ul class="bullets">
<li>التكرار</li>
<li>النسبة المئوية</li>
<li>العدد</li>
<li>المعدّل</li>
<li>مقياسًا ملخّصًا آخر</li>
</ul>
<p>تعطي القيم الأكبر أعمدة أطول.</p>
<p>يمثّل ارتفاع العمود (أو طوله) القيمة المرتبطة بالفئة، أما عرض العمود فليس له معنى إحصائي.</p>
<div class="concept-box">
<strong>الفكرة الأساسية:</strong>
<p>صُممت مخططات الأعمدة لمقارنة الفئات.</p>
</div>
<h2>مثال بسيط</h2>
<p>لنفترض أن استطلاعًا في صف دراسي سجّل المواد المفضلة لدى الطلاب.</p>
<img src="{{ 'descriptive/images/favorite-subjects-bar-chart.png' | relative_url }}" width="900" height="500"
alt="مخطط أعمدة للمواد المفضلة"
style="margin-top:15px; max-width:100%; height:auto;">
<p>يُظهر الرسم فورًا أن الرياضيات هي المادة الأكثر تفضيلًا.</p>
<div class="concept-box">
<strong>ملاحظة مهمة:</strong>
<p>مخططات الأعمدة فعّالة لأن الناس يقارنون الأطوال بدقة أكبر من المساحات أو الزوايا أو الحجوم.</p>
</div>
<h2>لماذا تنجح مخططات الأعمدة؟</h2>
<p>يجيد الناس مقارنة الأطوال كثيرًا.</p>
<p>ولأن أطوال الأعمدة تقابل القيم مباشرة، تسهل رؤية الفروق بين الفئات.</p>
<p>وهذا يجعل مخططات الأعمدة فعّالة جدًا في التواصل.</p>
<h2>متى نستعمل مخططات الأعمدة؟</h2>
<p>مخططات الأعمدة أنسب ما تكون لـ:</p>
<ul class="bullets">
<li>المتغيرات الفئوية</li>
<li>المتغيرات الاسمية</li>
<li>المتغيرات الرتبية</li>
<li>المتغيرات العددية المنفصلة ذات القيم القليلة</li>
</ul>
<p>من الأمثلة المعتادة:</p>
<ul class="bullets">
<li>فصيلة الدم</li>
<li>الحزب السياسي</li>
<li>فئة المنتج</li>
<li>المستوى التعليمي</li>
<li>الرياضة المفضلة</li>
</ul>
<h2>مخططات الأعمدة وجداول التكرار</h2>
<p>كثيرًا ما تُنشأ مخططات الأعمدة مباشرة من جداول التكرار.</p>
<div class="table-wrap">
<table>
<caption>تكرارات فصائل الدم</caption>
<thead>
<tr>
<th scope="col">فصيلة الدم</th>
<th scope="col">التكرار</th>
</tr>
</thead>
<tbody>
<tr>
<td>A</td>
<td>32</td>
</tr>
<tr>
<td>B</td>
<td>18</td>
</tr>
<tr>
<td>AB</td>
<td>7</td>
</tr>
<tr>
<td>O</td>
<td>43</td>
</tr>
</tbody>
</table>
</div>
<p>تصبح التكرارات ارتفاعات الأعمدة.</p>
<h2>يمكن لمخططات الأعمدة عرض النسب المئوية</h2>
<p>يمكن أن تمثّل الأعمدة النسب المئوية بدل التكرارات.</p>
<p>مثال:</p>
<img src="{{ 'descriptive/images/bar-chart-percentages.png' | relative_url }}" width="900" height="500"
alt="مخطط أعمدة يعرض النسب المئوية"
style="margin-top:15px; max-width:100%; height:auto;">
<p>يبقى التفسير متشابهًا سواء استُعملت التكرارات أو النسب المئوية.</p>
<p>تُفضَّل النسب المئوية غالبًا عند مقارنة مجموعات مختلفة الأحجام لأنها توفّر مقياسًا موحّدًا.</p>
<h2>مخططات الأعمدة الرأسية والأفقية</h2>
<p>يمكن عرض مخططات الأعمدة رأسيًا أو أفقيًا.</p>
<div class="grid grid-2">
<div class="card">
<h3>الأعمدة الرأسية</h3>
<p>الشكل الأكثر شيوعًا.</p>
<p>تظهر الفئات على المحور الأفقي.</p>
</div>
<div class="card">
<h3>الأعمدة الأفقية</h3>
<p>مفيدة عندما تكون أسماء الفئات طويلة.</p>
<p>أسهل قراءة في الغالب عند كثرة الفئات.</p>
</div>
</div>
<img src="{{ 'descriptive/images/vertical-vs-horizontal-bars.png' | relative_url }}" width="1000" height="500"
alt="مخططا أعمدة رأسي وأفقي"
style="margin-top:15px; max-width:100%; height:auto;">
<h2>ترتيب الفئات</h2>
<p>يؤثر ترتيب الفئات في سهولة القراءة.</p>
<p>من الطرق الشائعة:</p>
<ul class="bullets">
<li>الترتيب الأبجدي</li>
<li>الترتيب الطبيعي</li>
<li>ترتيب التكرارات تنازليًا</li>
<li>تسلسل منطقي</li>
</ul>
<p>يساعد الترتيب المناسب على كشف الأنماط.</p>
<p>كثيرًا ما يفيد ترتيب الفئات بحسب التكرار لأنه يُظهر أكبر المجموعات وأصغرها فورًا.</p>
<h2>مخططات الأعمدة والمدرّجات التكرارية</h2>
<p>كثيرًا ما يخلط المبتدئون بين مخططات الأعمدة والمدرّجات التكرارية.</p>
<div class="table-wrap">
<table>
<caption>مقارنة مخططات الأعمدة والمدرّجات التكرارية</caption>
<thead>
<tr>
<th scope="col">مخطط الأعمدة</th>
<th scope="col">المدرّج التكراري</th>
</tr>
</thead>
<tbody>
<tr>
<td>بيانات فئوية</td>
<td>بيانات عددية</td>
</tr>
<tr>
<td>أعمدة متباعدة</td>
<td>أعمدة متلاصقة</td>
</tr>
<tr>
<td>مقارنة الفئات</td>
<td>شكل التوزيع</td>
</tr>
</tbody>
</table>
</div>
<img src="{{ 'descriptive/images/bar-chart-vs-histogram.png' | relative_url }}" width="1000" height="500"
alt="مخطط أعمدة مقارنًا بمدرّج تكراري"
style="margin-top:15px; max-width:100%; height:auto;">
<p>يتشابهان في المظهر، لكن لكل منهما غرضًا مختلفًا.</p>
<h2>تفسير مخططات الأعمدة</h2>
<p>عند النظر إلى مخطط أعمدة، اسأل:</p>
<ul class="bullets">
<li>ما الفئة الأكبر؟</li>
<li>ما الفئة الأصغر؟</li>
<li>هل الفروق كبيرة أم صغيرة؟</li>
<li>هل تشكّل الفئات نمطًا؟</li>
<li>هل توجد فئات غير معتادة؟</li>
</ul>
<p>تساعد هذه الأسئلة على الوصول إلى نتائج ذات معنى.</p>
<h2>خطأ شائع: المحاور المقطوعة</h2>
<p>ينبغي أن تبدأ مخططات الأعمدة عادةً من الصفر.</p>
<p>إذا بدأ المحور فوق الصفر، فقد تبدو الفروق الصغيرة أكبر بكثير مما هي عليه.</p>
<div class="example-box">
<strong>تحذير:</strong>
<p>المحاور المقطوعة من أكثر مصادر الرسوم المضللة شيوعًا.</p>
</div>
<img src="{{ 'descriptive/images/truncated-axis-example.png' | relative_url }}" width="1000" height="500"
alt="أثر قطع محور مخطط الأعمدة"
style="margin-top:15px; max-width:100%; height:auto;">
<h2>خطأ شائع: فئات أكثر من اللازم</h2>
<p>تصعب قراءة مخطط أعمدة فيه عشرات الفئات.</p>
<p>من الحلول الممكنة:</p>
<ul class="bullets">
<li>دمج الفئات الصغيرة</li>
<li>ترتيب الفئات</li>
<li>استعمال التصميم الأفقي</li>
<li>إنشاء عدة رسوم</li>
</ul>
<h2>لماذا تنتشر مخططات الأعمدة؟</h2>
<p>تُستعمل مخططات الأعمدة على نطاق واسع لأنها:</p>
<ul class="bullets">
<li>بسيطة</li>
<li>مرنة</li>
<li>سهلة التفسير</li>
<li>فعّالة في المقارنة</li>
<li>مناسبة لجماهير كثيرة</li>
</ul>
<p>وهي من أهم أدوات الإحصاء الوصفي.</p>
<h2>ممارسة إحصائية جيدة</h2>
<p>قبل إنشاء مخطط أعمدة، تحقق من أن:</p>
<ul class="bullets">
<li>المتغير مناسب لمخطط الأعمدة</li>
<li>الفئات مسمّاة بوضوح</li>
<li>المحور غير مضلّل</li>
<li>القيم دقيقة</li>
<li>الرسم يجيب عن سؤال ذي معنى</li>
</ul>
<p>يبدأ التمثيل البياني الجيد بتصميم مدروس.</p>
<div class="concept-box">
<strong>الخلاصة الأساسية:</strong>
<p>صُممت مخططات الأعمدة للمقارنة. وتكمن قوتها في تسهيل رؤية الفروق بين الفئات وتفسيرها.</p>
</div>
<h2>اختياري: إنشاء مخططات الأعمدة في SPSS</h2>
<ul class="bullets">
<li><span dir="ltr">Graphs → Chart Builder</span></li>
<li>اختر <span dir="ltr">Bar Chart</span></li>
<li>ضع المتغير الفئوي على المحور <span dir="ltr">x</span></li>
<li>يحسب SPSS التكرارات أو النسب المئوية تلقائيًا</li>
</ul>
<p>تحقق دائمًا من التسميات والترتيب ومقاييس المحاور قبل عرض النتائج.</p>
<h3>مثال في Python</h3>
<p>ينشئ هذا المثال مخطط أعمدة بسيطًا يعرض عدد الطلاب الذين اختاروا كل مادة.</p>
<pre dir="ltr" style="text-align:left"><code>import matplotlib.pyplot as plt

subjects = ["Math", "Science", "History"]
counts = [40, 30, 15]

plt.bar(subjects, counts)
plt.show()
</code></pre>
<h3>مثال في R</h3>
<p>ينشئ هذا المثال مخطط أعمدة بسيطًا يعرض عدد الطلاب الذين اختاروا كل مادة.</p>
<pre dir="ltr" style="text-align:left"><code>subjects <- c("Math", "Science", "History")
counts <- c(40, 30, 15)

barplot(counts,
        names.arg = subjects)
</code></pre>
<div class="summary-box">
<h2>خلاصة الدرس</h2>
<ul class="bullets">
<li>تقارن مخططات الأعمدة الفئات بأطوال الأعمدة</li>
<li>تُستعمل غالبًا للمتغيرات الفئوية</li>
<li>يمكن أن تعرض مخططات الأعمدة التكرارات أو النسب المئوية</li>
<li>قد يحسّن ترتيب الفئات التفسير</li>
<li>لمخططات الأعمدة والمدرّجات التكرارية أغراض مختلفة</li>
<li>ينبغي أن تبدأ المحاور عادةً من الصفر</li>
<li>مخططات الأعمدة من أكثر الرسوم الإحصائية استعمالًا</li>
</ul>
</div>
<div class="lesson-nav">
<a class="btn btn-outline" href="/ar/descriptive/visualization/matching-graph-to-variable-type/">→ السابق: مطابقة الرسم لنوع المتغير</a>
<a class="btn" href="/ar/descriptive/visualization/pie-charts/">التالي: المخططات الدائرية ←</a>
</div>
</div></section>
