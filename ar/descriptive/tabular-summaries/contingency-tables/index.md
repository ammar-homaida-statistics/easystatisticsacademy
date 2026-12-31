---
layout: default
title: "جداول التوافق"
description: "درس عربي في جداول التوافق (الجداول التقاطعية) التي تلخّص العلاقة بين متغيرين فئويين، ولماذا لا تثبت السببية."
permalink: /ar/descriptive/tabular-summaries/contingency-tables/
lang: ar
sidebar: false
learning_resource: true
translation_pair: ts-contingency-tables
---
<section class="hero hero-section"><div class="hero-card">
<div class="badge-row"><span class="badge">الإحصاء الوصفي</span><span class="badge">الوحدة 2</span><span class="badge">البيانات الفئوية</span><span class="badge">الجداول التقاطعية</span></div>
<h1>جداول التوافق</h1><p class="lead">تلخّص جداول التكرار متغيرًا واحدًا.</p><p class="lead">لكن كثيرًا من الأسئلة الإحصائية يتناول العلاقة بين متغيرين فئويين. توفّر جداول التوافق طريقة منظّمة لفحص هذه العلاقات ومقارنة المجموعات.</p>
<p><a href="/descriptive/tabular-summaries/contingency-tables/" lang="en" dir="ltr">English version</a> · <a href="/ar/descriptive/tabular-summaries/grouped-frequency-tables/">الدرس السابق: جداول التكرار المجمّعة</a></p>
</div></section>
<section><div class="content-narrow">

<h2>1. من متغير واحد إلى متغيرين</h2>
<p>يلخّص جدول التكرار متغيرًا واحدًا.</p>
<p>على سبيل المثال:</p>
<ul class="bullets">
<li>تكرارات فصائل الدم</li>
<li>تكرارات الألوان المفضلة</li>
<li>تكرارات المستويات التعليمية</li>
</ul>
<p>لكن كثيرًا من الأسئلة الواقعية يتطلب مقارنة متغيرين في الوقت نفسه.</p>
<p>أمثلة:</p>
<ul class="bullets">
<li>الجنس وحالة التدخين</li>
<li>المستوى التعليمي وحالة العمل</li>
<li>مجموعة العلاج ونتيجة التعافي</li>
<li>الحزب السياسي وتفضيل التصويت</li>
</ul>
<div class="concept-box"><strong>الفكرة الأساسية:</strong><p>تلخّص جداول التوافق التوزيع المشترك لمتغيرين فئويين.</p>
</div>
<p>يصف التوزيع المشترك كيف تتوزع المشاهدات على توليفات الفئات من متغيرين.</p>
<h2>2. ما جدول التوافق؟</h2>
<p>يعرض <strong>جدول التوافق</strong> (ويسمى أيضًا الجدول التقاطعي، cross-tab) التكرارات لتوليفات الفئات.</p>
<p>يشكّل أحد المتغيرين الصفوف، ويشكّل الآخر الأعمدة.</p>
<p>تحتوي كل خلية على تكرار.</p>
<img src="{{ '/descriptive/images/contingency-table-structure.png' | relative_url }}" width="900" height="500"
     alt="بنية جدول التوافق"
     style="margin-top:15px; max-width:100%; height:auto;">
<p>تمثّل الصفوف فئات أحد المتغيرين، وتمثّل الأعمدة فئات المتغير الثاني، وتحتوي الخلايا على تكرارات توليفات الفئات.</p>
<h2>3. مثال: التدخين والجنس</h2>
<p>لنفترض أن استبانة سجّلت حالة التدخين والجنس.</p>
<div class="table-wrap"><table>
<caption>حالة التدخين حسب الجنس</caption>
<thead>
<tr>
<th scope="col"></th><th scope="col">مدخّن</th><th scope="col">غير مدخّن</th><th scope="col">المجموع</th></tr>
</thead>
<tbody>
<tr>
<td>ذكر</td><td>30</td><td>70</td><td>100</td></tr>
<tr>
<td>أنثى</td><td>20</td><td>80</td><td>100</td></tr>
<tr>
<td><strong>المجموع</strong></td><td><span dir="ltr"><strong>50</strong></span></td><td><span dir="ltr"><strong>150</strong></span></td><td><span dir="ltr"><strong>200</strong></span></td></tr>
</tbody>
</table>
</div>
<p>يلخّص هذا الجدول كيف يظهر متغيران فئويان معًا في مجموعة البيانات نفسها.</p>
<h2>4. فهم الخلايا</h2>
<p>تمثّل كل خلية توليفة من الفئات.</p>
<p>على سبيل المثال:</p>
<ul class="bullets">
<li>30 من الذكور مدخّنون</li>
<li>70 من الذكور غير مدخّنين</li>
<li>20 من الإناث مدخّنات</li>
<li>80 من الإناث غير مدخّنات</li>
</ul>
<p>يعطي هذا الجدول معلومات أغنى بكثير من جداول تكرار منفصلة.</p>
<p>لا تكشف أعداد الخلايا الخام وحدها دائمًا الفروق المهمة. وغالبًا ما تلزم النسب المئوية لمقارنة سليمة.</p>
<h2>5. مجاميع الصفوف ومجاميع الأعمدة</h2>
<p>تتضمن جداول التوافق غالبًا مجاميع.</p>
<div class="grid grid-2"><div class="card"><h3>مجاميع الصفوف</h3>
<p>تلخّص كل فئة من فئات الصفوف.</p>
<p>مثال: مجموع الذكور = 100.</p>
</div>
<div class="card"><h3>مجاميع الأعمدة</h3>
<p>تلخّص كل فئة من فئات الأعمدة.</p>
<p>مثال: مجموع المدخّنين = 50.</p>
</div>
</div>
<p>تساعد المجاميع على حساب النسب المئوية والمقارنات.</p>
<div class="concept-box"><strong>فكرة مهمة:</strong><p>لا تكتفي جداول التوافق بتلخيص الفئات، بل تلخّص العلاقات بين الفئات.</p>
</div>
<h2>6. لماذا تفيد جداول التوافق؟</h2>
<p>تتيح لنا أن نبحث هل يبدو المتغيران مرتبطين.</p>
<p>بالنظر إلى المثال:</p>
<ul class="bullets">
<li><span dir="ltr">30%</span> من الذكور يدخّنون</li>
<li><span dir="ltr">20%</span> من الإناث يدخّنّ</li>
</ul>
<p>يشير هذا إلى فروق محتملة بين المجموعتين.</p>
<img src="{{ '/descriptive/images/counts-vs-percentages-crosstab.png' | relative_url }}" width="1000" height="500"
     alt="الأعداد مقابل النسب المئوية في جدول التوافق"
     style="margin-top:15px; max-width:100%; height:auto;">
<p>كثيرًا ما تكشف النسب المئوية الفروق بين المجموعات بوضوح أكبر من الأعداد الخام.</p>
<p>لكن ينبغي عادةً أن تستند المقارنات إلى النسب المئوية لا إلى الأعداد الخام.</p>
<p>قد ينشأ الفرق في العيّنة عن المصادفة أيضًا. وتقيس طرق إحصائية لاحقة، مثل اختبار كاي تربيع، مدى توافقه مع المصادفة وحدها. في هذا الجدول يعطي الاختبار <span dir="ltr" style="white-space:nowrap">p = 0.10</span>. ولو كان في كل مجموعة 1000 شخص بالنسب المئوية نفسها لكانت p أصغر بكثير من 0.001.</p>
<p>الفرق في الحالتين واحد: 10 نقاط مئوية. أما هل هو كبير بما يكفي ليكون مهمًا فسؤال عن موضوع الدراسة، ولا يجيب عنه أي اختبار.</p>
<h2>7. جداول التوافق لا تثبت السببية</h2>
<p>لا يصف جدول التوافق إلا العلاقات المشاهدة.</p>
<p>ولا يمكنه أن يثبت:</p>
<ul class="bullets">
<li>السبب والنتيجة</li>
<li>اتجاه التأثير</li>
<li>الآليات الكامنة</li>
</ul>
<p>إنه أداة وصفية، وليس أداة تحليل سببي.</p>
<h2>8. جداول التوافق شائعة في البحث العلمي</h2>
<p>تظهر كثيرًا في:</p>
<ul class="bullets">
<li>الدراسات الطبية</li>
<li>البحوث المسحية</li>
<li>تحليل التسويق</li>
<li>البحوث التربوية</li>
<li>دراسات السياسات العامة</li>
<li>بحوث العلوم الاجتماعية</li>
</ul>
<p>عندما يُحلَّل متغيران فئويان معًا تكون جداول التوافق غالبًا نقطة البداية.</p>
<h2>9. الجداول الثنائية وما بعدها</h2>
<p>تركّز معظم مقررات الإحصاء التمهيدي على الجداول الثنائية التي تضم متغيرين.</p>
<p>وقد تتضمن التحليلات الأكثر تقدمًا:</p>
<ul class="bullets">
<li>جداول ثلاثية</li>
<li>جداول متعددة الأبعاد</li>
<li>بنى فئوية ذات أبعاد أعلى</li>
</ul>
<p>تبقى الفكرة الأساسية نفسها: تلخيص توليفات الفئات.</p>
<h2>10. جداول التوافق تقود إلى الاختبارات الإحصائية</h2>
<p>لاحقًا في الإحصاء تصبح جداول التوافق أساسًا لما يلي:</p>
<ul class="bullets">
<li>اختبارات مربع كاي</li>
<li>اختبارات الاستقلال</li>
<li>مقاييس الارتباط الفئوي</li>
<li>النمذجة الفئوية</li>
</ul>
<p>فهم الجدول نفسه يأتي قبل فهم هذه الطرق.</p>
<h2>11. السؤال الأهم</h2>
<p>عند النظر إلى جدول توافق اسأل دائمًا:</p>
<div class="example-box"><p>هل النسب متشابهة بين المجموعات، أم تظهر فروق مهمة؟</p>
</div>
<p>يوجّه هذا السؤال جزءًا كبيرًا من تحليل البيانات الفئوية.</p>
<div class="concept-box"><strong>الخلاصة الأساسية:</strong><p>تصف جداول التكرار متغيرًا واحدًا، بينما تصف جداول التوافق كيف يرتبط متغيران داخل مجموعة البيانات.</p>
</div>
<h2>12. اختياري: جداول التوافق في SPSS</h2>
<ul class="bullets">
<li><span dir="ltr">Analyze → Descriptive Statistics → Crosstabs</span></li>
<li>تُخصَّص الصفوف والأعمدة للمتغيرات الفئوية</li>
<li>يمكن لبرنامج SPSS عرض الأعداد والنسب المئوية وإحصاءات مربع كاي</li>
</ul>
<div style="display:flex; gap:20px; flex-wrap:wrap;"><div style="flex:1; min-width:min(300px,100%);"><img src="{{ 'descriptive/images/spss_crosstab_data.png' | relative_url }}" width="273" height="253"
         alt="عرض البيانات في SPSS"
         style="width:100%; height:auto;">
<p style="text-align:center;">البيانات المدخلة في SPSS</p>
</div>
<div style="flex:1; min-width:min(300px,100%);"><img src="{{ 'descriptive/images/spss_crosstabs_output.png' | relative_url }}" width="771" height="475"
         alt="مخرجات الجداول التقاطعية في SPSS"
         style="width:100%; height:auto;">
<p style="text-align:center;">مخرجات الجداول التقاطعية</p>
</div>
</div>
<h3>مثال بلغة Python</h3>
<p>ينشئ هذا المثال جدول توافق للجنس وحالة التدخين.</p>
<pre dir="ltr" style="text-align:left"><code>import pandas as pd

data = pd.DataFrame({
    "Gender": ["Male", "Male", "Female", "Female"],
    "Smoking": ["Yes", "No", "No", "Yes"]
})

print(pd.crosstab(data["Gender"], data["Smoking"]))
</code></pre>
<h3>مثال بلغة R</h3>
<p>ينشئ هذا المثال جدول توافق للجنس وحالة التدخين.</p>
<pre dir="ltr" style="text-align:left"><code>gender <- c("Male", "Male", "Female", "Female")
smoking <- c("Yes", "No", "No", "Yes")

table(gender, smoking)
</code></pre>
<div class="summary-box">
<h2>خلاصة الدرس</h2>
<ul class="bullets">
<li>تلخّص جداول التوافق متغيرين فئويين في الوقت نفسه</li>
<li>تمثّل الصفوف والأعمدة فئات متغيرين مختلفين</li>
<li>تحتوي الخلايا على تكرارات توليفات الفئات</li>
<li>تدعم المجاميع التفسير وحساب النسب المئوية</li>
<li>تكشف جداول التوافق الأنماط والفروق بين المجموعات</li>
<li>تصف العلاقات لكنها لا تثبت السببية</li>
<li>تشكّل الأساس للطرق الإحصائية الفئوية اللاحقة</li>
</ul>
</div>

<div class="lesson-nav">
<a class="btn btn-outline" href="/ar/descriptive/tabular-summaries/grouped-frequency-tables/">→ السابق: جداول التكرار المجمّعة</a>
<a class="btn" href="/ar/descriptive/tabular-summaries/choosing-the-right-percentage/">التالي: اختيار النسبة المئوية الصحيحة ←</a>
</div>
</div></section>
