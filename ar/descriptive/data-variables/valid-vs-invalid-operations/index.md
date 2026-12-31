---
layout: default
title: "العمليات الصالحة وغير الصالحة على البيانات"
description: "درس عربي في العمليات الإحصائية الصالحة لكل مقياس قياس، ومتى يكون المتوسط بلا معنى، ولماذا لا تحميك البرامج الإحصائية من الخطأ."
permalink: /ar/descriptive/data-variables/valid-vs-invalid-operations/
lang: ar
sidebar: false
learning_resource: true
translation_pair: dv-valid-vs-invalid-operations
---
<section class="hero hero-section"><div class="hero-card">
<div class="badge-row"><span class="badge">الإحصاء الوصفي</span><span class="badge">الوحدة 1</span><span class="badge">القياس</span><span class="badge">التفسير</span></div>
<h1>العمليات الصالحة مقابل العمليات غير الصالحة</h1><p class="lead">ليست كل عملية رياضية ذات معنى لكل متغير.</p>
<p class="lead">في الإحصاء يعتمد التحليل الصحيح على تطبيق عمليات توافق بنية البيانات ومستوى قياسها.</p>
<p><a href="/descriptive/data-variables/valid-vs-invalid-operations/" lang="en" dir="ltr">English version</a> · <a href="/ar/descriptive/data-variables/measurement-scales/">الدرس السابق: مقاييس القياس</a></p>
</div></section>
<section><div class="content-narrow">

<h2>1. لماذا قد تكون العمليات غير صالحة؟</h2>
<p>لا يكون للحسابات الإحصائية معنى إلا إذا احترمت معنى البيانات.</p>
<p>بعض المتغيرات يقبل العمليات الحسابية بطبيعته، وبعضها لا يقبلها.</p>
<p>استعمال عمليات لا توافق بنية القياس يخالف الافتراضات الإحصائية وقد يعطي استنتاجات مضللة.</p>
<p>ينتج عن العمليات غير الصالحة:</p>
<ul class="bullets">
<li>استنتاجات مضللة؛</li>
<li>ملخصات لا معنى لها؛</li>
<li>تفسيرات غير صحيحة؛</li>
<li>قرارات إحصائية ضعيفة.</li>
</ul>
<div class="concept-box"><strong>الفكرة الأساسية:</strong><p>قد تكون العملية ممكنة رياضيًا لكنها بلا معنى إحصائيًا.</p>
</div>

<h2>2. مثال: لون العينين</h2>
<p>لنفترض أننا رمّزنا لون العينين بأرقام:</p>
<div class="table-wrap"><table>
<caption>رموز رقمية للون العين</caption>
<thead>
<tr>
<th scope="col">لون العينين</th><th scope="col">الرمز</th></tr>
</thead>
<tbody>
<tr>
<td>بني</td><td>1</td></tr>
<tr>
<td>أزرق</td><td>2</td></tr>
<tr>
<td>أخضر</td><td>3</td></tr>
</tbody>
</table>
</div>
<p>هل يمكننا أن نحسب:</p>
<ul class="bullets">
<li>متوسط لون العينين؟</li>
<li>الفرق بين ألوان العينين؟</li>
<li>ضعف لون العينين؟</li>
</ul>
<p>لا.</p>
<p>الرموز العددية مجرد تسميات، والعمليات الحسابية هنا بلا معنى.</p>
<p>إعطاء الفئات أرقامًا لا ينشئ قياسًا عدديًا تلقائيًا.</p>

<h2>3. العمليات تعتمد على مقياس القياس</h2>
<p>تدعم مقاييس القياس المختلفة عمليات رياضية وإحصائية مختلفة.</p>
<div class="table-wrap"><table>
<caption>العمليات الصالحة لكل مقياس</caption>
<thead>
<tr>
<th scope="col">كمّي (Scale)</th><th scope="col">العمليات الصالحة</th></tr>
</thead>
<tbody>
<tr>
<td>اسمي (Nominal)</td><td>التساوي والأعداد والنسب المئوية</td></tr>
<tr>
<td>رتبي (Ordinal)</td><td>الترتيب والمقارنات</td></tr>
<tr>
<td>فتري (Interval)</td><td>الفروق والمتوسطات</td></tr>
<tr>
<td>نسبي (Ratio)</td><td>جميع العمليات الحسابية ومنها النسب</td></tr>
</tbody>
</table>
</div>
<img src="{{ 'descriptive/images/valid-vs-invalid-operations.png' | relative_url }}" width="1000" height="500" alt="العمليات الإحصائية الصالحة مقابل غير الصالحة" style="margin-top:15px; max-width:100%; height:auto;">
<p>تدعم مقاييس القياس المختلفة عمليات رياضية مختلفة.</p>

<h2>4. المتغيرات الاسمية</h2>
<p>لا تدعم المتغيرات الاسمية إلا التصنيف.</p>
<p>العمليات الصالحة:</p>
<ul class="bullets">
<li>عدّ التكرارات</li>
<li>حساب النسب المئوية</li>
<li>التحقق من التساوي</li>
</ul>
<p>العمليات غير الصالحة:</p>
<ul class="bullets">
<li>المتوسطات الحسابية</li>
<li>الفروق</li>
<li>النسب</li>
<li>الانحرافات المعيارية</li>
</ul>
<div class="example-box"><strong>مثال:</strong><p>«60% من المرضى مدخّنون» عبارة ذات معنى.</p>
<p>إذا كان الرمز 1 = غير مدخّن والرمز 2 = مدخّن، فإن «متوسط فئة التدخين = 1.6» لا يصف أي مريض. أما بالرمزين 0 و1 فالمتوسط 0.6، وهو ببساطة نسبة المدخّنين.</p>
</div>

<h2>5. المتغيرات الرتبية</h2>
<p>تدعم المتغيرات الرتبية الترتيب، لا تساوي المسافات.</p>
<p>العمليات الصالحة:</p>
<ul class="bullets">
<li>الترتيب</li>
<li>الوسيط</li>
<li>مقارنات الترتيب</li>
</ul>
<p>عمليات تتطلب الحذر:</p>
<ul class="bullets">
<li>المتوسطات الحسابية</li>
<li>الفروق بين الفئات</li>
</ul>
<p>مثال:</p>
<div class="table-wrap"><table>
<caption>رموز رقمية للرضا</caption>
<thead>
<tr>
<th scope="col">الرضا</th><th scope="col">الرمز</th></tr>
</thead>
<tbody>
<tr>
<td>ضعيف</td><td>1</td></tr>
<tr>
<td>مقبول</td><td>2</td></tr>
<tr>
<td>جيد</td><td>3</td></tr>
<tr>
<td>ممتاز</td><td>4</td></tr>
</tbody>
</table>
</div>
<p>الترتيب مهم، لكن «المسافة» بين الفئات قد لا تكون متساوية.</p>
<p>ولهذا يكون حساب المتوسط للبيانات الرتبية موضع جدل أحيانًا.</p>

<h2>6. المتغيرات الفترية</h2>
<p>تدعم المتغيرات الفترية الفروق ذات المعنى.</p>
<p>العمليات الصالحة:</p>
<ul class="bullets">
<li>الفروق</li>
<li>المتوسطات الحسابية</li>
<li>الانحرافات المعيارية</li>
</ul>
<p>التفسير غير الصالح:</p>
<ul class="bullets">
<li>النسب المحسوبة من صفر اصطلاحي</li>
</ul>
<p>مثال:</p>
<ul class="bullets">
<li><span dir="ltr">20°C − 10°C</span> = فرق ذو معنى</li>
<li>حرارة <span dir="ltr">20°C</span> ليست ضعف حرارة <span dir="ltr">10°C</span></li>
</ul>
<p>ليس لمقياس سلسيوس صفر حقيقي.</p>

<h2>7. المتغيرات النسبية</h2>
<p>تدعم المتغيرات النسبية جميع العمليات الحسابية.</p>
<p>العمليات الصالحة:</p>
<ul class="bullets">
<li>الجمع</li>
<li>الطرح</li>
<li>الضرب</li>
<li>القسمة</li>
<li>النسب</li>
</ul>
<p>مثال:</p>
<ul class="bullets">
<li>وزن 40 كغ ضعف وزن 20 كغ؛</li>
<li>مدة 10 دقائق نصف مدة 20 دقيقة.</li>
</ul>
<p>لهذه التفسيرات معنى لأن للمقاييس النسبية صفرًا حقيقيًا.</p>
<div class="concept-box"><strong>ملاحظة مهمة:</strong><p>تعتمد الصلاحية الإحصائية على المعنى، لا على الحساب العددي وحده.</p>
</div>

<h2>8. البرامج الإحصائية لا تحميك دائمًا</h2>
<p>تستطيع البرامج الحديثة أن تحسب أي شيء تقريبًا.</p>
<p>لكنها لا تستطيع دائمًا أن تحدد هل العملية صالحة مفاهيميًا.</p>
<p>مثال:</p>
<div class="example-box"><p>يستطيع برنامج الجداول حساب متوسط الرمز البريدي، لكن النتيجة بلا معنى إحصائي.</p>
</div>
<img src="{{ 'descriptive/images/meaningful-vs-meaningless-mean.png' | relative_url }}" width="1000" height="450" alt="متوسطات ذات معنى مقابل متوسطات بلا معنى" style="margin-top:15px; max-width:100%; height:auto;">
<p>قد تحسب البرامج المتوسطات تلقائيًا حتى حين تكون النتيجة بلا معنى إحصائي.</p>
<p>يتطلب التفكير الإحصائي الجيد التفسير، لا الحساب وحده.</p>

<h2>9. مثال من الواقع</h2>
<p>لنفترض أن بيانات مستشفى تحتوي على:</p>
<div class="table-wrap"><table>
<caption>هل للمتوسط معنى لكل متغير</caption>
<thead>
<tr>
<th scope="col">المتغير</th><th scope="col">هل للمتوسط معنى؟</th></tr>
</thead>
<tbody>
<tr>
<td>ضغط الدم</td><td>نعم</td></tr>
<tr>
<td>رقم المريض</td><td>لا</td></tr>
<tr>
<td>تقييم الرضا</td><td>يُستعمل بحذر</td></tr>
<tr>
<td>الوزن</td><td>نعم</td></tr>
</tbody>
</table>
</div>
<p>فهم مقياس القياس يمنع التحليل غير الصالح.</p>

<h2>10. المعنى الإحصائي أهم من الحساب</h2>
<p>من أهم دروس الإحصاء:</p>
<div class="concept-box"><strong>التفكير الإحصائي يسبق الصيغ.</strong><p>لا تفيد النتيجة إلا إذا كانت العملية نفسها ذات معنى.</p>
</div>
<p>يتطلب التحليل الصحيح فهم:</p>
<ul class="bullets">
<li>ما الذي يمثّله المتغير؛</li>
<li>كيف قيس؛</li>
<li>أي العمليات يحفظ المعنى.</li>
</ul>
<div class="concept-box"><strong>الخلاصة الأساسية:</strong><p>يبدأ التحليل الإحصائي الجيد بالسؤال: هل للعملية معنى؟ لا بمجرد السؤال: هل يمكن حسابها؟</p>
</div>
<div class="concept-box"><strong>في التطبيق:</strong><p>يستطيع SPSS وExcel ولغات البرمجة حساب كثير من الإحصاءات تلقائيًا، لكن على المحلل أن يحدد هل تلك العمليات صالحة مفاهيميًا.</p>
</div>
<div class="summary-box"><h2>خلاصات الدرس</h2>
<ul class="bullets">
<li>ليست كل عملية رياضية ذات معنى إحصائي؛</li>
<li>تعتمد العمليات الصالحة على مقياس القياس؛</li>
<li>تدعم المتغيرات الاسمية أساسًا العدّ والتصنيف؛</li>
<li>تدعم المتغيرات الرتبية الترتيب، ولا تضمن تساوي المسافات؛</li>
<li>تدعم المتغيرات الفترية الفروق لا النسب الحقيقية؛</li>
<li>تدعم المتغيرات النسبية التفسير الحسابي الكامل؛</li>
<li>المعنى الإحصائي أهم من إمكان الحساب.</li>
</ul>
</div>

<div class="lesson-nav">
<a class="btn btn-outline" href="/ar/descriptive/data-variables/measurement-scales/">→ السابق: مقاييس القياس</a>
<a class="btn" href="/ar/descriptive/tabular-summaries/">الوحدة التالية: الملخصات الجدولية ←</a>
</div>
</div></section>
