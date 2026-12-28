---
layout: default
title: "التحقق المتقاطع المتكرر والطبقي وحسب المجموعات"
description: "كيف تختار الطيات: كرّر التقسيم، ووازن الفئات النادرة، وأبقِ المجموعات معًا، واحترم الزمن. ولماذا تكون الفترة المعتادة أضيق من اللازم."
permalink: /ar/machine-learning/cross-validation/repeated-and-grouped-cross-validation/
lang: ar
sidebar: false
learning_resource: true
translation_pair: repeated-and-grouped-cross-validation
---
<section class="hero hero-section">
  <div class="hero-card">
    <div class="hero-copy">
      <div class="badge-row">
        <span class="badge">تعلم الآلة، الوحدة 5</span>
        <span class="badge">الدرس 2</span>
        <span class="badge">المجموعات</span>
        <span class="badge">الزمن</span>
      </div>
      <h1>التحقق المتقاطع المتكرر والطبقي وحسب المجموعات</h1>
      <p><a href="/machine-learning/cross-validation/repeated-and-grouped-cross-validation/" lang="en" dir="ltr">English version</a></p>
      <p class="lead">يجب أن تحاكي الطيات طريقة استخدام النموذج. والتقسيم العشوائي لا يحقق ذلك إلا إذا كانت الحالات مستقلة.</p>
      <div class="hero-actions">
        <a class="btn btn-outline" href="/ar/machine-learning/cross-validation/">العودة إلى الوحدة</a>
        <a class="btn btn-outline" href="/ar/machine-learning/">قسم تعلم الآلة</a>
      </div>
      <p class="muted-mini">تستخدم الأعداد المُحاكاة 50 حالة و10 متنبئات لا أثر لها وتباين خطأ يساوي 1.</p>
    </div>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>1) تكرار التقسيم</h2>
  </div>

  <p>يعطي تقسيم عشوائي آخر نتيجة أخرى. وفي التحقق المتقاطع <strong>المتكرر</strong> تُنفَّذ الخطوات مرات كثيرة ثم يُحسب المتوسط. وقد حاكينا مقدار الفائدة من ذلك:</p>

  <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="الانحراف المعياري لخطأ التحقق المتقاطع بعدد 5 طيات">
    <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
      <caption>تشتت نتيجة 5 طيات، ومتوسطها 1.39</caption>
      <thead><tr><th scope="col">المصدر</th><th scope="col">الانحراف المعياري</th></tr></thead>
      <tbody>
        <tr><th scope="row">تقسيمات أخرى للبيانات نفسها</th><td>0.16</td></tr>
        <tr><th scope="row">بيانات جديدة، تقسيم واحد</th><td>0.36</td></tr>
        <tr><th scope="row">بيانات جديدة، متوسط 20 تقسيمًا</th><td>0.32</td></tr>
      </tbody>
    </table>
  </div>

  <p>يزيل التكرار أثر المصادفة في التقسيم. لكنه لا يزيل أثر المصادفة في العيّنة، وهو الجزء الأكبر هنا. فعشرون تكرارًا لعيّنة من 50 حالة لا تساوي 1,000 حالة.</p>

</section>

<section class="section">
  <div class="section-head">
    <h2>2) ما مقدار عدم اليقين في النتيجة؟</h2>
  </div>

  <p>من الطرق المختصرة الشائعة معاملةُ أخطاء الحالات كأنها مستقلة وحسابُ المتوسط ± 1.96 خطأ معياري. لكن الأخطاء ليست مستقلة، لأن نماذج الطيات المختلفة تشترك في معظم حالات التدريب. وفي محاكاتنا بعدد 10 طيات احتوت فترة «95%» هذه متوسط خطأ هذه النماذج في 86% فقط من مجموعات البيانات، واحتوت خطأ النموذج النهائي في 84% منها.</p>

  <p>وقد أثبت بنجيو وغراندفاليه <span dir="ltr">(2004)</span> أنه لا يوجد مقدِّر غير متحيز لتباين التحقق المتقاطع بعدد k من الطيات يصلح لكل توزيع. اعرض النتيجة على أنها تقدير، واذكر عدد الطيات والتكرارات، وصف مثل هذه الفترة بأنها دليل تقريبي.</p>

</section>

<section class="section">
  <div class="section-head">
    <h2>3) الفئات النادرة</h2>
  </div>

  <p>لنفترض أن الحدث موجود في 10 حالات من 100، وأنك تستخدم 10 طيات عشوائية. عندئذ لا تحتوي طية معيّنة على أي حدث باحتمال 0.33، ولا يمكن حساب الحساسية فيها. أما الطيات <strong>الطبقية</strong> فتُسحب داخل كل فئة على حدة. وهنا تحصل كل طية على حدث واحد بالضبط.</p>

  <p>وحتى عندئذ يبقى حدث واحد في كل طية قليلًا. اجمع تنبؤات كل الطيات أولًا، ثم احسب الحساسية مرة واحدة من الأحداث كلها وعددها 10.</p>

</section>

<section class="section">
  <div class="section-head">
    <h2>4) المجموعات تبقى معًا</h2>
  </div>

  <p>والآن قيس 20 شخصًا، كل منهم 5 مرات. مع 5 طيات عشوائية في كل منها 20 صفًا تكون الصفوف الأخرى للشخص في جزء التدريب دائمًا تقريبًا: فاحتمال أن تقع صفوفه الخمسة كلها في الطية نفسها هو 0.001. وعندئذ يستطيع النموذج التعرف على الشخص بدلًا من تعلّم العلاقة.</p>

  <p>إذا كان النموذج مخصصًا لأشخاص <strong>جدد</strong>، فقسّم الأشخاص لا الصفوف. وينطبق الأمر نفسه على مرضى مستشفى واحد وتلاميذ مدرسة واحدة وقياسات مكان واحد. وقد راجع روبرتس وزملاؤه <span dir="ltr">(2017)</span> مثل هذه البنى في علم البيئة، وأوصوا بطيات مكوّنة من كتل كلما اعتمدت الحالات بعضها على بعض. وتترك <a href="/ar/modeling/case-study/">دراسة حالة البطاريق</a> عشًّا واحدًا في كل مرة.</p>

</section>

<section class="section">
  <div class="section-head">
    <h2>5) الزمن يسير إلى الأمام</h2>
  </div>

  <p>لا يجوز للتوقع أن يستخدم إلا الماضي. أما الطيات العشوائية فقد تتدرب على يوم الجمعة لتتنبأ بيوم الأربعاء. اجعل جزء التدريب ينمو، واختبر دائمًا على ما يأتي بعده:</p>

  <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="التحقق إلى الأمام بثمانية أشهر">
    <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
      <caption>التحقق إلى الأمام</caption>
      <thead><tr><th scope="col">الخطوة</th><th scope="col">أشهر التدريب</th><th scope="col">شهر الاختبار</th></tr></thead>
      <tbody>
        <tr><th scope="row">1</th><td>1 إلى 4</td><td>5</td></tr>
        <tr><th scope="row">2</th><td>1 إلى 5</td><td>6</td></tr>
        <tr><th scope="row">3</th><td>1 إلى 6</td><td>7</td></tr>
        <tr><th scope="row">4</th><td>1 إلى 7</td><td>8</td></tr>
      </tbody>
    </table>
  </div>

  <p>وإذا كنت تحتاج إلى توقع قبل ثلاثة أشهر، فاترك فجوة من شهرين بين جزء التدريب وشهر الاختبار.</p>

</section>

<section class="section">
  <div class="section-head">
    <h2>6) أي طيات لأي بيانات؟</h2>
  </div>

  <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="نوع الطيات حسب بنية البيانات">
    <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
      <caption>اختر الطيات بحسب الاستخدام المقصود</caption>
      <thead><tr><th scope="col">البيانات</th><th scope="col">الطيات</th></tr></thead>
      <tbody>
        <tr><th scope="row">حالات مستقلة</th><td>عشوائية، ومتكررة إن أمكن</td></tr>
        <tr><th scope="row">فئة نادرة</th><td>طبقية</td></tr>
        <tr><th scope="row">عدة صفوف لكل شخص أو مكان أو أسرة</th><td>مجموعات كاملة</td></tr>
        <tr><th scope="row">توقعات زمنية</th><td>إلى الأمام في الزمن</td></tr>
      </tbody>
    </table>
  </div>

</section>

<section class="section">
  <div class="section-head">
    <h2>المراجع</h2>
  </div>

  <ul class="bullets">
    <li><span dir="ltr">Bengio Y, Grandvalet Y (2004). No unbiased estimator of the variance of k-fold cross-validation. <em>Journal of Machine Learning Research</em> 5, 1089–1105.</span></li>
    <li><span dir="ltr">Roberts DR, Bahn V, Ciuti S, et al. (2017). Cross-validation strategies for data with temporal, spatial, hierarchical, or phylogenetic structure. <em>Ecography</em> 40(8), 913–929.</span></li>
  </ul>
</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>حصيلة هذا الدرس</h2>
      <ul class="bullets">
        <li>بيان ما يحسّنه التكرار وما لا يحسّنه</li>
        <li>التعامل بحذر مع فترات التحقق المتقاطع</li>
        <li>إبقاء الحالات المترابطة في الطية نفسها</li>
        <li>التحقق من التوقعات إلى الأمام في الزمن</li>
      </ul>
    </div>
  </div>
</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>التالي</h2>
      <div class="pill-row" style="margin-top:1rem;">
        <a class="btn" href="/ar/machine-learning/cross-validation/nested-cross-validation/">الدرس 3: اختيار النموذج وتقييمه: التحقق المتقاطع المتداخل</a>
      </div>
    </div>
    <div class="callout-side">
      <div class="mini">
        <div class="mini-title">السابق</div>
        <div class="mini-body"><a href="/ar/machine-learning/cross-validation/k-fold-cross-validation/">الدرس 1: التحقق المتقاطع بعدد k من الطيات</a></div>
      </div>
    </div>
  </div>
</section>
