---
layout: default
title: "مصفوفة الالتباس والانتشار"
description: "الحساسية والنوعية والقيمة التنبؤية الموجبة والدقة من أربعة أعداد، ولماذا تضلل الدقة مع الأحداث النادرة، وأثر الانتشار."
permalink: /ar/machine-learning/evaluation-metrics/confusion-matrix/
lang: ar
sidebar: false
learning_resource: true
translation_pair: confusion-matrix-and-prevalence
math: true
---
<section class="hero hero-section">
  <div class="hero-card">
    <div class="hero-copy">
      <div class="badge-row">
        <span class="badge">تعلم الآلة، الوحدة 3</span>
        <span class="badge">الدرس 1</span>
        <span class="badge">التصنيف</span>
        <span class="badge">الأحداث النادرة</span>
      </div>
      <h1>مصفوفة الالتباس والانتشار</h1>
      <p><a href="/machine-learning/evaluation-metrics/confusion-matrix/" lang="en" dir="ltr">English version</a></p>
      <p class="lead">قد تبلغ دقة نموذج 90% ومع ذلك تكون معظم إنذاراته كاذبة. وأربعة أعداد تبيّن السبب.</p>
      <div class="hero-actions">
        <a class="btn btn-outline" href="/ar/machine-learning/evaluation-metrics/">العودة إلى الوحدة</a>
        <a class="btn btn-outline" href="/ar/">فهرس الدروس العربية</a>
      </div>
      <p class="muted-mini">الأعداد مثال افتراضي.</p>
    </div>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>1) أربعة أعداد</h2>
  </div>

  <p>يفحص نموذج 1,000 شخص بحثًا عن مرض. المرضى منهم 50، أي أن <strong>الانتشار</strong> 5%. ويصنّف النموذج بعض الأشخاص إيجابيين. وهناك أربع حالات ممكنة:</p>

  <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="مصفوفة الالتباس لـ 1,000 شخص">
    <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
      <caption>مصفوفة الالتباس</caption>
      <thead><tr><th scope="col">الحقيقة</th><th scope="col">صُنّف إيجابيًا</th><th scope="col">صُنّف سلبيًا</th></tr></thead>
      <tbody>
        <tr><th scope="row">مريض</th><td>40 إيجابية صحيحة (<span dir="ltr" style="white-space:nowrap">TP</span>)</td><td>10 سلبية كاذبة (<span dir="ltr" style="white-space:nowrap">FN</span>)</td></tr>
        <tr><th scope="row">سليم</th><td>95 إيجابية كاذبة (<span dir="ltr" style="white-space:nowrap">FP</span>)</td><td>855 سلبية صحيحة (<span dir="ltr" style="white-space:nowrap">TN</span>)</td></tr>
      </tbody>
    </table>
  </div>

  <p>تُحسب كل المقاييس في هذا الدرس من هذه الأعداد الأربعة. اذكرها في تقريرك، ويستطيع القارئ حساب الباقي بنفسه.</p>

</section>

<section class="section">
  <div class="section-head">
    <h2>2) لكل مقياس سؤاله</h2>
  </div>

  <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="خمسة مقاييس مع سؤال كل منها وصيغته وقيمته">
    <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
      <caption>مقاييس المثال</caption>
      <thead><tr><th scope="col">المقياس</th><th scope="col">السؤال</th><th scope="col">القيمة</th></tr></thead>
      <tbody>
        <tr><th scope="row">الحساسية (<span dir="ltr" style="white-space:nowrap">recall</span>)</th><td>ما نسبة المرضى الذين اكتُشفوا؟</td><td><span dir="ltr" style="white-space:nowrap">40/50 = 80%</span></td></tr>
        <tr><th scope="row">النوعية</th><td>ما نسبة الأصحّاء الذين لم يُنذَروا؟</td><td><span dir="ltr" style="white-space:nowrap">855/950 = 90%</span></td></tr>
        <tr><th scope="row">القيمة التنبؤية الموجبة (<span dir="ltr" style="white-space:nowrap">precision</span>)</th><td>ما نسبة المرضى فعلًا بين المصنَّفين إيجابيين؟</td><td><span dir="ltr" style="white-space:nowrap">40/135 = 29.6%</span></td></tr>
        <tr><th scope="row">القيمة التنبؤية السالبة</th><td>ما نسبة الأصحّاء فعلًا بين الباقين؟</td><td><span dir="ltr" style="white-space:nowrap">855/865 = 98.8%</span></td></tr>
        <tr><th scope="row">الدقة</th><td>ما نسبة القرارات الصحيحة كلها؟</td><td><span dir="ltr" style="white-space:nowrap">895/1000 = 89.5%</span></td></tr>
      </tbody>
    </table>
  </div>

  <p>تبدأ الحساسية والقيمة التنبؤية الموجبة كلتاهما من الأشخاص الـ 40 الذين اكتُشفوا، لكن المقام مختلف: كل المرضى، أو كل المصنَّفين إيجابيين. والخلط بينهما هو الخطأ الموصوف في درس <a href="/ar/probability/conditional/base-rate-neglect-and-fallacies/">إهمال المعدل الأساسي</a>.</p>

</section>

<section class="section">
  <div class="section-head">
    <h2>3) لماذا تضلل الدقة مع الأحداث النادرة؟</h2>
  </div>

  <p>«النموذج» الذي لا يصنّف أحدًا إيجابيًا مصيب في الأصحّاء الـ 950 جميعًا. ودقته 95%، وهي أعلى من 89.5% للنموذج الفعلي، ومع ذلك لا يكتشف أحدًا.</p>

  <div class="card"><strong>قاعدة.</strong> قارن الدقة دائمًا بنسبة الفئة الأكثر شيوعًا. فإذا كانت الدقة أقل منها، لم تعطِ وحدها أي سبب لاستخدام النموذج.</div>

  <p>تعدّ الدقة تفويت مريض وإنذارًا كاذبًا متساويين في الضرر. فإذا لم يكونا كذلك، فانظر إلى الحساسية والنوعية كلٍّ على حدة، أو استخدم الكُلَف كما في الدرس التالي.</p>

</section>

<section class="section">
  <div class="section-head">
    <h2>4) القيمة التنبؤية الموجبة تتوقف على الانتشار</h2>
  </div>

  <p>إذا كانت الحساسية <span dir="ltr" style="white-space:nowrap">Se</span> والنوعية <span dir="ltr" style="white-space:nowrap">Sp</span> والانتشار π، فإن نظرية بايز تعطي</p>

  <div class="card esa-math-ltr">
  \[
  \text{PPV}=\frac{\pi\,Se}{\pi\,Se+(1-\pi)(1-Sp)}
  \]
  </div>

  <p>أبقِ الحساسية عند 80% والنوعية عند 90%، وغيّر الانتشار فقط:</p>

  <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="القيمة التنبؤية الموجبة والدقة عند أربعة معدلات انتشار">
    <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
      <caption>النموذج نفسه في مجتمعات مختلفة</caption>
      <thead><tr><th scope="col">الانتشار</th><th scope="col">القيمة التنبؤية الموجبة</th><th scope="col">الدقة</th></tr></thead>
      <tbody>
        <tr><th scope="row">50%</th><td>88.9%</td><td>85.0%</td></tr>
        <tr><th scope="row">20%</th><td>66.7%</td><td>88.0%</td></tr>
        <tr><th scope="row">5%</th><td>29.6%</td><td>89.5%</td></tr>
        <tr><th scope="row">1%</th><td>7.5%</td><td>89.9%</td></tr>
      </tbody>
    </table>
  </div>

  <p>لذلك فإن القيمة التنبؤية الموجبة المقيسة على مجموعة اختبار متساوية الفئات لا تقول شيئًا مباشرًا عن الاستخدام في مجتمع يندر فيه الحدث. فإذا وُوزنت مجموعة الاختبار عمدًا، فأعد حساب هذه القيمة بالانتشار الحقيقي.</p>

  <p>وتفترض الصيغة أيضًا أن الحساسية والنوعية لا تتغيران. وقد تتغيران فعلًا، مثلًا إذا كان المرض أخفّ لدى المرضى في المجتمع الجديد.</p>

</section>

<section class="section">
  <div class="section-head">
    <h2>5) المقياس F1</h2>
  </div>

  <p>F1 هو المتوسط التوافقي للقيمة التنبؤية الموجبة والحساسية:</p>

  <div class="card esa-math-ltr">
  \[
  F_1=\frac{2\,TP}{2\,TP+FP+FN}=\frac{80}{185}=0.432
  \]
  </div>

  <p>يتجاهل هذا المقياس الحالات السلبية الصحيحة، ولأنه يتضمن القيمة التنبؤية الموجبة فإنه يتغير مع الانتشار. ولا تصح المقارنة بين قيمتين للمقياس F1 إلا على بيانات الاختبار نفسها. استخدمه إذا كان اكتشاف الأحداث مهمًا والرفض الصحيح غير مهم، واذكر معه القيمة التنبؤية الموجبة والحساسية.</p>

</section>

<section class="section">
  <div class="section-head">
    <h2>6) ما مدى إحكام هذه الأعداد؟</h2>
  </div>

  <p>في مجموعة الاختبار 1,000 شخص، لكن الحساسية تعتمد على 50 منهم فقط. وفترة ويلسون 95% لـ 40 من 50 هي من 67.0% إلى 88.8%. أما للنوعية، أي 855 من 950، فهي من 87.9% إلى 91.7%.</p>

  <p>مع الأحداث النادرة خطّط مجموعة الاختبار بعدد الأحداث لا بعدد الصفوف. ويبيّن درس <a href="/ar/machine-learning/split-and-leakage/how-to-split-data/">كيف نقسم البيانات؟</a> كيف يتحسن التقدير مع زيادة عدد الحالات.</p>

</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>حصيلة هذا الدرس</h2>
      <ul class="bullets">
        <li>قراءة مصفوفة الالتباس</li>
        <li>التمييز بين الحساسية والقيمة التنبؤية الموجبة</li>
        <li>مقارنة الدقة بالفئة الأكثر شيوعًا</li>
        <li>إعادة حساب القيمة التنبؤية الموجبة عند انتشار آخر</li>
      </ul>
    </div>
  </div>
</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>التالي</h2>
      <div class="pill-row" style="margin-top:1rem;">
        <a class="btn" href="/ar/machine-learning/evaluation-metrics/roc-auc-and-thresholds/">الدرس 2: منحنى ROC والمساحة AUC واختيار العتبة</a>
      </div>
    </div>
    <div class="callout-side">
      <div class="mini">
        <div class="mini-title">السابق</div>
        <div class="mini-body"><a href="/ar/machine-learning/split-and-leakage/">الوحدة 2: تقسيم البيانات والتسرب</a></div>
      </div>
    </div>
  </div>
</section>
