---
layout: default
title: "أنماط التقارب (مراجعة)"
description: "التقارب في الاحتمال والتقارب شبه المؤكد وفي المتوسط وفي التوزيع: التعريفات والبراهين والأمثلة المضادة، مع مستكشف تفاعلي للمسارات."
permalink: /ar/mathematical-statistics/asymptotic-theory/modes-of-convergence-review/
lang: ar
sidebar: false
learning_resource: true
translation_pair: modes-of-convergence-review
math: true
---
<section class="hero hero-section">
  <div class="hero-card">
    <div class="hero-copy">

      <div class="badge-row">
        <span class="badge">الوحدة 6</span> <span class="badge">الدرس 1</span> <span class="badge">التقارب</span> <span class="badge">نظرية الاحتمال</span>
      </div>

      <h1>1. أنماط التقارب</h1>
      <p><a href="/mathematical-statistics/asymptotic-theory/modes-of-convergence-review/" lang="en" dir="ltr">English version</a></p>
{% include lab-noscript.html %}

      <p class="lead">
        تدرس النظرية التقاربية سلوك المقادير العشوائية عندما يكبر حجم العيّنة. وتحدد مفاهيم التقارب بدقة معنى أن يقترب المقدِّر من المعلمة الحقيقية.
      </p>

      <div class="hero-actions">
        <a class="btn btn-outline" href="/ar/mathematical-statistics/asymptotic-theory/">العودة إلى الوحدة 6</a>
        <a class="btn btn-outline" href="/ar/">فهرس الدروس العربية</a>
      </div>

      <p class="muted-mini">
        تصف أنماط التقارب المختلفة أشكالًا مختلفة من السلوك التقاربي.
      </p>

    </div>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>الهدف التعليمي</h2>
    <p>
      تعريف أربعة أنماط للتقارب، وبرهان ما يستلزم منها غيره، ومعرفة مثال مضاد لكل استلزام لا يصح.
    </p>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>1) التقارب في الاحتمال</h2>
  </div>

<div class="card">
    يتقارب \(X_n\) في الاحتمال إلى \(X\) إذا تحقق لكل \(\varepsilon>0\)
    <div class="esa-math-ltr" dir="ltr">\[
    P(|X_n - X| > \varepsilon) \to 0.
    \]</div>
  </div>
  <p>عندما يكون n كبيرًا يصبح الانحراف الكبير قليل الاحتمال. واتساق المقدِّر هو تقاربه في الاحتمال إلى المعلمة الحقيقية.</p>
  <p><strong>مثال.</strong> لبيانات مستقلة ومتماثلة التوزيع متوسطها μ وتباينها σ² تعطي متباينة تشيبيشيف</p>
  <div class="card">
    <div class="esa-math-ltr" dir="ltr">\[
    P(|\bar X_n - \mu| > \varepsilon) \le \frac{\sigma^2}{n\varepsilon^2} \to 0.
    \]</div>
  </div>
  <p>عندما يكون <span dir="ltr" style="white-space:nowrap">σ = 1</span> و<span dir="ltr" style="white-space:nowrap">ε = 0.1</span> يساوي الحد 0.1 عند <span dir="ltr" style="white-space:nowrap">n = 1,000</span> و0.01 عند <span dir="ltr" style="white-space:nowrap">n = 10,000</span>.</p>
</section>

<section class="section">
  <div class="section-head">
    <h2>2) التقارب شبه المؤكد</h2>
  </div>

<div class="card">
    يتقارب \(X_n\) تقاربًا شبه مؤكد إلى \(X\) إذا كان
    <div class="esa-math-ltr" dir="ltr">\[
    P\Bigl(\lim_{n\to\infty} X_n = X\Bigr) = 1.
    \]</div>
  </div>
  <p>يتعلق هذا الشرط بمسارات كاملة، لا بقيمة واحدة لـ n في كل مرة. وتوضح صيغة مكافئة هذا الفرق: لكل <span dir="ltr" style="white-space:nowrap">ε &gt; 0</span>،</p>
  <div class="card">
    <div class="esa-math-ltr" dir="ltr">\[
    P\Bigl(\sup_{m \ge n} |X_m - X| > \varepsilon\Bigr) \to 0.
    \]</div>
  </div>
  <p>
    ينظر التقارب في الاحتمال إلى الانحراف <em>عند</em> الزمن n. أما التقارب شبه المؤكد فينظر إلى أكبر انحراف <em>من الزمن n فصاعدًا</em>. وينص القانون القوي للأعداد الكبيرة على أن متوسط العيّنة يتقارب تقاربًا شبه مؤكد إلى μ.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>3) التقارب في المتوسط</h2>
  </div>

<div class="card">
    ليكن \(r \ge 1\). يتقارب \(X_n\) إلى \(X\) في المتوسط من الرتبة \(r\) إذا كان
    <div class="esa-math-ltr" dir="ltr">\[
    E|X_n - X|^r \to 0.
    \]</div>
  </div>
  <p>
    الحالة <span dir="ltr" style="white-space:nowrap">r = 2</span> هي التقارب في متوسط المربعات. وإذا كان لدينا مقدِّر وثابت θ فإن <span dir="ltr" style="white-space:nowrap">E(θ̂ − θ)²</span> هو متوسط مربعات الخطأ. ولذلك فإن المقدِّر الذي يؤول تحيزه وتباينه معًا إلى الصفر يتقارب في متوسط المربعات.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>4) التقارب في التوزيع</h2>
  </div>

<div class="card">
    يتقارب \(X_n\) في التوزيع إلى \(X\) إذا كان
    <div class="esa-math-ltr" dir="ltr">\[
    F_{X_n}(x) \to F_X(x)
    \]</div>
    عند كل نقطة \(x\) تكون عندها \(F_X\) متصلة.
  </div>
  <p>
    <strong>لماذا نقاط الاتصال فقط؟</strong> لتكن <span dir="ltr" style="white-space:nowrap">Xₙ = 1/n</span>. ينبغي أن تتقارب إلى <span dir="ltr" style="white-space:nowrap">X = 0</span>. لكن عند <span dir="ltr" style="white-space:nowrap">x = 0</span> تكون كل <span dir="ltr" style="white-space:nowrap">F<sub>Xₙ</sub>(0) = 0</span> بينما <span dir="ltr" style="white-space:nowrap">F<sub>X</sub>(0) = 1</span>. ويتجاهل التعريف هذه النقطة لأن F<sub>X</sub> تقفز عندها.
  </p>
  <p>
    يقارن هذا النمط التوزيعات لا المتغيرات العشوائية نفسها. بل لا يلزم أن تكون المتغيرات معرّفة على فضاء الاحتمال نفسه. ونظرية الحد المركزي والتقارب الطبيعي نتيجتان من هذا النوع.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>5) أي نمط يستلزم الآخر؟</h2>
  </div>

<div class="card">
    <div class="esa-math-ltr" dir="ltr">\[
    X_n \xrightarrow{a.s.} X \;\Rightarrow\; X_n \xrightarrow{p} X \;\Rightarrow\; X_n \xrightarrow{d} X
    \]</div>
    <div class="esa-math-ltr" dir="ltr">\[
    E|X_n - X|^r \to 0 \;\Rightarrow\; X_n \xrightarrow{p} X
    \]</div>
  </div>
  <p>لا يستلزم التقارب شبه المؤكد التقارب في المتوسط، ولا العكس. والبراهين قصيرة:</p>
  <ul class="bullets">
    <li><strong>شبه مؤكد ⇐ في الاحتمال.</strong> الانحراف عند الزمن n لا يزيد على أكبر انحراف من الزمن n فصاعدًا، واحتمال أن يكون هذا الأخير كبيرًا يؤول إلى الصفر.</li>
    <li><strong>في المتوسط ⇐ في الاحتمال.</strong> متباينة ماركوف: <span dir="ltr">P(|Xₙ − X| &gt; ε) ≤ E|Xₙ − X|<sup>r</sup> / ε<sup>r</sup></span>.</li>
    <li><strong>في الاحتمال ⇐ في التوزيع.</strong> إذا كان <span dir="ltr" style="white-space:nowrap">Xₙ ≤ x</span> فإما أن يكون <span dir="ltr" style="white-space:nowrap">X ≤ x + ε</span> وإما أن يكون <span dir="ltr" style="white-space:nowrap">|Xₙ − X| &gt; ε</span>. ومن ثم:</li>
  </ul>
  <div class="card">
    <div class="esa-math-ltr" dir="ltr">\[
    F_{X_n}(x) \le F_X(x+\varepsilon) + P(|X_n - X| > \varepsilon).
    \]</div>
  </div>
  <p>وتعطي الحجة نفسها من الأسفل الحد الأدنى المقابل. اجعل <span dir="ltr" style="white-space:nowrap">n → ∞</span> أولًا ثم <span dir="ltr" style="white-space:nowrap">ε → 0</span>. عند نقطة اتصال يساوي الحدان كلاهما <span dir="ltr" style="white-space:nowrap">F<sub>X</sub>(x)</span>.</p>
</section>

<section class="section">
  <div class="section-head">
    <h2>6) لماذا لا تصح الاستلزامات العكسية؟</h2>
  </div>

<p>في الصفوف الثلاثة الأولى تكون المتغيرات Xₙ مستقلة، ويساوي كل منها ارتفاعًا h باحتمال pₙ ويساوي 0 فيما عدا ذلك. وفي الصفوف الثلاثة يتقارب Xₙ إلى 0 في الاحتمال لأن <span dir="ltr" style="white-space:nowrap">pₙ → 0</span>.</p>
  <div class="table-wrap" tabindex="0" role="region" aria-label="أمثلة مضادة للاستلزامات العكسية">
    <table style="display:table;min-width:0;white-space:normal">
      <caption>أمثلة مضادة</caption>
      <thead><tr><th scope="col">المتتابعة</th><th scope="col">يتحقق</th><th scope="col">لا يتحقق</th></tr></thead>
      <tbody>
      <tr><th scope="row"><span dir="ltr">pₙ = 1/n, h = 1</span></th><td>في الاحتمال، وفي المتوسط من كل رتبة</td><td>شبه مؤكد</td></tr>
      <tr><th scope="row"><span dir="ltr">pₙ = 1/n, h = n</span></th><td>في الاحتمال</td><td>في المتوسط: <span dir="ltr" style="white-space:nowrap">E|Xₙ| = 1</span> لكل n</td></tr>
      <tr><th scope="row"><span dir="ltr">pₙ = 1/n², h = n</span></th><td>شبه مؤكد؛ <span dir="ltr" style="white-space:nowrap">E|Xₙ| = 1/n → 0</span></td><td>في متوسط المربعات: <span dir="ltr" style="white-space:nowrap">E|Xₙ|² = 1</span></td></tr>
      <tr><th scope="row"><span dir="ltr" style="white-space:nowrap">Xₙ = −Z</span> و<span dir="ltr" style="white-space:nowrap">X = Z</span>، حيث <span dir="ltr" style="white-space:nowrap">Z ~ N(0, 1)</span></th><td>في التوزيع</td><td>في الاحتمال: <span dir="ltr" style="white-space:nowrap">P(|2Z| &gt; 1) = 0.617</span></td></tr>
      </tbody>
    </table>
  </div>
  <p>
    يستخدم الصفان الأول والثالث تمهيديتي بوريل–كانتيلي. إذا كان المجموع <span dir="ltr" style="white-space:nowrap">Σ pₙ</span> منتهيًا، كما في <span dir="ltr" style="white-space:nowrap">1/n²</span>، فإن عددًا منتهيًا فقط من المتغيرات Xₙ يختلف عن 0 باحتمال 1. وإذا كانت الأحداث مستقلة وكان <span dir="ltr" style="white-space:nowrap">Σ pₙ</span> لانهائيًا، كما في <span dir="ltr" style="white-space:nowrap">1/n</span>، فإن عددًا لانهائيًا منها يقع باحتمال 1، فلا يستقر المسار أبدًا.
  </p>
</section>

<section class="section" aria-labelledby="esa-modes-title">
<div class="content-narrow">
  <div class="concept-box" id="esa-modes-lab" data-locale="ar" style="max-width:100%;min-width:0;overflow-wrap:anywhere">
    <h2 id="esa-modes-title">مستكشف تفاعلي: زمن واحد أم كل الأزمنة اللاحقة؟</h2>
    <p>كل Xₙ مستقل، ويساوي 1 باحتمال pₙ ويساوي 0 فيما عدا ذلك. قارن احتمال ظهور 1 <strong>عند</strong> الزمن m باحتمال ظهور 1 مرة واحدة على الأقل <strong>من</strong> الزمن m إلى الزمن N.</p>
    <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(190px,100%),1fr));gap:1rem">
      <label>احتمال ظهور 1 عند الزمن n
        <select id="esa-modes-rule" dir="ltr" style="display:block;width:100%"><option value="1">1/n</option><option value="2">1/n²</option></select></label>
      <label>زمن البداية m <span dir="ltr" style="white-space:nowrap">(2–1000)</span>
        <input id="esa-modes-m" type="number" dir="ltr" min="2" max="1000" step="1" value="100" style="display:block;width:100%"></label>
      <label>زمن النهاية N (حتى 1,000,000)
        <input id="esa-modes-end" type="number" dir="ltr" min="2" max="1000000" step="1" value="10000" style="display:block;width:100%"></label>
      <label>البذرة العشوائية
        <input id="esa-modes-seed" type="number" dir="ltr" min="1" max="999999" step="1" value="130" style="display:block;width:100%"></label>
    </div>
    <p style="display:flex;flex-wrap:wrap;gap:.6rem;margin-top:1rem">
      <button type="button" class="btn" id="esa-modes-new">مسارات عشوائية جديدة</button>
      <button type="button" class="btn btn-outline" id="esa-modes-reset">إعادة الضبط</button>
    </p>
    <p id="esa-modes-status" role="status" aria-live="polite"></p>
    <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="الاحتمالات الدقيقة واحتمالات المحاكاة">
      <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
        <caption>القيم الدقيقة و2,000 مسار بالمحاكاة</caption>
        <thead><tr><th scope="col">احتمال ظهور 1</th><th scope="col">دقيق</th><th scope="col">بالمحاكاة</th></tr></thead>
        <tbody id="esa-modes-table"></tbody>
      </table>
    </div>
    <figure style="margin:0;max-width:520px">
      <svg id="esa-modes-chart" viewBox="0 0 360 230" role="img" aria-label="أزمنة ظهور القيمة 1 في 20 مسارًا بالمحاكاة" style="width:100%;height:auto"></svg>
      <figcaption>كل صف مسار واحد. وتشير النقاط إلى الأزمنة n التي يكون عندها <span dir="ltr" style="white-space:nowrap">Xₙ = 1</span>، على محور لوغاريتمي. والخط المتقطع هو الزمن m.</figcaption>
    </figure>
    <p><strong>جرّب ما يلي:</strong></p>
    <ul class="bullets">
      <li>مع القاعدة <span dir="ltr" style="white-space:nowrap">1/n</span> أبقِ <span dir="ltr" style="white-space:nowrap">m = 100</span> وارفع N إلى 1,000,000. يبقى الاحتمال عند الزمن m مساويًا 0.01، لكن احتمال ظهور 1 لاحقًا يقترب من 1.</li>
      <li>اختر <span dir="ltr" style="white-space:nowrap">1/n²</span>. يبقى احتمال ظهور 1 لاحقًا قريبًا من <span dir="ltr" style="white-space:nowrap">1/m</span> مهما كبر N. ولا يظهر 1 بعد الزمن m في جميع المسارات تقريبًا.</li>
    </ul>
    <p>تأتي القيم الدقيقة من جداءين. احتمال ألا يظهر 1 من m إلى N هو <span dir="ltr" style="white-space:nowrap">(m − 1)/N</span> للقاعدة <span dir="ltr" style="white-space:nowrap">1/n</span>، و<span dir="ltr" style="white-space:nowrap">(m − 1)(N + 1)/(mN)</span> للقاعدة <span dir="ltr" style="white-space:nowrap">1/n²</span>.</p>
  </div>
</div>
</section>

<section class="section">
  <div class="section-head">
    <h2>7) متى يصح استلزام عكسي؟</h2>
  </div>

<ul class="bullets">
    <li><strong>النهاية ثابتة.</strong> إذا تقارب Xₙ في التوزيع إلى ثابت c فإنه يتقارب أيضًا في الاحتمال إلى c.</li>
    <li><strong>المتتابعات الجزئية.</strong> إذا تقارب Xₙ في الاحتمال فإن متتابعة جزئية منه تتقارب تقاربًا شبه مؤكد.</li>
    <li><strong>المتغيرات المحدودة.</strong> إذا كان <span dir="ltr" style="white-space:nowrap">|Xₙ| ≤ K</span> لكل n فإن التقارب في الاحتمال يعطي التقارب في المتوسط من كل رتبة r.</li>
  </ul>
  <p>النتيجة الأولى هي الأكثر استعمالًا في الإحصاء. ولا يحتاج برهانها إلا إلى أن تكون <span dir="ltr" style="white-space:nowrap">c − ε</span> و<span dir="ltr" style="white-space:nowrap">c + ε</span> نقطتي اتصال للنهاية:</p>
  <div class="card">
    <div class="esa-math-ltr" dir="ltr">\[
    P(|X_n - c| > \varepsilon) \le F_{X_n}(c-\varepsilon) + 1 - F_{X_n}(c+\varepsilon) \to 0.
    \]</div>
  </div>
  <p>ولذلك يكفي في برهان الاتساق أن نبيّن التقارب في التوزيع إلى المعلمة الحقيقية.</p>
</section>

<section class="section">
  <div class="section-head">
    <h2>8) ما ينبغي تذكره في الإحصاء التقاربي</h2>
  </div>

<div class="grid grid-2">

    <div class="card">
      <h3>الاتساق</h3>
      <p style="margin:0;">
        يعني عادةً التقارب في الاحتمال. أما الاتساق القوي فيعني التقارب شبه المؤكد.
      </p>
    </div>

    <div class="card">
      <h3>متوسط مربعات الخطأ ← 0</h3>
      <p style="margin:0;">
        شرط كافٍ للاتساق وليس لازمًا. فالصف الثاني من الجدول متسق للقيمة 0، لكن متوسط مربعات خطئه <span dir="ltr" style="white-space:nowrap">n²(1/n) = n</span> ويزداد.
      </p>
    </div>

    <div class="card">
      <h3>التقارب الطبيعي</h3>
      <p style="margin:0;">
        تقارب في التوزيع. ولا يتقارب المتوسط المعياري في الاحتمال إلى أي متغير عشوائي.
      </p>
    </div>

    <div class="card">
      <h3>المجاميع تحتاج إلى حذر</h3>
      <p style="margin:0;">
        إذا كان <span dir="ltr" style="white-space:nowrap">Xₙ = Z</span> و<span dir="ltr" style="white-space:nowrap">Yₙ = −Z</span> فإن توزيع كل منهما <span dir="ltr" style="white-space:nowrap">N(0, 1)</span> لكل n، لكن <span dir="ltr" style="white-space:nowrap">Xₙ + Yₙ = 0</span>. فالنهايات الهامشية لا تعطي نهاية المجموع.
      </p>
    </div>

  </div>

  <p>
    تعالج <a href="/ar/mathematical-statistics/asymptotic-theory/slutsky-theorem-and-continuous-mapping/">نظرية سلوتسكي</a> النقطة الأخيرة عندما تكون إحدى النهايتين ثابتًا. ولمدخل حدسي انظر <a href="/ar/probability/lln-clt/convergence-intuition/">حدس التقارب</a> و<a href="/ar/probability/lln-clt/weak-vs-strong-lln/">القانون الضعيف والقانون القوي للأعداد الكبيرة</a>.
  </p>
</section>

<section class="section section-slim">
<div class="callout">
<div class="callout-copy">

<h2>حصيلة هذا الدرس</h2>

<ul class="bullets">
<li>تعريف التقارب في الاحتمال والتقارب شبه المؤكد وفي المتوسط وفي التوزيع</li>
<li>برهان الاستلزامات بينها</li>
<li>إعطاء مثال مضاد عندما لا يصح الاستلزام</li>
<li>استخدام نتيجة النهاية الثابتة في براهين الاتساق</li>
</ul>

</div>
</div>
</section>

<!-- Next + Previous navigation -->

<section class="section section-slim">

<div class="callout">

<div class="callout-copy">

<h2>الدرس التالي</h2>

<p style="margin:0;">
نطبق الآن مفاهيم التقارب على التقدير، ونشرح لماذا يكون مقدِّر الإمكان الأعظم متسقًا.
</p>

<div class="pill-row" style="margin-top:1rem;">
<a class="btn" href="/ar/mathematical-statistics/asymptotic-theory/consistency-of-mle-idea/">
          تابع إلى الدرس 2: اتساق مقدِّر الإمكان الأعظم ←
        </a>
</div>

</div>

<div class="callout-side">

<div class="mini" style="border-left:4px solid #1a73e8; padding-left:12px;">

<div class="mini-title" style="color:#1a73e8;">
الوحدة السابقة
</div>

<div class="mini-body">
<a href="/ar/mathematical-statistics/fisher-information-and-efficiency/" style="color:#1a73e8;text-decoration:underline;">
            الوحدة 5 — معلومات فيشر والكفاءة
          </a>
</div>

</div>

</div>

</div>

</section>
<script src="/js/convergence-modes-lab.js" defer></script>
