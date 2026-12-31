---
layout: default
title: "التكرار التراكمي"
description: "درس عربي في التكرار التراكمي والنسبة المئوية التراكمية والمنحنى التراكمي، وكيف تُقرأ المئينات من جدول التكرار."
permalink: /ar/descriptive/tabular-summaries/cumulative-frequency/
lang: ar
sidebar: false
learning_resource: true
translation_pair: ts-cumulative-frequency
---
<section class="hero hero-section"><div class="hero-card">
<div class="badge-row"><span class="badge">الإحصاء الوصفي</span><span class="badge">الوحدة 2</span><span class="badge">تحليل التكرارات</span><span class="badge">المجاميع الجارية</span></div>
<h1>التكرار التراكمي</h1><p class="lead">لا تهمّنا أحيانًا التكرارات الفردية فقط، بل تهمّنا أيضًا كيف تتراكم التكرارات عبر القيم.</p><p class="lead">يساعد التكرار التراكمي على تلخيص التوزيعات تدريجيًا، فيسهّل فهم الترتيب والمئينات والحدود الفاصلة وبنية التوزيع العامة.</p>
<p><a href="/descriptive/tabular-summaries/cumulative-frequency/" lang="en" dir="ltr">English version</a> · <a href="/ar/descriptive/tabular-summaries/relative-frequency-and-percent/">الدرس السابق: التكرار النسبي والنسبة المئوية</a></p>
</div></section>
<section><div class="content-narrow">

<h2>1. ما التكرار التراكمي؟</h2>
<p><strong>التكرار التراكمي</strong> هو المجموع الجاري للتكرارات عند الانتقال عبر قيم أو فئات مرتبة.</p>
<p>بدل أن يبيّن عدد مرات ظهور القيمة فقط، يبيّن التكرار التراكمي عدد المشاهدات التي تساوي قيمة معيّنة أو تقل عنها.</p>
<div class="concept-box"><strong>الفكرة الأساسية:</strong><p>يجمع التكرار التراكمي الأعداد تدريجيًا عبر القيم المرتبة.</p>
</div>
<h2>2. لماذا يهمّ الترتيب؟</h2>
<div class="concept-box"><strong>فكرة مهمة:</strong><p>يعتمد التكرار التراكمي على ترتيب ذي معنى. ومن دون ترتيب لا يكون للتراكم تفسير إحصائي.</p>
</div>
<p>لا يكون للتكرار التراكمي معنى إلا إذا كانت القيم مرتبة.</p>
<p>لذلك تُستعمل التكرارات التراكمية عادةً مع:</p>
<ul class="bullets">
<li>المتغيرات العددية</li>
<li>المتغيرات الرتبية</li>
<li>الفترات المجمّعة</li>
</ul>
<p>ولا يكون لها معنى عمومًا مع الفئات الاسمية البحتة.</p>
<h2>3. مثال أساسي</h2>
<p>لنفترض أن درجات الامتحان ملخّصة كما يلي:</p>
<div class="table-wrap"><table>
<caption>تكرارات الدرجات</caption>
<thead>
<tr>
<th scope="col">الدرجة</th><th scope="col">التكرار</th></tr>
</thead>
<tbody>
<tr>
<td>60</td><td>2</td></tr>
<tr>
<td>70</td><td>5</td></tr>
<tr>
<td>80</td><td>4</td></tr>
<tr>
<td>90</td><td>3</td></tr>
</tbody>
</table>
</div>
<img src="{{ 'descriptive/images/frequency-vs-cumulative-frequency.png' | relative_url }}" width="1000" height="500"
     alt="التكرار مقابل التكرار التراكمي"
     style="margin-top:15px; max-width:100%; height:auto;">
<p>تبيّن التكرارات العدد عند كل قيمة، بينما تبيّن التكرارات التراكمية كيف تتراكم الأعداد عبر القيم.</p>
<p>نحسب الآن المجاميع الجارية:</p>
<div class="table-wrap"><table>
<caption>التكرارات والتكرارات التراكمية للدرجات</caption>
<thead>
<tr>
<th scope="col">الدرجة</th><th scope="col">التكرار</th><th scope="col">التكرار التراكمي</th></tr>
</thead>
<tbody>
<tr>
<td>60</td><td>2</td><td>2</td></tr>
<tr>
<td>70</td><td>5</td><td>7</td></tr>
<tr>
<td>80</td><td>4</td><td>11</td></tr>
<tr>
<td>90</td><td>3</td><td>14</td></tr>
</tbody>
</table>
</div>
<p>التفسير:</p>
<ul class="bullets">
<li>حصل 7 طلاب على 70 أو أقل</li>
<li>حصل 11 طالبًا على 80 أو أقل</li>
<li>حصل 14 طالبًا على 90 أو أقل</li>
</ul>
<h2>4. كيف يُحسب التكرار التراكمي؟</h2>
<p>كل تكرار تراكمي يساوي:</p>
<div class="formula-box"><span dir="ltr" style="white-space:nowrap">CFᵢ = CFᵢ₋₁ + fᵢ</span></div>
<img src="{{ '/descriptive/images/cumulative-running-total.png' | relative_url }}" width="900" height="300"
     alt="حساب المجموع الجاري"
     style="margin-top:15px; max-width:100%; height:auto;">
<p>يضيف كل تكرار تراكمي التكرار التالي إلى المجموع الجاري.</p>
<p>التكرار التراكمي الأخير يساوي دائمًا حجم العيّنة الكلي.</p>
<h2>5. التكرار النسبي التراكمي</h2>
<p>يمكننا أيضًا أن نجمع التكرارات النسبية أو النسب المئوية تراكميًا.</p>
<p>مثال:</p>
<div class="table-wrap"><table>
<caption>النسب المئوية والنسب التراكمية للدرجات</caption>
<thead>
<tr>
<th scope="col">الدرجة</th><th scope="col">النسبة المئوية</th><th scope="col">النسبة المئوية التراكمية</th></tr>
</thead>
<tbody>
<tr>
<td>60</td><td><span dir="ltr">14%</span></td><td><span dir="ltr">14%</span></td></tr>
<tr>
<td>70</td><td><span dir="ltr">36%</span></td><td><span dir="ltr">50%</span></td></tr>
<tr>
<td>80</td><td><span dir="ltr">29%</span></td><td><span dir="ltr">79%</span></td></tr>
<tr>
<td>90</td><td><span dir="ltr">21%</span></td><td><span dir="ltr">100%</span></td></tr>
</tbody>
</table>
</div>
<p>النسب المئوية التراكمية واسعة الاستعمال في التقارير والتفسير.</p>
<h2>6. لماذا يفيد التكرار التراكمي؟</h2>
<p>يساعد التكرار التراكمي على الإجابة عن أسئلة مثل:</p>
<ul class="bullets">
<li>كم مشاهدة تساوي حدًا معيّنًا أو تقل عنه؟</li>
<li>ما نسبة من حصلوا على 80 أو أقل؟</li>
<li>أين تقع المشاهدات الوسطى؟</li>
<li>ما مدى تركّز التوزيع؟</li>
</ul>
<p>تكشف التكرارات التراكمية كيف تتراكم المشاهدات عبر التوزيع، لا كيف تتوزع داخل كل فئة على حدة.</p>
<p>هذه الأسئلة شائعة جدًا في الإحصاء.</p>
<h2>7. التكرار التراكمي والمئينات</h2>
<p>ترتبط المئينات ارتباطًا وثيقًا بالتوزيعات التكرارية التراكمية.</p>
<p>مثال:</p>
<div class="example-box"><p>المئين 75 هو قيمة تساويها أو تقل عنها نحو <span dir="ltr">75%</span> من المشاهدات. في جدول الامتحان أعلاه تبلغ النسبة التراكمية <span dir="ltr">75%</span> أول مرة عند الدرجة 80، إذن 80 هي المئين 75.</p>
</div>
<p>تساعد التكرارات التراكمية على تحديد هذه الحدود الفاصلة. وقد تستكمل البرامج بين القيم فتعطي جوابًا مختلفًا قليلًا.</p>
<p>تُشتق الرُّبيعات والعُشيرات والمئينات كلها من التوزيعات التراكمية.</p>
<h2>8. منحنيات التكرار التراكمي</h2>
<p>يمكن أيضًا عرض التكرارات التراكمية بيانيًا.</p>
<p>يسمى الرسم البياني للتكرارات التراكمية:</p>
<ul class="bullets">
<li>المنحنى التكراري التراكمي (Ogive)</li>
</ul>
<p>تساعد هذه الرسوم على رؤية أنماط التراكم عبر التوزيعات.</p>
<h2>9. مثال: أوقات انتظار الزبائن</h2>
<p>لنفترض أن أوقات الانتظار ملخّصة كما يلي:</p>
<div class="table-wrap"><table>
<caption>النسبة التراكمية للعملاء حسب زمن الانتظار</caption>
<thead>
<tr>
<th scope="col">وقت الانتظار (دقيقة)</th><th scope="col">النسبة المئوية التراكمية</th></tr>
</thead>
<tbody>
<tr>
<td>5 أو أقل</td><td><span dir="ltr">20%</span></td></tr>
<tr>
<td>10 أو أقل</td><td><span dir="ltr">55%</span></td></tr>
<tr>
<td>15 أو أقل</td><td><span dir="ltr">82%</span></td></tr>
<tr>
<td>20 أو أقل</td><td><span dir="ltr">100%</span></td></tr>
</tbody>
</table>
</div>
<p>التفسير:</p>
<ul class="bullets">
<li>انتظر <span dir="ltr">55%</span> من الزبائن 10 دقائق أو أقل</li>
<li>انتظر <span dir="ltr">82%</span> من الزبائن 15 دقيقة أو أقل</li>
</ul>
<p>تعطي الملخصات التراكمية تفسيرًا أغنى من التكرارات الخام وحدها.</p>
<img src="{{ '/descriptive/images/ogive-example.png' | relative_url }}" width="800" height="500"
     alt="منحنى التكرار التراكمي (Ogive)"
     style="margin-top:15px; max-width:100%; height:auto;">
<p>يبيّن المنحنى التراكمي كيف تتراكم المشاهدات عبر التوزيع.</p>
<h2>10. أخطاء شائعة</h2>
<p>من الأخطاء الشائعة:</p>
<ul class="bullets">
<li>استعمال التكرار التراكمي مع فئات غير مرتبة</li>
<li>الخلط بين التكرار والتكرار التراكمي</li>
<li>جمع الفئات جمعًا خاطئًا</li>
<li>تجاهل أهمية الترتيب</li>
</ul>
<p>الترتيب الصحيح ضروري لتفسير تراكمي ذي معنى.</p>
<h2>11. التكرار التراكمي واسع الاستعمال</h2>
<p>تظهر الملخصات التراكمية في:</p>
<ul class="bullets">
<li>الاختبارات التعليمية</li>
<li>ضبط الجودة</li>
<li>تحليل الاستبانات</li>
<li>تحليلات الأعمال</li>
<li>التقارير الطبية</li>
<li>التوزيعات الاحتمالية</li>
</ul>
<p>وهي أدوات أساسية لفهم التوزيعات فهمًا تدريجيًا.</p>
<div class="concept-box"><strong>الخلاصة الأساسية:</strong><p>تبيّن جداول التكرار أين تقع المشاهدات، بينما تبيّن جداول التكرار التراكمي كيف تتراكم عبر التوزيع.</p>
</div>
<h2>12. اختياري: التكرارات التراكمية في SPSS</h2>
<ul class="bullets">
<li><span dir="ltr">Analyze → Descriptive Statistics → Frequencies</span></li>
<li>يمكن لبرنامج SPSS عرض التكرارات التراكمية والنسب المئوية التراكمية</li>
<li>تُستعمل النسب المئوية التراكمية عادةً لتحديد المئينات</li>
</ul>
<div style="display:flex; gap:20px; align-items:flex-start; flex-wrap:wrap;"><div style="flex:1; min-width:min(300px,100%);"><img src="{{ 'descriptive/images/spss_frequencies_data.png' | relative_url }}" width="307" height="442"
         alt="عرض البيانات في SPSS"
         style="width:100%; height:auto;">
<p style="text-align:center;">البيانات المدخلة في SPSS</p>
</div>
<div style="flex:1; min-width:min(300px,100%);"><img src="{{ 'descriptive/images/spss_frequencies.png' | relative_url }}" width="678" height="488"
         alt="مخرجات التكرارات في SPSS"
         style="width:100%; height:auto;">
<p style="text-align:center;">مخرجات جدول التكرار</p>
</div>
</div>
<p>يمكن لبرامج الجداول الإلكترونية مثل Excel أن تحسب المجاميع التراكمية باستعمال صيغ المجموع الجاري.</p>
<h3>مثال بلغة Python</h3>
<p>يحسب هذا المثال التكرارات التراكمية.</p>
<pre dir="ltr" style="text-align:left"><code>import pandas as pd

freq = [2, 5, 4, 3]

pd.Series(freq).cumsum()
</code></pre>
<h3>مثال بلغة R</h3>
<p>يحسب هذا المثال التكرارات التراكمية.</p>
<pre dir="ltr" style="text-align:left"><code>freq <- c(2, 5, 4, 3)

cumsum(freq)
</code></pre>
<div class="summary-box">
<h2>خلاصة الدرس</h2>
<ul class="bullets">
<li>يمثّل التكرار التراكمي المجاميع الجارية عبر القيم المرتبة</li>
<li>يبيّن عدد المشاهدات التي تساوي قيمة معيّنة أو تقل عنها</li>
<li>يتطلب التكرار التراكمي ترتيبًا ذا معنى</li>
<li>التكرار التراكمي الأخير يساوي حجم العيّنة الكلي</li>
<li>تساعد النسب المئوية التراكمية على تفسير التوزيعات والمئينات</li>
<li>الملخصات التراكمية مفيدة للحدود الفاصلة والترتيب</li>
<li>وهي واسعة الاستعمال في الإحصاء التطبيقي</li>
</ul>
</div>

<div class="lesson-nav">
<a class="btn btn-outline" href="/ar/descriptive/tabular-summaries/relative-frequency-and-percent/">→ السابق: التكرار النسبي والنسبة المئوية</a>
<a class="btn" href="/ar/descriptive/tabular-summaries/grouped-frequency-tables/">التالي: جداول التكرار المجمّعة ←</a>
</div>
</div></section>
