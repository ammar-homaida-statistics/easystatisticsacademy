---
layout: default
title: "الاحتمال مقابل الإمكان"
description: "يثبّت الاحتمال المعلمة ويصف البيانات الممكنة، ويثبّت الإمكان البيانات ويقارن قيم المعلمة. مثال محلول بقطعة نقود ومستكشف تفاعلي بالعربية."
permalink: /ar/mathematical-statistics/likelihood-and-log-likelihood/probability-vs-likelihood/
lang: ar
sidebar: false
learning_resource: true
translation_pair: probability-vs-likelihood
math: true
---
<section class="hero hero-section">
  <div class="hero-card">
    <div class="hero-copy">

      <div class="badge-row">
        <span class="badge">الوحدة 2</span>
        <span class="badge">الدرس 1</span>
        <span class="badge">الجوهر المفاهيمي</span>
        <span class="badge">التقدير</span>
      </div>

      <h1>1. الاحتمال مقابل الإمكان</h1>
      <p><a href="/mathematical-statistics/likelihood-and-log-likelihood/probability-vs-likelihood/" lang="en" dir="ltr">English version</a></p>
{% include lab-noscript.html %}
      <p class="lead">
        يعامل الاحتمال المعلمة على أنها ثابتة ويصف البيانات الممكنة. ويعامل الإمكان البيانات المشاهدة على أنها ثابتة ويقارن قيم المعلمة.
      </p>

      <div class="hero-actions">
        <a class="btn btn-outline" href="/ar/mathematical-statistics/likelihood-and-log-likelihood/">العودة إلى الوحدة 2</a>
        <a class="btn btn-outline" href="/ar/">فهرس الدروس العربية</a>
      </div>

      <p class="muted-mini">
        الصيغة نفسها، والمتغير مختلف.
      </p>
    </div>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>الهدف التعليمي</h2>
    <p>
      التمييز بين الاحتمال والإمكان، وحسابهما في مثال واحد، ومعرفة ما تقوله قيمة الإمكان وما لا تقوله.
    </p>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>1) الاحتمال: المعلمة ثابتة</h2>
  </div>

  <p>
    ارمِ قطعة نقود 10 مرات. ليكن <span dir="ltr" style="white-space:nowrap">p</span> احتمال الصورة و<span dir="ltr" style="white-space:nowrap">S</span> عدد الصور. عند قيمة ثابتة لـ <span dir="ltr" style="white-space:nowrap">p</span> تعطي صيغة ذي الحدين احتمال كل عدد ممكن <span dir="ltr" style="white-space:nowrap">s</span>:
  </p>
  <div class="card">
    <div class="esa-math-ltr" dir="ltr">\[
    P(S=s;\,p)=\binom{10}{s}p^{s}(1-p)^{10-s}.
    \]</div>
  </div>
  <p>
    مع <span dir="ltr" style="white-space:nowrap">p = 0.7</span> يكون احتمال 7 صور 0.267. ومجموع الاحتمالات على كل الأعداد من 0 إلى 10 يساوي 1.
  </p>
  <div class="card">
    <strong>البيانات المتصلة.</strong> للمتغير المتصل احتمال كل قيمة منفردة 0. وعندئذ يعطي النموذج <strong>كثافة</strong> <span dir="ltr" style="white-space:nowrap">f(x; θ)</span>، والاحتمالات مساحات تحتها. ويمكن أن تكون الكثافة أكبر من 1.
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>2) الإمكان: البيانات ثابتة</h2>
  </div>

  <p>
    انتهت التجربة الآن وشاهدنا <span dir="ltr" style="white-space:nowrap">x</span>. الصيغة نفسها، إذا قُرئت دالةً في المعلمة، هي الإمكان:
  </p>
  <div class="card">
    <div class="esa-math-ltr" dir="ltr">\[
    L(\theta)=f(x;\,\theta).
    \]</div>
  </div>
  <p>
    هنا <span dir="ltr" style="white-space:nowrap">f</span> هي احتمال البيانات في النموذج المنفصل، والكثافة عند البيانات في النموذج المتصل. ولـ 7 صور في 10 رميات:
  </p>
  <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="إمكان أربع قيم لاحتمال الصورة عند سبع صور في عشر رميات">
    <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
      <thead><tr><th scope="col"><span dir="ltr" style="white-space:nowrap">p</span></th><th scope="col"><span dir="ltr" style="white-space:nowrap">P(S = 7; p)</span></th><th scope="col">نسبةً إلى أفضل <span dir="ltr" style="white-space:nowrap">p</span></th></tr></thead>
      <tbody>
        <tr><th scope="row">0.3</th><td>0.009</td><td>0.034</td></tr>
        <tr><th scope="row">0.5</th><td>0.117</td><td>0.439</td></tr>
        <tr><th scope="row">0.7</th><td>0.267</td><td>1.000</td></tr>
        <tr><th scope="row">0.9</th><td>0.057</td><td>0.215</td></tr>
      </tbody>
    </table>
  </div>
  <p>
    القيمة 0.7 هي الأكثر ملاءمة لهذه البيانات. والقيمة 0.5 أقل دعمًا لكنها ما زالت معقولة، أما 0.3 فدعمها ضعيف.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>3) صيغة واحدة ودالتان</h2>
  </div>

  <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="الفروق بين الاحتمال والإمكان">
    <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
      <thead><tr><th scope="col"></th><th scope="col">الاحتمال</th><th scope="col">الإمكان</th></tr></thead>
      <tbody>
        <tr><th scope="row">الثابت</th><td><span dir="ltr" style="white-space:nowrap">θ</span></td><td>البيانات</td></tr>
        <tr><th scope="row">المتغير</th><td>البيانات</td><td><span dir="ltr" style="white-space:nowrap">θ</span></td></tr>
        <tr><th scope="row">المجموع على ما يتغير</th><td>1</td><td>أي عدد موجب، أو ما لا نهاية</td></tr>
        <tr><th scope="row">السؤال</th><td>أي بيانات تولّدها هذه القيمة من <span dir="ltr" style="white-space:nowrap">θ</span>؟</td><td>أي قيمة من <span dir="ltr" style="white-space:nowrap">θ</span> تفسر هذه البيانات؟</td></tr>
      </tbody>
    </table>
  </div>
  <p>
    في المثال، المساحة تحت <span dir="ltr" style="white-space:nowrap">L(p)</span> عندما تتغير <span dir="ltr" style="white-space:nowrap">p</span> من 0 إلى 1 هي <span dir="ltr" style="white-space:nowrap">1/11 = 0.091</span>، لا 1. فالإمكان <strong>ليس</strong> توزيعًا احتماليًا للمعلمة. وقد تكون المساحة غير منتهية: لمشاهدة واحدة x من <span dir="ltr" style="white-space:nowrap">Uniform(0, θ)</span> يكون الإمكان <span dir="ltr" style="white-space:nowrap">1/θ</span> عندما <span dir="ltr" style="white-space:nowrap">θ ≥ x</span>، ولا حد لمجموعه.
  </p>
  <div class="card">
    <strong>خطأ شائع.</strong> «إمكان <span dir="ltr" style="white-space:nowrap">p = 0.7</span> هو 0.267، إذن احتمال أن يكون <span dir="ltr" style="white-space:nowrap">p = 0.7</span> هو 26.7%.» العدد 0.267 هو احتمال البيانات إذا كان <span dir="ltr" style="white-space:nowrap">p = 0.7</span>. أما احتمال المعلمة فيحتاج إلى توزيع قبلي، كما في <a href="/ar/mathematical-statistics/alternative-estimation-methods/bayesian-point-estimation-preview/">درس التقدير البايزي</a>.
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>4) النِّسب وحدها هي المهمة</h2>
  </div>

  <p>
    إذا عرفنا ترتيب الرميات يختفي معامل ذي الحدين ويصبح الإمكان
  </p>
  <div class="card">
    <div class="esa-math-ltr" dir="ltr">\[
    L(p)=p^{7}(1-p)^{3}.
    \]</div>
  </div>
  <p>
    كل قيمه أصغر 120 مرة من قبل، لكن كل نسبة تبقى نفسها: <span dir="ltr" style="white-space:nowrap">L(0.7)/L(0.5) = 2.28</span> في الحالتين. فالعوامل التي لا تحتوي على المعلمة لا تحمل معلومات عنها.
  </p>
  <p>
    يصح هذا داخل نموذج واحد وبيانات واحدة. ولا يمكن مقارنة قيم الإمكان من بيانات مختلفة بهذه الطريقة.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>5) مستكشف تفاعلي</h2>
  </div>

  <p>
    يعرض المستكشف الدالتين معًا. يجيب الرسم الأول عن سؤال احتمال، والآخر عن سؤال إمكان.
  </p>
  <div class="card" id="esa-lik-lab" data-locale="ar" aria-labelledby="esa-lik-title" style="min-width:0;overflow-wrap:anywhere">
    <h3 id="esa-lik-title">مستكشف الاحتمال والإمكان</h3>
    <div style="display:flex;flex-wrap:wrap;gap:1rem;align-items:end">
      <label style="flex:1 1 130px">عدد المحاولات <span dir="ltr" style="white-space:nowrap">n</span>
        <input id="esa-lik-n" type="number" dir="ltr" min="1" max="200" step="1" value="10" style="display:block;width:100%;max-width:130px"></label>
      <label style="flex:1 1 130px">النجاحات المشاهدة <span dir="ltr" style="white-space:nowrap">x</span>
        <input id="esa-lik-x" type="number" dir="ltr" min="0" max="200" step="1" value="7" style="display:block;width:100%;max-width:130px"></label>
      <label style="flex:1 1 100%">احتمال النجاح <span dir="ltr" style="white-space:nowrap">p =</span> <output dir="ltr" id="esa-lik-value" for="esa-lik-p">0.50</output>
        <input id="esa-lik-p" type="range" dir="ltr" min="0" max="1" step="0.01" value="0.5" style="display:block;width:100%;max-width:320px"></label>
      <button type="button" class="btn btn-outline" id="esa-lik-reset">إعادة</button>
    </div>
    <p id="esa-lik-status" role="status" aria-live="polite"></p>
    <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="الاحتمال والإمكان والدرجة عند القيمة المختارة">
      <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
        <caption>القيم عند <span dir="ltr" style="white-space:nowrap">p</span> المختارة</caption>
        <thead><tr><th scope="col">الكمية</th><th scope="col">القيمة</th></tr></thead>
        <tbody id="esa-lik-table"></tbody>
      </table>
    </div>
    <div style="display:flex;flex-wrap:wrap;gap:1rem">
      <figure style="margin:0;flex:1 1 240px;min-width:0;max-width:420px">
        <svg dir="ltr" id="esa-lik-prob" viewBox="0 0 360 200" role="img" aria-label="احتمال كل عدد ممكن من النجاحات" style="width:100%;height:auto"></svg>
        <figcaption>الاحتمال: <span dir="ltr" style="white-space:nowrap">p</span> ثابتة والعدد <span dir="ltr" style="white-space:nowrap">s</span> يتغير. العمود البرتقالي هو العدد المشاهد.</figcaption>
      </figure>
      <figure style="margin:0;flex:1 1 240px;min-width:0;max-width:420px">
        <svg dir="ltr" id="esa-lik-curve" viewBox="0 0 360 200" role="img" aria-label="الإمكان النسبي بحسب احتمال النجاح" style="width:100%;height:auto"></svg>
        <figcaption>الإمكان: العدد ثابت و<span dir="ltr" style="white-space:nowrap">p</span> تتغير. النقطة هي <span dir="ltr" style="white-space:nowrap">p</span> المختارة، والخط المتقطع هو تقدير الإمكان الأعظم.</figcaption>
      </figure>
    </div>
    <p><strong>جرّب ما يلي:</strong></p>
    <ul class="bullets">
      <li>حرّك <span dir="ltr" style="white-space:nowrap">p</span> من 0.50 إلى 0.70. يتغير شكل الأعمدة، بينما يبقى منحنى الإمكان كما هو. النقطة وحدها تتحرك.</li>
      <li>عند <span dir="ltr" style="white-space:nowrap">p = 0.70</span> تكون الدرجة 0 والإمكان النسبي 1.</li>
      <li>اجعل <span dir="ltr" style="white-space:nowrap">n = 100</span> و<span dir="ltr" style="white-space:nowrap">x = 70</span>. يبقى تقدير الإمكان الأعظم 0.700، لكن المنحنى أضيق كثيرًا. والإمكان النسبي عند <span dir="ltr" style="white-space:nowrap">p = 0.50</span> هو الآن 0.0003 فقط.</li>
      <li>أعد الضبط واجعل <span dir="ltr" style="white-space:nowrap">x = 0</span>. ينخفض المنحنى من أعلى نقطة له عند <span dir="ltr" style="white-space:nowrap">p = 0</span>، فتقدير الإمكان الأعظم على الحد، والدرجة هناك ليست 0.</li>
    </ul>
  </div>
  <script src="/js/likelihood-explorer.js" defer></script>
</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>حصيلة هذا الدرس</h2>
      <ul class="bullets">
        <li>تحديد الثابت والمتغير في كل حالة</li>
        <li>حساب احتمال وإمكان من الصيغة نفسها</li>
        <li>شرح لماذا ليس الإمكان احتمالًا للمعلمة</li>
        <li>مقارنة قيم المعلمة بنِسب الإمكان</li>
      </ul>
    </div>
  </div>
</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>الدرس التالي</h2>
      <p style="margin:0;">
        نصوغ الآن الإمكان رسميًا ونقدم لوغاريتم الإمكان بوصفه الأداة العملية في التقدير.
      </p>

      <div class="pill-row" style="margin-top:1rem;">
        <a class="btn" href="/ar/mathematical-statistics/likelihood-and-log-likelihood/likelihood-and-log-likelihood/">
          تابع إلى الدرس 2 ←
        </a>
      </div>
    </div>
  </div>
</section>
