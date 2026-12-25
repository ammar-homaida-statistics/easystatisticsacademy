---
layout: default
title: "فكرة الانكماش (تمهيد)"
description: "لماذا يمكن أن يقلل التحيز متوسط مربع الخطأ، ومتى يفيد الانكماش أو يضر، مع مستكشف تفاعلي ومقدِّر جيمس–ستاين."
permalink: /ar/mathematical-statistics/alternative-estimation-methods/shrinkage-intuition-preview/
lang: ar
sidebar: false
learning_resource: true
translation_pair: shrinkage-intuition-preview
math: true
---
<section class="hero hero-section">
  <div class="hero-card">
    <div class="hero-copy">

      <div class="badge-row">
        <span class="badge">الوحدة 7</span>
        <span class="badge">الدرس 4</span>
        <span class="badge">الانكماش</span>
        <span class="badge">التحيز والتباين</span>
      </div>

      <h1>4. فكرة الانكماش (تمهيد)</h1>
{% include lab-noscript.html %}
      <p><a href="/mathematical-statistics/alternative-estimation-methods/shrinkage-intuition-preview/" lang="en" dir="ltr">English version</a></p>

      <p class="lead">
        يمكن أحيانًا أن تقلل إضافة التحيز خطأ التقدير الكلي. وتحرّك طرق الانكماش (Shrinkage) التقديرات عمدًا نحو هدف.
      </p>

      <div class="hero-actions">
        <a class="btn btn-outline" href="/ar/mathematical-statistics/alternative-estimation-methods/">العودة إلى الوحدة 7</a>
        <a class="btn btn-outline" href="/ar/">فهرس الدروس العربية</a>
      </div>

      <p class="muted-mini">
        قد يفوق انخفاض التباين أثر تحيز صغير.
      </p>
    </div>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>الهدف التعليمي</h2>
    <p>
      فهم كيف يُدخل الانكماش تحيزًا لتقليل التباين، ولماذا يمكن أن يحسّن ذلك متوسط مربع الخطأ.
    </p>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>1) المقايضة بين التحيز والتباين</h2>
  </div>

  <div class="card">
    <div class="esa-math-ltr" dir="ltr">\[
    \text{MSE} = \text{Bias}^2 + \text{Variance}
    \]</div>
  </div>
  <p>
    يكون قبول بعض التحيز مجديًا إذا انخفض التباين بأكثر مما يرتفع مربع التحيز.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>2) مقدِّر انكماش</h2>
  </div>

  <p>
    حرّك متوسط العيّنة نحو <strong>هدف</strong> ثابت θ₀. ويقع الوزن w بين 0 و1:
  </p>
  <div class="card">
    <div class="esa-math-ltr" dir="ltr">\[
    \hat{\theta}_w = w\,\bar{X} + (1-w)\,\theta_0.
    \]</div>
  </div>
  <p>
    ليكن <span dir="ltr" style="white-space:nowrap">v = σ²/n</span> تباين متوسط العيّنة، وليكن <span dir="ltr" style="white-space:nowrap">d = θ − θ₀</span> البعد عن الهدف. عندئذ
  </p>
  <div class="card">
    <div class="esa-math-ltr" dir="ltr">\[
    \text{MSE}(\hat{\theta}_w) = w^2 v + (1-w)^2 d^2.
    \]</div>
  </div>
  <p class="muted-mini">
    يُضرب التباين في <span dir="ltr" style="white-space:nowrap">w²</span>، وهي أصغر من 1. والثمن هو التحيز <span dir="ltr" style="white-space:nowrap">−(1 − w)d</span>.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>3) متى يتفوق؟</h2>
  </div>

  <p>
    أفضل وزن هو
  </p>
  <div class="card">
    <div class="esa-math-ltr" dir="ltr">\[
    w^* = \frac{d^2}{d^2+v}.
    \]</div>
  </div>
  <p>
    بهذا الوزن يساوي متوسط مربع الخطأ <span dir="ltr" style="white-space:nowrap">d²v/(d² + v)</span>، وهو دائمًا أصغر من v.
  </p>
  <p>
    يتفوق الوزن <span dir="ltr" style="white-space:nowrap">w &lt; 1</span> على متوسط العيّنة إذا وفقط إذا كان
  </p>
  <div class="card">
    <div class="esa-math-ltr" dir="ltr">\[
    w > \frac{d^2-v}{d^2+v}.
    \]</div>
  </div>
  <div class="card">
    <strong>مثال.</strong> ليكن <span dir="ltr" style="white-space:nowrap">θ = 1</span> و<span dir="ltr" style="white-space:nowrap">θ₀ = 0</span> و<span dir="ltr" style="white-space:nowrap">σ = 2</span> و<span dir="ltr" style="white-space:nowrap">n = 10</span>، فيكون <span dir="ltr" style="white-space:nowrap">v = 0.4</span> و<span dir="ltr" style="white-space:nowrap">d² = 1</span>. أفضل وزن هو <span dir="ltr" style="white-space:nowrap">1/1.4 = 0.714</span>، ومتوسط مربع خطئه 0.286 بدلًا من 0.4. وكل وزن بين 0.429 و1 يحقق تحسنًا. أما الوزن الأصغر من 0.429 فيبالغ في الانكماش ويكون أسوأ.
  </div>
  <p>
    يتوقف أفضل وزن على θ المجهولة. وعمليًا يجب اختياره من معرفة قبلية أو تقديره من البيانات، بالتحقق المتقاطع مثلًا. والوزن المقدَّر لا يضمن التحسن الذي تعطيه الصيغة.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>4) مستكشف تفاعلي: متى يفيد الانكماش؟</h2>
  </div>

  <p>
    يقارن المستكشف متوسط العيّنة بمتوسط مقلَّص. وتأتي القيم الدقيقة من الصيغ أعلاه. أما القيم بين القوسين فتأتي من <span dir="ltr">4,000</span> عيّنة محاكاة من بيانات طبيعية.
  </p>

  <div class="card" data-locale="ar" id="esa-shrink-lab" aria-labelledby="esa-shrink-title" style="min-width:0;overflow-wrap:anywhere">
    <h3 id="esa-shrink-title">مستكشف الانكماش</h3>
    <div style="display:flex;flex-wrap:wrap;gap:1rem;align-items:end">
      <label style="flex:1 1 130px">المتوسط الحقيقي θ
        <input dir="ltr" id="esa-shrink-theta" type="number" min="-10" max="10" step="any" value="1" style="display:block;width:100%;max-width:130px"></label>
      <label style="flex:1 1 130px">الهدف θ₀
        <input dir="ltr" id="esa-shrink-target" type="number" min="-10" max="10" step="any" value="0" style="display:block;width:100%;max-width:130px"></label>
      <label style="flex:1 1 130px">الانحراف المعياري σ
        <input dir="ltr" id="esa-shrink-sigma" type="number" min="0.1" max="10" step="any" value="2" style="display:block;width:100%;max-width:130px"></label>
      <label style="flex:1 1 130px">حجم العيّنة n
        <input dir="ltr" id="esa-shrink-n" type="number" min="1" max="1000" step="1" value="10" style="display:block;width:100%;max-width:130px"></label>
      <label style="flex:1 1 130px">البذرة
        <input dir="ltr" id="esa-shrink-seed" type="number" min="1" max="999999" step="1" value="127" style="display:block;width:100%;max-width:130px"></label>
      <label style="flex:1 1 100%">وزن متوسط العيّنة، <span dir="ltr" style="white-space:nowrap">w = <output id="esa-shrink-weight" for="esa-shrink-w" dir="ltr">0.80</output></span>
        <input dir="ltr" id="esa-shrink-w" type="range" min="0" max="1" step="0.01" value="0.8" style="display:block;width:100%;max-width:320px"></label>
      <button type="button" class="btn" id="esa-shrink-new">عيّنات جديدة</button>
      <button type="button" class="btn btn-outline" id="esa-shrink-reset">إعادة الضبط</button>
    </div>
    <p id="esa-shrink-status" role="status" aria-live="polite"></p>
    <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="التحيز ومتوسط مربع الخطأ للمقدِّرين، بالحساب الدقيق وبالمحاكاة">
      <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
        <caption>القيمة الدقيقة، والقيمة المحاكاة بين قوسين</caption>
        <thead><tr><th scope="col">المقدِّر</th><th scope="col">التحيز</th><th scope="col">متوسط مربع الخطأ</th></tr></thead>
        <tbody id="esa-shrink-table"></tbody>
      </table>
    </div>
    <figure style="margin:0;max-width:420px">
      <svg dir="ltr" id="esa-shrink-chart" viewBox="0 0 360 230" role="img" aria-label="متوسط مربع الخطأ بحسب الوزن" style="width:100%;height:auto"></svg>
      <figcaption>الخط المتصل: متوسط مربع خطأ المتوسط المقلَّص. الخط المنقّط: تباينه. المنحنى المتقطع: مربع تحيزه. الخط الأفقي المتقطع: متوسط مربع خطأ متوسط العيّنة.</figcaption>
    </figure>
    <p><strong>جرّب ما يلي:</strong></p>
    <ul class="bullets">
      <li>ابدأ بالقيم الابتدائية. يخفض الانكماش متوسط مربع الخطأ من 0.400 إلى 0.296.</li>
      <li>غيّر θ إلى 3 وأبقِ <span dir="ltr" style="white-space:nowrap">w = 0.80</span>. الهدف الآن بعيد، ويرتفع متوسط مربع الخطأ إلى 0.616.</li>
      <li>أعد الضبط، ثم غيّر n إلى 100. الوزن نفسه أسوأ الآن من متوسط العيّنة: 0.066 مقابل 0.040. ويقترب أفضل وزن من 1 كلما زاد n.</li>
      <li>أعد الضبط واجعل <span dir="ltr" style="white-space:nowrap">θ = 0</span>، أي مساوية للهدف. كل وزن أصغر من 1 يفيد، والوزن <span dir="ltr" style="white-space:nowrap">w = 0</span> لا خطأ فيه أصلًا. فالتخمين التام لا يحتاج إلى بيانات، لكنك لا تعرف أبدًا أنه تام.</li>
    </ul>
  </div>
  <script src="/js/shrinkage-target-lab.js" defer></script>
</section>

<section class="section">
  <div class="section-head">
    <h2>5) متوسطات كثيرة معًا: مقدِّر جيمس–ستاين</h2>
  </div>

  <p>
    لتكن <span dir="ltr" style="white-space:nowrap">X₁, …, X<sub>p</sub></span> مستقلة، يتبع كل منها توزيعًا طبيعيًا بمتوسطه الخاص وبتباين 1. عندما يكون <span dir="ltr" style="white-space:nowrap">p ≥ 3</span> فإن للمقدِّر
  </p>
  <div class="card">
    <div class="esa-math-ltr" dir="ltr">\[
    \hat{\theta}_{JS} = \left(1-\frac{p-2}{\sum_j X_j^2}\right)X
    \]</div>
  </div>
  <p>
    متوسط مربع خطأ <strong>كليًا</strong> أصغر من نظيره في X نفسها، مهما كانت المتوسطات الحقيقية (جيمس وستاين، 1961). والوزن هنا مقدَّر من قيم p كلها معًا.
  </p>
  <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="متوسط مربع الخطأ الكلي لمقدِّر جيمس–ستاين عند تقدير عشرة متوسطات">
    <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
      <caption><span dir="ltr" style="white-space:nowrap">p = 10</span>. متوسط مربع الخطأ الكلي للمقدِّر المعتاد 10.</caption>
      <thead><tr><th scope="col">مجموع مربعات المتوسطات الحقيقية</th><th scope="col">متوسط مربع الخطأ الكلي لجيمس–ستاين</th></tr></thead>
      <tbody>
        <tr><th scope="row"><span dir="ltr">0</span></th><td><span dir="ltr">2.00</span></td></tr>
        <tr><th scope="row"><span dir="ltr">10</span></th><td><span dir="ltr">6.21</span></td></tr>
        <tr><th scope="row"><span dir="ltr">40</span></th><td><span dir="ltr">8.62</span></td></tr>
      </tbody>
    </table>
  </div>
  <div class="card">
    <strong>كلي وليس فرديًا.</strong> إذا كان أحد المتوسطات العشرة 5 وكانت البقية 0، فإن متوسط مربع الخطأ نحو 0.59 لكل متوسط صفري، لكنه نحو 2.68 للمتوسط الكبير، مقارنةً بالقيمة 1 للمقدِّر المعتاد. يتحسن المجموع، أما الوحدة غير المألوفة فتُقدَّر تقديرًا أسوأ.
  </div>
  <p class="muted-mini">
    <span dir="ltr">James, W. and Stein, C. (1961). Estimation with quadratic loss. Proceedings of the Fourth Berkeley Symposium, 1, 361–379.</span>
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>6) الصلة بالأساليب الحديثة</h2>
  </div>

  <div class="card">
    <ul class="bullets">
      <li><strong>انحدار ريدج:</strong> عندما تكون المتنبئات متعامدة ومعيارية (Orthonormal) يُضرب كل معامل في <span dir="ltr" style="white-space:nowrap">1/(1 + k)</span>، حيث k هي الجزاء. والهدف هو 0.</li>
      <li><strong>لاسو (Lasso):</strong> عندما تكون المتنبئات متعامدة ومعيارية يتحرك كل معامل نحو 0 بمقدار ثابت، وتصبح المعاملات الصغيرة 0 تمامًا.</li>
      <li><strong>التقدير البايزي:</strong> مع توزيع قبلي طبيعي متمركز عند θ₀ وتباينه τ²، يأخذ المتوسط البعدي الصيغة السابقة بالوزن <span dir="ltr" style="white-space:nowrap">w = τ²/(τ² + v)</span>.</li>
    </ul>
  </div>
  <p>
    التقديرات المقلَّصة متحيزة، ولذلك لا يكفي أن نجعل فترات الثقة المعتادة متمركزة عندها.
  </p>
</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>حصيلة هذا الدرس</h2>
      <ul class="bullets">
        <li>حساب متوسط مربع الخطأ لمقدِّر انكماش</li>
        <li>تحديد متى يفيد الانكماش ومتى يضر</li>
        <li>معرفة ما الذي يحسّنه جيمس–ستاين وما الذي لا يحسّنه</li>
        <li>ربط الانكماش بريدج ولاسو والتوزيعات القبلية البايزية</li>
      </ul>
    </div>
  </div>
</section>

<section class="section section-slim">
  <div class="callout">

    <div class="callout-copy">
      <h2>الدرس التالي</h2>
      <p style="margin:0;">
        ندرس الآن الحصانة: ماذا يحدث عندما لا تتحقق الافتراضات؟
      </p>

      <div class="pill-row" style="margin-top:1rem;">
        <a class="btn" href="/ar/mathematical-statistics/alternative-estimation-methods/robustness-preview/">
          تابع إلى الدرس 5 ←
        </a>
      </div>
    </div>

    <div class="callout-side">
      <div class="mini" style="border-left:4px solid #1a73e8; padding-left:12px;">
        <div class="mini-title" style="color:#1a73e8;">الدرس السابق</div>
        <div class="mini-body">
          <a href="/ar/mathematical-statistics/alternative-estimation-methods/bayesian-point-estimation-preview/" style="color:#1a73e8; text-decoration:underline;">
            الدرس 3: التقدير النقطي البايزي
          </a>
        </div>
      </div>
    </div>

  </div>
</section>
