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
    <p>المستوى المبتدئ كاملًا: 18 تمرينًا في ست مجموعات. وتمارين المستوى المتوسط متاحة بالإنجليزية.</p>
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
      <p class="muted-mini">الحالة: متاح · 9 تمارين</p>
      <a class="card-foot" href="/code-lab/intermediate/" hreflang="en" lang="en" dir="ltr">Open Intermediate (English) →</a>
    </div>

    <div class="card card-muted">
      <span class="clab-level-badge">المستوى 3</span>
      <h3>المتقدم</h3>
      <p>الأداء، وسير العمل القابل لإعادة الإنتاج، وبناء حزم صغيرة، والعمل على البيانات بلغة SQL.</p>
      <p class="muted-mini">الحالة: مخطط له</p>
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
      <p>R (الإصدار 4.3 أو أحدث) و/أو Python (الإصدار 3.11 أو أحدث) مع NumPy وpandas. ويستعمل التمرين 7.2 أيضًا SciPy. وتصلح للعمل كل من RStudio وPositron و<span dir="ltr">VS Code</span> وJupyter.</p>
    </div>
    <div class="card card-muted">
      <h3>هل تريد دليلًا خطوة بخطوة؟</h3>
      <p>يُبنى قسم البرمجيات خطوة بعد خطوة. وتنتقل أدلته الخمسة من ملف CSV إلى مقارنة المجموعات وخط انحدار في R وPython. أما مختبر البرمجة فهو غرفة التدريب: تمارين قصيرة تحلها بنفسك.</p>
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
