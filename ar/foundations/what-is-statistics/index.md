---
layout: default
title: "ما الإحصاء؟"
description: "تعرّف في هذا الدرس العربي على معنى الإحصاء، وسبب الحاجة إليه، والفرق بينه وبين مجرد وصف البيانات أو إجراء الحسابات، مع مثال محلول لفترة ثقة."
permalink: /ar/foundations/what-is-statistics/
lang: ar
sidebar: false
learning_resource: true
translation_pair: fnd-what-is-statistics
---

<section class="hero hero-section">
  <div class="hero-card">

    <div class="badge-row">

      <span class="badge">أساسيات الإحصاء</span>

      <span class="badge">مفهوم أساسي</span>

      <span class="badge">لا غنى عنه</span>

    </div>

    <h1>ما الإحصاء؟</h1>

    {% include lab-noscript.html %}

    <p><a href="/foundations/what-is-statistics/" lang="en" dir="ltr">English version</a></p>
<p class="lead">
      الإحصاء هو علم التعلّم من البيانات في ظل عدم اليقين.
    </p>

    <div class="hero-actions">

      <a class="btn" href="#content">ابدأ الدرس</a>

      <a class="btn btn-outline" href="/ar/">الدروس العربية</a>

    </div>

  </div>
</section>

<section class="section" id="content">

  <div class="section-block">
    <h2>الفكرة بصورة حدسية</h2>

    <p>
      نادرًا ما نملك في الواقع معلومات كاملة. فنحن نشاهد بيانات، ونحاول أن نفهم ما تقوله لنا عن العالم.
    </p>

    <p>
      يقدم الإحصاء إطارًا من أجل:
    </p>

    <ul class="bullets">
      <li>تلخيص البيانات</li>
      <li>فهم الأنماط</li>
      <li>اتخاذ القرارات في ظل عدم اليقين</li>
      <li>استخلاص استنتاجات عن منظومة أكبر</li>
    </ul>

    <p>
      الفكرة الأساسية هي أن <strong>البيانات ليست إلا صورة جزئية وغير كاملة عن الواقع</strong>. ويساعدنا الإحصاء على التفكير السليم رغم هذا القيد.
    </p>
  </div>

  <div class="section-block">
    <h2>التعريف الرسمي</h2>

    <p>
      الإحصاء هو المجال الذي يُعنى بجمع البيانات وتنظيمها وتحليلها وتفسيرها وعرض نتائجها، ولا سيما عند وجود تباين وعدم يقين.
    </p>

    <p>
      وهو يجمع بين:
    </p>

    <ul class="bullets">
      <li><strong>جمع البيانات</strong> (كيفية الحصول عليها)</li>
      <li><strong>وصف البيانات</strong> (الملخصات والتمثيل البياني)</li>
      <li><strong>الاستدلال</strong> (استخلاص استنتاجات تتجاوز البيانات المتاحة)</li>
    </ul>
  </div>

  <div class="section-block">
    <h2>الفكرة الجوهرية: التباين بين القيم</h2>

    <p>
      من المفاهيم المركزية في الإحصاء مفهوم <strong>التباين بين القيم</strong>.
    </p>

    <p>
      حتى عند قياس الشيء نفسه، نادرًا ما تتطابق النتائج.
    </p>

    <p>
      على سبيل المثال:
    </p>

    <ul class="bullets">
      <li>تختلف أطوال الناس</li>
      <li>تختلف درجات الاختبارات</li>
      <li>تتضمن القياسات ضجيجًا</li>
    </ul>

    <p>
      يُعنى الإحصاء في جوهره بفهم هذا التباين ونمذجته.
    </p>
  </div>

  <div class="section-block">
    <h2>مثال</h2>

    <p>
      لنفترض أننا نريد معرفة متوسط أطوال الطلاب في إحدى الجامعات.
    </p>

    <p>
      قد يتعذر قياس طول كل طالب، لذلك نأخذ عيّنة:
    </p>

    <p>
      أطوال العيّنة (سم): 170، 175، 168، 180، 172
    </p>

    <p>
      نحسب المتوسط:
    </p>

    <p>
      المتوسط = 173 سم
    </p>

    <p>
      متوسط العيّنة (173 سم) هو <strong>تقدير نقطي</strong> لمتوسط أطوال جميع الطلاب، وهو متوسط مجهول. ولقياس عدم اليقين الناتج عن المعاينة يمكننا حساب فترة ثقة.
    </p>

    <p>
      نفترض في هذا المثال التوضيحي أن الطلاب الخمسة عيّنة عشوائية مستقلة من توزيع طبيعي تقريبًا لأطوال الطلاب. ومع خمس مشاهدات فقط يكون افتراض الطبيعية مهمًا، أما العيّنة غير العشوائية فلا تبرر الاستدلال نفسه.
    </p>

    <p>
      مجموع مربعات الانحرافات عن 173 هو 88 سم². وبالقسمة على <span dir="ltr" style="white-space:nowrap">5 − 1 = 4</span> نحصل على تباين العيّنة، وهو 22 سم². إذن الانحراف المعياري للعيّنة يساوي 4.69 سم تقريبًا، والخطأ المعياري للمتوسط هو <span dir="ltr" style="white-space:nowrap">4.69 / √5 ≈ 2.10</span> سم.
    </p>

    <p>
      باستخدام توزيع t لستودنت بأربع درجات حرية، تكون القيمة الحرجة ثنائية الطرف عند مستوى 95% نحو 2.776. والفترة هي <span dir="ltr" style="white-space:nowrap">173 ± 2.776 × √(22 / 5)</span>، فنحصل على <strong>فترة ثقة 95% تمتد من 167.18 سم إلى 178.82 سم تقريبًا</strong> لمتوسط المجتمع وفق هذه الافتراضات.
    </p>

    <p>
      لا تحدد الفترة متوسط المجتمع بدقة. ولو كررنا أخذ عيّنات مستقلة وفق الافتراضات نفسها، فإن نحو 95% من الفترات المبنية بهذه الطريقة ستحتوي ذلك المتوسط الثابت المجهول. ولا يعني هذا أن 95% من أطوال الأفراد تقع بين هذين الحدين.
    </p>

    <p>
      يساعدنا الإحصاء على الإجابة عن أسئلة مثل:
    </p>

    <ul class="bullets">
      <li>ما مدى دقة هذا التقدير؟</li>
      <li>ما مقدار التغير الممكن فيه؟</li>
      <li>ماذا يمكننا أن نقول عن جميع الطلاب؟</li>
    </ul>
  </div>

  <div class="section-block">
    <h2>الإحصاء ليس مجرد حساب</h2>

    <p>
      حساب متوسط أو رسم مخطط ليس في حد ذاته إحصاءً.
    </p>

    <p>
      يتضمن الإحصاء:
    </p>

    <ul class="bullets">
      <li>اختيار البيانات التي ينبغي جمعها</li>
      <li>فهم حدود البيانات</li>
      <li>تفسير النتائج تفسيرًا صحيحًا</li>
      <li>إدراك عدم اليقين</li>
    </ul>

    <p>
      يمكن لشخصين أن يحسبا العدد نفسه ثم يصلا إلى استنتاجين مختلفين بحسب طريقة تفسير كل منهما.
    </p>
  </div>

  <div class="section-block">
    <h2>مفاهيم خاطئة شائعة</h2>

    <ul class="bullets">
      <li>الإحصاء مجرد صيغ ← ❌ بل هو تفكير منطقي في ظل عدم اليقين</li>
      <li>يعطي الإحصاء إجابات دقيقة تمامًا ← ❌ بل يعطي استنتاجات احتمالية</li>
      <li>زيادة البيانات تعني دائمًا نتائج صحيحة ← ❌ فقد يبقى التحيز موجودًا</li>
      <li>البرمجيات تقوم بالإحصاء ← ❌ البرمجيات تحسب فقط، ولا تفكر</li>
    </ul>
  </div>

  <div class="section-block">
    <h2>لماذا يهمّ هذا؟</h2>

    <p>
      يُستخدم الإحصاء في:
    </p>

    <ul class="bullets">
      <li>الطب (التجارب السريرية)</li>
      <li>الاقتصاد (قرارات السياسات)</li>
      <li>تعلّم الآلة (تدريب النماذج)</li>
      <li>البحث العلمي</li>
    </ul>

    <p>
      من دون تفكير إحصائي سليم قد تكون الاستنتاجات مضللة أو خاطئة تمامًا.
    </p>
  </div>

  <div class="section-block esa-self-check" id="esa-self-check" aria-labelledby="esa-self-check-heading">
    <h2 id="esa-self-check-heading">اختبر فهمك</h2>
    <p>اختر إجابة لترى الشرح. ويمكنك تغييرها في أي وقت.</p>

    <fieldset data-answer="b"
      data-explanation="تختلف المشاهدات وتكون المعلومات ناقصة. ويساعدنا الإحصاء على التعلّم بمسؤولية من التباين وعدم اليقين.">
      <legend>1. لماذا نحتاج إلى التفكير الإحصائي؟</legend>
      <label><input type="radio" name="esa-check-1" value="a"> لأن كل المشاهدات متطابقة.</label>
      <label><input type="radio" name="esa-check-1" value="b"> لأن البيانات متباينة والمعلومات ناقصة.</label>
      <label><input type="radio" name="esa-check-1" value="c"> لأن الصيغ الرياضية تزيل كل عدم اليقين.</label>
      <p class="esa-check-feedback" role="status" aria-live="polite"></p>
    </fieldset>

    <fieldset data-answer="a"
      data-explanation="متوسط العيّنة تقدير لمتوسط المجتمع. ويعني تباين المعاينة أن التقدير لا يساوي بالضرورة قيمة المجتمع المجهولة.">
      <legend>2. ماذا يخبرنا متوسط العيّنة عن متوسط المجتمع؟</legend>
      <label><input type="radio" name="esa-check-2" value="a"> يقدم تقديرًا قد يختلف عن متوسط المجتمع.</label>
      <label><input type="radio" name="esa-check-2" value="b"> يساوي دائمًا متوسط المجتمع بالضبط.</label>
      <label><input type="radio" name="esa-check-2" value="c"> يثبت أن متغيرًا يسبب متغيرًا آخر.</label>
      <p class="esa-check-feedback" role="status" aria-live="polite"></p>
    </fieldset>

    <fieldset data-answer="c"
      data-explanation="تحتوي العيّنات على معلومات جزئية. ويؤثر تباين المعاينة والتحيز المحتمل وقيود أخرى فيما يمكن أن نستنتجه عن المجتمع.">
      <legend>3. لماذا ينبغي الحذر عند تعميم نتائج العيّنة؟</legend>
      <label><input type="radio" name="esa-check-3" value="a"> لأن الحسابات الإحصائية مستحيلة دائمًا.</label>
      <label><input type="radio" name="esa-check-3" value="b"> لأن قياسات المجتمع الأكبر متطابقة دائمًا.</label>
      <label><input type="radio" name="esa-check-3" value="c"> لأن تباين المعاينة والتحيز المحتمل قد يؤثران في الاستنتاجات.</label>
      <p class="esa-check-feedback" role="status" aria-live="polite"></p>
    </fieldset>
  </div>
</section>

<section class="section section-slim">
  <div class="callout">

    <div class="callout-copy">
      <h2>الخطوات التالية</h2>

      <div class="hero-actions">

      <a class="btn btn-outline" href="/ar/">→ الدروس العربية</a>

      <a class="btn" href="/ar/foundations/what-statistics-is-not/">التالي: ما ليس إحصاءً ←</a>

      </div>

    </div>

  </div>
</section>

<script>
(function () {
  const check = document.getElementById("esa-self-check");
  if (!check) return;
  check.querySelectorAll("fieldset").forEach(question => {
    question.addEventListener("change", event => {
      const option = event.target;
      if (!option.matches('input[type="radio"]') || !option.checked) return;
      const feedback = question.querySelector(".esa-check-feedback");
      if (!feedback) return;
      const correct = option.value === question.dataset.answer;
      feedback.textContent = (correct ? "صحيح. " : "ليس تمامًا. ") +
                             question.dataset.explanation;
      feedback.dataset.state = correct ? "correct" : "incorrect";
    });
  });
})();
</script>
