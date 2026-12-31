---
layout: default
title: "جداول التكرار المجمّعة"
description: "درس عربي في تجميع البيانات العددية في فترات: طول الفترة والحدود الفعلية واختيار عدد الفترات، مع أمثلة في Python وR."
permalink: /ar/descriptive/tabular-summaries/grouped-frequency-tables/
lang: ar
sidebar: false
learning_resource: true
translation_pair: ts-grouped-frequency-tables
---
<section class="hero hero-section"><div class="hero-card">
<div class="badge-row"><span class="badge">الإحصاء الوصفي</span><span class="badge">الوحدة 2</span><span class="badge">البيانات المجمّعة</span><span class="badge">الملخصات الجدولية</span></div>
<h1>جداول التكرار المجمّعة</h1><p class="lead">يصعب غالبًا تلخيص مجموعات البيانات العددية الكبيرة باستعمال القيم الفردية.</p><p class="lead">تنظّم جداول التكرار المجمّعة المشاهدات العددية في فترات، فيسهل تفسير التوزيعات وعرضها بيانيًا.</p>
<p><a href="/descriptive/tabular-summaries/grouped-frequency-tables/" lang="en" dir="ltr">English version</a> · <a href="/ar/descriptive/tabular-summaries/cumulative-frequency/">الدرس السابق: التكرار التراكمي</a></p>
</div></section>
<section><div class="content-narrow">

<h2>1. لماذا نجمّع البيانات؟</h2>
<p>يمكن غالبًا تلخيص مجموعات البيانات الصغيرة مباشرة.</p>
<p>لكن عندما تصبح مجموعات البيانات العددية كبيرة، يصبح سرد كل قيمة مختلفة غير عملي.</p>
<p>مثال:</p>
<div class="example-box"><p><span dir="ltr">58, 61, 63, 65, 67, 68, 69, 70, 71, 72, 73, 74, 74, 75, 76, 77, 78...</span></p>
</div>
<p>حتى مجموعات البيانات المتوسطة الحجم يصعب تفسيرها مباشرة.</p>
<p>تجميع القيم في فترات يبسّط التفسير.</p>
<img src="{{ 'descriptive/images/raw-to-grouped-table.png' | relative_url }}" width="1000" height="500" 
     alt="تحويل البيانات العددية الخام إلى فترات مجمّعة" 
     style="margin-top:15px; max-width:100%; height:auto;">
<p>يحوّل التجميع القوائم الطويلة من المشاهدات العددية إلى ملخصات مختصرة بالفترات.</p>
<div class="concept-box"><strong>الفكرة الأساسية:</strong><p>تلخّص جداول التكرار المجمّعة نطاقات من القيم بدل المشاهدات الفردية.</p>
</div>
<h2>2. ما جدول التكرار المجمّع؟</h2>
<p>ينظّم <strong>جدول التكرار المجمّع</strong> البيانات العددية في فترات تسمى أيضًا «فئات الجدول» (classes).</p>
<p>بدل عدّ كل قيمة على حدة، نعدّ المشاهدات التي تقع داخل كل فترة.</p>
<p>يعطي التجميع ملخصًا تقريبيًا للتوزيع العددي الأصلي.</p>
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
<p>يعطي هذا الجدول ملخصًا مختصرًا لتوزيع درجات الامتحان.</p>
<h2>3. فهم فترات الجدول</h2>
<p>تسمى كل فترة <strong>فئة جدول</strong> (class).</p>
<p>مثال:</p>
<ul class="bullets">
<li><span dir="ltr">50–59</span></li>
<li><span dir="ltr">60–69</span></li>
<li><span dir="ltr">70–79</span></li>
</ul>
<p>تقسّم هذه الفترات مجموعة البيانات إلى نطاقات.</p>
<p>تنتمي كل مشاهدة إلى فترة واحدة بالضبط.</p>
<h2>4. طول الفترة</h2>
<p>يسمى حجم كل فترة <strong>طول الفترة</strong> (class width).</p>
<p>الصيغة:</p>
<div class="formula-box">طول الفترة = الحد الفعلي الأعلى − الحد الفعلي الأدنى</div>
<p>مثال:</p>
<ul class="bullets">
<li><span dir="ltr">70–79</span> ← الحدان الفعليان 69.5 و79.5 ← الطول = <span dir="ltr" style="white-space:nowrap">79.5 − 69.5 = 10</span></li>
<li><span dir="ltr">80–89</span> ← الحدان الفعليان 79.5 و89.5 ← الطول = <span dir="ltr" style="white-space:nowrap">89.5 − 79.5 = 10</span></li>
</ul>
<p>في القيم الناتجة عن العدّ أو المقرَّبة إلى أعداد صحيحة تقع الحدود الفعلية في منتصف المسافة بين فترتين متجاورتين. وطرح الحدود المكتوبة <span dir="ltr" style="white-space:nowrap">(79 − 70 = 9)</span> يعطي طولًا أقل من الصحيح بوحدة واحدة.</p>
<p>العمر بالسنوات المكتملة استثناء، لأنه يُقرَّب إلى الأدنى. يبقى عمر الشخص 79 حتى عيد ميلاده رقم 80، ولذلك تمتد الفترة <span dir="ltr" style="white-space:nowrap">70–79</span> من 70 إلى ما قبل 80. فالحدّان هما 70 و80. ويبقى الطول 10، لكن منتصف الفترة 75 وليس 74.5.</p>
<p>يُحسّن تساوي أطوال الفترات عادةً سهولة القراءة.</p>
<div class="concept-box"><strong>فكرة مهمة:</strong><p>يحوّل التجميع مجموعات كبيرة من القيم العددية الخام إلى أنماط توزيع قابلة للتفسير.</p>
</div>
<h2>5. لماذا يفيد التجميع؟</h2>
<p>جداول التكرار المجمّعة:</p>
<ul class="bullets">
<li>تقلّل التعقيد</li>
<li>تكشف شكل التوزيع</li>
<li>تُظهر تركّز المشاهدات</li>
<li>تهيّئ البيانات للمدرّجات التكرارية</li>
<li>تسهّل قراءة مجموعات البيانات الكبيرة</li>
</ul>
<p>وتساعد المحللين على فهم التوزيعات العددية الكبيرة بسرعة.</p>
<h2>6. الجداول المجمّعة مقابل غير المجمّعة</h2>
<div class="table-wrap"><table>
<caption>مقارنة الجداول غير المجمّعة والمجمّعة</caption>
<thead>
<tr>
<th scope="col">جدول غير مجمّع</th><th scope="col">جدول مجمّع</th></tr>
</thead>
<tbody>
<tr>
<td>يسرد القيم الفردية</td><td>يسرد الفترات</td></tr>
<tr>
<td>مفيد لمجموعات البيانات الصغيرة</td><td>مفيد لمجموعات البيانات الكبيرة</td></tr>
<tr>
<td>أكثر تفصيلًا</td><td>أكثر اختصارًا</td></tr>
<tr>
<td>قد يصبح مزدحمًا</td><td>أسهل في التلخيص البصري</td></tr>
</tbody>
</table>
</div>
<h2>7. اختيار الفترات المناسبة</h2>
<p>يؤثر اختيار الفترات في التفسير.</p>
<p>فترات أكثر من اللازم:</p>
<ul class="bullets">
<li>تنتج تفاصيل غير ضرورية</li>
<li>تجعل رؤية الأنماط أصعب</li>
</ul>
<p>فترات أقل من اللازم:</p>
<ul class="bullets">
<li>تبسّط البيانات أكثر مما ينبغي</li>
<li>تُخفي تباينًا مهمًا</li>
</ul>
<p>التجميع الجيد يوازن بين الوضوح والتفصيل.</p>
<img src="{{ 'descriptive/images/too-many-vs-too-few-bins.png' | relative_url }}" width="1000" height="500" 
     alt="فترات كثيرة جدًا مقابل فترات قليلة جدًا" 
     style="margin-top:15px; max-width:100%; height:auto;">
<p>يؤثر اختيار الفترات بقوة في شكل التوزيع الظاهر.</p>
<h2>8. مثال: أطوال الطلاب</h2>
<p>لنفترض أن أطوال الطلاب مجمّعة كما يلي:</p>
<div class="table-wrap"><table>
<caption>أطوال الطلاب مجمّعة في فترات</caption>
<thead>
<tr>
<th scope="col">الطول (سم)</th><th scope="col">التكرار</th></tr>
</thead>
<tbody>
<tr>
<td><span dir="ltr">150–159</span></td><td>5</td></tr>
<tr>
<td><span dir="ltr">160–169</span></td><td>14</td></tr>
<tr>
<td><span dir="ltr">170–179</span></td><td>18</td></tr>
<tr>
<td><span dir="ltr">180–189</span></td><td>7</td></tr>
</tbody>
</table>
</div>
<p>يشير التوزيع المجمّع إلى أن المشاهدات تتركّز بين 160 سم و179 سم.</p>
<h2>9. الجداول المجمّعة تفقد بعض التفاصيل</h2>
<p>يبسّط التجميع التفسير، لكنه يقلّل الدقة أيضًا.</p>
<p>لم نعد نعرف القيم الفردية بدقة.</p>
<p>مثال:</p>
<ul class="bullets">
<li>نعرف أن الطالب ضمن الفترة <span dir="ltr">170–179</span> سم</li>
<li>لا نعرف طوله الدقيق</li>
</ul>
<p>يقايض التجميع التفصيل بالبساطة.</p>
<p>وقد يُخفي التجميع أيضًا التباينات الصغيرة ويجعل التوزيعات تبدو أكثر انتظامًا.</p>
<h2>10. الجداول المجمّعة ترتبط مباشرةً بالمدرّجات التكرارية</h2>
<p>المدرّجات التكرارية تمثيل بياني لجداول التكرار المجمّعة.</p>
<p>تصبح كل فترة عمودًا. وعندما تتساوى أطوال الفترات يمكن أن يمثّل ارتفاع العمود التكرار.</p>
<p>لذلك تعرض المدرّجات التكرارية البنية المجمّعة للتوزيعات العددية.</p>
<p>ومن ثم يساعد فهم الجداول المجمّعة على تفسير المدرّجات التكرارية لاحقًا.</p>
<img src="{{ 'descriptive/images/grouped-table-to-histogram.png' | relative_url }}" width="1000" height="500" 
     alt="جدول تكرار مجمّع مرتبط بمدرّج تكراري" 
     style="margin-top:15px; max-width:100%; height:auto;">
<p>تعرض المدرّجات التكرارية التوزيعات المجمّعة بأعمدة متلاصقة.</p>
<h2>11. جداول التكرار المجمّعة شائعة في الإحصاء</h2>
<p>تظهر الملخصات المجمّعة كثيرًا في:</p>
<ul class="bullets">
<li>تحليل الاستبانات</li>
<li>الاختبارات التعليمية</li>
<li>تقارير الصحة العامة</li>
<li>الإحصاءات الاقتصادية</li>
<li>ضبط الجودة</li>
<li>القياسات العلمية</li>
</ul>
<p>وهي أدوات أساسية في التحليل الاستكشافي للبيانات.</p>
<div class="concept-box"><strong>الخلاصة الأساسية:</strong><p>تبسّط جداول التكرار المجمّعة مجموعات البيانات العددية الكبيرة بتقريب التوزيع من خلال بنية الفترات.</p>
</div>
<div class="concept-box"><strong>في التطبيق:</strong><p>تنظّم المدرّجات التكرارية والملخصات المجمّعة في SPSS القيم العددية في فترات تلقائيًا.</p>
</div>
<p>يمكن لبرامج الجداول الإلكترونية مثل Excel أن تجمّع القيم العددية في فترات لإنشاء المدرّج التكراري.</p>
<h3>مثال بلغة Python</h3>
<p>يعدّ هذا المثال 14 درجة امتحان في فترات طول كل منها 10. مع <span dir="ltr">right=False</span> تشمل كل فترة حدها الأدنى ولا تشمل حدها الأعلى.</p>
<pre dir="ltr" style="text-align:left"><code>import pandas as pd

scores = [52, 58, 61, 64, 67, 70, 72, 75, 78, 79, 83, 85, 88, 94]
classes = pd.cut(scores, bins=[50, 60, 70, 80, 90, 100], right=False)

pd.Series(classes).value_counts(sort=False)
</code></pre>
<h3>مثال بلغة R</h3>
<p>ينشئ هذا المثال الجدول نفسه بلغة R.</p>
<pre dir="ltr" style="text-align:left"><code>scores &lt;- c(52, 58, 61, 64, 67, 70, 72, 75, 78, 79, 83, 85, 88, 94)

table(cut(scores, breaks = seq(50, 100, by = 10), right = FALSE))
</code></pre>
<p>يعطي البرنامجان الأعداد 2 و3 و5 و3 و1.</p>
<p>اختر حدود الفترات بنفسك. في R يتعامل الأمر <span dir="ltr" style="white-space:nowrap">hist(scores, breaks = 5)</span> مع العدد 5 على أنه اقتراح فقط، وقد يستعمل عددًا مختلفًا من الفترات. وفي Python ينشئ الأمر <span dir="ltr" style="white-space:nowrap">plt.hist(scores, bins=5)</span> 5 فترات بالضبط، لكن حدودها تعتمد على أصغر قيمة وأكبر قيمة.</p>
<div class="summary-box">
<h2>خلاصة الدرس</h2>
<ul class="bullets">
<li>تلخّص جداول التكرار المجمّعة البيانات العددية باستعمال الفترات</li>
<li>تسمى الفترات أيضًا فئات الجدول</li>
<li>يبسّط التجميع تفسير مجموعات البيانات الكبيرة</li>
<li>يؤثر طول الفترة في سهولة القراءة والتفسير</li>
<li>تكشف الجداول المجمّعة أنماط التوزيع ومواضع التركّز</li>
<li>يقلّل التجميع التفاصيل لكنه يزيد الوضوح</li>
<li>تعتمد المدرّجات التكرارية مباشرةً على جداول التكرار المجمّعة</li>
</ul>
</div>

<div class="lesson-nav">
<a class="btn btn-outline" href="/ar/descriptive/tabular-summaries/cumulative-frequency/">→ السابق: التكرار التراكمي</a>
<a class="btn" href="/ar/descriptive/tabular-summaries/contingency-tables/">التالي: جداول التوافق ←</a>
</div>
</div></section>
