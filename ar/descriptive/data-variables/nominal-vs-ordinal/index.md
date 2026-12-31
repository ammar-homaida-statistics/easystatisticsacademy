---
layout: default
title: "البيانات الاسمية مقابل البيانات الرتبية"
description: "درس عربي في الفرق بين المتغيرات الاسمية والرتبية، ومقياس ليكرت، ولماذا لا تجعل الرموز العددية المتغير عدديًا، مع مثال بلغتي Python وR."
permalink: /ar/descriptive/data-variables/nominal-vs-ordinal/
lang: ar
sidebar: false
learning_resource: true
translation_pair: dv-nominal-vs-ordinal
---
<section class="hero hero-section"><div class="hero-card">
<div class="badge-row"><span class="badge">الإحصاء الوصفي</span><span class="badge">الوحدة 1</span><span class="badge">المتغيرات الفئوية</span><span class="badge">القياس</span></div>
<h1>البيانات الاسمية مقابل البيانات الرتبية</h1><p class="lead">لا تتصرف المتغيرات الفئوية كلها بالطريقة نفسها.</p>
<p class="lead">بعض الفئات مجرد تسميات، ولبعضها ترتيب ذو معنى. وهذا هو الفرق بين البيانات الاسمية والبيانات الرتبية.</p>
<p><a href="/descriptive/data-variables/nominal-vs-ordinal/" lang="en" dir="ltr">English version</a> · <a href="/ar/descriptive/data-variables/categorical-vs-numerical/">الدرس السابق: الفئوية مقابل العددية</a></p>
</div></section>
<section><div class="content-narrow">

<h2>1. نوعان من المتغيرات الفئوية</h2>
<p>تعلّمنا في الدرس السابق أن المتغيرات الفئوية تصنّف المشاهدات في مجموعات.</p>
<p>لكن المتغيرات الفئوية نفسها نوعان رئيسان:</p>
<ul class="bullets">
<li>المتغيرات الاسمية</li>
<li>المتغيرات الرتبية</li>
</ul>
<p>والفرق الأساسي هو هل للفئات ترتيب ذو معنى.</p>
<div class="concept-box"><strong>الفكرة الأساسية:</strong><p>تحمل المتغيرات الرتبية معلومات عن الترتيب، ولا تحملها المتغيرات الاسمية.</p>
</div>

<h2>2. ما البيانات الاسمية؟</h2>
<p><strong>البيانات الاسمية</strong> فئات ليس لها ترتيب طبيعي.</p>
<p>والفئات مجرد تسميات أو أسماء.</p>
<p>أمثلة:</p>
<div class="table-wrap"><table>
<caption>أمثلة على المتغيرات الاسمية</caption>
<thead>
<tr>
<th scope="col">المتغير</th><th scope="col">الفئات</th></tr>
</thead>
<tbody>
<tr>
<td>فصيلة الدم</td><td><span dir="ltr">A, B, AB, O</span></td></tr>
<tr>
<td>لون العينين</td><td>بني، أزرق، أخضر</td></tr>
<tr>
<td>البلد</td><td>اليابان، البرازيل، مصر</td></tr>
<tr>
<td>نظام التشغيل</td><td><span dir="ltr">Windows, macOS, Linux</span></td></tr>
</tbody>
</table>
</div>
<p>تختلف هذه الفئات، لكن ليس فيها ما هو «أعلى» أو «أدنى» من غيره.</p>

<h2>3. ما البيانات الرتبية؟</h2>
<p><strong>البيانات الرتبية</strong> فئات لها ترتيب ذو معنى.</p>
<p>أمثلة:</p>
<div class="table-wrap"><table>
<caption>أمثلة على المتغيرات الرتبية</caption>
<thead>
<tr>
<th scope="col">المتغير</th><th scope="col">الفئات المرتبة</th></tr>
</thead>
<tbody>
<tr>
<td>المستوى التعليمي</td><td>ثانوية ← بكالوريوس ← ماجستير ← دكتوراه</td></tr>
<tr>
<td>شدة الألم</td><td>خفيف ← متوسط ← شديد</td></tr>
<tr>
<td>تقييم الرضا</td><td>ضعيف ← مقبول ← جيد ← ممتاز</td></tr>
<tr>
<td>الرتبة العسكرية</td><td>جندي ← رقيب ← نقيب</td></tr>
</tbody>
</table>
</div>
<p>تحمل الفئات هنا معلومات واضحة عن الترتيب.</p>

<h2>4. الفرق الجوهري</h2>
<p>تقع المتغيرات الرتبية مفاهيميًا بين المتغيرات الاسمية والمتغيرات العددية الكاملة.</p>
<p>فهي تحمل معلومات أكثر من التسميات المجردة، وأقل من القياسات العددية الحقيقية.</p>
<div class="table-wrap"><table>
<caption>مقارنة البيانات الاسمية والرتبية</caption>
<thead>
<tr>
<th scope="col">اسمي (Nominal)</th><th scope="col">رتبي (Ordinal)</th></tr>
</thead>
<tbody>
<tr>
<td>لا ترتيب ذا معنى</td><td>يوجد ترتيب ذو معنى</td></tr>
<tr>
<td>تسميات مجردة</td><td>فئات مرتبة</td></tr>
<tr>
<td>المهم هو التساوي فقط</td><td>المهم هو الموضع النسبي</td></tr>
<tr>
<td>أمثلة: اللون، الجنسية</td><td>أمثلة: التقييمات، التعليم</td></tr>
</tbody>
</table>
</div>
<img src="{{ 'descriptive/images/nominal-vs-ordinal-visual.png' | relative_url }}" width="900" height="450" alt="الفئات الاسمية مقابل الفئات الرتبية" style="margin-top:15px; max-width:100%; height:auto;">
<p>الفئات الاسمية تسميات غير مرتبة، والفئات الرتبية تحمل ترتيبًا ذا معنى.</p>

<h2>5. الرتبي لا يعني العددي</h2>
<p>من الأخطاء الشائعة معاملة المتغيرات الرتبية كأنها متغيرات عددية كاملة.</p>
<p>تأمّل استبانة رضا:</p>
<div class="table-wrap"><table>
<caption>رموز إجابات الرضا</caption>
<thead>
<tr>
<th scope="col">الإجابة</th><th scope="col">الرمز</th></tr>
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
<p>تدل الأرقام على الترتيب، لكنها لا تضمن تساوي المسافات.</p>
<p>إعطاء الفئات رموزًا عددية لا يجعل المتغير عدديًا تلقائيًا.</p>
<p>فالفرق بين:</p>
<ul class="bullets">
<li>ضعيف ومقبول؛</li>
<li>مقبول وجيد؛</li>
<li>جيد وممتاز،</li>
</ul>
<p>قد لا يمثّل «مسافات» متساوية.</p>
<div class="example-box"><strong>مهم:</strong><p>تحفظ المتغيرات الرتبية معلومات الترتيب، لكنها لا تحفظ بالضرورة مسافات متساوية أو قابلة للقياس بين الفئات.</p>
</div>

<h2>6. لماذا يهمّ هذا التمييز؟</h2>
<p>تفترض بعض الطرائق الإحصائية وجود مسافات عددية، وقد لا تحقق البيانات الرتبية ذلك.</p>
<p>تعتمد الطرائق الإحصائية على كون الفئات مرتبة أو غير مرتبة.</p>
<div class="grid grid-2"><div class="card"><h3>المتغيرات الاسمية</h3>
<ul class="bullets">
<li>الأعداد</li>
<li>النسب المئوية</li>
<li>المنوال</li>
<li>مخططات الأعمدة</li>
</ul>
</div>
<div class="card"><h3>المتغيرات الرتبية</h3>
<ul class="bullets">
<li>ملخصات قائمة على الترتيب</li>
<li>الوسيط</li>
<li>مقارنات الرتب</li>
<li>مخططات مرتبة</li>
</ul>
</div>
</div>
<p>معاملة البيانات الرتبية كأنها اسمية محضة تفقد معلومات الترتيب.</p>
<p>ومعاملتها كأنها عددية كاملة قد تبالغ في الدقة.</p>
<div class="concept-box"><strong>في التطبيق:</strong><p>يميّز SPSS بين:</p>
<ul class="bullets">
<li>المتغيرات الاسمية</li>
<li>المتغيرات الرتبية</li>
<li>المتغيرات الكمية (Scale)</li>
</ul>
<p>ويؤثر اختيار مستوى القياس الصحيح في التحليلات والرسوم المتاحة.</p>
</div>

<h2>7. مثال من الواقع</h2>
<p>لنفترض أن مستشفى يستطلع رضا المرضى:</p>
<div class="table-wrap"><table>
<caption>رضا كل مريض</caption>
<thead>
<tr>
<th scope="col">المريض</th><th scope="col">الرضا</th></tr>
</thead>
<tbody>
<tr>
<td>P01</td><td>ممتاز</td></tr>
<tr>
<td>P02</td><td>مقبول</td></tr>
<tr>
<td>P03</td><td>جيد</td></tr>
</tbody>
</table>
</div>
<p>لفئات الرضا ترتيب واضح، فهذا متغير رتبي.</p>
<p>لكن الفئات ليست قياسات عددية حقيقية.</p>

<h2>8. المتغيرات الرتبية شائعة جدًا</h2>
<p>تظهر البيانات الرتبية باستمرار في:</p>
<ul class="bullets">
<li>المسوح</li>
<li>الاستبانات</li>
<li>أنظمة التقييم</li>
<li>فئات المخاطر</li>
<li>مقاييس الشدة الطبية</li>
<li>المستويات التعليمية</li>
</ul>
<p>من أشهر البنى الرتبية مقياس ليكرت المستعمل في المسوح، مثل:</p>
<ul class="bullets">
<li>لا أوافق بشدة</li>
<li>لا أوافق</li>
<li>محايد</li>
<li>أوافق</li>
<li>أوافق بشدة</li>
</ul>
<p>وفهم البنية الرتبية أساسي في الإحصاء التطبيقي وعلم البيانات.</p>
<img src="{{ 'descriptive/images/likert-scale.png' | relative_url }}" width="900" height="220" alt="مثال على مقياس ليكرت" style="margin-top:15px; max-width:100%; height:auto;">
<p>مقاييس ليكرت من الأمثلة الشائعة على القياس الرتبي.</p>
<div class="concept-box"><strong>ملاحظة مهمة:</strong><p>تحديد البنية الرتبية تحديدًا صحيحًا يساعد على تجنب الدقة الزائفة في التحليل الإحصائي.</p>
</div>
<h3>مثال Python</h3>
<p>ينشئ هذا المثال متغير رضا رتبيًا.</p>
<pre dir="ltr"><code>import pandas as pd

ratings = pd.Categorical(
    ["Poor", "Good", "Excellent"],
    categories=["Poor", "Fair", "Good", "Excellent"],
    ordered=True
)
</code></pre>
<h3>مثال R</h3>
<p>ينشئ هذا المثال عاملًا مرتبًا (ordered factor) في R.</p>
<pre dir="ltr"><code>ratings &lt;- factor(
  c("Poor", "Good", "Excellent"),
  levels = c("Poor", "Fair", "Good", "Excellent"),
  ordered = TRUE
)
</code></pre>
<p>اكتب الفئات مرتبةً دائمًا. فمن دون القائمة يرتّبها البرنامجان أبجديًا، فتصبح Excellent أدنى من Poor.</p>
<div class="summary-box"><h2>خلاصات الدرس</h2>
<ul class="bullets">
<li>للمتغيرات الاسمية فئات بلا ترتيب ذي معنى؛</li>
<li>للمتغيرات الرتبية فئات مرتبة؛</li>
<li>تحفظ المتغيرات الرتبية الترتيب، لا تساوي المسافات بالضرورة؛</li>
<li>الأرقام المستعملة رموزًا لا تنشئ بيانات عددية تلقائيًا؛</li>
<li>تتطلب الأنواع الفئوية المختلفة معاملة إحصائية مختلفة؛</li>
<li>يحسّن التصنيف الصحيح التفسير والتحليل.</li>
</ul>
</div>

<div class="lesson-nav">
<a class="btn btn-outline" href="/ar/descriptive/data-variables/categorical-vs-numerical/">→ السابق: الفئوية مقابل العددية</a>
<a class="btn" href="/ar/descriptive/data-variables/discrete-vs-continuous/">التالي: المنفصلة مقابل المتصلة ←</a>
</div>
</div></section>
