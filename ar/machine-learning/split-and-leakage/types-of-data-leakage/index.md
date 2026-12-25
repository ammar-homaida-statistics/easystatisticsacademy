---
layout: default
title: "أنواع تسرب البيانات"
description: "ما تسرب البيانات وكيف يدخل إلى النموذج: متنبئات من المستقبل، ونسخ مكررة ومجموعات، واستخدام متكرر لمجموعة الاختبار، مع أمثلة محسوبة وفحوص."
permalink: /ar/machine-learning/split-and-leakage/types-of-data-leakage/
lang: ar
sidebar: false
learning_resource: true
translation_pair: types-of-data-leakage
math: true
---
<section class="hero hero-section">
  <div class="hero-card">
    <div class="hero-copy">
      <div class="badge-row">
        <span class="badge">تعلم الآلة، الوحدة 2</span>
        <span class="badge">الدرس 2</span>
        <span class="badge">التسرب</span>
        <span class="badge">الفحوص</span>
      </div>
      <h1>أنواع تسرب البيانات</h1>
      <p><a href="/machine-learning/split-and-leakage/types-of-data-leakage/" lang="en" dir="ltr">English version</a></p>
      <p class="lead">التسرب (Data leakage) هو أن يُبنى النموذج أو يُحكم عليه بمعلومات لن تتوافر له عند استخدامه. وعندئذ يكون الأداء المعلن أفضل من الأداء الفعلي.</p>
      <div class="hero-actions">
        <a class="btn btn-outline" href="/ar/machine-learning/split-and-leakage/">العودة إلى الوحدة</a>
        <a class="btn btn-outline" href="/ar/">فهرس الدروس العربية</a>
      </div>
      <p class="muted-mini">التسرب خطأ في التصميم، ولا تصلحه خوارزمية أفضل.</p>
    </div>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>1) متنبئ يأتي بعد النتيجة</h2>
  </div>

  <p>يسمى هذا <strong>تسرب الهدف</strong>. فالمتنبئ نتيجة لما نريد التنبؤ به، أو سُجّل بعده.</p>

  <p>مثال مفترض: يريد مستشفى أن يتنبأ بالالتهاب الرئوي عند الدخول. يحتوي الملف على <span dir="ltr">1,000</span> مريض وعلى عمود «أُعطي مضادًا حيويًا أثناء الإقامة».</p>

  <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="الالتهاب الرئوي والمضاد الحيوي في الملف المفترض">
    <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
      <caption>عدد المرضى</caption>
      <thead><tr><th scope="col">التشخيص</th><th scope="col">مضاد حيوي</th><th scope="col">دون مضاد</th></tr></thead>
      <tbody>
        <tr><th scope="row">التهاب رئوي</th><td><span dir="ltr">90</span></td><td><span dir="ltr">10</span></td></tr>
        <tr><th scope="row">دون التهاب رئوي</th><td><span dir="ltr">45</span></td><td><span dir="ltr">855</span></td></tr>
      </tbody>
    </table>
  </div>

  <p>القاعدة «مضاد حيوي، إذن التهاب رئوي» صحيحة لدى <span dir="ltr" style="white-space:nowrap">90 + 855 = 945</span> مريضًا، أي بدقة 94.5%، وتكتشف 90 من 100 حالة. ومجموعة اختبار عشوائية تؤكد ذلك، لأن العمود نفسه موجود فيها.</p>

  <p>لكن لم يتلقَّ أحد مضادًا حيويًا بعد عند الدخول. وعندئذ تكتشف القاعدة 0 من 100 حالة. وتبقى دقتها 90%، وهذا يبيّن أيضًا أن الدقة وحدها لا تقول الكثير عن نتيجة نادرة.</p>

</section>

<section class="section">
  <div class="section-head">
    <h2>2) نسخ في الجانبين</h2>
  </div>

  <p>لنفترض أن النتيجة مصادفة محضة بفئتين متساويتي الاحتمال، وأن لنسبة 20% من الصفوف نسخة مطابقة في موضع آخر من الملف. إذا سُحب 200 من <span dir="ltr">1,000</span> صف لمجموعة الاختبار، فإن احتمال أن تكون نسخة الصف المكرر ضمن بيانات التدريب هو <span dir="ltr" style="white-space:nowrap">800/999 = 0.801</span>. والقاعدة التي تبحث عن الصفوف المطابقة وتخمّن في غير ذلك تبلغ</p>

  <div class="card"><div class="esa-math-ltr" dir="ltr">\[
  0.5 + 0.5(0.20)(0.801) = 0.58,
  \]</div></div>

  <p>أي 58% بينما لا يمكن تجاوز 50% لدى الحالات الجديدة. احذف النسخ قبل التقسيم. وصفوف الشخص نفسه صورة أخف من المشكلة نفسها، وتحتاج إلى التقسيم حسب المجموعات الوارد في الدرس السابق.</p>

</section>

<section class="section">
  <div class="section-head">
    <h2>3) معلومات من المستقبل</h2>
  </div>

  <p>قد يكون المتنبئ صحيحًا ويستخدم مع ذلك بيانات لاحقة: كمتوسط السنة كلها في توقع لشهر آذار، أو قيمة عُدّلت بعد أشهر. اسأل عن كل عمود: هل كنت سأعرف هذا العدد لحظة التنبؤ؟</p>

</section>

<section class="section">
  <div class="section-head">
    <h2>4) استخدام مجموعة الاختبار مرات كثيرة</h2>
  </div>

  <p>قارن 20 نموذجًا عديم الفائدة، الدقة الحقيقية لكل منها 50%، على حالات الاختبار نفسها وعددها 100. إذا كانت نتائجها مستقلة، فإن أفضلها يُظهر 59% في المتوسط. يصف هذا العدد حظ الفائز لا جودته. اختر ببيانات التحقق أو بالتحقق المتقاطع، واستخدم مجموعة الاختبار مرة واحدة.</p>

</section>

<section class="section">
  <div class="section-head">
    <h2>5) خطوات تحضير ترى بيانات الاختبار</h2>
  </div>

  <p>اختيار المتنبئات أو تعويض القيم المفقودة أو توحيد المقياس باستخدام كل الصفوف يسمح لبيانات الاختبار بالتأثير في النموذج. ويبيّن الدرس التالي كم قد يبلغ هذا الأثر وكيف نتجنبه.</p>

</section>

<section class="section">
  <div class="section-head">
    <h2>6) كيف نبحث عن التسرب؟</h2>
  </div>

  <div class="card">
    <ul class="bullets">
      <li><strong>التواريخ:</strong> دوّن لكل متنبئ متى يصبح معلومًا.</li>
      <li><strong>متنبئ واحد مهيمن:</strong> العمود الذي يتنبأ وحده بدقة شبه تامة يستحق الشك إلى أن تعرف سبب نجاحه.</li>
      <li><strong>النسخ والمعرّفات:</strong> عُدّ الصفوف المكررة، وتأكد من عدم وجود وحدة في الجانبين.</li>
      <li><strong>تقسيم أشد:</strong> إذا انخفض الأداء بشدة مع التقسيم حسب المجموعات أو حسب الزمن، فابحث عن السبب.</li>
      <li><strong>بيانات جديدة:</strong> الحالات المجموعة لاحقًا وفي مكان آخر هي أقوى فحص.</li>
    </ul>
  </div>

  <p>لا يثبت أي من هذه الفحوص خلوّ التحليل من التسرب. والمشكلة شائعة: فقد جمع كابور ونارايانان (2023) مراجعات سابقة وجدتها في 294 بحثًا من 17 مجالًا.</p>

</section>

<section class="section">
  <div class="section-head">
    <h2>المراجع</h2>
  </div>

  <p class="muted-mini" dir="ltr" lang="en">Kapoor, S. and Narayanan, A. (2023). Leakage and the reproducibility crisis in machine-learning-based science. Patterns, 4(9), 100804.</p>

  <p class="muted-mini" dir="ltr" lang="en">Kaufman, S., Rosset, S., Perlich, C. and Stitelman, O. (2012). Leakage in data mining: formulation, detection, and avoidance. ACM Transactions on Knowledge Discovery from Data, 6(4), article 15.</p>

</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>حصيلة هذا الدرس</h2>
      <ul class="bullets">
        <li>تعريف التسرب وتسمية صوره الشائعة</li>
        <li>شرح سبب عدم كشف مجموعة الاختبار العشوائية لتسرب الهدف</li>
        <li>فحص مجموعة بيانات بحثًا عن النسخ والوحدات المشتركة والمتنبئات المتأخرة</li>
      </ul>
    </div>
  </div>
</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>التالي</h2>
      <p style="margin:0;">تأتي صورة خفية كثيرة الحدوث من تحضير البيانات قبل التقسيم.</p>
      <div class="pill-row" style="margin-top:1rem;">
        <a class="btn" href="/ar/machine-learning/split-and-leakage/preprocessing-inside-the-split/">الدرس 3: المعالجة المسبقة داخل التقسيم ←</a>
      </div>
    </div>
    <div class="callout-side">
      <div class="mini">
        <div class="mini-title">السابق</div>
        <div class="mini-body"><a href="/ar/machine-learning/split-and-leakage/how-to-split-data/">الدرس 1: كيف نقسم البيانات؟</a></div>
      </div>
    </div>
  </div>
</section>
