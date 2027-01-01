---
layout: default
title: مختبر البرمجة
seo_title: "مختبر البرمجة: تمارين الإحصاء في R وPython"
description: "تمارين عملية في R وPython للإحصاء: توقّع المخرجات، واكتب الشيفرة، واستعن بالتلميحات، ثم تحقق من إجابتك. تمارين المستوى المبتدئ كلها بالعربية."
permalink: /ar/code-lab/
lang: ar
sidebar: false
paths_styles: true
learning_resource: true
translation_pair: code-lab-section
---
{% include code-lab-styles.html %}

<div class="esa-paths clab">

<!-- Code Lab hero -->
<section class="esa-paths-hero" aria-labelledby="esa-codelab-title">
  <p class="esa-paths-eyebrow">مختبر البرمجة · <span dir="ltr">R · Python</span></p>
  <h1 id="esa-codelab-title">تعلّم البرمجة الإحصائية بالممارسة.</h1>
  <p class="esa-paths-lead">
    تمارين قصيرة ومركّزة في R وPython جنبًا إلى جنب. توقّع ما تفعله الشيفرة، واكتب حلك،
    ولا تفتح التلميحات إلا عند الحاجة، ثم قارن إجابتك بنتيجة متحقَّق منها.
    وتتدرج التمارين من الخطوات الأولى إلى الحوسبة الإحصائية المتقدمة.
  </p>
  <p><a style="color:#fff;text-decoration:underline" href="/code-lab/" lang="en" dir="ltr">English version</a></p>
  <div class="esa-paths-actions">
    <a class="esa-paths-button esa-paths-button--primary" href="/ar/code-lab/beginner/vectors-and-arrays/recycling-and-broadcasting/">ابدأ بالتمرين 1.1 ←</a>
    <a class="esa-paths-button esa-paths-button--secondary" href="#levels">كل المستويات</a>
  </div>
</section>

<!-- ARABIC EXERCISES -->
<section class="section" id="exercises">
  <div class="section-head">
    <h2>التمارين المتاحة بالعربية</h2>
    <p>المستوى المبتدئ كاملًا: 18 تمرينًا في ست مجموعات. والمستوى المتوسط: 12 تمرينًا في أربع مجموعات. والمستوى المتقدم: 6 تمارين في مجموعتين.</p>
  </div>

  <div class="grid grid-3">
    <div class="card">
      <h3>1.1 إعادة التدوير والبث</h3>
      <p>كيف تجمع R وNumPy متجهات مختلفة الأطوال، وكيف تمركز أعمدة مصفوفة بلا خطأ صامت.</p>
      <a class="card-foot" href="/ar/code-lab/beginner/vectors-and-arrays/recycling-and-broadcasting/">افتح التمرين 1.1 ←</a>
    </div>
    <div class="card">
      <h3>1.2 القيم المفقودة</h3>
      <p>ثلاثة إعدادات افتراضية مختلفة في R وNumPy وpandas، وكيف تذكر عدد القيم المستعملة.</p>
      <a class="card-foot" href="/ar/code-lab/beginner/vectors-and-arrays/missing-values/">افتح التمرين 1.2 ←</a>
    </div>
    <div class="card">
      <h3>1.3 مقارنة الأعداد العشرية</h3>
      <p>لماذا تفشل المقارنة التامة، وكيف تستعمل هامش سماح.</p>
      <a class="card-foot" href="/ar/code-lab/beginner/vectors-and-arrays/comparing-decimals/">افتح التمرين 1.3 ←</a>
    </div>
    <div class="card">
      <h3>2.1 العوامل والفئات</h3>
      <p>لماذا يعيد تحويل العامل إلى أعداد رموزًا لا قيمًا، وكيف تستعيد القيم الأصلية.</p>
      <a class="card-foot" href="/ar/code-lab/beginner/data-types/factors-and-categories/">افتح التمرين 2.1 ←</a>
    </div>
    <div class="card">
      <h3>2.2 نص كان ينبغي أن يكون أعدادًا</h3>
      <p>كيف تحوّل قيمة نصية واحدة عمودًا كاملًا إلى نص، وكيف تعدّ ما ضاع عند إعادته.</p>
      <a class="card-foot" href="/ar/code-lab/beginner/data-types/text-to-numbers/">افتح التمرين 2.2 ←</a>
    </div>
    <div class="card">
      <h3>2.3 القيم المنطقية</h3>
      <p>العدّ والنسب بقيم TRUE وFALSE، والجمع بين شرطين من دون أخطاء.</p>
      <a class="card-foot" href="/ar/code-lab/beginner/data-types/logical-values/">افتح التمرين 2.3 ←</a>
    </div>
    <div class="card">
      <h3>3.1 ترشيح الصفوف مع قيم مفقودة</h3>
      <p>ما يفعله الترشيح بالقيم المفقودة في R وpandas، وكيف تذكر من استُبعد.</p>
      <a class="card-foot" href="/ar/code-lab/beginner/data-frames/filtering-rows-with-missing-values/">افتح التمرين 3.1 ←</a>
    </div>
    <div class="card">
      <h3>3.2 الملخصات حسب المجموعات</h3>
      <p>المجموعة المفقودة التي تختفي من الجدول، وكيف تُظهرها.</p>
      <a class="card-foot" href="/ar/code-lab/beginner/data-frames/grouped-summaries/">افتح التمرين 3.2 ←</a>
    </div>
    <div class="card">
      <h3>3.3 دمج الجداول</h3>
      <p>صفوف تختفي وصفوف تتكرر عند الدمج، وفحصان يكشفان ذلك.</p>
      <a class="card-foot" href="/ar/code-lab/beginner/data-frames/joining-tables/">افتح التمرين 3.3 ←</a>
    </div>
    <div class="card">
      <h3>4.1 الانحراف المعياري</h3>
      <p>لماذا تعطي R وNumPy قيمتين مختلفتين للأعداد نفسها، وكيف توحّدهما.</p>
      <a class="card-foot" href="/ar/code-lab/beginner/describing-data/standard-deviation-divisor/">افتح التمرين 4.1 ←</a>
    </div>
    <div class="card">
      <h3>4.2 المئينات والربيعات</h3>
      <p>تسعة تعريفات لمئين العيّنة، وكيف تعيد إنتاج ربيعات كل برنامج.</p>
      <a class="card-foot" href="/ar/code-lab/beginner/describing-data/quantiles-and-quartiles/">افتح التمرين 4.2 ←</a>
    </div>
    <div class="card">
      <h3>4.3 تقريب الأعداد في التقارير</h3>
      <p>التقريب إلى الزوجي، وأثر التخزين الثنائي، ومتى تقرّب.</p>
      <a class="card-foot" href="/ar/code-lab/beginner/describing-data/rounding-for-reports/">افتح التمرين 4.3 ←</a>
    </div>
    <div class="card">
      <h3>5.1 فترات المدرّج التكراري</h3>
      <p>عدد الفترات وحدودها وقاعدة الحد، وكيف تحصل على المدرّج نفسه في اللغتين.</p>
      <a class="card-foot" href="/ar/code-lab/beginner/first-plots/histogram-bins/">افتح التمرين 5.1 ←</a>
    </div>
    <div class="card">
      <h3>5.2 القيم الشاذة في المخطط الصندوقي</h3>
      <p>لماذا تكون النقطة نفسها شاذة في برنامج وعادية في آخر.</p>
      <a class="card-foot" href="/ar/code-lab/beginner/first-plots/boxplot-outliers/">افتح التمرين 5.2 ←</a>
    </div>
    <div class="card">
      <h3>5.3 ترتيب مخطط الأعمدة</h3>
      <p>الترتيب الأبجدي والترتيب بحسب التكرار والترتيب ذو المعنى.</p>
      <a class="card-foot" href="/ar/code-lab/beginner/first-plots/bar-chart-order/">افتح التمرين 5.3 ←</a>
    </div>
    <div class="card">
      <h3>6.1 دالتك الأولى</h3>
      <p>القيمة المُعادة، وفحص المدخلات، والخطأ المعياري مع قيم مفقودة.</p>
      <a class="card-foot" href="/ar/code-lab/beginner/functions-and-loops/first-function/">افتح التمرين 6.1 ←</a>
    </div>
    <div class="card">
      <h3>6.2 الحلقات والمدخلات الفارغة</h3>
      <p>لماذا يفشل <code dir="ltr">1:length(x)</code> مع متجه فارغ، وما البديل.</p>
      <a class="card-foot" href="/ar/code-lab/beginner/functions-and-loops/loops-and-empty-input/">افتح التمرين 6.2 ←</a>
    </div>
    <div class="card">
      <h3>6.3 حلقة أم شيفرة متجهية</h3>
      <p>لماذا تحتاج <code dir="ltr">if</code> إلى قيمة واحدة، وكيف تختبر نسخة بأخرى.</p>
      <a class="card-foot" href="/ar/code-lab/beginner/functions-and-loops/loop-or-vectorised/">افتح التمرين 6.3 ←</a>
    </div>
    <div class="card">
      <h3>7.1 البذور العشوائية</h3>
      <p>لماذا توضع البذرة خارج الحلقة، وكيف يعيد غيرك إنتاج محاكاتك.</p>
      <a class="card-foot" href="/ar/code-lab/intermediate/simulation/random-seeds/">افتح التمرين 7.1 ←</a>
    </div>
    <div class="card">
      <h3>7.2 تغطية الفترة</h3>
      <p>كم مرة تحتوي فترة الثقة على القيمة الحقيقية، وما يكلفه استعمال 1.96.</p>
      <a class="card-foot" href="/ar/code-lab/intermediate/simulation/interval-coverage/">افتح التمرين 7.2 ←</a>
    </div>
    <div class="card">
      <h3>7.3 خطأ مونت كارلو</h3>
      <p>كم تكرارًا تحتاج المحاكاة، وأي أرقام النتيجة ليست إلا ضجيجًا.</p>
      <a class="card-foot" href="/ar/code-lab/intermediate/simulation/monte-carlo-error/">افتح التمرين 7.3 ←</a>
    </div>
    <div class="card">
      <h3>8.1 الإجابات المعروفة</h3>
      <p>لماذا لا يثبت الاختبار الذي لا يمكن أن يفشل شيئًا.</p>
      <a class="card-foot" href="/ar/code-lab/intermediate/testing/known-answers/">افتح التمرين 8.1 ←</a>
    </div>
    <div class="card">
      <h3>8.2 الحالات الحدّية</h3>
      <p>صفر نجاحات ومجموعة فارغة وعدد مستحيل: أين تختبئ الأخطاء.</p>
      <a class="card-foot" href="/ar/code-lab/intermediate/testing/edge-cases/">افتح التمرين 8.2 ←</a>
    </div>
    <div class="card">
      <h3>8.3 المقارنة بمرجع</h3>
      <p>مئات المقارنات العشوائية تكشف خطأ يخفيه مثال واحد.</p>
      <a class="card-foot" href="/ar/code-lab/intermediate/testing/reference-check/">افتح التمرين 8.3 ←</a>
    </div>
    <div class="card">
      <h3>9.1 المعادلات الطبيعية أم QR</h3>
      <p>الصيغة الصحيحة التي تعطي حدًّا ثابتًا خاطئًا، والبديل الآمن.</p>
      <a class="card-foot" href="/ar/code-lab/intermediate/linear-algebra/normal-equations-or-qr/">افتح التمرين 9.1 ←</a>
    </div>
    <div class="card">
      <h3>9.2 الأعمدة الزائدة</h3>
      <p>ماذا تفعل R وNumPy حين يكرر عمود ما في الأعمدة الأخرى.</p>
      <a class="card-foot" href="/ar/code-lab/intermediate/linear-algebra/redundant-columns/">افتح التمرين 9.2 ←</a>
    </div>
    <div class="card">
      <h3>9.3 التمركز وتغيير المقياس</h3>
      <p>النموذج نفسه بأعداد لا يفقد فيها الحاسوب أرقامه.</p>
      <a class="card-foot" href="/ar/code-lab/intermediate/linear-algebra/centring-and-scaling/">افتح التمرين 9.3 ←</a>
    </div>
    <div class="card">
      <h3>10.1 قراءة رسالة الخطأ</h3>
      <p>أين يتوقف البرنامج، وأين يقع السبب فعلًا.</p>
      <a class="card-foot" href="/ar/code-lab/intermediate/debugging/reading-errors/">افتح التمرين 10.1 ←</a>
    </div>
    <div class="card">
      <h3>10.2 الأخطاء الصامتة</h3>
      <p>دالة تعمل وتعطي عددًا معقولًا لكنه خاطئ.</p>
      <a class="card-foot" href="/ar/code-lab/intermediate/debugging/silent-errors/">افتح التمرين 10.2 ←</a>
    </div>
    <div class="card">
      <h3>10.3 المثال الأصغر</h3>
      <p>من 1000 صف إلى الصفين اللذين يسببان الخطأ.</p>
      <a class="card-foot" href="/ar/code-lab/intermediate/debugging/minimal-example/">افتح التمرين 10.3 ←</a>
    </div>
    <div class="card">
      <h3>11.1 فترة بوتستراب</h3>
      <p>خطأ معياري صفري سببه وسيط واحد منسي، وفترة مئينية تتحقق منها.</p>
      <a class="card-foot" href="/ar/code-lab/advanced/resampling/bootstrap-interval/">افتح التمرين 11.1 ←</a>
    </div>
    <div class="card">
      <h3>11.2 اختبار التباديل</h3>
      <p>لماذا لا تكون القيمة الاحتمالية صفرًا، وكيف يغيّر التقريب النتيجة.</p>
      <a class="card-foot" href="/ar/code-lab/advanced/resampling/permutation-test/">افتح التمرين 11.2 ←</a>
    </div>
    <div class="card">
      <h3>11.3 بوتستراب العناقيد</h3>
      <p>سحب صفوف دراسية كاملة، ومرشّح يحذف المكرر منها بصمت.</p>
      <a class="card-foot" href="/ar/code-lab/advanced/resampling/cluster-bootstrap/">افتح التمرين 11.3 ←</a>
    </div>
    <div class="card">
      <h3>12.1 تشغيل واحد نظيف</h3>
      <p>كل خطوة دالة، والبيانات الخام لا تتغير، ولكل استبعاد سببه وعدده.</p>
      <a class="card-foot" href="/ar/code-lab/advanced/reproducibility/one-clean-run/">افتح التمرين 12.1 ←</a>
    </div>
    <div class="card">
      <h3>12.2 تدفقات عشوائية مستقلة</h3>
      <p>سيناريو جديد أو ترتيب آخر لا يغيّر أي نتيجة قديمة.</p>
      <a class="card-foot" href="/ar/code-lab/advanced/reproducibility/independent-random-streams/">افتح التمرين 12.2 ←</a>
    </div>
    <div class="card">
      <h3>12.3 كشف التغيّرات</h3>
      <p>بصمة الملف وإصدار البرنامج وهامش سماح: ما الذي تغيّر؟</p>
      <a class="card-foot" href="/ar/code-lab/advanced/reproducibility/detect-changes/">افتح التمرين 12.3 ←</a>
    </div>
  </div>
</section>

<!-- LEVELS -->
<section class="section" id="levels">
  <div class="section-head">
    <h2>ثلاثة مستويات</h2>
    <p>ينقسم كل مستوى إلى مجموعات صغيرة من التمارين. وتُنشر المجموعات واحدة بعد أخرى بعد التحقق من كل إجابة في اللغتين R وPython.</p>
  </div>

  <div class="grid grid-3">

    <div class="card">
      <span class="clab-level-badge">المستوى 1</span>
      <h3>المبتدئ</h3>
      <p>المتجهات والمصفوفات، وأنواع البيانات، وإطارات البيانات، والملخصات والرسوم. أكثر سلوكيات R وPython مفاجأةً للمستخدمين الجدد.</p>
      <p class="muted-mini">الحالة: متاح · 18 تمرينًا (كلها بالعربية)</p>
      <a class="card-foot" href="/ar/code-lab/beginner/">افتح المستوى المبتدئ ←</a>
    </div>

    <div class="card">
      <span class="clab-level-badge">المستوى 2</span>
      <h3>المتوسط</h3>
      <p>كتابة الدوال واختبارها، والمحاكاة ومونت كارلو، والجبر الخطي العددي للانحدار، وتصحيح شيفرة لم تكتبها أنت.</p>
      <p class="muted-mini">الحالة: متاح · 12 تمرينًا (كلها بالعربية)</p>
      <a class="card-foot" href="/ar/code-lab/intermediate/">افتح المستوى المتوسط ←</a>
    </div>

    <div class="card">
      <span class="clab-level-badge">المستوى 3</span>
      <h3>المتقدم</h3>
      <p>بوتستراب واختبارات التباديل مكتوبة من البداية، وسير العمل القابل لإعادة الإنتاج. ومن المخطط له: الأداء، والحزم الصغيرة، والبيانات بلغة SQL.</p>
      <p class="muted-mini">الحالة: متاح · 6 تمارين (كلها بالعربية)</p>
      <a class="card-foot" href="/ar/code-lab/advanced/">افتح المستوى المتقدم ←</a>
    </div>

  </div>
</section>

<!-- HOW AN EXERCISE WORKS -->
<section class="section section-soft">
  <div class="section-head">
    <h2>كيف يعمل كل تمرين؟</h2>
    <p>الخطوات الخمس نفسها دائمًا، فتعرف ما ينتظرك.</p>
  </div>

  <div class="grid grid-3">
    <div class="card">
      <h3>1 · توقّع</h3>
      <p>اقرأ قطعة قصيرة من الشيفرة وقرر ما ستعيده <em>قبل</em> تشغيلها. وهذه هي المهارة الأساسية لقراءة شيفرة كتبها غيرك، ومنهم أدوات الذكاء الاصطناعي.</p>
    </div>
    <div class="card">
      <h3>2 · اكتب</h3>
      <p>حُلّ مهمة صغيرة واضحة في R أو Python أو كلتيهما. وتُقدَّم شيفرة بداية حيث تفيد.</p>
    </div>
    <div class="card">
      <h3>3 · التلميحات ثم الحل</h3>
      <p>تُفتح التلميحات واحدًا بعد آخر. ويبقى الحل الكامل مع مخرجاته مخفيًا حتى تختار رؤيته.</p>
    </div>
    <div class="card">
      <h3>4 · تحقق بنفسك</h3>
      <p>يعطي كل تمرين النتيجة المتوقعة بدقة، فتستطيع التحقق من شيفرتك بدلًا من الاكتفاء بأنها «تعمل».</p>
    </div>
    <div class="card">
      <h3>5 · لماذا يهمّ ذلك؟</h3>
      <p>ملاحظة قصيرة عن العاقبة الإحصائية للخطأ، وأين تظهر الفكرة في التحليلات الواقعية.</p>
    </div>
  </div>
</section>

<!-- CODE LAB VS COURSES -->
<section class="section section-slim">
  <div class="grid grid-3">
    <div class="card">
      <h3>ما الذي تحتاج إليه؟</h3>
      <p>R (الإصدار 4.3 أو أحدث) و/أو Python (الإصدار 3.11 أو أحدث) مع NumPy وpandas. ويستعمل التمرينان 7.2 و11.1 أيضًا SciPy. وتصلح للعمل كل من RStudio وPositron و<span dir="ltr">VS Code</span> وJupyter.</p>
    </div>
    <div class="card card-muted">
      <h3>هل تريد دليلًا خطوة بخطوة؟</h3>
      <p>يُبنى قسم البرمجيات خطوة بعد خطوة. وتنتقل أدلته الثمانية من ملف CSV إلى مقارنة المجموعات وخط انحدار في R وPython. أما مختبر البرمجة فهو غرفة التدريب: تمارين قصيرة تحلها بنفسك.</p>
      <a class="card-foot" href="/ar/software/">إلى قسم البرمجيات ←</a>
    </div>
    <div class="card card-muted">
      <h3>هل تبحث عن النظرية؟</h3>
      <p>تطوّر الدورات الأساليب مع اشتقاقاتها. ويدرّبك مختبر البرمجة على الشيفرة التي تطبقها.</p>
      <a class="card-foot" href="/courses/" hreflang="en" lang="en" dir="ltr">Go to Courses (English) →</a>
    </div>
  </div>
</section>

</div>
