---
layout: default
title: الاختبارات الإحصائية الكلاسيكية
description: "دليل عربي للاختبارات الإحصائية الكلاسيكية: اختبارات Z وt وكاي تربيع وتحليل التباين، مع أداة لاختيار الاختبار المناسب والمختبرات التفاعلية المرافقة."
permalink: /ar/inference/classical-tests/
lang: ar
sidebar: false
learning_resource: true
translation_pair: classical-tests-hub
---
<section class="hero hero-section"><div class="hero-card">
<h1>الاختبارات الإحصائية الكلاسيكية</h1>
<p class="lead">الاختبارات الكلاسيكية هي الأدوات المعيارية لتقييم الفرضيات حول المتوسطات والنسب وتوزيعات الفئات. يجمع هذا القسم الدروس العربية المتاحة بترتيب التعلّم المقترح، مع أداة تساعدك على اختيار الاختبار المناسب لسؤالك البحثي.</p>
<p><a href="/inference/classical-tests/" lang="en" dir="ltr">English version</a> · <a href="/ar/inference/">قسم الاستدلال الإحصائي</a> · <a href="/ar/">الصفحة العربية الرئيسية</a></p>
</div></section>
<section class="section" id="ar-test-guide-section" aria-labelledby="ar-test-guide-heading"><div class="content-narrow">
<h2 id="ar-test-guide-heading">اختر الاختبار الإحصائي المناسب</h2>
<p>النتيجة نقطة انطلاق فقط: تحقق دائمًا من تصميم الدراسة والاستقلال وافتراضات التوزيع وحجم العينة.</p>
<div class="card" id="esa-ar-test-guide">
<label for="esa-ar-test-outcome"><strong>ما نوع النتيجة التي تحللها؟</strong></label>
<select id="esa-ar-test-outcome">
<option value="mean">قياس كمي / متوسط المجتمع</option>
<option value="binary">نتيجة ثنائية (نعم/لا) / نسبة المجتمع</option>
<option value="categorical">تكرارات فئوية / توزيع الفئات</option>
</select>
<label for="esa-ar-test-design"><strong>ما تصميم الدراسة أو السؤال؟</strong></label>
<select id="esa-ar-test-design">
<option value="one">عينة واحدة مقارنة بقيمة مرجعية</option>
<option value="paired">مشاهدات مزدوجة / متطابقة</option>
<option value="independent">عينتان أو مجموعتان مستقلتان</option>
<option value="multiple">ثلاث مجموعات مستقلة أو أكثر</option>
<option value="association">ارتباط بين متغيرين فئويين</option>
</select>
<div id="esa-ar-test-sigma-wrapper">
<label for="esa-ar-test-sigma"><strong>لمتوسط عينة واحدة: هل σ السكاني معلوم؟</strong></label>
<select id="esa-ar-test-sigma">
<option value="unknown">لا — استخدم الانحراف المعياري للعينة</option>
<option value="known">نعم — σ معلوم فعلًا</option>
</select>
</div>
<div id="esa-ar-test-result" role="status" aria-live="polite" aria-atomic="true">اختر نوع النتيجة والتصميم لعرض التوصية.</div>
</div>
<noscript><p class="esa-noscript" role="note">تتطلب أداة اختيار الاختبار تفعيل JavaScript. يمكنك استخدام قائمة الدروس أدناه لمقارنة الاختبارات وافتراضاتها.</p></noscript>
</div></section>
<section class="section" id="lessons" aria-labelledby="ar-lessons-heading"><div class="content-narrow">
<h2 id="ar-lessons-heading">الدروس بترتيب التعلّم</h2>
<ol class="bullets esa-ar-hub-list">
  <li><a href="/ar/inference/classical-tests/decision-framework-and-assumptions/">إطار اتخاذ القرار والافتراضات</a></li>
  <li><a href="/ar/inference/classical-tests/one-sample-z-test-for-mean/">اختبار Z لعينة واحدة لمتوسط المجتمع</a></li>
  <li><a href="/ar/inference/classical-tests/one-sample-t-test-for-mean/">اختبار t لعينة واحدة لمتوسط المجتمع</a></li>
  <li><a href="/ar/inference/classical-tests/paired-t-test/">اختبار t للعينات المزدوجة</a></li>
  <li><a href="/ar/inference/classical-tests/two-sample-t-test-independent/">اختبار t لعينتين مستقلتين</a></li>
  <li><a href="/ar/inference/classical-tests/one-proportion-z-test/">اختبار Z لنسبة مجتمع واحد</a></li>
  <li><a href="/ar/inference/classical-tests/two-proportion-z-test/">اختبار Z لنسبتين مستقلتين</a></li>
  <li><a href="/ar/inference/classical-tests/chi-square-goodness-of-fit/">اختبار كاي تربيع لحسن المطابقة</a></li>
  <li><a href="/ar/inference/classical-tests/chi-square-independence-test/">اختبار كاي تربيع للاستقلال</a></li>
  <li><a href="/ar/inference/classical-tests/chi-square-homogeneity-test/">اختبار كاي تربيع للتجانس</a></li>
  <li><a href="/ar/inference/classical-tests/one-way-anova-f-test/">تحليل التباين الأحادي (اختبار F)</a></li>
  <li><a href="/ar/inference/classical-tests/post-hoc-tests-and-multiple-comparisons-preview/">الاختبارات البعدية والمقارنات المتعددة</a></li>
</ol>
<h2 id="ar-labs-heading">المختبرات المرافقة</h2>
<ul class="bullets esa-ar-hub-list">
  <li><a href="/ar/inference/classical-tests/mcnemar-test/">اختبار ماكنمار للنسب المزدوجة</a></li>
  <li><a href="/ar/inference/classical-tests/fisher-exact-vs-chi-square/">اختبار فيشر الدقيق مقابل كاي تربيع</a></li>
  <li><a href="/ar/inference/classical-tests/exact-binomial-vs-z-test/">اختبار ذات الحدين الدقيق مقابل اختبار Z</a></li>
  <li><a href="/ar/inference/classical-tests/welch-pooled-monte-carlo/">مختبر مونت كارلو: ويلش مقابل التباين المشترك</a></li>
  <li><a href="/ar/inference/classical-tests/cohens-kappa/">معامل كوهين كابا لاتفاق المقيّمين</a></li>
</ul>
<p class="muted-mini">الروابط المشار إليها بـ(بالإنجليزية) تنقلك إلى الدرس الإنجليزي حتى تتوفر نسخته العربية.</p>
</div></section>


<!-- SELF-CHECK -->
<section class="section" id="self-check" aria-labelledby="esa-tests-check-heading">
  <div class="content-narrow esa-self-check" id="esa-tests-check" data-self-check>
    <h2 id="esa-tests-check-heading">اختبر فهمك للاختبارات الكلاسيكية</h2>
    <p>ستة أسئلة عن دروس هذه الوحدة. تحصل بعد كل إجابة على شرح، وعلى رابط الدرس لمراجعته. لا تُحفظ الإجابات ولا تُرسل.</p>
    <fieldset data-answer="a" data-lesson="/ar/inference/classical-tests/paired-t-test/" data-title="اختبار t للعينات المزدوجة">
      <legend>1. يُقاس ضغط الدم لدى 20 مريضًا قبل العلاج وبعده. أي اختبار يقارن المتوسطين؟</legend>
      <label><input type="radio" name="esa-tests-check-1" value="a" data-why="يعطي كل مريض قيمتين مرتبطتين، ويستخدم الاختبار الفروق وعددها 20."> <span>اختبار ⁦t⁩ للعينات المزدوجة</span></label>
      <label><input type="radio" name="esa-tests-check-1" value="b" data-why="يفترض مجموعتين مستقلتين، لكن المرضى هنا هم أنفسهم."> <span>اختبار ⁦t⁩ لعينتين مستقلتين</span></label>
      <label><input type="radio" name="esa-tests-check-1" value="c" data-why="هو للمتغيرات الفئوية، وضغط الدم متغير عددي."> <span>اختبار كاي تربيع للاستقلال</span></label>
      <p class="esa-check-feedback" role="status" aria-live="polite"></p>
    </fieldset>
    <fieldset data-answer="b" data-lesson="/ar/inference/classical-tests/two-sample-t-test-independent/" data-title="اختبار t لعينتين مستقلتين">
      <legend>2. في مجموعتين مستقلتين 12 و40 شخصًا، وللمجموعة الأصغر انحراف معياري أكبر بكثير. أي اختبار أفضل لمقارنة المتوسطين؟</legend>
      <label><input type="radio" name="esa-tests-check-2" value="a" data-why="يفترض تساوي التباينين، وسيرفض هنا فرضية صفرية صحيحة أكثر مما ينبغي."> <span>اختبار ⁦t⁩ بالتباين المشترك</span></label>
      <label><input type="radio" name="esa-tests-check-2" value="b" data-why="لا يحتاج إلى تساوي التباينين ولا إلى تساوي حجمي المجموعتين."> <span>اختبار ويلش</span></label>
      <label><input type="radio" name="esa-tests-check-2" value="c" data-why="تضم المجموعتان أشخاصًا مختلفين، فلا توجد أزواج."> <span>اختبار ⁦t⁩ للعينات المزدوجة</span></label>
      <p class="esa-check-feedback" role="status" aria-live="polite"></p>
    </fieldset>
    <fieldset data-answer="c" data-lesson="/ar/inference/classical-tests/fisher-exact-vs-chi-square/" data-title="اختبار فيشر الدقيق مقابل كاي تربيع">
      <legend>3. في جدول ⁦2 × 2⁩ من دراسة صغيرة خلية تكرارها المتوقع 1.5. أي اختبار للارتباط أكثر موثوقية؟</legend>
      <label><input type="radio" name="esa-tests-check-3" value="a" data-why="تستند قيمته الاحتمالية إلى تقريب للعيّنات الكبيرة، وقد يكون ضعيفًا مع التكرارات المتوقعة الصغيرة."> <span>اختبار كاي تربيع لبيرسون</span></label>
      <label><input type="radio" name="esa-tests-check-3" value="b" data-why="يقارن متوسطات متغير عددي."> <span>اختبار ⁦t⁩ لعينتين مستقلتين</span></label>
      <label><input type="radio" name="esa-tests-check-3" value="c" data-why="يحسب القيمة الاحتمالية بدقة من هوامش الجدول، ولا يحتاج إلى تكرارات كبيرة."> <span>اختبار فيشر الدقيق</span></label>
      <p class="esa-check-feedback" role="status" aria-live="polite"></p>
    </fieldset>
    <fieldset data-answer="b" data-lesson="/ar/inference/classical-tests/chi-square-independence-test/" data-title="اختبار كاي تربيع للاستقلال">
      <legend>4. كم درجة حرية لاختبار كاي تربيع للاستقلال في جدول من 3 صفوف و4 أعمدة؟</legend>
      <label><input type="radio" name="esa-tests-check-4" value="a" data-why="هذا هو عدد الخلايا."> <span>12</span></label>
      <label><input type="radio" name="esa-tests-check-4" value="b" data-why="درجات الحرية هي ⁦(3 − 1) × (4 − 1) = 6⁩."> <span>6</span></label>
      <label><input type="radio" name="esa-tests-check-4" value="c" data-why="يصح عدد الخلايا ناقص 1 إذا لم تُقدَّر الهوامش من البيانات."> <span>11</span></label>
      <p class="esa-check-feedback" role="status" aria-live="polite"></p>
    </fieldset>
    <fieldset data-answer="a" data-lesson="/ar/inference/classical-tests/one-way-anova-f-test/" data-title="تحليل التباين الأحادي واختبار F">
      <legend>5. يعطي تحليل تباين أحادي لأربع مجموعات القيمة ⁦p = 0.01⁩. ماذا تدعم هذه النتيجة؟</legend>
      <label><input type="radio" name="esa-tests-check-5" value="a" data-why="ينظر اختبار ⁦F⁩ إلى كل المتوسطات معًا، ولا يحدد أيها يختلف."> <span>يختلف متوسط واحد على الأقل من المتوسطات الأربعة عن متوسط آخر.</span></label>
      <label><input type="radio" name="esa-tests-check-5" value="b" data-why="قد تنتج النتيجة عن مجموعة واحدة تختلف عن البقية."> <span>المتوسطات الأربعة كلها مختلفة.</span></label>
      <label><input type="radio" name="esa-tests-check-5" value="c" data-why="لا يرتب اختبار ⁦F⁩ المجموعات، وتحتاج المقارنات الثنائية إلى إجراء خاص بها."> <span>للمجموعة ذات أكبر متوسط في العيّنة أكبر متوسط حقيقي.</span></label>
      <p class="esa-check-feedback" role="status" aria-live="polite"></p>
    </fieldset>
    <fieldset data-answer="c" data-lesson="/ar/inference/classical-tests/mcnemar-test/" data-title="اختبار ماكنمار للنسب المزدوجة">
      <legend>6. يخضع 100 طالب أنفسهم لاختبار نتيجته نجاح أو رسوب قبل دورة وبعدها. أي اختبار يقارن نسبتي النجاح؟</legend>
      <label><input type="radio" name="esa-tests-check-6" value="a" data-why="يفترض مجموعتين مستقلتين، لكن كل طالب يظهر في النسبتين."> <span>اختبار ⁦z⁩ لنسبتين</span></label>
      <label><input type="radio" name="esa-tests-check-6" value="b" data-why="يقارن مجموعة واحدة من التكرارات بنسب متوقعة ثابتة."> <span>اختبار كاي تربيع لجودة المطابقة</span></label>
      <label><input type="radio" name="esa-tests-check-6" value="c" data-why="يستخدم الطلاب الذين تغيرت نتيجتهم، وبذلك يأخذ الازدواج في الحسبان."> <span>اختبار ماكنمار</span></label>
      <p class="esa-check-feedback" role="status" aria-live="polite"></p>
    </fieldset>
    <p class="esa-check-score" role="status" aria-live="polite"></p>
    <button type="button" class="btn btn-outline esa-check-reset">ابدأ من جديد</button>
    <noscript><p class="esa-noscript" role="note">تتطلب التغذية الراجعة تفعيل JavaScript. الإجابات الصحيحة: 1: الخيار الأول؛ 2: الخيار الثاني؛ 3: الخيار الثالث؛ 4: الخيار الثاني؛ 5: الخيار الأول؛ 6: الخيار الثالث.</p></noscript>
  </div>
</section>
<script src="/js/self-check.js" defer></script>

<style>
#esa-ar-test-guide select{display:block;box-sizing:border-box;width:100%;max-width:100%;padding:10px;margin:8px 0 16px;font:inherit}
#esa-ar-test-guide [hidden]{display:none!important}
#esa-ar-test-result{padding:12px;border:1px solid currentColor;border-radius:8px;margin-top:12px;overflow-wrap:anywhere}
#esa-ar-test-guide :is(select,a):focus-visible{outline:2px solid var(--accent);outline-offset:2px}
.esa-ar-hub-list li{margin:6px 0}
</style>
<script>
(function () {
  "use strict";
  const guide = document.getElementById("esa-ar-test-guide");
  if (!guide) return;
  const outcome = guide.querySelector("#esa-ar-test-outcome");
  const design = guide.querySelector("#esa-ar-test-design");
  const sigma = guide.querySelector("#esa-ar-test-sigma");
  const sigmaWrapper = guide.querySelector("#esa-ar-test-sigma-wrapper");
  const result = guide.querySelector("#esa-ar-test-result");
  // Same recommendation table as the English hub; [url, name, note, arabicAvailable].
  const methods = {
 "mean-one-unknown": [
  "/ar/inference/classical-tests/one-sample-t-test-for-mean/",
  "اختبار t لعينة واحدة لمتوسط المجتمع",
  "عندما تكون المشاهدات مستقلة والانحراف المعياري السكاني σ مجهولًا. الدقة في العينات الصغيرة تفترض توزيعًا طبيعيًا تقريبًا.",
  true
 ],
 "mean-one-known": [
  "/ar/inference/classical-tests/one-sample-z-test-for-mean/",
  "اختبار Z لعينة واحدة لمتوسط المجتمع",
  "يتطلب σ معلومًا فعلًا، ومشاهدات مستقلة، وتوزيع معاينة طبيعيًا للمتوسط.",
  true
 ],
 "mean-paired": [
  "/ar/inference/classical-tests/paired-t-test/",
  "اختبار t للعينات المزدوجة",
  "يحلل الفروق داخل الأزواج؛ يجب أن تكون الأزواج مستقلة، والاستدلال في العينات الصغيرة يفترض فروقًا طبيعية تقريبًا.",
  true
 ],
 "mean-independent": [
  "/ar/inference/classical-tests/two-sample-t-test-independent/",
  "اختبار t لعينتين مستقلتين (ويلش)",
  "لمجموعتين مستقلتين؛ يقدّر اختبار ويلش تباينًا منفصلًا لكل مجموعة. تحقق من الاستقلال وشكل التوزيع.",
  true
 ],
 "mean-multiple": [
  "/ar/inference/classical-tests/one-way-anova-f-test/",
  "تحليل التباين الأحادي",
  "لمقارنة متوسطات ثلاث مجموعات مستقلة أو أكثر؛ يفترض أخطاء مستقلة وتوزيعًا طبيعيًا تقريبًا وتباينات متقاربة.",
  true
 ],
 "binary-one": [
  "/ar/inference/classical-tests/one-proportion-z-test/",
  "اختبار Z لنسبة مجتمع واحد",
  "لمحاولات ثنائية مستقلة مع عدد كافٍ من النجاحات والإخفاقات المتوقعة تحت الفرضية الصفرية.",
  true
 ],
 "binary-paired": [
  "/ar/inference/classical-tests/mcnemar-test/",
  "اختبار ماكنمار للنسب المزدوجة",
  "عندما تعطي الوحدات نفسها نتيجة ثنائية مرتين (قبل/بعد، أو مقيّمان، أو اختباران تشخيصيان). الأزواج المتغيّرة وحدها تحمل المعلومة؛ فضّل القيمة الدقيقة عند قلة هذه الأزواج.",
  true
 ],
 "binary-independent": [
  "/ar/inference/classical-tests/two-proportion-z-test/",
  "اختبار Z لنسبتين مستقلتين",
  "لمقارنة نسب مجموعتين مستقلتين عندما تبرر التكرارات المتوقعة التقريب الطبيعي؛ العينات الصغيرة قد تحتاج طرقًا دقيقة.",
  true
 ],
 "categorical-one": [
  "/ar/inference/classical-tests/chi-square-goodness-of-fit/",
  "اختبار كاي تربيع لحسن المطابقة",
  "لمقارنة تكرارات فئات متغير واحد بتوزيع احتمالي محدد مسبقًا؛ مشاهدات مستقلة وتكرارات متوقعة كافية.",
  true
 ],
 "categorical-independent": [
  "/ar/inference/classical-tests/chi-square-homogeneity-test/",
  "اختبار كاي تربيع للتجانس",
  "لمقارنة توزيعات فئوية بين مجتمعات أو مجموعات سُحبت منها عينات مستقلة.",
  true
 ],
 "categorical-association": [
  "/ar/inference/classical-tests/chi-square-independence-test/",
  "اختبار كاي تربيع للاستقلال",
  "لاختبار الارتباط بين متغيرين فئويين مُقاسين على عينة واحدة من مشاهدات مستقلة.",
  true
 ]
};
  function update() {
    sigmaWrapper.hidden = !(outcome.value === "mean" && design.value === "one");
    const suffix = outcome.value === "mean" && design.value === "one" ? "-" + sigma.value : "";
    const choice = methods[outcome.value + "-" + design.value + suffix];
    result.replaceChildren();
    if (!choice) {
      result.textContent = "هذا الجمع يحتاج إلى طريقة مختلفة خاصة بالتصميم. راجع نوع النتيجة وبنية المعاينة، واطّلع على الدروس أدناه أو على مرجع إحصائي.";
      return;
    }
    const heading = document.createElement("strong");
    heading.textContent = "نقطة انطلاق مقترحة: ";
    const link = document.createElement("a");
    link.href = choice[0];
    link.textContent = choice[1] + (choice[3] ? "" : " (بالإنجليزية)");
    const explanation = document.createElement("p");
    explanation.textContent = choice[2];
    result.append(heading, link, explanation);
  }
  outcome.addEventListener("change", update);
  design.addEventListener("change", update);
  sigma.addEventListener("change", update);
  update();
})();
</script>
