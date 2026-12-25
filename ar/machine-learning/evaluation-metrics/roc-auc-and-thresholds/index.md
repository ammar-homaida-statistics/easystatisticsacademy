---
layout: default
title: "منحنى ROC والمساحة AUC واختيار العتبة"
description: "ماذا تعني المساحة تحت منحنى ROC، وكيف تحدد كلفة الأخطاء العتبة، ولماذا تهم معايرة الاحتمالات. مع مختبر تفاعلي."
permalink: /ar/machine-learning/evaluation-metrics/roc-auc-and-thresholds/
lang: ar
sidebar: false
learning_resource: true
translation_pair: roc-auc-and-thresholds
math: true
---
<section class="hero hero-section">
  <div class="hero-card">
    <div class="hero-copy">
      <div class="badge-row">
        <span class="badge">تعلم الآلة، الوحدة 3</span>
        <span class="badge">الدرس 2</span>
        <span class="badge">العتبة</span>
        <span class="badge">مختبر تفاعلي</span>
      </div>
      <h1>منحنى ROC والمساحة AUC واختيار العتبة</h1>
{% include lab-noscript.html %}
      <p><a href="/machine-learning/evaluation-metrics/roc-auc-and-thresholds/" lang="en" dir="ltr">English version</a></p>
      <p class="lead">الدرجة ترتّب الحالات، والعتبة تتخذ القرارات. ولكل منهما مقاييسه.</p>
      <div class="hero-actions">
        <a class="btn btn-outline" href="/ar/machine-learning/evaluation-metrics/">العودة إلى الوحدة</a>
        <a class="btn btn-outline" href="/ar/">فهرس الدروس العربية</a>
      </div>
      <p class="muted-mini">يستخدم الدرس الحساسية والنوعية والقيمة التنبؤية الموجبة من الدرس 1.</p>
    </div>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>1) من الدرجة إلى القرار</h2>
  </div>

  <p>لا تجيب معظم المصنِّفات بنعم أو لا. فهي تعطي درجة أو احتمالًا، ثم تحوّله <strong>عتبة</strong> إلى قرار. والعتبة الأدنى تصنّف حالات أكثر إيجابية: فترتفع الحساسية أو تبقى كما هي، وتنخفض النوعية أو تبقى كما هي.</p>

  <p>يعرض <strong>منحنى ROC</strong> كل العتبات معًا. فهو يرسم الحساسية مقابل معدل الإيجابية الكاذبة، وهو 1 ناقص النوعية.</p>

</section>

<section class="section">
  <div class="section-head">
    <h2>2) ماذا تعني المساحة AUC؟</h2>
  </div>

  <p>للمساحة تحت منحنى ROC معنى مباشر: إنها احتمال أن تحصل حالة وقع فيها الحدث، اختيرت عشوائيًا، على درجة أعلى من حالة لم يقع فيها الحدث، اختيرت عشوائيًا أيضًا. ويُحسب التساوي نصفًا (<span dir="ltr" style="white-space:nowrap">Hanley &amp; McNeil, 1982</span>).</p>

  <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="أزواج الحالات لحساب المساحة AUC يدويًا">
    <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
      <caption>درجات الحالات التي لم يقع فيها الحدث: <span dir="ltr" style="white-space:nowrap">0.8, 0.5, 0.3, 0.2</span></caption>
      <thead><tr><th scope="col">درجة حالة وقع فيها الحدث</th><th scope="col">الأزواج الرابحة</th></tr></thead>
      <tbody>
        <tr><th scope="row">0.9</th><td>4 من 4</td></tr>
        <tr><th scope="row">0.7</th><td>3 من 4</td></tr>
        <tr><th scope="row">0.4</th><td>2 من 4</td></tr>
      </tbody>
    </table>
  </div>

  <p>المجموع 9 أزواج رابحة من 12، فالمساحة هي <span dir="ltr" style="white-space:nowrap">9/12 = 0.75</span>. والقيمة 0.5 تعني أن الدرجة لا ترتّب الحالات أفضل من المصادفة.</p>

  <p>لا تستخدم المساحة AUC إلا ترتيب الدرجات. فهي لا تتوقف على الانتشار، وتأخذ في متوسطها عتبات لن يستخدمها أحد. ولذلك لا تخبرك أي عتبة تختار، ولا كم إنذارًا سيكون كاذبًا.</p>

</section>

<section class="section">
  <div class="section-head">
    <h2>3) مختبر تفاعلي</h2>
  </div>

  <p>الدرجات موزعة طبيعيًا بانحراف معياري 1. ومتوسطها 0 عندما لا يقع الحدث، ويساوي الفرق المُدخل عندما يقع. وتُصنَّف الحالة إيجابية إذا تجاوزت درجتها العتبة. كلفة الإنذار الكاذب <span dir="ltr" style="white-space:nowrap">1</span>، وكلفة تفويت حدث هي العدد الذي تدخله. وكل النتائج احتمالات دقيقة وليست محاكاة.</p>

  <div class="card" id="esa-thr-lab" data-locale="ar" aria-labelledby="esa-thr-title" style="min-width:0;overflow-wrap:anywhere">
    <h3 id="esa-thr-title">حرّك العتبة</h3>
    <div style="display:flex;flex-wrap:wrap;gap:1rem;align-items:end">
      <label style="flex:1 1 130px">الفرق بين المتوسطين (انحراف معياري)
        <input id="esa-thr-d" type="number" min="0.1" max="5" step="any" value="2.12" style="display:block;width:100%;max-width:130px"></label>
      <label style="flex:1 1 130px">الانتشار (%)
        <input id="esa-thr-prev" type="number" min="0.1" max="99" step="any" value="5" style="display:block;width:100%;max-width:130px"></label>
      <label style="flex:1 1 130px">العتبة
        <input id="esa-thr-t" type="number" min="-4" max="9" step="any" value="1.28" style="display:block;width:100%;max-width:130px"></label>
      <label style="flex:1 1 130px">كلفة تفويت حدث
        <input id="esa-thr-cost" type="number" min="1" max="1000" step="any" value="10" style="display:block;width:100%;max-width:130px"></label>
      <button type="button" class="btn" id="esa-thr-best">العتبة الأقل كلفة</button>
      <button type="button" class="btn btn-outline" id="esa-thr-reset">إعادة الضبط</button>
    </div>
    <p id="esa-thr-status" role="status" aria-live="polite"></p>
    <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
      <caption>التكرارات المتوقعة لكل 10,000 حالة</caption>
      <thead><tr><th scope="col">الحقيقة</th><th scope="col">صُنّف إيجابيًا</th><th scope="col">صُنّف سلبيًا</th></tr></thead>
      <tbody>
        <tr><th scope="row">وقع الحدث</th><td dir="ltr" id="esa-thr-tp">—</td><td dir="ltr" id="esa-thr-fn">—</td></tr>
        <tr><th scope="row">لم يقع</th><td dir="ltr" id="esa-thr-fp">—</td><td dir="ltr" id="esa-thr-tn">—</td></tr>
      </tbody>
    </table>
    <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
      <caption>المقاييس عند هذه العتبة</caption>
      <thead><tr><th scope="col">المقياس</th><th scope="col">القيمة</th></tr></thead>
      <tbody id="esa-thr-table"></tbody>
    </table>
    <figure style="margin:0;max-width:340px">
      <svg id="esa-thr-chart" viewBox="0 0 280 274" role="img" aria-label="منحنى ROC مع العتبة المختارة" style="width:100%;height:auto"></svg>
      <figcaption>الأزرق: كل العتبات. النقطة البرتقالية: العتبة المختارة. الخط المتقطع: التخمين.</figcaption>
    </figure>
    <p><strong>جرّب ما يأتي:</strong></p>
      <ul class="bullets">
        <li>القيم الابتدائية قريبة من مثال الدرس 1: الحساسية 80.0% والنوعية 90.0% والقيمة التنبؤية الموجبة 29.6%.</li>
        <li>اجعل الانتشار 1. تهبط القيمة التنبؤية الموجبة إلى 7.5%، لكن المنحنى والمساحة 0.933 لا يتغيران.</li>
        <li>أعد الضبط واجعل الكلفة 50 واضغط «العتبة الأقل كلفة». تنتقل العتبة إلى 0.60: يُقبل عدد أكبر من الإنذارات الكاذبة، وترتفع الحساسية إلى 93.6%.</li>
        <li>والآن اجعل الكلفة 1 واضغط الزر مرة أخرى. تصبح العتبة 2.45 والدقة 96.2%، ولا يُكتشف إلا 37.1% من الأحداث.</li>
      </ul>
  </div>
  <script src="/js/threshold-lab.js" defer></script>

</section>

<section class="section">
  <div class="section-head">
    <h2>4) اختيار العتبة بحسب الكُلَف</h2>
  </div>

  <p>لنفترض أن النموذج يعطي احتمالًا صحيحًا p للحدث، وأن كلفة الإنذار الكاذب <span dir="ltr" style="white-space:nowrap">C<sub>FP</sub></span> وكلفة تفويت حدث <span dir="ltr" style="white-space:nowrap">C<sub>FN</sub></span>، وأن القرارات الصحيحة بلا كلفة. الكلفة المتوقعة للتصنيف الإيجابي هي <span dir="ltr" style="white-space:nowrap">(1 − p) C<sub>FP</sub></span>، وللتصنيف السلبي <span dir="ltr" style="white-space:nowrap">p C<sub>FN</sub></span>. ويكون التصنيف الإيجابي أقل كلفة إذا كان</p>

  <div class="card esa-math-ltr">
  \[
  p>\frac{C_{FP}}{C_{FP}+C_{FN}}
  \]
  </div>

  <div class="card"><strong>مثال.</strong> إذا كانت كلفة تفويت حدث تعادل 9 أمثال كلفة إنذار كاذب، فالعتبة هي <span dir="ltr" style="white-space:nowrap">1/(1 + 9) = 0.10</span>. أما القيمة المألوفة 0.50 فلا تصح إلا إذا تساوت كلفة الخطأين.</div>

  <p>تعود هذه القاعدة إلى نظرية القرار، ويناقشها Elkan (2001) في سياق تعلم الآلة. أما إذا بحثت عن أفضل عتبة في البيانات نفسها، فافعل ذلك ببيانات التحقق. فالبحث في مجموعة الاختبار يجعل النتيجة متفائلة أكثر مما ينبغي.</p>

</section>

<section class="section">
  <div class="section-head">
    <h2>5) هل الاحتمالات صحيحة؟</h2>
  </div>

  <p>تحتاج قاعدة الكلفة إلى احتمالات صحيحة. ويكون النموذج <strong>معايَرًا</strong> إذا وقع الحدث فعلًا في نحو 20% من الحالات التي كان احتمالها المتنبأ به 20%. فيما يلي نموذج معايَر، ونموذج ثانٍ يعطي مربع كل احتمال:</p>

  <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="النسب المتنبأ بها والمشاهدة للأحداث في ثلاث مجموعات">
    <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
      <caption>1,000 حالة فيها 150 حدثًا</caption>
      <thead><tr><th scope="col">الحالات</th><th scope="col">الأحداث</th><th scope="col">النموذج 1</th><th scope="col">النموذج 2</th></tr></thead>
      <tbody>
        <tr><th scope="row">600</th><td>30 (5%)</td><td>5%</td><td>0.25%</td></tr>
        <tr><th scope="row">300</th><td>60 (20%)</td><td>20%</td><td>4%</td></tr>
        <tr><th scope="row">100</th><td>60 (60%)</td><td>60%</td><td>36%</td></tr>
      </tbody>
    </table>
  </div>

  <p>يرتّب النموذجان الحالات بالطريقة نفسها، ولذلك فلهما المساحة AUC نفسها، وهي 0.782. لكن النموذج الثاني يتوقع 49.5 حدثًا حيث يقع 150. ولا تستطيع المساحة AUC رؤية هذا الفرق.</p>

  <p>أما <strong>مقياس براير</strong> (<span dir="ltr" style="white-space:nowrap">Brier score</span>) فيستطيع. وهو متوسط مربع الفرق بين الاحتمال المتنبأ به والنتيجة المرمَّزة 1 أو 0، والأصغر أفضل. وقيمته 0.101 للنموذج الأول و0.115 للثاني. والتنبؤ بـ 15% للجميع يعطي 0.128.</p>

  <p>يشرح <span dir="ltr" style="white-space:nowrap">Van Calster</span> وزملاؤه (2019) لماذا تستحق المعايرة من الاهتمام ما تستحقه المساحة AUC عندما يدعم النموذج القرارات.</p>

</section>

<section class="section">
  <div class="section-head">
    <h2>المراجع</h2>
  </div>

  <p class="muted-mini" dir="ltr">Elkan, C. (2001). The foundations of cost-sensitive learning. Proceedings of the Seventeenth International Joint Conference on Artificial Intelligence.</p>

  <p class="muted-mini" dir="ltr">Hanley, J. A. and McNeil, B. J. (1982). The meaning and use of the area under a receiver operating characteristic (ROC) curve. Radiology, 143(1), 29–36.</p>

  <p class="muted-mini" dir="ltr">Van Calster, B., McLernon, D. J., van Smeden, M., Wynants, L. and Steyerberg, E. W. (2019). Calibration: the Achilles heel of predictive analytics. BMC Medicine, 17, 230.</p>

</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>حصيلة هذا الدرس</h2>
      <ul class="bullets">
        <li>شرح المساحة AUC بوصفها احتمالًا</li>
        <li>تحديد العتبة من كلفة الخطأين</li>
        <li>التحقق من معايرة الاحتمالات المتنبأ بها</li>
      </ul>
    </div>
  </div>
</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>التالي</h2>
      <div class="pill-row" style="margin-top:1rem;">
        <a class="btn" href="/ar/machine-learning/evaluation-metrics/mae-and-rmse/">الدرس 3: MAE وRMSE: أخطاء التنبؤات العددية</a>
      </div>
    </div>
    <div class="callout-side">
      <div class="mini">
        <div class="mini-title">السابق</div>
        <div class="mini-body"><a href="/ar/machine-learning/evaluation-metrics/confusion-matrix/">الدرس 1: مصفوفة الالتباس والانتشار</a></div>
      </div>
    </div>
  </div>
</section>
