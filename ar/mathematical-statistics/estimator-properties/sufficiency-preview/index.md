---
layout: default
title: "الكفاية (تمهيد)"
description: "تمهيد للإحصاءات الكافية: الفكرة والتعريف ونظرية التحليل إلى عوامل وراو–بلاكويل، مع أمثلة من نماذج برنولي وبواسون والطبيعي."
permalink: /ar/mathematical-statistics/estimator-properties/sufficiency-preview/
lang: ar
sidebar: false
learning_resource: true
translation_pair: sufficiency-preview
math: true
---
<section class="hero hero-section">
  <div class="hero-card">
    <div class="hero-copy">

      <div class="badge-row">
        <span class="badge">الوحدة 4</span>
        <span class="badge">الدرس 5</span>
        <span class="badge">الكفاية</span>
        <span class="badge">المعلومات</span>
      </div>

      <h1>5. الكفاية (تمهيد)</h1>
      <p><a href="/mathematical-statistics/estimator-properties/sufficiency-preview/" lang="en" dir="ltr">English version</a></p>

      <p class="lead">
        تكون الإحصاءة كافية إذا احتوت على كل ما في العيّنة من معلومات عن المعلمة.
      </p>

      <div class="hero-actions">
        <a class="btn btn-outline" href="/ar/mathematical-statistics/estimator-properties/">العودة إلى الوحدة 4</a>
        <a class="btn btn-outline" href="/ar/">فهرس الدروس العربية</a>
      </div>

      <p class="muted-mini">
        الكفاية هي ضغط المعلومات دون فقد.
      </p>
    </div>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>الهدف التعليمي</h2>
    <p>
      فهم الفكرة وراء الإحصاءات الكافية وسبب أهميتها في نظرية التقدير.
    </p>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>1) الفكرة الحدسية</h2>
  </div>

  <div class="card">
    افترض أننا نشاهد البيانات \(X_1, \dots, X_n\).
  </div>

  <div class="card">
    تكون الإحصاءة \(T(X)\) كافية إذا كانت بقية البيانات، بعد معرفة \(T(X)\)، لا تقدم أي معلومات إضافية عن \(\theta\).
  </div>

  <p class="muted-mini">
    تلخص الإحصاءة كل ما يتعلق بالمعلمة.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>2) مثال: نموذج برنولي</h2>
  </div>

  <div class="card">
    لمشاهدات مستقلة ومتماثلة التوزيع من نموذج برنولي بالمعلمة \(p\) تكون الإحصاءة
    <div class="esa-math-ltr" dir="ltr">\[
    T = \sum_{i=1}^n X_i
    \]</div>
    كافية للمعلمة \(p\).
  </div>

  <p>
    لا نحتاج إلى البيانات كلها، بل إلى عدد النجاحات الكلي فقط.
  </p>

  <p class="muted-mini">
    إذا كان النموذج صحيحًا فالمجموع يحتوي على كل المعلومات عن <span dir="ltr" style="white-space:nowrap">p</span>.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>3) مثال: النموذج الطبيعي</h2>
  </div>

  <div class="card">
    إذا كان \(X_i \sim N(\mu, \sigma^2)\) بتباين معلوم، فإن متوسط العيّنة \(\bar{X}\) إحصاءة كافية للمتوسط \(\mu\).
  </div>

  <p class="muted-mini">
    تُختزل البيانات هنا أيضًا إلى ملخص أقل أبعادًا.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>4) التعريف الدقيق</h2>
  </div>

  <div class="card">
    تكون الإحصاءة <span dir="ltr" style="white-space:nowrap">T(X)</span> كافية للمعلمة <span dir="ltr" style="white-space:nowrap">θ</span> إذا كان التوزيع الشرطي للبيانات <span dir="ltr" style="white-space:nowrap">X</span> بشرط <span dir="ltr" style="white-space:nowrap">T(X)</span> لا يعتمد على <span dir="ltr" style="white-space:nowrap">θ</span>.
  </div>

  <p>
    تحقق من ذلك لثلاث مشاهدات برنولي مجموعها 2. العيّنات الممكنة هي 110 و101 و011. احتمال كل منها <span dir="ltr" style="white-space:nowrap">p²(1 − p)</span>، فالاحتمال الشرطي لكل منها بشرط المجموع هو <span dir="ltr" style="white-space:nowrap">1/3</span>. لقد اختفت قيمة <span dir="ltr" style="white-space:nowrap">p</span>: فبعد معرفة المجموع لا يحمل الترتيب أي معلومات عن <span dir="ltr" style="white-space:nowrap">p</span>.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>5) نظرية التحليل إلى عوامل</h2>
  </div>

  <div class="card">
    تكون <span dir="ltr" style="white-space:nowrap">T(X)</span> كافية للمعلمة <span dir="ltr" style="white-space:nowrap">θ</span> إذا وفقط إذا أمكن كتابة الكثافة المشتركة (أو الاحتمال المشترك) على الصورة
    <div class="esa-math-ltr" dir="ltr">\[
    f(x;\theta) = g(T(x);\theta)\,h(x),
    \]</div>
    حيث <span dir="ltr" style="white-space:nowrap">h</span> لا تعتمد على <span dir="ltr" style="white-space:nowrap">θ</span>.
  </div>

  <div class="card">
    <strong>مثال بواسون.</strong> ليكن <span dir="ltr" style="white-space:nowrap">s</span> مجموع المشاهدات وعددها <span dir="ltr" style="white-space:nowrap">n</span>، عندئذٍ
    <div class="esa-math-ltr" dir="ltr">\[
    f(x;\lambda)
    =
    \underbrace{e^{-n\lambda}\lambda^{s}}_{g(s;\,\lambda)}
    \cdot
    \underbrace{\frac{1}{\prod x_i!}}_{h(x)}.
    \]</div>
    فالمجموع إذن إحصاءة كافية للمعلمة <span dir="ltr" style="white-space:nowrap">λ</span>.
  </div>

  <div class="card">
    <strong>مثال التوزيع الطبيعي.</strong> إذا كان <span dir="ltr" style="white-space:nowrap">μ</span> و<span dir="ltr" style="white-space:nowrap">σ²</span> مجهولين معًا، فالزوج <span dir="ltr" style="white-space:nowrap">(X̄, S²)</span> إحصاءة كافية. ولا يكفي <span dir="ltr" style="white-space:nowrap">X̄</span> وحده.
  </div>

  <p>
    <strong>لماذا تصح النظرية (الحالة المنفصلة)؟</strong> اقسم <span dir="ltr" style="white-space:nowrap">f(x; θ)</span> على احتمال <span dir="ltr" style="white-space:nowrap">T = t</span>، وهو <span dir="ltr" style="white-space:nowrap">g(t; θ)</span> مضروبًا في مجموع <span dir="ltr" style="white-space:nowrap">h</span> على كل العيّنات التي تحقق <span dir="ltr" style="white-space:nowrap">T = t</span>. يُختصر العامل <span dir="ltr" style="white-space:nowrap">g</span>، ولا يعتمد الاحتمال الشرطي <span dir="ltr" style="white-space:nowrap">h(x)/Σh</span> على <span dir="ltr" style="white-space:nowrap">θ</span>.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>6) لماذا الكفاية مهمة؟</h2>
  </div>

  <div class="grid grid-2">
    <div class="card"><h3>اختزال البيانات</h3><p style="margin:0;">احتفظ بالإحصاءة <span dir="ltr" style="white-space:nowrap">T</span> واترك الباقي دون فقد معلومات عن <span dir="ltr" style="white-space:nowrap">θ</span>.</p></div>
    <div class="card"><h3>بنية الإمكان</h3><p style="margin:0;">بحسب نظرية التحليل إلى عوامل لا يعتمد الإمكان على البيانات إلا من خلال <span dir="ltr" style="white-space:nowrap">T</span>، عدا عاملًا لا يحتوي على <span dir="ltr" style="white-space:nowrap">θ</span>. ولذلك يكون تقدير الإمكان الأعظم، إذا كان وحيدًا، دالة في <span dir="ltr" style="white-space:nowrap">T</span>.</p></div>
    <div class="card"><h3>مقدِّرات أفضل</h3><p style="margin:0;">راو–بلاكويل: استبدل بالمقدِّر غير المتحيز توقعه الشرطي بشرط <span dir="ltr" style="white-space:nowrap">T</span>. يبقى غير متحيز، ولا يزداد تباينه أبدًا.</p></div>
    <div class="card"><h3>الاعتماد على النموذج</h3><p style="margin:0;">تكون <span dir="ltr" style="white-space:nowrap">T</span> كافية فقط إذا كان النموذج صحيحًا. فاحتفظ بالبيانات الأصلية لفحص النموذج.</p></div>
  </div>

  <p>
    <strong>راو–بلاكويل في مثال.</strong> لمشاهدات برنولي وعددها <span dir="ltr" style="white-space:nowrap">n</span>، تكون المشاهدة الأولى وحدها مقدِّرًا غير متحيز للمعلمة <span dir="ltr" style="white-space:nowrap">p</span>، وتباينها <span dir="ltr" style="white-space:nowrap">p(1 − p)</span>. وتوقعها الشرطي بشرط المجموع <span dir="ltr" style="white-space:nowrap">T</span> هو <span dir="ltr" style="white-space:nowrap">T/n</span>، أي نسبة العيّنة، وتباينه <span dir="ltr" style="white-space:nowrap">p(1 − p)/n</span>. هكذا يتحول مقدِّر ضعيف إلى أفضل مقدِّر غير متحيز.
  </p>
</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>حصيلة هذا الدرس</h2>
      <ul class="bullets">
        <li>فهم الفكرة وراء الكفاية</li>
        <li>الاطلاع على أمثلة في نموذجي برنولي والطبيعي</li>
        <li>معرفة دور الكفاية في نظرية الكفاءة</li>
        <li>الاستعداد لمعلومات فيشر</li>
      </ul>
    </div>
  </div>
</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>الوحدة التالية</h2>
      <p style="margin:0;">
        نصوغ الآن مفهوم المعلومات بدقة، ونشتق حدود الكفاءة باستخدام معلومات فيشر.
      </p>

      <div class="pill-row" style="margin-top:1rem;">
        <a class="btn" href="/mathematical-statistics/fisher-information-and-efficiency/" hreflang="en" lang="en" dir="ltr">
          Continue to Block 5 — Fisher Information (English) →
        </a>
      </div>
    </div>

    <div class="callout-side">
      <div class="mini" style="border-left:4px solid #1a73e8; padding-left:12px;">
        <div class="mini-title" style="color:#1a73e8;">الدرس السابق</div>
        <div class="mini-body">
          <a href="/ar/mathematical-statistics/estimator-properties/efficiency-and-comparing-estimators/" style="color:#1a73e8; text-decoration:underline;">
            الدرس 4: الكفاءة ومقارنة المقدِّرات
          </a>
        </div>
      </div>
    </div>

  </div>
</section>
