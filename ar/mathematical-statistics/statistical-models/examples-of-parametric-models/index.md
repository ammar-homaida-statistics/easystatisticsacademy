---
layout: default
title: "أمثلة على النماذج المعلمية"
description: "نماذج برنولي وبواسون والطبيعي والأسي: القيم الممكنة والمتوسطات والتباينات، والفرق بين المعدل والمقياس في البرامج، وصيغة العائلة الأسية."
permalink: /ar/mathematical-statistics/statistical-models/examples-of-parametric-models/
lang: ar
sidebar: false
learning_resource: true
translation_pair: examples-of-parametric-models
math: true
---
<section class="hero hero-section">
  <div class="hero-card">
    <div class="hero-copy">

      <div class="badge-row">
        <span class="badge">الوحدة 1</span>
        <span class="badge">الدرس 4</span>
        <span class="badge">برنولي</span>
        <span class="badge">الطبيعي</span>
      </div>

      <h1>4. أمثلة على النماذج المعلمية</h1>
      <p><a href="/mathematical-statistics/statistical-models/examples-of-parametric-models/" lang="en" dir="ltr">English version</a></p>
      <p class="lead">
        يصف النموذج المعلمي التوزيع الكامل للبيانات بعدد منتهٍ من المعلمات. وتتكرر أربعة نماذج مرة بعد مرة.
      </p>

      <div class="hero-actions">
        <a class="btn btn-outline" href="/ar/mathematical-statistics/statistical-models/">العودة إلى الوحدة 1</a>
        <a class="btn btn-outline" href="/ar/">فهرس الدروس العربية</a>
      </div>

      <p class="muted-mini">
        تحقق أولًا من القيم التي يمكن أن تأخذها البيانات.
      </p>
    </div>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>الهدف التعليمي</h2>
    <p>
      معرفة أربعة نماذج معلمية معيارية ومعلماتها ومتوسطاتها وتبايناتها، والعائلة التي تربط بينها.
    </p>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>1) أربعة نماذج في لمحة</h2>
  </div>

  <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="القيم الممكنة والمتوسط والتباين لأربعة نماذج معلمية">
    <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
      <thead><tr><th scope="col">النموذج</th><th scope="col">القيم الممكنة</th><th scope="col">المتوسط</th><th scope="col">التباين</th></tr></thead>
      <tbody>
        <tr><th scope="row">برنولي <span dir="ltr" style="white-space:nowrap">(p)</span></th><td><span dir="ltr" style="white-space:nowrap">0, 1</span></td><td><span dir="ltr" style="white-space:nowrap">p</span></td><td><span dir="ltr" style="white-space:nowrap">p(1 − p)</span></td></tr>
        <tr><th scope="row">بواسون <span dir="ltr" style="white-space:nowrap">(λ)</span></th><td><span dir="ltr" style="white-space:nowrap">0, 1, 2, …</span></td><td><span dir="ltr" style="white-space:nowrap">λ</span></td><td><span dir="ltr" style="white-space:nowrap">λ</span></td></tr>
        <tr><th scope="row">الطبيعي <span dir="ltr" style="white-space:nowrap">(μ, σ²)</span></th><td>كل الأعداد الحقيقية</td><td><span dir="ltr" style="white-space:nowrap">μ</span></td><td><span dir="ltr" style="white-space:nowrap">σ²</span></td></tr>
        <tr><th scope="row">الأسي <span dir="ltr" style="white-space:nowrap">(λ)</span></th><td><span dir="ltr" style="white-space:nowrap">x ≥ 0</span></td><td><span dir="ltr" style="white-space:nowrap">1/λ</span></td><td><span dir="ltr" style="white-space:nowrap">1/λ²</span></td></tr>
      </tbody>
    </table>
  </div>
  <p>
    القيم الممكنة هي أول ما يُفحَص. فالأعداد الناتجة عن العدّ لا تكون سالبة أبدًا، وأزمنة الانتظار ليست متماثلة حول 0.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>2) برنولي وبواسون: بيانات العدّ</h2>
  </div>

  <p>
    يصف نموذج <strong>برنولي</strong> نتيجة واحدة لها احتمالان، مع <span dir="ltr" style="white-space:nowrap">0 &lt; p &lt; 1</span>. ويبلغ التباين أكبر قيمة له عند <span dir="ltr" style="white-space:nowrap">p = 0.5</span>.
  </p>
  <p>
    يصف نموذج <strong>بواسون</strong> عدد الأحداث في مدة أو مساحة ثابتة، مع <span dir="ltr" style="white-space:nowrap">λ &gt; 0</span>:
  </p>
  <div class="card">
    <div class="esa-math-ltr" dir="ltr">\[
    P(X=x;\,\lambda)=\frac{e^{-\lambda}\lambda^{x}}{x!}.
    \]</div>
  </div>
  <div class="card">
    <strong>مثال.</strong> مع <span dir="ltr" style="white-space:nowrap">λ = 2</span> مكالمة في الساعة يكون احتمال ساعة بلا مكالمات <span dir="ltr" style="white-space:nowrap">e<sup>−2</sup> = 0.135</span>. ويقول النموذج أيضًا إن التباين 2. فإذا كان تباين الأعداد أكبر كثيرًا من متوسطها فنموذج بواسون غير ملائم.
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>3) الطبيعي: الموقع والانتشار</h2>
  </div>

  <p>
    في النموذج <strong>الطبيعي</strong> تحرّك <span dir="ltr" style="white-space:nowrap">μ</span> المنحنى وتتحكم <span dir="ltr" style="white-space:nowrap">σ²</span> في عرضه، ويمكن اختيارهما بحرية. أما في النماذج الثلاثة الأخرى فالمتوسط يحدد التباين.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>4) الأسي: أزمنة الانتظار</h2>
  </div>

  <div class="card">
    <div class="esa-math-ltr" dir="ltr">\[
    f(x;\,\lambda)=\lambda e^{-\lambda x},\quad x\ge 0.
    \]</div>
  </div>
  <p>
    مع معدل <span dir="ltr" style="white-space:nowrap">λ = 0.5</span> في الدقيقة يكون متوسط زمن الانتظار 2 دقيقة، واحتمال الانتظار أكثر من 5 دقائق هو <span dir="ltr" style="white-space:nowrap">e<sup>−2.5</sup> = 0.082</span>.
  </p>
  <div class="card">
    <strong>معدل أم متوسط؟</strong> تستخدم بعض الكتب والبرامج المتوسط <span dir="ltr" style="white-space:nowrap">1/λ</span> معلمةً. تأخذ الدالة <code>rexp</code> في <span dir="ltr" style="white-space:nowrap">R</span> المعدل، بينما تأخذ <code>exponential</code> في <span dir="ltr" style="white-space:nowrap">NumPy</span> و<code>expon</code> في <span dir="ltr" style="white-space:nowrap">SciPy</span> المقياس، وهو المتوسط. تحقق من ذلك قبل مقارنة النتائج.
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>5) ما الذي يجعل النموذج معلميًا؟</h2>
  </div>

  <p>
    أن يحدد عدد منتهٍ من المعلمات التوزيع كله، ولا يُشترط غير ذلك. ولا يلزم على وجه الخصوص أن يكون حساب الإمكان سهلًا: فلبعض النماذج المعلمية دوال إمكان لا يمكن حسابها إلا تقريبًا.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>6) العائلة الأسية</h2>
  </div>

  <p>
    لا تخلط بين <em>التوزيع</em> الأسي و<em>العائلة</em> الأسية. للعائلة الأسية ذات المعلمة الواحدة كثافات من الصورة
  </p>
  <div class="card">
    <div class="esa-math-ltr" dir="ltr">\[
    f(x;\,\theta)=h(x)\exp\{\eta(\theta)T(x)-A(\theta)\}.
    \]</div>
  </div>
  <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="صيغة العائلة الأسية لنماذج برنولي وبواسون والأسي">
    <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
      <thead><tr><th scope="col">النموذج</th><th scope="col"><span dir="ltr" style="white-space:nowrap">T(x)</span></th><th scope="col"><span dir="ltr" style="white-space:nowrap">η(θ)</span></th></tr></thead>
      <tbody>
        <tr><th scope="row">برنولي <span dir="ltr" style="white-space:nowrap">(p)</span></th><td><span dir="ltr" style="white-space:nowrap">x</span></td><td><span dir="ltr" style="white-space:nowrap">log(p/(1 − p))</span></td></tr>
        <tr><th scope="row">بواسون <span dir="ltr" style="white-space:nowrap">(λ)</span></th><td><span dir="ltr" style="white-space:nowrap">x</span></td><td><span dir="ltr" style="white-space:nowrap">log λ</span></td></tr>
        <tr><th scope="row">الأسي <span dir="ltr" style="white-space:nowrap">(λ)</span></th><td><span dir="ltr" style="white-space:nowrap">x</span></td><td><span dir="ltr" style="white-space:nowrap">−λ</span></td></tr>
      </tbody>
    </table>
  </div>
  <p>
    للنموذج الطبيعي معلمتان، ويحل الزوج <span dir="ltr" style="white-space:nowrap">x, x²</span> محل <span dir="ltr" style="white-space:nowrap">T(x)</span>. ومع <span dir="ltr" style="white-space:nowrap">n</span> مشاهدة مستقلة يكون مجموع <span dir="ltr" style="white-space:nowrap">T(x)</span> إحصاءة كافية، انظر <a href="/mathematical-statistics/estimator-properties/sufficiency-preview/" hreflang="en" lang="en" dir="ltr">Sufficiency (English)</a>، وذلك مهما كان <span dir="ltr" style="white-space:nowrap">n</span>.
  </p>
  <p>
    التوزيع المنتظم على <span dir="ltr" style="white-space:nowrap">(0, θ)</span> ليس عائلة أسية، لأن قيمه الممكنة تعتمد على <span dir="ltr" style="white-space:nowrap">θ</span>. وكذلك عائلة توزيعات <span dir="ltr" style="white-space:nowrap">t</span> بدرجات حرية مجهولة ليست عائلة أسية.
  </p>
</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>حصيلة هذا الدرس</h2>
      <ul class="bullets">
        <li>مطابقة النموذج مع نوع البيانات</li>
        <li>ذكر متوسط أربعة نماذج وتباينها</li>
        <li>التحقق هل يستخدم البرنامج معدلًا أم مقياسًا</li>
        <li>التعرف على صيغة العائلة الأسية</li>
      </ul>
    </div>
  </div>
</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>الدرس التالي</h2>
      <p style="margin:0;">
        نفحص الآن لماذا تحدد النماذج الإمكان، ولماذا تُعد هذه الصلة محور التقدير.
      </p>

      <div class="pill-row" style="margin-top:1rem;">
        <a class="btn" href="/ar/mathematical-statistics/statistical-models/likelihood-preview-why-models-matter/">
          تابع إلى الدرس 5 ←
        </a>
      </div>
    </div>

    <div class="callout-side">
      <div class="mini">
        <div class="mini-title">الدرس السابق</div>
        <div class="mini-body">
          <a href="/ar/mathematical-statistics/statistical-models/iid-and-modeling-assumptions/">
            الدرس 3: الاستقلال وتماثل التوزيع وافتراضات النموذج
          </a>
        </div>
      </div>
    </div>
  </div>
</section>
