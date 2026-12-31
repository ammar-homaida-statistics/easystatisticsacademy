---
layout: default
title: "بنية البيانات ومجموعات البيانات"
description: "درس عربي في تنظيم مجموعات البيانات: الصفوف والأعمدة، والبنية المرتبة، ومشكلات البيانات غير المرتبة، مع أمثلة بلغتي Python وR."
permalink: /ar/descriptive/data-variables/data-structure-and-datasets/
lang: ar
sidebar: false
learning_resource: true
translation_pair: dv-data-structure-and-datasets
---
<section class="hero hero-section"><div class="hero-card">
<div class="badge-row"><span class="badge">الإحصاء الوصفي</span><span class="badge">الوحدة 1</span><span class="badge">مجموعات البيانات</span><span class="badge">البنية</span></div>
<h1>بنية البيانات ومجموعات البيانات</h1><p class="lead">يبدأ التحليل الإحصائي ببيانات منظّمة.</p>
<p class="lead">قبل حساب الملخصات أو بناء النماذج، علينا أن نفهم بنية مجموعات البيانات، وكيف تُنظَّم المعلومات، وكيف ترتبط المتغيرات بالمشاهدات.</p>
<p><a href="/descriptive/data-variables/data-structure-and-datasets/" lang="en" dir="ltr">English version</a> · <a href="/ar/descriptive/data-variables/discrete-vs-continuous/">الدرس السابق: المنفصلة مقابل المتصلة</a></p>
</div></section>
<section><div class="content-narrow">

<h2>1. ما مجموعة البيانات؟</h2>
<p><strong>مجموعة البيانات</strong> تجميع منظّم للبيانات.</p>
<p>تُبنى معظم مجموعات البيانات على هيئة جداول فيها صفوف وأعمدة.</p>
<p>مثال:</p>
<img src="{{ 'descriptive/images/dataset-structure.png' | relative_url }}" width="900" height="500" alt="بنية مجموعة بيانات" style="margin-top:15px; max-width:100%; height:auto;">
<p>تمثّل الصفوف عادةً المشاهدات، وتمثّل الأعمدة المتغيرات.</p>
<p>يمثّل هذا الجدول مجموعة بيانات منظّمة.</p>

<h2>2. الصفوف تمثّل المشاهدات</h2>
<p>في معظم مجموعات البيانات يمثّل كل صف مشاهدة واحدة أو وحدة واحدة.</p>
<p>في المثال أعلاه:</p>
<ul class="bullets">
<li>صف واحد = طالب واحد؛</li>
<li>كل طالب مشاهدة واحدة.</li>
</ul>
<p>يجمع الصف كل المعلومات المسجّلة عن وحدة واحدة.</p>
<div class="concept-box"><strong>الفكرة الأساسية:</strong><p>تمثّل الصفوف عادةً المشاهدات.</p>
<p>في معظم مجموعات البيانات الإحصائية تمثّل الصفوف المشاهدات وتمثّل الأعمدة المتغيرات، مع أن بعض البنى المتخصصة قد تختلف.</p>
</div>

<h2>3. الأعمدة تمثّل المتغيرات</h2>
<p>تمثّل الأعمدة عادةً المتغيرات.</p>
<p>في بيانات الطلاب:</p>
<ul class="bullets">
<li>العمر متغير؛</li>
<li>التخصص متغير؛</li>
<li>المعدل التراكمي متغير.</li>
</ul>
<p>يخزّن كل عمود القياسات أو الفئات لجميع المشاهدات.</p>
<div class="concept-box"><strong>الفكرة الأساسية:</strong><p>تمثّل الأعمدة عادةً متغيرات مقيسة على الوحدات.</p>
</div>

<h2>4. مجموعات البيانات تمثّل أنظمة حقيقية</h2>
<p>تستعمل برامج الجداول مثل Excel بنية الصفوف والأعمدة نفسها الشائعة في البيانات الإحصائية.</p>
<p>مجموعة البيانات ليست مجرد جدول أرقام.</p>
<p>بل هي تمثيل منظّم لنظام من العالم الواقعي.</p>
<p>أمثلة:</p>
<div class="table-wrap"><table>
<caption>ما تمثله مجموعات بيانات مختلفة</caption>
<thead>
<tr>
<th scope="col">مجموعة البيانات</th><th scope="col">ما تمثّله</th></tr>
</thead>
<tbody>
<tr>
<td>بيانات مستشفى</td><td>المرضى والقياسات الطبية</td></tr>
<tr>
<td>بيانات تجارية</td><td>العملاء والمعاملات</td></tr>
<tr>
<td>بيانات مسح</td><td>الأشخاص والإجابات</td></tr>
<tr>
<td>بيانات مناخية</td><td>قياسات بيئية</td></tr>
</tbody>
</table>
</div>
<p>يعتمد التحليل الإحصائي اعتمادًا كبيرًا على فهم ما تمثّله البيانات فعلًا.</p>
<p>وقيم البيانات وحدها غالبًا بلا معنى من دون فهم السياق والتعريفات وطريقة الجمع التي وراءها.</p>

<h2>5. البنية المرتبة للبيانات</h2>
<p>تُنظَّم مجموعات البيانات الجيدة عادةً ببنية نظيفة:</p>
<ul class="bullets">
<li>كل صف = مشاهدة واحدة؛</li>
<li>كل عمود = متغير واحد؛</li>
<li>كل خلية = قيمة مسجّلة واحدة.</li>
</ul>
<p>البنية الواضحة تحسّن الاتساق وتقلّل الأخطاء وتبسّط التحليل الإحصائي.</p>
<div class="concept-box"><strong>في التطبيق:</strong><p>تنظّم نافذة Data View في SPSS البيانات بصفوف للمشاهدات وأعمدة للمتغيرات.</p>
</div>

<h2>6. مثال على بيانات منظّمة</h2>
<div class="table-wrap"><table>
<caption>بيانات مرضى بصف واحد لكل مريض</caption>
<thead>
<tr>
<th scope="col">رقم المريض</th><th scope="col">العمر</th><th scope="col">ضغط الدم</th><th scope="col">مدخّن</th></tr>
</thead>
<tbody>
<tr>
<td>P01</td><td>54</td><td>140</td><td>نعم</td></tr>
<tr>
<td>P02</td><td>38</td><td>118</td><td>لا</td></tr>
<tr>
<td>P03</td><td>61</td><td>152</td><td>نعم</td></tr>
</tbody>
</table>
</div>
<p>من السهل تفسير هذه البيانات لأن:</p>
<ul class="bullets">
<li>الصفوف مشاهدات بوضوح؛</li>
<li>المتغيرات مسمّاة بوضوح؛</li>
<li>القيم منظّمة باتساق.</li>
</ul>

<h2>7. البيانات غير المرتبة تسبب المشكلات</h2>
<p>مجموعات البيانات سيئة البنية تسبب مشكلات تحليلية خطيرة.</p>
<p>ومن المشكلات الشائعة:</p>
<ul class="bullets">
<li>عدة متغيرات في عمود واحد؛</li>
<li>تسميات مفقودة؛</li>
<li>صيغ غير متسقة؛</li>
<li>سجلات أُدخلت مرتين بالخطأ؛</li>
<li>وحدات قياس مختلطة.</li>
</ul>
<p>ولا تُعدّ الصفوف المتعددة للوحدة نفسها خطأً إذا قيست الوحدة عدة مرات. وتحتاج هذه البيانات إلى عمود يحدد الوحدة وعمود يحدد زمن القياس أو مناسبته، وإلى تحليل لا يعامل الصفوف بوصفها مستقلة.</p>
<img src="{{ 'descriptive/images/clean-vs-messy-data.png' | relative_url }}" width="1000" height="500" alt="بنية بيانات نظيفة مقابل بنية غير مرتبة" style="margin-top:15px; max-width:100%; height:auto;">
<p>البنية الواضحة تحسّن الاتساق وتقلّل الأخطاء التحليلية.</p>
<p>ويصبح التحليل الإحصائي صعبًا حين تكون بنية البيانات غير واضحة.</p>

<h2>8. مجموعات البيانات قد تكون كبيرة أو صغيرة</h2>
<p>تحتوي بعض مجموعات البيانات على مشاهدات قليلة فقط.</p>
<p>وقد تحتوي أخرى على:</p>
<ul class="bullets">
<li>ملايين الصفوف؛</li>
<li>آلاف المتغيرات؛</li>
<li>تحديثات مستمرة في الزمن الحقيقي.</li>
</ul>
<p>ومهما كان الحجم تنطبق المبادئ البنيوية نفسها.</p>

<h2>9. بنية البيانات أساس علم البيانات</h2>
<p>فهم مجموعات البيانات ضروري من أجل:</p>
<ul class="bullets">
<li>الإحصاء الوصفي</li>
<li>عرض البيانات بيانيًا</li>
<li>تعلم الآلة</li>
<li>أنظمة قواعد البيانات</li>
<li>النمذجة الإحصائية</li>
<li>تنظيف البيانات</li>
</ul>
<p>يبدأ معظم تحليل البيانات الحديث بمجموعات بيانات منظّمة.</p>

<h2>10. التفكير الإحصائي الجيد يبدأ بتنظيم البيانات</h2>
<p>قبل إجراء الحسابات يسأل الإحصائيون أولًا:</p>
<ul class="bullets">
<li>ما الوحدات؟</li>
<li>ما المتغيرات؟</li>
<li>كيف جُمعت البيانات؟</li>
<li>هل البنية موثوقة؟</li>
<li>هل المشاهدات مستقلة؟</li>
</ul>
<p>الفهم السليم لمجموعات البيانات يحسّن كل تحليل لاحق.</p>
<div class="concept-box"><strong>ملاحظة مهمة:</strong><p>كثير من المشكلات الإحصائية هي في الحقيقة مشكلات في بنية البيانات.</p>
<p>وقد يؤدي سوء التنظيم إلى تحليل مضلل حتى قبل تطبيق أي طريقة إحصائية.</p>
</div>
<h3>مثال Python</h3>
<p>ينشئ هذا المثال مجموعة بيانات بسيطة باستعمال DataFrame.</p>
<pre dir="ltr"><code>import pandas as pd

data = pd.DataFrame({
    "Age": [20, 22, 21],
    "GPA": [3.5, 3.9, 3.2]
})
</code></pre>
<img src="{{ 'descriptive/images/Python_output_Create_dataset.png' | relative_url }}" width="958" height="577" alt="مخرجات Python تعرض DataFrame" style="margin-top:15px; max-width:100%; height:auto;">
<h3>مثال R</h3>
<p>ينشئ هذا المثال مجموعة بيانات باستعمال data frame.</p>
<pre dir="ltr"><code>data &lt;- data.frame(
  Age = c(20, 22, 21),
  GPA = c(3.5, 3.9, 3.2)
)
</code></pre>
<img src="{{ 'descriptive/images/R_output_Create_dataset.png' | relative_url }}" width="200" height="127" alt="مخرجات R تعرض data frame" style="margin-top:15px; max-width:100%; height:auto;">
<div class="summary-box"><h2>خلاصات الدرس</h2>
<ul class="bullets">
<li>مجموعة البيانات تجميع منظّم للبيانات؛</li>
<li>تمثّل الصفوف عادةً المشاهدات؛</li>
<li>تمثّل الأعمدة عادةً المتغيرات؛</li>
<li>تمثّل مجموعات البيانات مشاهدات منظّمة لأنظمة من العالم الواقعي؛</li>
<li>البنية النظيفة تزيد موثوقية التحليل؛</li>
<li>فهم تنظيم البيانات أساسي في الإحصاء وعلم البيانات.</li>
</ul>
</div>

<div class="lesson-nav">
<a class="btn btn-outline" href="/ar/descriptive/data-variables/discrete-vs-continuous/">→ السابق: المنفصلة مقابل المتصلة</a>
<a class="btn" href="/ar/descriptive/data-variables/measurement-scales/">التالي: مقاييس القياس ←</a>
</div>
</div></section>
