---
layout: default
title: "الوحدات والمشاهدات والمتغيرات"
description: "درس عربي في بنية مجموعة البيانات: ما الوحدة وما المشاهدة وما المتغير، ولماذا يغيّر الخلط بينها تفسير التحليل، مع أمثلة بجداول وشيفرة."
permalink: /ar/descriptive/data-variables/units-observations-and-variables/
lang: ar
sidebar: false
learning_resource: true
translation_pair: dv-units-observations-and-variables
---
<section class="hero hero-section"><div class="hero-card">
<div class="badge-row"><span class="badge">الإحصاء الوصفي</span><span class="badge">الوحدة 1</span><span class="badge">بنية البيانات</span><span class="badge">مفاهيم أساسية</span></div>
<h1>الوحدات والمشاهدات والمتغيرات</h1><p class="lead">لكل مجموعة بيانات بنية.</p>
<p class="lead">لفهم الإحصاء فهمًا صحيحًا ينبغي التمييز بوضوح بين: الكيانات المدروسة، والمشاهدات المسجّلة، والمتغيرات المقيسة عليها.</p>
<p><a href="/descriptive/data-variables/units-observations-and-variables/" lang="en" dir="ltr">English version</a> · <a href="/ar/descriptive/data-variables/what-does-it-mean-to-describe-data/">الدرس السابق: ماذا يعني أن «نصف» البيانات؟</a></p>
</div></section>
<section><div class="content-narrow">

<h2>1. البنية الأساسية لمجموعة البيانات</h2>
<p>يمكن النظر إلى معظم مجموعات البيانات على أنها جداول.</p>
<p>فمثلًا، العبارة:</p>
<div class="table-wrap"><table>
<caption>بيانات طلاب بصف واحد لكل طالب</caption>
<thead>
<tr>
<th scope="col">الطالب</th><th scope="col">العمر</th><th scope="col">التخصص</th><th scope="col">المعدل التراكمي (GPA)</th></tr>
</thead>
<tbody>
<tr>
<td>أليس</td><td>20</td><td>الأحياء</td><td>3.5</td></tr>
<tr>
<td>عمر</td><td>22</td><td>الإحصاء</td><td>3.9</td></tr>
<tr>
<td>سارة</td><td>21</td><td>الهندسة</td><td>3.2</td></tr>
</tbody>
</table>
</div>
<p>تمثّل الصفوف عادةً المشاهدات، وتمثّل الأعمدة المتغيرات.</p>
<p>يحتوي هذا الجدول وحده على لغة الإحصاء الأساسية:</p>
<ul class="bullets">
<li>الوحدات</li>
<li>المشاهدات</li>
<li>المتغيرات</li>
</ul>
<p>وفهم هذه الأفكار فهمًا صحيحًا أمر أساسي.</p>

<h2>2. ما الوحدة؟</h2>
<p><strong>الوحدة</strong> هي الكيان المدروس.</p>
<p>الوحدات هي «الأشياء» التي تُجمع البيانات عنها.</p>
<p>في كثير من مجموعات البيانات تظهر كل وحدة مرة واحدة فقط. وفي حالات أكثر تقدمًا قد تُرصد الوحدة نفسها عدة مرات.</p>
<p>تختلف الوحدات باختلاف الدراسة، فقد تكون:</p>
<div class="grid grid-2"><div class="card"><h3>أمثلة على الوحدات</h3>
<ul class="bullets">
<li>طلابًا</li>
<li>مرضى</li>
<li>دولًا</li>
<li>شركات</li>
<li>منتجات</li>
<li>مواقع إلكترونية</li>
</ul>
</div>
<div class="card"><h3>طريقة أخرى للتفكير</h3>
<p>الوحدة هي الشيء الذي تُسجَّل القياسات عنه.</p>
</div>
</div>
<div class="concept-box"><strong>الفكرة الأساسية:</strong><p>الوحدات ليست هي القياسات، بل هي الكيانات التي تُقاس.</p>
</div>

<h2>3. ما المشاهدة؟</h2>
<p><strong>المشاهدة</strong> هي مجموعة القيم المسجّلة عن وحدة واحدة في مناسبة قياس واحدة. وإذا قيست كل وحدة مرة واحدة فقط كانت لكل وحدة مشاهدة واحدة.</p>
<p>في مجموعة البيانات يمثّل كل صف عادةً مشاهدة واحدة.</p>
<p>فمثلًا، العبارة:</p>
<div class="table-wrap"><table>
<caption>مشاهدة واحدة من بيانات الطلاب</caption>
<thead>
<tr>
<th scope="col">الطالب</th><th scope="col">العمر</th><th scope="col">التخصص</th><th scope="col">المعدل التراكمي (GPA)</th></tr>
</thead>
<tbody>
<tr>
<td>عمر</td><td>22</td><td>الإحصاء</td><td>3.9</td></tr>
</tbody>
</table>
</div>
<p>هذا الصف كله مشاهدة واحدة.</p>
<p>وهو يضم جميع القياسات المسجّلة لتلك الوحدة.</p>

<h2>4. ما المتغير؟</h2>
<p><strong>المتغير</strong> خاصية تُقاس على كل وحدة.</p>
<p>تختلف المتغيرات من وحدة إلى أخرى.</p>
<p>وتحدّد المتغيرات أنواع الأسئلة والتحليلات الإحصائية الممكنة.</p>
<p>في بيانات الطلاب:</p>
<ul class="bullets">
<li>العمر متغير؛</li>
<li>التخصص متغير؛</li>
<li>المعدل التراكمي متغير.</li>
</ul>
<p>تُمثَّل المتغيرات عادةً أعمدةً في البيانات الجدولية.</p>
<div class="example-box"><strong>مهم:</strong><p>يجب أن يكون المتغير قادرًا على أخذ قيم مختلفة.</p>
<p>ولو كان لجميع الطلاب المعدل نفسه تمامًا، لما تغيّر المعدل فعليًا في تلك البيانات.</p>
</div>

<h2>5. الصفوف والأعمدة في البيانات الإحصائية</h2>
<div class="table-wrap"><table>
<caption>أجزاء مجموعة البيانات ومعناها</caption>
<thead>
<tr>
<th scope="col">جزء البيانات</th><th scope="col">المعنى</th></tr>
</thead>
<tbody>
<tr>
<td>الصفوف</td><td>المشاهدات</td></tr>
<tr>
<td>الأعمدة</td><td>المتغيرات</td></tr>
<tr>
<td>الجدول كله</td><td>مجموعة البيانات</td></tr>
</tbody>
</table>
<div class="example-box"><strong>مهم:</strong><p>في بعض مجموعات البيانات تمثّل الصفوف قياسات متكررة لا أفرادًا مختلفين.</p>
</div>
</div>
<p>تظهر بنية الصفوف والأعمدة هذه في الإحصاء وتعلم الآلة وقواعد البيانات وعلم البيانات.</p>
<div class="concept-box"><strong>في التطبيق:</strong><p>في نافذة Data View في SPSS:</p>
<ul class="bullets">
<li>تمثّل الصفوف المشاهدات؛</li>
<li>تمثّل الأعمدة المتغيرات.</li>
</ul>
<img src="{{ 'descriptive/images/SPSS_Data_View.png' | relative_url }}" width="1885" height="840" alt="مخطط بنية مجموعة البيانات" style="margin-top:15px; max-width:100%; height:auto;">
</div>

<h2>6. لماذا يهمّ هذا التمييز؟</h2>
<p>الخلط بين الوحدات والمشاهدات والمتغيرات يسبب أخطاء إحصائية خطيرة.</p>
<p>فمثلًا، العبارة:</p>
<ul class="bullets">
<li>استعمال وحدة خاطئة يغيّر التفسير؛</li>
<li>الجمع بين مشاهدات غير متوافقة يفسد التحليل؛</li>
<li>سوء فهم المتغيرات يقود إلى طرائق خاطئة؛</li>
<li>الخطأ في نوع المتغير يؤدي إلى طرائق إحصائية غير صحيحة.</li>
</ul>
<p>يبدأ التفكير الإحصائي بتحديد بنية البيانات تحديدًا صحيحًا.</p>

<h2>7. مثال من الواقع</h2>
<p>لنفترض أن مستشفى يدرس المرضى.</p>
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
</tbody>
</table>
</div>
<ul class="bullets">
<li>الوحدات = المرضى</li>
<li>المشاهدات = الصفوف</li>
<li>المتغيرات = العمر وضغط الدم وحالة التدخين</li>
</ul>
<p>وتصبح هذه البنية أساسًا لكل تحليل إحصائي لاحق.</p>

<h2>8. مجموعات البيانات تمثّل أنظمة واقعية</h2>
<p>مجموعات البيانات ليست مجرد جداول.</p>
<p>تخزّن برامج الجداول مثل Excel البيانات ببنية الصفوف والأعمدة نفسها المستعملة في الإحصاء وعلم البيانات.</p>
<p>وهي تمثيلات منظّمة لأنظمة من العالم الواقعي.</p>
<p>يتطلب فهم مجموعة البيانات معرفة السياق، ومنه كيف جُمعت البيانات وما الذي يمثّله كل متغير فعلًا.</p>
<p>يعتمد التحليل الإحصائي على فهم:</p>
<ul class="bullets">
<li>ما الذي تمثّله الوحدات حقًا؛</li>
<li>كيف قيست المتغيرات؛</li>
<li>هل المشاهدات موثوقة؛</li>
<li>هل بنية البيانات منطقية.</li>
</ul>
<p>يبدأ الإحصاء الجيد قبل الصيغ بكثير.</p>
<div class="concept-box"><strong>الخلاصة الأساسية:</strong><p>يبدأ التحليل الإحصائي بفهم ما تمثّله البيانات، لا بتطبيق الصيغ فورًا.</p>
</div>
<div><h3>مثال Python</h3>
<p>تنشئ هذه الشيفرة مجموعة بيانات بسيطة باستعمال بنية DataFrame.</p>
<pre dir="ltr"><code>import pandas as pd

data = pd.DataFrame({
    "Age": [20, 22, 21],
    "GPA": [3.5, 3.9, 3.2]
})
</code></pre>
<h3>مثال R</h3>
<p>تنشئ هذه الشيفرة مجموعة بيانات باستعمال data frame.</p>
<pre dir="ltr"><code>data &lt;- data.frame(
  Age = c(20, 22, 21),
  GPA = c(3.5, 3.9, 3.2)
)
</code></pre>
</div>
<div class="summary-box"><h2>خلاصات الدرس</h2>
<ul class="bullets">
<li>الوحدات هي الكيانات المدروسة؛</li>
<li>المشاهدة سجل وحدة واحدة في مناسبة قياس واحدة؛</li>
<li>المتغيرات خصائص تُقاس على الوحدات؛</li>
<li>تمثّل الصفوف عادةً المشاهدات؛</li>
<li>تمثّل الأعمدة عادةً المتغيرات؛</li>
<li>يبدأ التفكير الإحصائي الصحيح بفهم بنية البيانات.</li>
</ul>
</div>

<div class="lesson-nav">
<a class="btn btn-outline" href="/ar/descriptive/data-variables/what-does-it-mean-to-describe-data/">→ السابق: ماذا يعني أن «نصف» البيانات؟</a>
<a class="btn" href="/ar/descriptive/data-variables/categorical-vs-numerical/">التالي: الفئوية مقابل العددية ←</a>
</div>
</div></section>
