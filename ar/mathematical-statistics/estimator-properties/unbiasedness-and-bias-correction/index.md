---
layout: default
title: "عدم التحيز وتصحيح التحيز"
description: "تعريف المقدِّر غير المتحيز، وتصحيح تحيز مقدِّر التباين، وحدود عدم التحيز، مع مستكشف تفاعلي يقارن ثلاثة مقامات للتباين."
permalink: /ar/mathematical-statistics/estimator-properties/unbiasedness-and-bias-correction/
lang: ar
sidebar: false
learning_resource: true
translation_pair: unbiasedness-and-bias-correction
math: true
---
<section class="hero hero-section">
  <div class="hero-card">
    <div class="hero-copy">

      <div class="badge-row">
        <span class="badge">الوحدة 4</span>
        <span class="badge">الدرس 2</span>
        <span class="badge">عدم التحيز</span>
        <span class="badge">التصحيح</span>
      </div>

      <h1>2. عدم التحيز وتصحيح التحيز</h1>
{% include lab-noscript.html %}
      <p><a href="/mathematical-statistics/estimator-properties/unbiasedness-and-bias-correction/" lang="en" dir="ltr">English version</a></p>

      <p class="lead">
        يكون المقدِّر غير متحيز إذا كان توقعه مساويًا للقيمة الحقيقية للمعلمة. لكن عدم التحيز وحده لا يضمن أفضل أداء.
      </p>

      <div class="hero-actions">
        <a class="btn btn-outline" href="/ar/mathematical-statistics/estimator-properties/">العودة إلى الوحدة 4</a>
        <a class="btn btn-outline" href="/ar/">فهرس الدروس العربية</a>
      </div>

      <p class="muted-mini">
        غياب التحيز لا يعني غياب الخطأ.
      </p>
    </div>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>الهدف التعليمي</h2>
    <p>
      تعريف المقدِّرات غير المتحيزة، ودراسة متى يكون عدم التحيز ذا معنى، وفهم الطرائق الأساسية لتصحيح التحيز.
    </p>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>1) تعريف عدم التحيز</h2>
  </div>

  <div class="card">
    يكون المقدِّر \(\hat{\theta}\) غير متحيز إذا تحقق
    <div class="esa-math-ltr" dir="ltr">\[
    \mathbb{E}[\hat{\theta}] = \theta.
    \]</div>
  </div>

  <p class="muted-mini">
    في المتوسط يساوي المقدِّر القيمة الحقيقية للمعلمة.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>2) مثال: متوسط العيّنة</h2>
  </div>

  <div class="card">
    لبيانات مستقلة ومتماثلة التوزيع متوسطها \(\mu\)، فإن
    <div class="esa-math-ltr" dir="ltr">\[
    \bar{X} = \frac{1}{n}\sum_{i=1}^n X_i
    \]</div>
    يحقق
    <div class="esa-math-ltr" dir="ltr">\[
    \mathbb{E}[\bar{X}] = \mu.
    \]</div>
  </div>

  <p class="muted-mini">
    متوسط العيّنة مقدِّر غير متحيز لمتوسط المجتمع.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>3) مثال: مقدِّر التباين</h2>
  </div>

  <div class="card">
    مقدِّر الإمكان الأعظم للتباين:
    <div class="esa-math-ltr" dir="ltr">\[
    \hat{\sigma}^2_{\text{MLE}}
    =
    \frac{1}{n}\sum (X_i-\bar{X})^2
    \]</div>
  </div>

  <div class="card">
    وتوقعه:
    <div class="esa-math-ltr" dir="ltr">\[
    \mathbb{E}[\hat{\sigma}^2_{\text{MLE}}]
    =
    \frac{n-1}{n}\sigma^2.
    \]</div>
  </div>

  <p class="muted-mini">
    وهو متحيز نحو الأسفل.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>4) تصحيح التحيز</h2>
  </div>

  <div class="card">
    نضرب في معامل التصحيح:
    <div class="esa-math-ltr" dir="ltr">\[
    \hat{\sigma}^2
    =
    \frac{n}{n-1}
    \hat{\sigma}^2_{\text{MLE}}
    =
    \frac{1}{n-1}\sum (X_i-\bar{X})^2.
    \]</div>
  </div>

  <p class="muted-mini">
    ينتج عن ذلك مقدِّر غير متحيز للتباين، لأي توزيع تباينه منتهٍ.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>5) متى يكون عدم التحيز مضللًا؟</h2>
  </div>

  <div class="grid grid-2">

    <div class="card">
      <h3>تباين كبير</h3>
      <p style="margin:0;">
        قد يتقلب مقدِّر غير متحيز تقلبًا شديدًا.
      </p>
    </div>

    <div class="card">
      <h3>المفاضلة</h3>
      <p style="margin:0;">
        قد يكون لمقدِّر متحيز قليلًا متوسط مربع خطأ أصغر.
      </p>
    </div>

    <div class="card">
      <h3>الانكماش</h3>
      <p style="margin:0;">
        يمكن لمقدِّرات متحيزة أن تتفوق على مقدِّرات غير متحيزة.
      </p>
    </div>

    <div class="card">
      <h3>العيّنة المحدودة مقابل التقارب</h3>
      <p style="margin:0;">
        عدم التحيز خاصية للعيّنات المحدودة.
      </p>
    </div>

  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>6) مستكشف تفاعلي: ما أفضل مقام؟</h2>
  </div>

  <p>
    تقسم المقدِّرات الثلاثة مجموع المربعات نفسه على <span dir="ltr" style="white-space:nowrap">n − 1</span> أو <span dir="ltr" style="white-space:nowrap">n</span> أو <span dir="ltr" style="white-space:nowrap">n + 1</span>. يقارن المستكشف تحيزها ومتوسط مربع خطئها بالقيم الدقيقة مع 4,000 عيّنة محاكاة. كل القيم بوحدات <span dir="ltr" style="white-space:nowrap">σ²</span> (التحيز) و<span dir="ltr" style="white-space:nowrap">σ⁴</span> (متوسط مربع الخطأ).
  </p>

  <div class="card" id="esa-divisor-lab" data-locale="ar" aria-labelledby="esa-divisor-title" style="min-width:0;overflow-wrap:anywhere">
    <h3 id="esa-divisor-title">مستكشف مقام التباين</h3>
    <div style="display:flex;flex-wrap:wrap;gap:1rem;align-items:end">
      <label style="flex:1 1 170px">توزيع البيانات
        <select id="esa-divisor-dist" style="display:block;width:100%;max-width:220px">
          <option value="normal">طبيعي</option>
          <option value="uniform">منتظم</option>
          <option value="laplace">لابلاس</option>
          <option value="exponential">أسي</option>
        </select></label>
      <label style="flex:1 1 110px">حجم العيّنة <span dir="ltr" style="white-space:nowrap">n</span>
        <input id="esa-divisor-n" dir="ltr" type="number" min="2" max="100" step="1" value="10" style="display:block;width:100%;max-width:120px"></label>
      <label style="flex:1 1 110px">البذرة
        <input id="esa-divisor-seed" dir="ltr" type="number" min="1" max="999999" step="1" value="126" style="display:block;width:100%;max-width:120px"></label>
      <button type="button" class="btn" id="esa-divisor-new">عيّنات جديدة</button>
      <button type="button" class="btn btn-outline" id="esa-divisor-reset">إعادة الضبط</button>
    </div>
    <p id="esa-divisor-status" role="status" aria-live="polite"></p>
    <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="التحيز ومتوسط مربع الخطأ لثلاثة مقامات، بالقيم الدقيقة وبالمحاكاة">
      <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
        <caption>القيمة الدقيقة، وبين القوسين قيمة المحاكاة</caption>
        <thead><tr><th scope="col">المقام</th><th scope="col">التحيز</th><th scope="col">متوسط مربع الخطأ</th></tr></thead>
        <tbody id="esa-divisor-table" dir="ltr"></tbody>
      </table>
    </div>
    <figure style="margin:0;max-width:420px">
      <svg id="esa-divisor-chart" viewBox="0 0 360 230" role="img" aria-label="متوسط مربع الخطأ بحسب المقام" style="width:100%;height:auto"></svg>
      <figcaption>الخط: متوسط مربع الخطأ الدقيق لكل مقام. النقاط: <span dir="ltr" style="white-space:nowrap">n − 1</span> و<span dir="ltr" style="white-space:nowrap">n</span> و<span dir="ltr" style="white-space:nowrap">n + 1</span>. الخط العمودي المتقطع: المقام ذو أصغر متوسط مربع خطأ.</figcaption>
    </figure>
    <p><strong>جرّب ما يلي:</strong></p>
    <ul class="bullets">
      <li>ابدأ ببيانات طبيعية مع <span dir="ltr" style="white-space:nowrap">n = 10</span>. للمقام غير المتحيز أكبر متوسط مربع خطأ بين الثلاثة، وللمقام <span dir="ltr" style="white-space:nowrap">n + 1</span> أصغره.</li>
      <li>ارفع <span dir="ltr" style="white-space:nowrap">n</span> إلى 100. تصبح المقدِّرات الثلاثة شبه متساوية، فالاختيار مهم في العيّنات الصغيرة أساسًا.</li>
      <li>اختر التوزيع الأسي مع <span dir="ltr" style="white-space:nowrap">n = 10</span>. ينتقل أفضل مقام إلى 16.4، لأن الذيول الثقيلة تجعل تقدير التباين أقل استقرارًا.</li>
      <li>اختر التوزيع المنتظم مع <span dir="ltr" style="white-space:nowrap">n = 10</span>. أفضل مقام الآن هو 9.9، ولذلك يكون <span dir="ltr" style="white-space:nowrap">n</span> أفضل من <span dir="ltr" style="white-space:nowrap">n + 1</span>.</li>
    </ul>
  </div>
  <script src="/js/variance-divisor-lab.js" defer></script>
</section>

<section class="section">
  <div class="section-head">
    <h2>7) حدود عدم التحيز</h2>
  </div>

  <div class="card">
    <strong>يضيع عند التحويل.</strong> <span dir="ltr" style="white-space:nowrap">S²</span> مقدِّر غير متحيز للتباين <span dir="ltr" style="white-space:nowrap">σ²</span>، لكن <span dir="ltr" style="white-space:nowrap">S</span> مقدِّر متحيز للانحراف المعياري <span dir="ltr" style="white-space:nowrap">σ</span>. فلبيانات طبيعية مع <span dir="ltr" style="white-space:nowrap">n = 10</span>،
    <div class="esa-math-ltr" dir="ltr">\[
    \mathbb{E}[S] = 0.973\,\sigma.
    \]</div>
  </div>

  <div class="card">
    <strong>قد يكون مستحيلًا.</strong> لمشاهدات برنولي وعددها <span dir="ltr" style="white-space:nowrap">n</span> يكون توقع كل مقدِّر كثير حدود في <span dir="ltr" style="white-space:nowrap">p</span>. والدالة <span dir="ltr" style="white-space:nowrap">1/p</span> ليست كثير حدود، ولذلك ليس لها مقدِّر غير متحيز.
  </div>

  <div class="card">
    <strong>أصغر متوسط مربع خطأ ليس قاعدة عامة.</strong> يعتمد أفضل مقام على التوزيع. فهو <span dir="ltr" style="white-space:nowrap">n + 1</span> للبيانات الطبيعية، لكن <span dir="ltr" style="white-space:nowrap">n − 1</span> يبقى المعتمد عمليًا، لأن طرائق <span dir="ltr" style="white-space:nowrap">t</span> و<span dir="ltr" style="white-space:nowrap">F</span> المعتادة مبنية على <span dir="ltr" style="white-space:nowrap">S²</span>.
  </div>
</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>حصيلة هذا الدرس</h2>
      <ul class="bullets">
        <li>تعريف المقدِّر غير المتحيز بدقة</li>
        <li>فهم تصحيح التحيز</li>
        <li>معرفة حدود عدم التحيز</li>
        <li>الاستعداد لدراسة الاتساق</li>
      </ul>
    </div>
  </div>
</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>الدرس التالي</h2>
      <p style="margin:0;">
        ننتقل الآن إلى سلوك العيّنات الكبيرة ونعرّف الاتساق.
      </p>

      <div class="pill-row" style="margin-top:1rem;">
        <a class="btn" href="/ar/mathematical-statistics/estimator-properties/consistency-basic-idea/">
          تابع إلى الدرس 3 ←
        </a>
      </div>
    </div>

    <div class="callout-side">
      <div class="mini" style="border-left:4px solid #1a73e8; padding-left:12px;">
        <div class="mini-title" style="color:#1a73e8;">الدرس السابق</div>
        <div class="mini-body">
          <a href="/ar/mathematical-statistics/estimator-properties/bias-variance-and-mse/" style="color:#1a73e8; text-decoration:underline;">
            الدرس 1: التحيز والتباين ومتوسط مربع الخطأ
          </a>
        </div>
      </div>
    </div>

  </div>
</section>
