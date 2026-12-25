---
layout: default
title: "دالة الدرجة"
seo_title: "دالة الدرجة في نظرية الإمكان"
description: "دالة الدرجة هي مشتقة لوغاريتم الإمكان: تعريفها، ومتى تعطي معادلتها تقدير الإمكان الأعظم ومتى لا تعطيه، ومتوسطها وتباينها، مع مثال برنولي."
permalink: /ar/mathematical-statistics/likelihood-and-log-likelihood/score-function/
lang: ar
sidebar: false
learning_resource: true
translation_pair: score-function
math: true
---
<section class="hero hero-section">
  <div class="hero-card">
    <div class="hero-copy">

      <div class="badge-row">
        <span class="badge">الوحدة 2</span>
        <span class="badge">الدرس 3</span>
        <span class="badge">المشتقة</span>
        <span class="badge">التقدير</span>
      </div>

      <h1>3. دالة الدرجة</h1>
      <p><a href="/mathematical-statistics/likelihood-and-log-likelihood/score-function/" lang="en" dir="ltr">English version</a></p>
      <p class="lead">
        دالة الدرجة <span dir="ltr" style="white-space:nowrap">(score)</span> هي مشتقة لوغاريتم الإمكان. وعندما تقع القيمة العظمى داخل فضاء المعلمة تكون الدرجة هناك صفرًا.
      </p>

      <div class="hero-actions">
        <a class="btn btn-outline" href="/ar/mathematical-statistics/likelihood-and-log-likelihood/">العودة إلى الوحدة 2</a>
        <a class="btn btn-outline" href="/ar/">فهرس الدروس العربية</a>
      </div>

      <p class="muted-mini">
        يبدأ التقدير بالاشتقاق.
      </p>
    </div>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>الهدف التعليمي</h2>
    <p>
      تعريف دالة الدرجة رسميًا وفهم دورها في التقدير بالإمكان الأعظم.
    </p>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>1) التعريف</h2>
  </div>

  <div class="card">
    تُعرَّف دالة الدرجة كما يلي
    <div class="esa-math-ltr" dir="ltr">\[
    U(\theta)
    =
    \frac{\partial}{\partial \theta}
    \ell(\theta).
    \]</div>
  </div>

  <p style="margin-top:.75rem;">
    وهي مشتقة لوغاريتم الإمكان بالنسبة إلى المعلمة.
  </p>

  <p class="muted-mini">
    في النماذج متعددة المعلمات تكون الدرجة متجه تدرّج.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>2) شرط الرتبة الأولى لتقدير الإمكان الأعظم</h2>
  </div>

  <div class="card">
    إذا كان لوغاريتم الإمكان قابلًا للاشتقاق ووقعت قيمته العظمى في <strong>داخل</strong> فضاء المعلمة، فإن
    <div class="esa-math-ltr" dir="ltr">\[
    U(\hat{\theta}) = 0.
    \]</div>
  </div>

  <p>
    هذا الشرط ضروري لا كافٍ. فقد يكون صفر الدرجة قيمة صغرى أو قيمة عظمى محلية فقط. وتؤكد المشتقة الثانية السالبة عند الصفر وجود قيمة عظمى محلية. ويبقى من الواجب مقارنة لوغاريتم الإمكان عند كل الأصفار وعند الحد.
  </p>

  <p class="muted-mini">
    يُعرَّف تقدير الإمكان الأعظم بأنه القيمة التي تجعل الإمكان أعظم ما يمكن. ومعادلة الدرجة إحدى طرق إيجاده، لا تعريفه.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>3) مثال: نموذج برنولي</h2>
  </div>

  <div class="card">
    ليكن <span dir="ltr" style="white-space:nowrap">s</span> عدد النجاحات في <span dir="ltr" style="white-space:nowrap">n</span> محاولة. لوغاريتم الإمكان هو
    <div class="esa-math-ltr" dir="ltr">\[
    \ell(p) = s\log p + (n-s)\log(1-p),
    \]</div>
    إذن عندما يكون <span dir="ltr" style="white-space:nowrap">0 &lt; p &lt; 1</span> تكون الدرجة
    <div class="esa-math-ltr" dir="ltr">\[
    U(p) = \frac{s}{p} - \frac{n-s}{1-p}.
    \]</div>
  </div>

  <div class="card">
    إذا كان <span dir="ltr" style="white-space:nowrap">0 &lt; s &lt; n</span> فإن وضع <span dir="ltr" style="white-space:nowrap">U(p) = 0</span> يعطي
    <div class="esa-math-ltr" dir="ltr">\[
    \hat{p} = \frac{s}{n}.
    \]</div>
  </div>

  <p>
    مع <span dir="ltr" style="white-space:nowrap">s = 7</span> نجاحات في <span dir="ltr" style="white-space:nowrap">n = 10</span> محاولات تغيّر الدرجة إشارتها عند 0.7، من الموجب (ما زال الإمكان يرتفع) إلى السالب.
  </p>

  <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="درجة نموذج برنولي عند سبعة نجاحات في عشر محاولات">
    <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
      <caption><span dir="ltr" style="white-space:nowrap">s = 7, n = 10</span></caption>
      <thead><tr><th scope="col"><span dir="ltr" style="white-space:nowrap">p</span></th><th scope="col"><span dir="ltr" style="white-space:nowrap">U(p)</span></th></tr></thead>
      <tbody>
        <tr><th scope="row">0.5</th><td>8.0</td></tr>
        <tr><th scope="row">0.7</th><td>0.0</td></tr>
        <tr><th scope="row">0.9</th><td><span dir="ltr" style="white-space:nowrap">−22.2</span></td></tr>
      </tbody>
    </table>
  </div>

  <div class="card" style="margin-top:1rem">
    <strong>عندما لا يكون للدرجة صفر.</strong> إذا كانت كل المشاهدات وعددها <span dir="ltr" style="white-space:nowrap">n</span> تساوي 0، فإن <span dir="ltr" style="white-space:nowrap">U(p) = −n/(1 − p)</span>، وهي سالبة لكل <span dir="ltr" style="white-space:nowrap">p</span>. فالإمكان ينخفض من البداية، والقيمة العظمى عند نقطة الحد <span dir="ltr" style="white-space:nowrap">p = 0</span>. وإذا كانت كل المشاهدات 1 فالقيمة العظمى عند <span dir="ltr" style="white-space:nowrap">p = 1</span>. وفي الحالتين يبقى تقدير الإمكان الأعظم <span dir="ltr" style="white-space:nowrap">s/n</span> عندما يكون فضاء المعلمة الفترة المغلقة من 0 إلى 1، لكن معادلة الدرجة لا تجده.
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>4) الدرجة بوصفها متغيرًا عشوائيًا</h2>
  </div>

  <p>
    قبل مشاهدة البيانات تكون الدرجة عشوائية. وعند القيمة الحقيقية للمعلمة، وبشروط الانتظام المعتادة،
  </p>

  <div class="card">
    <div class="esa-math-ltr" dir="ltr">\[
    \mathbb{E}_\theta[U(\theta)] = 0.
    \]</div>
    <div class="esa-math-ltr" dir="ltr">\[
    \operatorname{Var}_\theta(U(\theta)) = I(\theta).
    \]</div>
  </div>

  <div class="grid grid-2">

    <div class="card">
      <h3>متوسط صفري</h3>
      <p style="margin:0;">
        عند القيمة الحقيقية يكون ميل لوغاريتم الإمكان صفرًا في المتوسط، مع أنه نادرًا ما يكون صفرًا في عيّنة واحدة.
      </p>
    </div>

    <div class="card">
      <h3>التباين</h3>
      <p style="margin:0;">
        تباين الدرجة هو معلومات فيشر. ولـ <span dir="ltr" style="white-space:nowrap">n</span> محاولة برنولي يساوي <span dir="ltr" style="white-space:nowrap">n/(p(1 − p))</span>.
      </p>
    </div>

  </div>
</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>حصيلة هذا الدرس</h2>
      <ul class="bullets">
        <li>تعريف دالة الدرجة</li>
        <li>معرفة متى تجد معادلة الدرجة تقدير الإمكان الأعظم ومتى لا تجده</li>
        <li>حساب الدرجة في نماذج بسيطة</li>
        <li>التهيئة للمعلومات والانحناء</li>
      </ul>
    </div>
  </div>
</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>الدرس التالي</h2>
      <p style="margin:0;">
        ندرس الآن انحناء لوغاريتم الإمكان من خلال المعلومات المشاهدة والمتوقعة.
      </p>

      <div class="pill-row" style="margin-top:1rem;">
        <a class="btn" href="/ar/mathematical-statistics/likelihood-and-log-likelihood/observed-vs-expected-information/">
          تابع إلى الدرس 4 ←
        </a>
      </div>
    </div>

    <div class="callout-side">
      <div class="mini" style="border-left:4px solid #1a73e8; padding-left:12px;">
        <div class="mini-title" style="color:#1a73e8;">الدرس السابق</div>
        <div class="mini-body">
          <a href="/ar/mathematical-statistics/likelihood-and-log-likelihood/likelihood-and-log-likelihood/" style="color:#1a73e8; text-decoration:underline;">
            الدرس 2: الإمكان ولوغاريتم الإمكان
          </a>
        </div>
      </div>
    </div>

  </div>
</section>
