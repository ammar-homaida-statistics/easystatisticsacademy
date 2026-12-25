---
layout: default
title: "الحصانة (تمهيد)"
description: "سلوك المتوسط والوسيط عندما يخطئ النموذج: دالة التأثير ونقطة الانهيار والكفاءة، وما الذي لا تصلحه المقدِّرات الحصينة."
permalink: /ar/mathematical-statistics/alternative-estimation-methods/robustness-preview/
lang: ar
sidebar: false
learning_resource: true
translation_pair: robustness-preview
math: true
---
<section class="hero hero-section">
  <div class="hero-card">
    <div class="hero-copy">

      <div class="badge-row">
        <span class="badge">الوحدة 7</span>
        <span class="badge">الدرس 5</span>
        <span class="badge">الحصانة</span>
        <span class="badge">الافتراضات</span>
      </div>

      <h1>5. الحصانة (تمهيد)</h1>
      <p><a href="/mathematical-statistics/alternative-estimation-methods/robustness-preview/" lang="en" dir="ltr">English version</a></p>

      <p class="lead">
        نادرًا ما تحقق البيانات الواقعية افتراضات النموذج تمامًا. وتدرس الحصانة (Robustness) سلوك التقدير عندما تكون النماذج خاطئة.
      </p>

      <div class="hero-actions">
        <a class="btn btn-outline" href="/ar/mathematical-statistics/alternative-estimation-methods/">العودة إلى الوحدة 7</a>
        <a class="btn btn-outline" href="/ar/">فهرس الدروس العربية</a>
      </div>

      <p class="muted-mini">
        ينبغي ألا تنهار المقدِّرات الجيدة أمام مخالفات صغيرة.
      </p>
    </div>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>الهدف التعليمي</h2>
    <p>
      فهم معنى الحصانة، ولماذا لا تتحقق الافتراضات عمليًا، وكيف يمكن أن تبقى المقدِّرات موثوقة عند الابتعاد عنها.
    </p>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>1) النماذج تقريبات</h2>
  </div>

  <p>
    الافتراضات المعتادة هي توزيع معين، ومشاهدات مستقلة، وتوزيع مشترك واحد لها كلها. والقيمة الشاذة ليست افتراضًا، بل مشاهدة لا تلائم النموذج المفترض جيدًا.
  </p>
  <p>
    يكون المقدِّر <strong>حصينًا</strong> إذا لم تغيّر الانحرافات الصغيرة عن النموذج سلوكه إلا قليلًا. وتخص الحصانة دائمًا نوعًا معينًا من الانحراف.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>2) قيمة واحدة خاطئة</h2>
  </div>

  <p>
    لنأخذ البيانات 10 و11 و12 و13 و14، ولنفترض أن 14 سُجلت 140.
  </p>
  <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="المتوسط والوسيط قبل خطأ تسجيل واحد وبعده">
    <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
      <caption>قيمة واحدة من خمس قيم خاطئة</caption>
      <thead><tr><th scope="col">المقدِّر</th><th scope="col">البيانات الصحيحة</th><th scope="col">مع 140</th></tr></thead>
      <tbody>
        <tr><th scope="row">المتوسط</th><td><span dir="ltr">12</span></td><td><span dir="ltr">37.2</span></td></tr>
        <tr><th scope="row">الوسيط</th><td><span dir="ltr">12</span></td><td><span dir="ltr">12</span></td></tr>
      </tbody>
    </table>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>3) ثلاث طرق لقياس الحصانة</h2>
  </div>

  <div class="grid grid-2">

    <div class="card">
      <h3>دالة التأثير</h3>
      <p style="margin:0;">
        أثر مقدار ضئيل من التلوث عند النقطة x. وهي للمتوسط <span dir="ltr" style="white-space:nowrap">x − μ</span>، ولا حد لها. أما للوسيط فهي محدودة.
      </p>
    </div>

    <div class="card">
      <h3>نقطة الانهيار</h3>
      <p style="margin:0;">
        أصغر نسبة من القيم الخاطئة يمكنها أن تحرّك التقدير بلا حد. وهي <span dir="ltr" style="white-space:nowrap">1/n</span> للمتوسط ونحو 50% للوسيط.
      </p>
    </div>

    <div class="card">
      <h3>الكفاءة</h3>
      <p style="margin:0;">
        الدقة المفقودة إذا كان النموذج المفترض صحيحًا في النهاية.
      </p>
    </div>

  </div>
  <p style="margin-top:.75rem;">
    يحذف المتوسط المشذَّب بنسبة 10% ما نسبته 10% من القيم عند كل طرف. وهو يقاوم القيم الخاطئة حتى نحو 10% من العيّنة.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>4) ثمن الحصانة ومكافأتها</h2>
  </div>

  <p>
    لنفترض أن 90% من المشاهدات طبيعية معيارية، وأن 10% منها تأتي من توزيع طبيعي له المتوسط نفسه لكن انحرافه المعياري أكبر. يعطي الجدول تباين العيّنات الكبيرة مضروبًا في n.
  </p>
  <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="تباين المتوسط والوسيط في العيّنات الكبيرة عندما يكون تشتت عشرة في المئة من البيانات أكبر">
    <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
      <caption>10% من البيانات بانحراف معياري أكبر</caption>
      <thead><tr><th scope="col">الانحراف المعياري لنسبة 10%</th><th scope="col">المتوسط</th><th scope="col">الوسيط</th></tr></thead>
      <tbody>
        <tr><th scope="row">1 (دون تلوث)</th><td><span dir="ltr">1.00</span></td><td><span dir="ltr">1.57</span></td></tr>
        <tr><th scope="row"><span dir="ltr">3</span></th><td><span dir="ltr">1.80</span></td><td><span dir="ltr">1.80</span></td></tr>
        <tr><th scope="row"><span dir="ltr">5</span></th><td><span dir="ltr">3.40</span></td><td><span dir="ltr">1.86</span></td></tr>
      </tbody>
    </table>
  </div>
  <p>
    في البيانات الطبيعية النقية يحتاج الوسيط إلى مشاهدات أكثر بنحو 57% مما يحتاج إليه المتوسط للدقة نفسها. ومع تلوث بنسبة 10% وانحراف معياري 3 يتساوى الاثنان، ومع انحراف معياري 5 يكون المتوسط أسوأ بكثير. ويصعب أن يُرى مثل هذا التلوث في رسم عيّنة صغيرة.
  </p>
  <p>
    اقترح هوبر (1964) مقدِّرًا بين الاثنين: يعامل المشاهدات المركزية كما يعاملها المتوسط، ويحدّ من أثر المشاهدات البعيدة.
  </p>
  <p class="muted-mini">
    <span dir="ltr">Huber, P. J. (1964). Robust estimation of a location parameter. The Annals of Mathematical Statistics, 35(1), 73–101.</span>
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>5) ما الذي لا تصلحه المقدِّرات الحصينة؟</h2>
  </div>

  <div class="card">
    <ul class="bullets">
      <li><strong>التحيز في التصميم.</strong> يبقى وسيط العيّنة المتحيزة متحيزًا.</li>
      <li><strong>الاعتماد.</strong> الأخطاء المعيارية المحسوبة بافتراض الاستقلال خاطئة للوسيط أيضًا.</li>
      <li><strong>سؤال مختلف.</strong> في المجتمع الملتوي المتوسط والوسيط معلمتان مختلفتان. وتبديل المقدِّر يغيّر الهدف.</li>
      <li><strong>التلوث الكبير.</strong> لا يمكن الوثوق بأي مقدِّر موقع من هذا النوع عندما يكون نصف البيانات خاطئًا.</li>
    </ul>
  </div>
  <p>
    اذكر التقدير المعتاد والتقدير الحصين معًا. وإذا اختلفا اختلافًا واضحًا، فابحث عن السبب قبل اختيار أحدهما.
  </p>
</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>حصيلة هذا الدرس</h2>
      <ul class="bullets">
        <li>مقارنة المتوسط والوسيط عند وجود خطأ تسجيل</li>
        <li>شرح دالة التأثير ونقطة الانهيار والكفاءة</li>
        <li>الموازنة بين كلفة المقدِّرات الحصينة وفائدتها</li>
        <li>معرفة المشكلات التي لا تحلها الحصانة</li>
      </ul>
    </div>
  </div>
</section>

<!-- ✅ Final navigation -->
<section class="section section-slim">
  <div class="callout">

    <div class="callout-copy">
      <h2>الخطوة التالية</h2>
      <p style="margin:0;">
        أكملت وحدات الإحصاء الرياضي. يمكنك الآن العودة إلى الفهرس أو الانتقال إلى الاستدلال الإحصائي.
      </p>

      <div class="pill-row" style="margin-top:1rem;">
        <a class="btn" href="/ar/">
          العودة إلى فهرس الدروس العربية ←
        </a>
      </div>
    </div>

    <div class="callout-side">
      <div class="mini" style="border-left:4px solid #1a73e8; padding-left:12px;">
        <div class="mini-title" style="color:#1a73e8;">الدرس السابق</div>
        <div class="mini-body">
          <a href="/ar/mathematical-statistics/alternative-estimation-methods/shrinkage-intuition-preview/" style="color:#1a73e8; text-decoration:underline;">
            الدرس 4: فكرة الانكماش
          </a>
        </div>
      </div>
    </div>

  </div>
</section>
