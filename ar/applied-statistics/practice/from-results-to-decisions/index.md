---
layout: default
title: "من النتائج إلى القرارات"
description: "حوّل النتيجة الإحصائية إلى قرار: حدّد البدائل، واحسب أثر التعادل، وقارنه بالفترة، ووازن بين تكلفة كل خطأ."
permalink: /ar/applied-statistics/practice/from-results-to-decisions/
lang: ar
sidebar: false
learning_resource: true
translation_pair: from-results-to-decisions
---
<section class="hero hero-section">

  <div class="hero-card">

    <div class="badge-row">
      <span class="badge">الإحصاء التطبيقي</span>
      <span class="badge">الوحدة 7</span>
      <span class="badge">الممارسة</span>
      <span class="badge">القرارات</span>
    </div>

    <h1>من النتائج إلى القرارات</h1>
    <p><a href="/applied-statistics/practice/from-results-to-decisions/" lang="en" dir="ltr">English version</a></p>

    <p class="lead">التحليل يقدّر أثرًا، والقرار يختار بين بدائل. وتحتاج الخطوة الثانية إلى معلومات ليست في البيانات.</p>
    <p class="lead">يبيّن هذا الدرس ما هذه المعلومات، وبأي ترتيب تُستخدم.</p>

    <div class="hero-actions">
      <a class="btn" href="/ar/applied-statistics/practice/">→ العودة إلى من التحليل إلى الممارسة</a>
      <a class="btn btn-outline" href="/ar/applied-statistics/practice/practical-vs-statistical-significance/">التالي: الأهمية العملية والدلالة الإحصائية ←</a>
    </div>

  </div>

</section>

<section>

<div class="content-narrow">

<h2>ما الذي لا تستطيع البيانات أن تخبرك به؟</h2>
<p>قارنت الدراسة المستخدمة في <a href="/ar/applied-statistics/reporting/writing-statistical-statements/">إعداد تقارير النتائج</a> طريقة تدريس جديدة بالطريقة المعتادة. وأعطت الطريقة الجديدة 5.1 نقاط إضافية في الامتحان (فترة الثقة 95% من 1.0 إلى 9.2، <span dir="ltr" style="white-space:nowrap">p = 0.015</span>).</p>
<p>هل ينبغي أن تغيّر المدرسة طريقتها؟ لا تجيب القيمة الاحتمالية عن هذا السؤال، ولا تجيب عنه الفترة وحدها. فعلى المدرسة أن تعرف أيضًا كم يكلف التغيير وكم تساوي النقطة الواحدة.</p>
<div class="table-wrap" tabindex="0" role="region" aria-label="أسئلة وراء القرار">
<table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
<thead><tr><th scope="col">السؤال</th><th scope="col">من يجيب عنه؟</th></tr></thead>
<tbody>
<tr><td>ما مقدار الأثر، وما مدى اليقين فيه؟</td><td>التحليل</td></tr>
<tr><td>كم يكلف كل بديل؟</td><td>المؤسسة</td></tr>
<tr><td>ما قيمة النتيجة؟</td><td>المتأثرون بها والمسؤولون عنها</td></tr>
<tr><td>ماذا يحدث إذا أخطأنا؟</td><td>المعرفة بالموضوع والقيم</td></tr>
</tbody>
</table>
</div>
<h2>الخطوة 1: حدّد البدائل</h2>
<p>نادرًا ما تكون «نعتمد الطريقة أو لا نفعل شيئًا» هي القائمة الكاملة. فقد تجري المدرسة تجربة أكبر، أو تعتمد الطريقة في بعض الصفوف فقط، أو تعتمدها الآن وتراجعها بعد سنة.</p>
<h2>الخطوة 2: احسب أثر التعادل</h2>
<p>لنفترض أن الطريقة الجديدة تكلف 30 لكل طالب، وأن المدرسة تقدّر قيمة النقطة الواحدة في الامتحان بمقدار 10. هذان العددان مفترضان لغرض المثال، أما في التطبيق فيحتاجان إلى نقاش.</p>
<div class="concept-box">
<strong>أثر التعادل:</strong>
<p>التكلفة ÷ قيمة الوحدة الواحدة، أي <span dir="ltr" style="white-space:nowrap">30 ÷ 10 = 3</span> نقاط. الأثر الحقيقي الذي يزيد على 3 نقاط يستحق تكلفته، والأثر الأصغر لا يستحقها.</p>
</div>
<p>ينقل أثر التعادل السؤال بعيدًا عن الصفر. فالمدرسة لا تحتاج إلى أثر يختلف عن 0، بل إلى أثر أكبر من 3.</p>
<h2>الخطوة 3: قارن الفترة به</h2>
<div class="table-wrap" tabindex="0" role="region" aria-label="أربع فترات وأثر تعادل مقداره 3 نقاط">
<table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
<thead><tr><th scope="col">الفترة 95%</th><th scope="col">العلاقة بالقيمة 3 نقاط</th><th scope="col">ما الذي توحي به؟</th></tr></thead>
<tbody>
<tr><td>من 4.2 إلى 6.0</td><td>كلها أعلى</td><td>البيانات تدعم الاعتماد</td></tr>
<tr><td>من 1.0 إلى 9.2</td><td>القيمة 3 داخلها</td><td>أفضل تقدير يرجّح الاعتماد، لكن الخسارة ممكنة</td></tr>
<tr><td>من 0.4 إلى 1.8</td><td>كلها أدنى</td><td>يوجد أثر، لكنه لا يغطي تكلفة الطريقة</td></tr>
<tr><td>من <span dir="ltr" style="white-space:nowrap">−2.0</span> إلى 2.4</td><td>كلها أدنى</td><td>لا يوجد ما يدعم الاعتماد</td></tr>
</tbody>
</table>
</div>
<p>الصف الثالث دالّ إحصائيًا، ومع ذلك لا تستحق الطريقة تكلفتها. ودراستنا في الصف الثاني.</p>
<h2>الخطوة 4: وازن بين الخطأين</h2>
<div class="table-wrap" tabindex="0" role="region" aria-label="القرارات وعواقبها">
<table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
<thead><tr><th scope="col">القرار</th><th scope="col">الأثر الحقيقي أكبر من 3</th><th scope="col">الأثر الحقيقي أصغر من 3</th></tr></thead>
<tbody>
<tr><td>الاعتماد</td><td>صواب</td><td>مال أُنفق مقابل فائدة أقل مما ينبغي</td></tr>
<tr><td>عدم الاعتماد</td><td>ضياع طريقة مفيدة</td><td>صواب</td></tr>
</tbody>
</table>
</div>
<p>يعامل المستوى المعتاد 5% النتيجة الإيجابية الكاذبة على أنها الخطأ الأشد في كل دراسة. أما في القرار الواقعي فتختلف التكاليف، وتعتمد أيضًا على إمكان التراجع عن القرار. فعقد مدته سنة واحدة يمكن إنهاؤه، والمبنى الجديد لا يمكن التراجع عنه.</p>
<h2>الخطوة 5: قرّر ودوّن السبب</h2>
<div class="example-box">
<p>«نعتمد الطريقة في جميع الصفوف لمدة سنة واحدة. فالمكسب المقدّر، وهو 5.1 نقاط، أعلى من قيمة التعادل لدينا وهي 3 نقاط. وتشمل الفترة (من 1.0 إلى 9.2) مكاسب أصغر أيضًا، ولذلك سنقارن نتائج الامتحانات من جديد في الصيف القادم.»</p>
</div>
<p>تجمع هذه العبارة بين النتيجة والعتبة وعدم اليقين المتبقي والمراجعة التالية. ومن لا يوافق عليها يستطيع أن يرى أي جزء منها يخالفه.</p>
<h2>حدّد العتبة قبل أن ترى النتيجة</h2>
<p>إذا اختيرت قيمة التعادل بعد التحليل، سهُل اختيار قيمة تناسب الرغبة. لذلك دوّنها في مرحلة التخطيط مع حجم العيّنة.</p>
<p>يحتوي درس <a href="/ar/applied-statistics/effect-sizes/confidence-intervals-in-interpretation/">فترات الثقة في التفسير</a> على أداة لاستكشاف الفترات وأصغر فرق مهم.</p>

<div class="summary-box">
<h2>خلاصة الدرس</h2>
<ul class="bullets">
<li>يحتاج القرار إلى التكاليف والقيم والبدائل إضافة إلى التقدير</li>
<li>أثر التعادل هو التكلفة مقسومة على قيمة الوحدة الواحدة</li>
<li>قارن الفترة بأثر التعادل، لا بالقيمة 0 فقط</li>
<li>تختلف تكلفة الخطأين الممكنين في العادة</li>
<li>اختر العتبة قبل معرفة النتائج</li>
</ul>
</div>

<div class="lesson-nav">
<a class="btn btn-outline" href="/ar/applied-statistics/practice/">→ الوحدة 7: من التحليل إلى الممارسة</a>
      <a class="btn" href="/ar/applied-statistics/practice/practical-vs-statistical-significance/">التالي: الأهمية العملية والدلالة الإحصائية ←</a>
</div>

</div>

</section>
