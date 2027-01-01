---
layout: default
title: "السياق والمعرفة بالمجال"
description: "كيف تدخل المعرفة بالموضوع في التحليل قبل الحساب وأثناءه وبعده، ولماذا يختلف معنى العدد نفسه، وكيف تتجنب تفسير النتائج وفق الرغبة."
permalink: /ar/applied-statistics/practice/context-and-domain-knowledge/
lang: ar
sidebar: false
learning_resource: true
translation_pair: context-and-domain-knowledge
---
<section class="hero hero-section">

  <div class="hero-card">

    <div class="badge-row">
      <span class="badge">الإحصاء التطبيقي</span>
      <span class="badge">الوحدة 7</span>
      <span class="badge">الممارسة</span>
      <span class="badge">السياق</span>
    </div>

    <h1>السياق والمعرفة بالمجال</h1>
    <p><a href="/applied-statistics/practice/context-and-domain-knowledge/" lang="en" dir="ltr">English version</a></p>

    <p class="lead">قد يكون العدد نفسه خبرًا جيدًا في موقف وعديم الفائدة في موقف آخر. والحساب لا يعرف الموقف.</p>
    <p class="lead">المعرفة بالمجال هي التي تقدّمه. وهي تحتاج أيضًا إلى قواعد، حتى لا تصبح وسيلة لتفسير أي نتيجة.</p>

    <div class="hero-actions">
      <a class="btn" href="/ar/applied-statistics/practice/understanding-limitations/">→ الدرس السابق</a>
      <a class="btn btn-outline" href="/ar/applied-statistics/">الصفحة الرئيسة للإحصاء التطبيقي ←</a>
    </div>

  </div>

</section>

<section>

<div class="content-narrow">

<h2>فحص واحد في موقفين</h2>
<p>يكتشف فحص 90% من الحالات (الحساسية)، وتكون نتيجته سلبية لدى 90% من الأشخاص غير المصابين (النوعية). وظهرت نتيجة شخص إيجابية. فما احتمال أن يكون مصابًا؟</p>
<div class="table-wrap" tabindex="0" role="region" aria-label="الفحص نفسه في موقفين">
<table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
<thead><tr><th scope="col">الموقف</th><th scope="col">نسبة المصابين</th><th scope="col">الاحتمال بعد نتيجة إيجابية</th></tr></thead>
<tbody>
<tr><td>مسح عام للسكان</td><td>1%</td><td>8%</td></tr>
<tr><td>عيادة متخصصة</td><td>30%</td><td>79%</td></tr>
</tbody>
</table>
</div>
<p>الفحص هو نفسه، ونفترض أن له الحساسية والنوعية نفسيهما في الموقفين. وقد تختلفان عمليًا، مثلًا لأن العيادة ترى حالات أكثر تقدمًا، وهي أسهل كشفًا.</p>
<p>وفي المسح العام تكون معظم النتائج الإيجابية إنذارات كاذبة، لأن المصابين قليلون جدًا. ولا تستطيع بيانات الفحص أن تبيّن ذلك، بل يجب أن يعرف أحد طبيعة الموقف. انظر <a href="/ar/probability/conditional/bayes-theorem/">نظرية بايز</a> لطريقة الحساب.</p>
<h2>أثر واحد في مجتمعين</h2>
<p>يخفّض برنامج خطرًا بمقدار الربع. ونفترض أن هذا الأثر النسبي هو نفسه في كل مكان:</p>
<div class="table-wrap" tabindex="0" role="region" aria-label="الأثر النسبي نفسه في مجتمعين">
<table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
<thead><tr><th scope="col">المجتمع</th><th scope="col">الخطر من دونه</th><th scope="col">الخطر معه</th><th scope="col">الحالات الأقل لكل 1,000</th></tr></thead>
<tbody>
<tr><td>خطر مرتفع</td><td>20%</td><td>15%</td><td>50</td></tr>
<tr><td>خطر منخفض</td><td>2%</td><td>1.5%</td><td>5</td></tr>
</tbody>
</table>
</div>
<p>لا يمكن لقرار يخص المجموعة الثانية أن يستخدم العدد 50 من المجموعة الأولى. أما هل ينتقل الأثر النسبي فعلًا من مجتمع إلى آخر، فهذا أيضًا سؤال للمعرفة بالموضوع.</p>
<h2>أين تدخل المعرفة؟</h2>
<div class="table-wrap" tabindex="0" role="region" aria-label="المعرفة بالمجال قبل التحليل وأثناءه وبعده">
<table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
<thead><tr><th scope="col">المرحلة</th><th scope="col">ما الذي تضيفه؟</th></tr></thead>
<tbody>
<tr><td>قبل التحليل</td><td>سؤالًا مفيدًا، والنتيجة المناسبة، والأسباب المشتركة التي ينبغي قياسها، وأصغر فرق مهم</td></tr>
<tr><td>أثناء التحليل</td><td>القيم المستحيلة أو المشكوك فيها، والوحدات والمجموعات المناسبة، وشكلًا معقولًا للنموذج</td></tr>
<tr><td>بعد التحليل</td><td>هل المقدار معقول؟ وما الذي قد يفسره غير ذلك؟ وأين ينطبق؟</td></tr>
</tbody>
</table>
</div>
<h2>المعرفة بالبيانات</h2>
<div class="example-box">
<p>تحتوي مجموعة بيانات لبالغين على طول مقداره 17.2 سم. يقبله البرنامج، أما من يعرف البيانات فيلاحظ فاصلة عشرية في غير مكانها، ويراجع السجل الأصلي.</p>
<p>وفي جدول مبيعات تظهر القيمة 999 في 40 موضعًا. وهي رمز للقيمة «غير معروف»، لا سعر.</p>
</div>
<p>صحّح مثل هذه القيم من مصدرها لا بالتخمين، واذكر ما الذي غيّرته.</p>
<h2>المعرفة بالأسباب</h2>
<p>نادرًا ما تبيّن البيانات وحدها أي المتغيرات ينبغي التعديل وفقها. فالسبب المشترك للتعرض والنتيجة ينبغي التعديل وفقه. أما المتغير الواقع على المسار بينهما فلا، إذا كان السؤال عن الأثر الكلي. وللتمييز بينهما يجب أن نعرف كيف تعمل العملية. ويقدّم درس <a href="/ar/modeling/multiple-regression/confounding/">الإرباك</a> أمثلة.</p>
<h2>هل المقدار معقول؟</h2>
<p>النتيجة التي تفوق كل ما هو معروف بكثير تستحق نظرة ثانية قبل الاحتفاء بها. ففي الدراسات الصغيرة تميل التقديرات التي تبلغ مستوى الدلالة إلى أن تكون أكبر من الحقيقة. افحص البيانات، ثم التحليل، ثم ابحث عن تكرار للدراسة.</p>
<p>في مختبر درس <a href="/ar/applied-statistics/practice/decisions-under-uncertainty/">القرارات في ظل عدم اليقين</a> ينفّذ الخيار المتشكك ذلك بالأعداد: فهو يجمع بين التقدير 5.1 نقاط والخبرة بأن معظم الآثار قريبة من 0، ويعطي 4.0.</p>
<h2>متى تضلل المعرفة؟</h2>
<ul class="bullets">
<li><strong>قصة لكل نتيجة:</strong> إذا كان الخبير يستطيع تفسير الزيادة والنقصان معًا، فلا قيمة للتفسير</li>
<li><strong>النتائج المتوقعة تُفحص أقل:</strong> طبّق الفحوص نفسها على النتائج المرغوبة وغير المرغوبة</li>
<li><strong>المكانة تحل محل الدليل:</strong> اسأل: ما المشاهدة التي قد تغيّر رأي الخبير؟</li>
</ul>
<p>وثمة وقاية بسيطة: دوّن الاتجاه المتوقع ومدى المقادير المعقولة والتعديلات المخطط لها قبل أن ترى النتائج.</p>
<h2>العمل معًا</h2>
<div class="table-wrap" tabindex="0" role="region" aria-label="أسئلة متبادلة بين المحلل وخبير الموضوع">
<table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
<thead><tr><th scope="col">يسأل المحلل</th><th scope="col">يسأل خبير الموضوع</th></tr></thead>
<tbody>
<tr><td>ما الفرق الذي له معنى؟</td><td>ما مدى يقيننا؟</td></tr>
<tr><td>كيف سُجّلت هذه القيم؟</td><td>ما الذي لا تستطيع البيانات إظهاره؟</td></tr>
<tr><td>ما الذي يؤثر في النتيجة غير ذلك؟</td><td>هل يعطي تحليل آخر الجواب نفسه؟</td></tr>
</tbody>
</table>
</div>
<h2>قائمة تحقق أخيرة للإحصاء التطبيقي</h2>
<ol>
<li>هل السؤال واضح، وهل يقود إلى قرار؟</li>
<li>هل يناسب التصميم السؤال؟</li>
<li>هل فُحصت البيانات ودُرست الافتراضات؟</li>
<li>هل ذُكر الأثر ووحدته وفترته؟</li>
<li>هل المقدار مهم للأشخاص المعنيين؟</li>
<li>أي قيد قد يغيّر الاستنتاج؟</li>
<li>ما الذي سيُراجع بعد القرار؟</li>
</ol>
<p>بهذا الدرس يكتمل الإحصاء التطبيقي. ولبناء نماذجك الخاصة تابع إلى <a href="/ar/modeling/">النمذجة الإحصائية</a>.</p>

<div class="summary-box">
<h2>خلاصة الدرس</h2>
<ul class="bullets">
<li>قد يقود العدد نفسه إلى استنتاجات مختلفة في مواقف مختلفة</li>
<li>المعرفة بالموضوع لازمة قبل التحليل وأثناءه وبعده</li>
<li>التعديل وفق متغيرات أخرى يحتاج إلى معرفة بالأسباب</li>
<li>دوّن توقعاتك قبل أن ترى النتائج</li>
<li>افحص النتائج المرغوبة بالعناية نفسها التي تفحص بها غير المرغوبة</li>
</ul>
</div>

<div class="lesson-nav">
<a class="btn btn-outline" href="/ar/applied-statistics/practice/understanding-limitations/">→ السابق: فهم القيود</a>
      <a class="btn" href="/ar/applied-statistics/">الصفحة الرئيسة للإحصاء التطبيقي ←</a>
</div>

</div>

</section>
