---
layout: default
title: "كيف نقسم البيانات؟"
description: "اختيار تقسيم للبيانات يحاكي طريقة استخدام النموذج: عشوائي أو طبقي أو حسب المجموعات أو حسب الزمن، مع دقة مجموعة الاختبار بالأرقام."
permalink: /ar/machine-learning/split-and-leakage/how-to-split-data/
lang: ar
sidebar: false
learning_resource: true
translation_pair: how-to-split-data
math: true
---
<section class="hero hero-section">
  <div class="hero-card">
    <div class="hero-copy">
      <div class="badge-row">
        <span class="badge">تعلم الآلة، الوحدة 2</span>
        <span class="badge">الدرس 1</span>
        <span class="badge">التدريب والاختبار</span>
        <span class="badge">المجموعات والزمن</span>
      </div>
      <h1>كيف نقسم البيانات؟</h1>
      <p><a href="/machine-learning/split-and-leakage/how-to-split-data/" lang="en" dir="ltr">English version</a></p>
      <p class="lead">لا تفيد مجموعة الاختبار إلا إذا أشبهت الحالات التي سيواجهها النموذج لاحقًا. وطريقة تقسيم البيانات هي التي تحدد السؤال الذي يجيب عنه الاختبار.</p>
      <div class="hero-actions">
        <a class="btn btn-outline" href="/ar/machine-learning/split-and-leakage/">العودة إلى الوحدة</a>
        <a class="btn btn-outline" href="/ar/">فهرس الدروس العربية</a>
      </div>
      <p class="muted-mini">يفترض الدرس أنك تعرف لماذا يكون خطأ التدريب متفائلًا أكثر مما ينبغي.</p>
    </div>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>1) ثلاث مهام للبيانات</h2>
  </div>

  <p>يشرح درس <a href="/ar/modeling/model-fit-comparison/train-vs-test/">أداء التدريب مقابل أداء الاختبار</a> لماذا يجب الحكم على النموذج ببيانات لم يرها. وعمليًا للبيانات ثلاث مهام:</p>

  <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="أدوار بيانات التدريب والتحقق والاختبار">
    <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
      <caption>استخدام كل جزء</caption>
      <thead><tr><th scope="col">الجزء</th><th scope="col">يُستخدم في</th><th scope="col">عدد المرات</th></tr></thead>
      <tbody>
        <tr><th scope="row">التدريب</th><td>ملاءمة النموذج</td><td>مرات كثيرة</td></tr>
        <tr><th scope="row">التحقق</th><td>الاختيار بين النماذج والإعدادات</td><td>مرات كثيرة</td></tr>
        <tr><th scope="row">الاختبار</th><td>تقدير أداء النموذج النهائي</td><td>مرة واحدة</td></tr>
      </tbody>
    </table>
  </div>

  <p>كثيرًا ما يحل التحقق المتقاطع محل جزء التحقق المنفصل. وإذا استخدمت بيانات الاختبار لاختيار نموذج، فقد أصبحت بيانات تحقق، ولم يعد لديك اختبار.</p>

</section>

<section class="section">
  <div class="section-head">
    <h2>2) ما دقة مجموعة الاختبار؟</h2>
  </div>

  <p>الدقة المقيسة على n من حالات الاختبار المستقلة هي نسبة عيّنة، وخطؤها المعياري</p>

  <div class="card"><div class="esa-math-ltr" dir="ltr">\[
  \sqrt{\frac{p(1-p)}{n}}.
  \]</div></div>

  <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="الخطأ المعياري للدقة المقيسة بحسب حجم مجموعة الاختبار">
    <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
      <caption>الدقة الحقيقية 80%</caption>
      <thead><tr><th scope="col">حالات الاختبار</th><th scope="col">الخطأ المعياري</th></tr></thead>
      <tbody>
        <tr><th scope="row"><span dir="ltr">50</span></th><td>5.7 نقطة</td></tr>
        <tr><th scope="row"><span dir="ltr">100</span></th><td>4.0 نقطة</td></tr>
        <tr><th scope="row"><span dir="ltr">200</span></th><td>2.8 نقطة</td></tr>
        <tr><th scope="row"><span dir="ltr">1,000</span></th><td>1.3 نقطة</td></tr>
      </tbody>
    </table>
  </div>

  <p>مع 80 تنبؤًا صحيحًا من 100، تمتد فترة ويلسون 95% من 71.1% إلى 86.7%. والفرق البالغ 2 نقطة بين نموذجين على مجموعة اختبار كهذه لا يكاد يدل على شيء.</p>

  <p>مجموعة الاختبار الأكبر تترك حالات أقل للتدريب. ولا توجد نسبة مناسبة لكل دراسة: فنسبة 20% من مليون حالة أكثر بكثير مما يلزم، ونسبة 20% من 60 حالة ليست سوى 12. وعندما تكون الحالات قليلة يستخدم التحقق المتقاطع البيانات استخدامًا أفضل.</p>

</section>

<section class="section">
  <div class="section-head">
    <h2>3) التقسيم العشوائي والتقسيم الطبقي</h2>
  </div>

  <p>يناسب التقسيم العشوائي الحالة التي تكون فيها الصفوف مستقلة وتأتي الحالات المستقبلية من المجتمع نفسه. أما التقسيم <strong>الطبقي</strong> فيحافظ أيضًا على نسبة كل فئة في كل الأجزاء.</p>

  <div class="card"><strong>مثال.</strong> من <span dir="ltr">1,000</span> حالة وقع الحدث في 50، وسُحبت 200 حالة لمجموعة الاختبار. يضع التقسيم العشوائي 10 أحداث في مجموعة الاختبار في المتوسط، بانحراف معياري 2.8. وفي نحو 10% من التقسيمات يكون العدد 5 أو أقل، أو 15 أو أكثر. أما التقسيم الطبقي فيعطي دائمًا 10 بالضبط.</div>

</section>

<section class="section">
  <div class="section-head">
    <h2>4) عدة صفوف من الوحدة نفسها</h2>
  </div>

  <p>إذا أسهم مريض أو مدرسة أو آلة بعدة صفوف، فإن هذه الصفوف تتشابه. وعندئذ يضع التقسيم العشوائي للصفوف المريض نفسه في الجانبين، ويستطيع النموذج أن يحقق نتيجة جيدة بالتعرف على المريض.</p>

  <div class="card"><strong>مثال بالمحاكاة.</strong> هناك 100 مريض لكل منهم 5 سجلات. والنتيجة تخص المريض وقد حُددت بالمصادفة، فلا يمكن لأي نموذج أن يتجاوز 50% لدى مرضى جدد. وتتغير القياسات العشرة في كل سجل حول المستوى الخاص بالمريض. القاعدة التي تنسخ نتيجة أكثر سجلات التدريب شبهًا تبلغ نحو 89% مع التقسيم العشوائي للصفوف، ونحو 50% عندما يبقى كل مريض كاملًا في جانب واحد (متوسطات عبر <span dir="ltr">4,000</span> مجموعة بيانات محاكاة).</div>

  <p>قسّم حسب المريض لا حسب الصف كلما كان النموذج سيُستخدم لمرضى جدد. ويسمى هذا التقسيم <strong>حسب المجموعات</strong>.</p>

</section>

<section class="section">
  <div class="section-head">
    <h2>5) البيانات المرتبة زمنيًا</h2>
  </div>

  <p>لا يجوز للتوقع أن يستخدم إلا الماضي. ومع التقسيم العشوائي يكون اليوم السابق ليوم الاختبار واليوم اللاحق له ضمن بيانات التدريب، فيملأ النموذج فجوة بدلًا من أن يتوقع.</p>

  <p>لنأخذ سلسلة تتغير كل يوم بخطوة مستقلة متوسطها 0 وتباينها 1. متوسط مربع خطأ أفضل تنبؤ هو:</p>

  <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="متوسط مربع الخطأ لثلاثة تنبؤات بسير عشوائي">
    <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
      <caption>سلسلة ذات خطوات يومية مستقلة</caption>
      <thead><tr><th scope="col">المهمة</th><th scope="col">متوسط مربع الخطأ</th></tr></thead>
      <tbody>
        <tr><th scope="row">ملء يوم مفقود من اليومين المجاورين</th><td><span dir="ltr">0.5</span></td></tr>
        <tr><th scope="row">توقع اليوم التالي</th><td><span dir="ltr">1</span></td></tr>
        <tr><th scope="row">التوقع لمدة 10 أيام</th><td><span dir="ltr">10</span></td></tr>
      </tbody>
    </table>
  </div>

  <p>درّب على الفترة الأسبق واختبر على الفترة اللاحقة، بالبعد الزمني نفسه الذي ستتوقع به في الاستخدام الفعلي.</p>

</section>

<section class="section">
  <div class="section-head">
    <h2>6) أي تقسيم أحتاج؟</h2>
  </div>

  <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="اختيار التقسيم بحسب الاستخدام المقصود للنموذج">
    <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
      <caption>حاكِ الاستخدام المقصود</caption>
      <thead><tr><th scope="col">سيتنبأ النموذج بـ</th><th scope="col">التقسيم</th></tr></thead>
      <tbody>
        <tr><th scope="row">حالات جديدة مستقلة</th><td>عشوائي، طبقي حسب الفئة</td></tr>
        <tr><th scope="row">مرضى أو مدارس أو مواقع جديدة</th><td>حسب المجموعات</td></tr>
        <tr><th scope="row">المستقبل</th><td>حسب الزمن</td></tr>
        <tr><th scope="row">مستقبل مرضى جدد</th><td>حسب المجموعات وحسب الزمن</td></tr>
      </tbody>
    </table>
  </div>

  <p>قسّم قبل أن تبحث عن أنماط في البيانات، وسجّل البذرة، واحفظ أرقام الصفوف الموجودة في مجموعة الاختبار.</p>

</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>حصيلة هذا الدرس</h2>
      <ul class="bullets">
        <li>تحديد مهام بيانات التدريب والتحقق والاختبار</li>
        <li>إرفاق خطأ معياري بالدقة المقيسة</li>
        <li>الاختيار بين التقسيم العشوائي والطبقي وحسب المجموعات وحسب الزمن</li>
      </ul>
    </div>
  </div>
</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>التالي</h2>
      <p style="margin:0;">حتى التقسيم الجيد يفشل إذا عبرته المعلومات. ويسمّي الدرس التالي الطرق التي يحدث بها ذلك.</p>
      <div class="pill-row" style="margin-top:1rem;">
        <a class="btn" href="/ar/machine-learning/split-and-leakage/types-of-data-leakage/">الدرس 2: أنواع تسرب البيانات ←</a>
      </div>
    </div>
    <div class="callout-side">
      <div class="mini">
        <div class="mini-title">السابق</div>
        <div class="mini-body"><a href="/ar/machine-learning/split-and-leakage/">الوحدة 2: التقسيم والتسرب</a></div>
      </div>
    </div>
  </div>
</section>
