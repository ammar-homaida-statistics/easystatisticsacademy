---
layout: default
title: "جداول التكرار"
description: "درس عربي في جداول التكرار للمتغيرات الفئوية والعددية، وما تكشفه عن شكل التوزيع وجودة البيانات، مع أمثلة في SPSS وR."
permalink: /ar/descriptive/tabular-summaries/frequency-tables/
lang: ar
sidebar: false
learning_resource: true
translation_pair: ts-frequency-tables
---
<section class="hero hero-section"><div class="hero-card">
<div class="badge-row"><span class="badge">الإحصاء الوصفي</span><span class="badge">الوحدة 2</span><span class="badge">تحليل التكرارات</span><span class="badge">الملخصات الجدولية</span></div>
<h1>جداول التكرار</h1><p class="lead">من أولى الطرق التي يلخّص بها الإحصائيون البيانات عدّ مرات ظهور القيم.</p><p class="lead">تنظّم جداول التكرار المشاهدات في فئات أو قيم وتعرض عدد مرات ظهور كل منها في مجموعة البيانات. وهي أدوات أساسية في الإحصاء الوصفي.</p>
<p><a href="/descriptive/tabular-summaries/frequency-tables/" lang="en" dir="ltr">English version</a> · <a href="/ar/descriptive/tabular-summaries/why-tables-come-first/">الدرس السابق: لماذا تأتي الجداول أولًا؟</a></p>
</div></section>
<section><div class="content-narrow">

<h2>1. ما التكرار؟</h2>
<p><strong>التكرار</strong> هو ببساطة عدد مرات ظهور قيمة أو فئة.</p>
<p>مثال:</p>
<p>لنفترض أننا سجّلنا المشروبات المفضلة:</p>
<div class="example-box"><p>قهوة، شاي، قهوة، عصير، شاي، قهوة، ماء، قهوة</p>
</div>
<p>يمكن لبرامج الجداول الإلكترونية مثل Excel أن تنشئ ملخصات التكرار باستعمال دوال مثل <span dir="ltr">COUNTIF()</span>.</p>
<p>يمكننا أن نعدّ مرات ظهور كل فئة.</p>
<div class="table-wrap"><table>
<caption>تكرارات المشروبات المفضلة</caption>
<thead>
<tr>
<th scope="col">المشروب</th><th scope="col">التكرار</th></tr>
</thead>
<tbody>
<tr>
<td>قهوة</td><td>4</td></tr>
<tr>
<td>شاي</td><td>2</td></tr>
<tr>
<td>عصير</td><td>1</td></tr>
<tr>
<td>ماء</td><td>1</td></tr>
</tbody>
</table>
</div>
<p>هذا جدول تكرار.</p>
<p>تسمى هذه الأعداد <strong>التكرارات المطلقة</strong> لأنها تمثّل العدد الخام لمرات الظهور.</p>
<h2>2. ما جدول التكرار؟</h2>
<p>يلخّص <strong>جدول التكرار</strong> عدد مرات ظهور القيم أو الفئات في مجموعة البيانات.</p>
<p>في الإحصاء الوصفي تُعدّ جداول التكرار من أبسط الطرق لتمثيل التوزيع التجريبي.</p>
<p>جداول التكرار:</p>
<ul class="bullets">
<li>تقلّل تعقيد البيانات الخام</li>
<li>تكشف الأنماط بسرعة</li>
<li>تُظهر التركّز وعدم التوازن</li>
<li>تهيّئ البيانات للرسوم والتحليل</li>
</ul>
<img src="{{ 'descriptive/images/raw-to-frequency-table.png' | relative_url }}" width="1000" height="500" 
     alt="تحويل المشاهدات الخام إلى جدول تكرار" 
     style="margin-top:15px; max-width:100%; height:auto;">
<p>تنظّم جداول التكرار المشاهدات المتكررة في ملخصات منظّمة.</p>
<div class="concept-box"><strong>الفكرة الأساسية:</strong><p>تحوّل جداول التكرار المشاهدات الخام إلى توزيعات منظّمة.</p>
</div>
<h2>3. جداول التكرار للمتغيرات الفئوية</h2>
<p>جداول التكرار مفيدة خصوصًا للبيانات الفئوية.</p>
<p>مثال:</p>
<div class="table-wrap"><table>
<caption>تكرارات فصائل الدم</caption>
<thead>
<tr>
<th scope="col">فصيلة الدم</th><th scope="col">التكرار</th></tr>
</thead>
<tbody>
<tr>
<td>A</td><td>32</td></tr>
<tr>
<td>B</td><td>18</td></tr>
<tr>
<td>AB</td><td>7</td></tr>
<tr>
<td>O</td><td>43</td></tr>
</tbody>
</table>
</div>
<p>يُظهر الجدول مباشرة توزيع فصائل الدم في العيّنة.</p>
<h2>4. جداول التكرار للمتغيرات العددية</h2>
<p>يمكن لجداول التكرار أن تلخّص البيانات العددية أيضًا.</p>
<p>مثال:</p>
<div class="example-box"><p>عدد الأطفال في كل أسرة:</p>
<p><span dir="ltr" style="white-space:nowrap">0, 1, 2, 2, 3, 1, 0, 2, 1, 4</span></p>
</div>
<div class="table-wrap"><table>
<caption>تكرارات عدد الأطفال</caption>
<thead>
<tr>
<th scope="col">عدد الأطفال</th><th scope="col">التكرار</th></tr>
</thead>
<tbody>
<tr>
<td>0</td><td>2</td></tr>
<tr>
<td>1</td><td>3</td></tr>
<tr>
<td>2</td><td>3</td></tr>
<tr>
<td>3</td><td>1</td></tr>
<tr>
<td>4</td><td>1</td></tr>
</tbody>
</table>
</div>
<p>يلخّص هذا الجدول توزيع الأعداد.</p>
<div class="concept-box"><strong>فكرة مهمة:</strong><p>تحوّل جداول التكرار المشاهدات الفردية إلى ملخصات منظّمة تبيّن كيف تتوزع البيانات.</p>
</div>
<h2>5. جداول التكرار تكشف شكل التوزيع</h2>
<p>تساعد جداول التكرار على تحديد:</p>
<ul class="bullets">
<li>القيم الشائعة</li>
<li>القيم النادرة</li>
<li>تركّز المشاهدات</li>
<li>القيم الشاذة المحتملة</li>
<li>شكل التوزيع</li>
</ul>
<p>حتى قبل إنشاء الرسوم، تعطي جداول التكرار فهمًا مهمًا للبيانات.</p>
<h2>6. جداول التكرار المجمّعة</h2>
<p>عندما تصبح مجموعات البيانات كبيرة، يصبح سرد كل قيمة مختلفة غير عملي.</p>
<p>عندئذٍ تُجمَّع القيم في فترات.</p>
<p>مثال:</p>
<div class="table-wrap"><table>
<caption>درجات الامتحان مجمّعة في فترات</caption>
<thead>
<tr>
<th scope="col">فترة درجة الامتحان</th><th scope="col">التكرار</th></tr>
</thead>
<tbody>
<tr>
<td><span dir="ltr">50–59</span></td><td>4</td></tr>
<tr>
<td><span dir="ltr">60–69</span></td><td>9</td></tr>
<tr>
<td><span dir="ltr">70–79</span></td><td>15</td></tr>
<tr>
<td><span dir="ltr">80–89</span></td><td>11</td></tr>
<tr>
<td><span dir="ltr">90–99</span></td><td>3</td></tr>
</tbody>
</table>
</div>
<img src="{{ 'descriptive/images/grouped-frequency-histogram.png' | relative_url }}" width="900" height="500" 
     alt="جدول تكرار مجمّع ومدرّج تكراري" 
     style="margin-top:15px; max-width:100%; height:auto;">
<p>ترتبط جداول التكرار المجمّعة ارتباطًا وثيقًا بالمدرّجات التكرارية.</p>
<p>يقلّل التجميع التعقيد ويسهّل تفسير مجموعات البيانات العددية الكبيرة.</p>
<h2>7. جداول التكرار تساعد على كشف المشكلات</h2>
<p>جداول التكرار مفيدة أيضًا لفحص جودة البيانات.</p>
<p>وقد تكشف:</p>
<ul class="bullets">
<li>قيمًا مستحيلة</li>
<li>أخطاء مطبعية</li>
<li>فئات غير متوقعة</li>
<li>مشاهدات مفقودة</li>
<li>عدم توازن شديد</li>
</ul>
<p>يبدأ التحليل الاستكشافي غالبًا بفحص التكرارات.</p>
<h2>8. جداول التكرار تهيّئ البيانات للعرض البياني</h2>
<p>تعتمد رسوم إحصائية كثيرة مباشرةً على جداول التكرار.</p>
<p>أمثلة:</p>
<ul class="bullets">
<li>مخططات الأعمدة</li>
<li>المدرّجات التكرارية</li>
<li>المخططات الدائرية</li>
<li>المضلعات التكرارية</li>
</ul>
<img src="{{ 'descriptive/images/frequency-table-to-bar-chart.png' | relative_url }}" width="1000" height="500" 
     alt="تحويل جدول تكرار إلى مخطط أعمدة" 
     style="margin-top:15px; max-width:100%; height:auto;">
<p>تُبنى مخططات الأعمدة غالبًا مباشرةً من جداول التكرار.</p>
<p>كثيرًا ما تكون جداول التكرار أساس التحليل البصري.</p>
<h2>9. التكرار لا يعني الأهمية دائمًا</h2>
<p>الفئة التي تظهر كثيرًا ليست بالضرورة أهم من غيرها.</p>
<p>يصف التكرار مرات الظهور فقط، ولا يصف القيمة أو الأهمية.</p>
<p>يعتمد التفسير دائمًا على السياق.</p>
<h2>10. جداول التكرار في كل مكان في الإحصاء</h2>
<p>تظهر ملخصات التكرار في:</p>
<ul class="bullets">
<li>تحليل الاستبانات</li>
<li>الدراسات السريرية</li>
<li>تحليلات الأعمال</li>
<li>المعالجة الأولية في تعلّم الآلة</li>
<li>التحليل الاستكشافي للبيانات</li>
<li>ضبط الجودة</li>
</ul>
<p>وهي من أهم الأدوات الوصفية الأساسية.</p>
<div class="concept-box"><strong>الخلاصة الأساسية:</strong><p>تحليل التكرارات من الخطوات الأولى لفهم توزيع البيانات وتركّزها وبنيتها.</p>
</div>
<div class="concept-box"><strong>في التطبيق:</strong><p>في SPSS تُنشأ جداول التكرار عادةً من القائمة:</p>
<ul class="bullets">
<li><span dir="ltr">Analyze → Descriptive Statistics → Frequencies</span></li>
</ul>
</div>
<h3>مثال بلغة R</h3>
<p>ينشئ هذا المثال جدول تكرار.</p>
<pre dir="ltr" style="text-align:left"><code>drinks <- c("Coffee", "Tea", "Coffee")

table(drinks)
</code></pre>
<img src="{{ 'descriptive/images/R_Output_frequency tables_Coffee_Tea.png' | relative_url }}" width="462" height="122"
     alt="مخرجات R: جدول تكرار لأعداد القهوة والشاي"
     style="margin-top:15px; max-width:100%; height:auto;">
<div class="summary-box">
<h2>خلاصة الدرس</h2>
<ul class="bullets">
<li>التكرار هو عدد مرات ظهور قيمة أو فئة</li>
<li>تنظّم جداول التكرار التوزيعات في ملخصات مفهومة</li>
<li>وهي مفيدة للبيانات الفئوية والعددية معًا</li>
<li>تكشف جداول التكرار الأنماط ومواضع التركّز</li>
<li>تبسّط جداول التكرار المجمّعة مجموعات البيانات الكبيرة</li>
<li>يساعد تحليل التكرارات على كشف مشكلات جودة البيانات</li>
<li>تُبنى رسوم إحصائية كثيرة من جداول التكرار</li>
</ul>
</div>

<div class="lesson-nav">
<a class="btn btn-outline" href="/ar/descriptive/tabular-summaries/why-tables-come-first/">→ السابق: لماذا تأتي الجداول أولًا؟</a>
<a class="btn" href="/ar/descriptive/tabular-summaries/relative-frequency-and-percent/">التالي: التكرار النسبي والنسبة المئوية ←</a>
</div>
</div></section>
