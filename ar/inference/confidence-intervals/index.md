---
layout: default
title: "الوحدة 2 — فترات الثقة"
description: "وحدة عربية في فترات الثقة: المعنى والتغطية، وفترات المتوسط والنسبة والفروق، والعرض والدقة، مع اختبار ذاتي ودليل لاختيار الفترة المناسبة."
permalink: /ar/inference/confidence-intervals/
lang: ar
sidebar: false
learning_resource: true
translation_pair: confidence-intervals-hub
---
<section class="hero hero-section"><div class="hero-card hero-split">
<div class="hero-copy">
<div class="badge-row"><span class="badge">الاستدلال</span><span class="badge">الوحدة 2</span><span class="badge">الفترات</span><span class="badge">التغطية</span></div>
<h1>الوحدة 2 — فترات الثقة</h1>
{% include lab-noscript.html %}
<p><a href="/inference/confidence-intervals/" lang="en" dir="ltr">English version</a></p>
<p class="lead">توفر فترات الثقة طريقة منظمة لقياس عدم اليقين حول التقديرات الإحصائية.</p>
<p class="lead">تطوّر هذه الوحدة التقدير بفترة من المبادئ الأولى، وتبيّن كيف تجتمع التقديرات والأخطاء المعيارية والقيم الحرجة لإنتاج عبارات مفيدة عن عدم اليقين.</p>
<p class="muted-mini">12 درسًا • أدوات الاستدلال الجوهرية • تبني على أسس الاستدلال • تمهّد لاختبار الفرضيات</p>
<div class="hero-actions"><a class="btn" href="#lessons">افتح الدروس</a><a class="btn btn-outline" href="/ar/inference/">قسم الاستدلال الإحصائي</a>
<a class="btn btn-outline" href="/ar/inference/confidence-intervals/summary/">ملخص للطباعة</a><a class="btn btn-outline" href="/ar/">فهرس الدروس العربية</a></div>
<div class="hero-highlight"><div class="hero-highlight-icon" aria-hidden="true">📏</div><div><strong>لماذا تهمّ هذه الوحدة؟</strong><p>التقديرات النقطية وحدها ناقصة. وتوفر فترات الثقة سياق عدم اليقين اللازم لاستنتاجات إحصائية مسؤولة وقرارات مبنية على الأدلة.</p></div></div>
</div>
<div class="hero-panel"><div class="panel-card">
<h2 class="panel-title">نظرة عامة على الوحدة</h2>
<div class="mini"><div class="mini-title">الدروس</div><div class="mini-body">12 درسًا مرتّبًا</div></div>
<div class="mini"><div class="mini-title">المستوى</div><div class="mini-body">الاستدلال الإحصائي الأساسي</div></div>
<div class="mini"><div class="mini-title">المهارة الأساسية</div><div class="mini-body">بناء فترات الثقة وتفسيرها</div></div>
<div class="mini"><div class="mini-title">الوحدة التالية</div><div class="mini-body">اختبار الفرضيات</div></div>
</div></div>
</div></section>

<section class="section" id="esa-ci-self-check-section" aria-labelledby="esa-ci-self-check-heading">
  <div class="content-narrow esa-self-check" id="esa-ci-self-check">
    <h2 id="esa-ci-self-check-heading">اختبر فهمك لفترات الثقة</h2>
    <p>أجب عن كل سؤال لتحصل على تقييم فوري وشرح قصير. استخدم مفتاح التبويب ومفاتيح الأسهم للتنقل بين الخيارات. لا تُحفظ الإجابات ولا تُرسل.</p>
    <fieldset data-answer="b" data-explanation="يغطي الإجراء التكراري بمستوى 95% المعلمة الثابتة في نحو 95% من العيّنات المتكررة، في ظل افتراضات النموذج والمعاينة. ولا يعطي المعلمة احتمالًا قدره 95% بعد مشاهدة هذه الفترة بعينها.">
      <legend>1. ماذا تعني الثقة 95% لإجراء فترة صالح؟</legend>
      <label><input type="radio" name="esa-ci-check-1" value="a"> لمعلمة المجتمع الثابتة احتمال 95% أن تتغير بين العيّنات.</label>
      <label><input type="radio" name="esa-ci-check-1" value="b"> نحو 95% من الفترات المبنية بالإجراء نفسه تحتوي على المعلمة الثابتة عند تكرار المعاينة.</label>
      <label><input type="radio" name="esa-ci-check-1" value="c"> يجب أن تقع 95% من مشاهدات العيّنة داخل كل فترة.</label>
      <p class="esa-check-feedback" role="status" aria-live="polite"></p>
    </fieldset>

    <fieldset data-answer="a" data-explanation="هامش الخطأ يساوي القيمة الحرجة مضروبة في الخطأ المعياري المقدَّر: ⁦1.96 × 0.02 = 0.0392⁩.">
      <legend>2. إذا كان الخطأ المعياري 0.02 والقيمة الحرجة ⁦z⁩ الثنائية الطرف عند 95% هي 1.96، فما هامش الخطأ؟</legend>
      <label><input type="radio" name="esa-ci-check-2" value="a"> 0.0392</label>
      <label><input type="radio" name="esa-ci-check-2" value="b"> 0.0200</label>
      <label><input type="radio" name="esa-ci-check-2" value="c"> 0.0980</label>
      <p class="esa-check-feedback" role="status" aria-live="polite"></p>
    </fieldset>

    <fieldset data-answer="c" data-explanation="يتناسب الخطأ المعياري عادةً مع مقلوب الجذر التربيعي لحجم العيّنة. ومضاعفة ⁦n⁩ أربع مرات تنصّف الخطأ المعياري، وتنصّف تقريبًا هامش الخطأ والعرض.">
      <legend>3. مع معاينة مستقلة والتباين نفسه، ماذا يحدث تقريبًا لعرض فترة الثقة عندما يتضاعف حجم العيّنة أربع مرات؟</legend>
      <label><input type="radio" name="esa-ci-check-3" value="a"> يتضاعف.</label>
      <label><input type="radio" name="esa-ci-check-3" value="b"> يبقى دون تغيير.</label>
      <label><input type="radio" name="esa-ci-check-3" value="c"> ينخفض إلى النصف تقريبًا.</label>
      <p class="esa-check-feedback" role="status" aria-live="polite"></p>
    </fieldset>

    <fieldset data-answer="a" data-explanation="عند الخطأ المعياري نفسه يتطلب مستوى الثقة الأعلى قيمة حرجة أكبر، ومن ثم هامش خطأ أكبر؛ فهناك مفاضلة بين التغطية والدقة.">
      <legend>4. مع البيانات نفسها وطريقة الفترة نفسها، كيف تقارن فترة الثقة 99% بفترة الثقة 95%؟</legend>
      <label><input type="radio" name="esa-ci-check-4" value="a"> تكون أعرض لأن القيمة الحرجة تزداد.</label>
      <label><input type="radio" name="esa-ci-check-4" value="b"> تكون أضيق لأن 99% تعني دقة أعلى.</label>
      <label><input type="radio" name="esa-ci-check-4" value="c"> لها العرض نفسه تمامًا.</label>
      <p class="esa-check-feedback" role="status" aria-live="polite"></p>
    </fieldset>

    <fieldset data-answer="b" data-explanation="في اختبار ثنائي الطرف وفترة الثقة 95% المقابلة له بالافتراضات نفسها، يعني استبعاد القيمة الصفرية 20 الرفض عند مستوى الدلالة 5%. وليس التقدير النقطي برهانًا على القيمة الدقيقة للمعلمة.">
      <legend>5. فترة الثقة 95% لمتوسط هي <span dir="ltr">[12, 18]</span>. ماذا ينتج عن ذلك في الاختبار الثنائي الطرف المقابل <span dir="ltr">H₀: μ = 20</span> عند <span dir="ltr">α = 0.05</span>؟</legend>
      <label><input type="radio" name="esa-ci-check-5" value="a"> لا نرفض ⁦H₀⁩ لأن مستوى الثقة مرتفع.</label>
      <label><input type="radio" name="esa-ci-check-5" value="b"> نرفض ⁦H₀⁩ لأن الفترة لا تتضمن 20.</label>
      <label><input type="radio" name="esa-ci-check-5" value="c"> تثبت الفترة أن ⁦μ⁩ تساوي 15.</label>
      <p class="esa-check-feedback" role="status" aria-live="polite"></p>
    </fieldset>

    <fieldset data-answer="c" data-explanation="الخطأ المعياري بالتعويض هو الجذر التربيعي لـ ⁦p̂(1 − p̂)/n⁩. وتحتاج فترة والد إلى عدد كافٍ من النجاحات وحالات الفشل، وقد تقل تغطيتها عن المستوى الاسمي، وخاصة قرب 0 أو 1؛ وكثيرًا ما تكون فترات ويلسون أفضل.">
      <legend>6. في فترة والد البسيطة 95% لنسبة عيّنة، ما الكمية التي تُقدَّر باستخدام ⁦p̂⁩ و⁦n⁩؟</legend>
      <label><input type="radio" name="esa-ci-check-6" value="a"> الانحراف المعياري في المجتمع لمشاهدات متصلة.</label>
      <label><input type="radio" name="esa-ci-check-6" value="b"> خطأ المعاينة المتحقق بالضبط في التقدير النقطي.</label>
      <label><input type="radio" name="esa-ci-check-6" value="c"> الخطأ المعياري لنسبة العيّنة.</label>
      <p class="esa-check-feedback" role="status" aria-live="polite"></p>
    </fieldset>
  </div>
</section>
<script>
(function () {
  const quiz = document.getElementById("esa-ci-self-check");
  if (!quiz) return;
  quiz.querySelectorAll("fieldset").forEach(field => {
    field.addEventListener("change", event => {
      const choice = event.target;
      if (!choice.matches('input[type="radio"]') || !choice.checked) return;
      const feedback = field.querySelector(".esa-check-feedback");
      if (!feedback) return;
      const correct = choice.value === field.dataset.answer;
      feedback.textContent = (correct ? "صحيح. " : "ليس تمامًا. ") +
        field.dataset.explanation;
      feedback.dataset.state = correct ? "correct" : "incorrect";
    });
  });
})();
</script>
<section class="section" id="esa-ci-method-guide" aria-labelledby="esa-ci-method-guide-heading">
  <div class="content-narrow">
    <h2 id="esa-ci-method-guide-heading">أي فترة ثقة ينبغي أن أدرس؟</h2>
    <p>اختر الكمية التي تريد تقديرها وكيف جُمعت البيانات. يشير هذا الدليل إلى درس موجود؛ وتبقى صلاحية الطريقة معتمدة على تصميم المعاينة والاستقلال وحجم العيّنة وافتراضات التوزيع.</p>
    <div class="concept-box esa-ci-method-card">
      <div class="esa-ci-method-fields">
        <div>
          <label for="esa-ci-goal"><strong>ماذا تقدّر؟</strong></label>
          <select id="esa-ci-goal">
            <option value="mean">متوسط مجتمع أو فرق بين متوسطين</option>
            <option value="proportion">نسبة مجتمع أو فرق بين نسبتين</option>
          </select>
        </div>
        <div>
          <label for="esa-ci-design"><strong>ما تصميم العيّنة؟</strong></label>
          <select id="esa-ci-design">
            <option value="one">عيّنة واحدة</option>
            <option value="independent">مجموعتان مستقلتان</option>
            <option value="paired">مشاهدات مزدوجة أو متطابقة</option>
          </select>
        </div>
        <div id="esa-ci-known-sigma-wrapper">
          <label for="esa-ci-known-sigma"><strong>لمتوسط مجتمع واحد، هل <span dir="ltr">σ</span> في المجتمع معلوم فعلًا؟</strong></label>
          <select id="esa-ci-known-sigma">
            <option value="unknown">لا، يُقدَّر ⁦σ⁩ من العيّنة</option>
            <option value="known">نعم، ⁦σ⁩ معلوم بصورة مستقلة عن العيّنة</option>
          </select>
        </div>
      </div>
      <div id="esa-ci-method-result" role="status" aria-live="polite">
        <p id="esa-ci-method-name"></p>
        <p id="esa-ci-method-assumptions"></p>
        <p id="esa-ci-method-caution"></p>
        <p id="esa-ci-method-link-wrapper"></p>
      </div>
      <p class="muted-mini">يغطي هذا الدليل طرق فترات الثقة التي تدرّسها هذه الوحدة. وتحتاج النسب الثنائية المزدوجة والتصاميم العنقودية والقياسات المتكررة والأعداد القليلة والمعاينة المعقدة إلى طرق متخصصة خارج هذه الأداة.</p>
      <noscript>يتطلب هذا الدليل تفعيل JavaScript. وتبقى دروس فترات الثقة المنشورة متاحة أدناه.</noscript>
    </div>
  </div>
</section>
<style>
  #esa-ci-method-guide,#esa-ci-method-guide .esa-ci-method-card {min-width:0;max-width:100%;overflow-wrap:anywhere}
  #esa-ci-method-guide .esa-ci-method-fields {display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,240px),1fr));gap:14px}
  #esa-ci-method-guide label {display:block;margin-bottom:7px}
  #esa-ci-method-guide select {display:block;box-sizing:border-box;width:100%;max-width:100%;min-width:0;padding:10px;margin:0}
  #esa-ci-method-guide #esa-ci-method-result p {margin:8px 0}
  #esa-ci-method-guide #esa-ci-method-result a {display:inline-block}
  #esa-ci-method-guide [hidden] {display:none!important}
</style>
<script>
(function () {
  "use strict";
  function init() {
    const root=document.getElementById("esa-ci-method-guide");
    if (!root) return;
    const field=id=>root.querySelector("#"+id);
    const goal=field("esa-ci-goal"),design=field("esa-ci-design"),
          sigma=field("esa-ci-known-sigma");
    const published=new Set(Array.from(document.querySelectorAll(
      "#lessons .lesson-card h3 a[href]"),a=>a.getAttribute("href"))
      .filter(path=>typeof path==="string" &&
       /^\/ar\/inference\/confidence-intervals\/[a-z0-9-]+\/$/.test(path)));
    const base="/ar/inference/confidence-intervals/";
    const methods={
      "mean-one-known":{name:"فترة ثقة \u2066z\u2069 للمتوسط (\u2066σ\u2069 معلوم)",path:base+"ci-for-mean-sigma-known-z/",
        assumptions:"\u2066σ\u2069 في المجتمع معلوم فعلًا؛ والمشاهدات مستقلة؛ وتوزيع المعاينة طبيعي، تمامًا مع معاينة طبيعية أو تقريبًا مع حجم عيّنة مناسب.",
        caution:"لا تعامل الانحراف المعياري للعيّنة على أنه \u2066σ\u2069 المعلوم للمجتمع."},
      "mean-one-unknown":{name:"فترة ثقة \u2066t\u2069 لمتوسط عيّنة واحدة",path:base+"ci-for-mean-sigma-unknown-t/",
        assumptions:"مشاهدات مستقلة؛ ومجتمع قريب من الطبيعي للعيّنات الصغيرة، أو مبرر مناسب للعيّنات الكبيرة.",
        caution:"قيّم الالتواء الشديد والقيم الشاذة المؤثرة وتصميم العيّنة."},
      "mean-independent":{name:"فترة ثقة ويلش للفرق بين متوسطين مستقلين",path:base+"ci-for-difference-of-means-independent/",
        assumptions:"مجموعتان مستقلتان ومشاهدات مستقلة داخل كل مجموعة؛ استخدم تبايني العيّنتين منفصلين ودرجات حرية ويلش–ساترثويت.",
        caution:"لا يجوز معاملة البيانات المزدوجة كأنها مستقلة. وتتطلب العيّنات الصغيرة جدًا شروط توزيع مناسبة."},
      "mean-paired":{name:"فترة ثقة \u2066t\u2069 المزدوجة لمتوسط الفروق",path:base+"ci-for-paired-mean-difference/",
        assumptions:"مشاهدات متطابقة تطابقًا ذا معنى؛ واستقلال بين الأزواج؛ وفروق طبيعية تقريبًا للعيّنات الصغيرة، أو مبرر مناسب للعيّنات الكبيرة.",
        caution:"احسب الفروق داخل الأزواج أولًا وحلّل تباينها، لا الانحرافين المعياريين للمجموعتين."},
      "proportion-one":{name:"فترة ثقة لنسبة مجتمع واحد",path:base+"ci-for-proportion/",
        assumptions:"مشاهدات ثنائية مستقلة وتصميم معاينة مناسب؛ واختر طريقة فترة تكون تغطيتها مبررة للأعداد المتوقعة.",
        caution:"قد تكون تغطية فترة والد البسيطة ضعيفة قرب 0 أو 1 ومع العيّنات الصغيرة. انظر في طريقة ويلسون أو الطرق الدقيقة بحسب الحاجة."},
      "proportion-independent":{name:"فترة ثقة لنسبتين مستقلتين",path:base+"ci-for-difference-of-proportions/",
        assumptions:"مشاهدات ثنائية مستقلة داخل كل من مجموعتين مستقلتين؛ وأحجام عيّنات كافية للتقريب المختار.",
        caution:"تحتاج النسب المزدوجة والأعداد القليلة إلى إجراءات مختلفة؛ وقد يكون أداء فترة والد الطبيعية ضعيفًا قرب الحدود."}
    };
    function update() {
      const showSigma=goal.value==="mean"&&design.value==="one";
      field("esa-ci-known-sigma-wrapper").hidden=!showSigma;
      const key=goal.value+"-"+design.value+(showSigma?"-"+sigma.value:"");
      const item=methods[key];
      const name=field("esa-ci-method-name"),assumptions=field("esa-ci-method-assumptions"),
            caution=field("esa-ci-method-caution"),link=field("esa-ci-method-link-wrapper");
      link.replaceChildren();
      if (!item || !published.has(item.path)) {
        name.textContent="لا توجد في هذه الوحدة طريقة مباشرة لهذا الاختيار.";
        assumptions.textContent="أعد النظر في تصميم المعاينة وراجع مرجعًا إحصائيًا خاصًا بالتصميم.";
        caution.textContent="لا يخترع هذا الدليل طريقة ولا يشير إلى درس غير منشور.";
        return;
      }
      name.textContent="الدرس المقترح: "+item.name;
      assumptions.textContent="الشروط: "+item.assumptions;
      caution.textContent="تنبيه: "+item.caution;
      const a=document.createElement("a");
      a.href=item.path;a.className="btn btn-outline";
      a.textContent="افتح درس "+item.name;
      link.appendChild(a);
    }
    [goal,design,sigma].forEach(input=>input.addEventListener("change",update));
    update();
  }
  if (document.readyState==="loading") document.addEventListener("DOMContentLoaded",init,{once:true});
  else init();
})();
</script>

<section class="section" id="lessons">
<div class="section-head"><h2>الدروس</h2><p>تطوّر هذه الدروس التقدير بفترة من الأسس المفاهيمية إلى البناء العملي والتفسير.</p></div>
<div class="grid grid-2">
<div class="card lesson-card lesson-block-card">
<h3><a href="/ar/inference/confidence-intervals/what-is-a-confidence-interval/">ما فترة الثقة؟</a></h3>
<p>تعلّم معنى فترات الثقة والتغطية على المدى الطويل، وما الذي تعنيه «ثقة 95%» فعلًا.</p>
<div class="lesson-card-tags"><span class="pill">الثقة</span><span class="pill">التغطية</span><span class="pill">الأسس</span></div>
<a class="btn btn-outline" href="/ar/inference/confidence-intervals/what-is-a-confidence-interval/">افتح الدرس</a>
</div>
<div class="card lesson-card lesson-block-card">
<h3><a href="/ar/inference/confidence-intervals/interval-blueprint-estimate-plus-minus/">مخطط فترة الثقة — التقدير ± هامش الخطأ</a></h3>
<p>تعلّم البنية العامة المشتركة بين معظم فترات الثقة.</p>
<div class="lesson-card-tags"><span class="pill">المخطط العام</span><span class="pill">هامش الخطأ</span><span class="pill">البنية</span></div>
<a class="btn btn-outline" href="/ar/inference/confidence-intervals/interval-blueprint-estimate-plus-minus/">افتح الدرس</a>
</div>
<div class="card lesson-card lesson-block-card">
<h3><a href="/ar/inference/confidence-intervals/critical-values-z-and-t/">القيم الحرجة لتوزيعي <span dir="ltr">z</span> و<span dir="ltr">t</span></a></h3>
<p>افهم القيم الحرجة ومستويات الثقة، ولماذا يُستخدم توزيعا <span dir="ltr" style="white-space:nowrap">z</span> و<span dir="ltr" style="white-space:nowrap">t</span>.</p>
<div class="lesson-card-tags"><span class="pill"><span dir="ltr" style="white-space:nowrap">z</span></span><span class="pill"><span dir="ltr" style="white-space:nowrap">t</span></span><span class="pill">القيم الحرجة</span></div>
<a class="btn btn-outline" href="/ar/inference/confidence-intervals/critical-values-z-and-t/">افتح الدرس</a>
</div>
<div class="card lesson-card lesson-block-card">
<h3><a href="/ar/inference/confidence-intervals/ci-for-mean-sigma-known-z/">فترة الثقة للمتوسط عندما يكون <span dir="ltr">σ</span> معلومًا — فترة <span dir="ltr">z</span></a></h3>
<p>ابنِ فترات ثقة لمتوسط المجتمع عندما يكون الانحراف المعياري للمجتمع معلومًا.</p>
<div class="lesson-card-tags"><span class="pill">فترة <span dir="ltr" style="white-space:nowrap">z</span></span><span class="pill">المتوسط</span><span class="pill">التقدير</span></div>
<a class="btn btn-outline" href="/ar/inference/confidence-intervals/ci-for-mean-sigma-known-z/">افتح الدرس</a>
</div>
<div class="card lesson-card lesson-block-card">
<h3><a href="/ar/inference/confidence-intervals/ci-for-mean-sigma-unknown-t/">فترة الثقة للمتوسط عندما يكون <span dir="ltr">σ</span> مجهولًا — فترة <span dir="ltr">t</span></a></h3>
<p>استخدم تباين العيّنة والقيم الحرجة لتوزيع <span dir="ltr" style="white-space:nowrap">t</span> لبناء فترات ثقة للمتوسطات.</p>
<div class="lesson-card-tags"><span class="pill">فترة <span dir="ltr" style="white-space:nowrap">t</span></span><span class="pill">درجات الحرية</span><span class="pill">المتوسط</span></div>
<a class="btn btn-outline" href="/ar/inference/confidence-intervals/ci-for-mean-sigma-unknown-t/">افتح الدرس</a>
</div>
<div class="card lesson-card lesson-block-card">
<h3><a href="/ar/inference/confidence-intervals/conditions-normality-clt-independence/">الشروط — الطبيعية ومبرهنة النهاية المركزية والاستقلال</a></h3>
<p>تعلّم الافتراضات اللازمة لفترات الثقة وكيف تقيّمها عمليًا.</p>
<div class="lesson-card-tags"><span class="pill">الشروط</span><span class="pill">النهاية المركزية</span><span class="pill">الصلاحية</span></div>
<a class="btn btn-outline" href="/ar/inference/confidence-intervals/conditions-normality-clt-independence/">افتح الدرس</a>
</div>
<div class="card lesson-card lesson-block-card">
<h3><a href="/ar/inference/confidence-intervals/ci-for-proportion/">فترة الثقة للنسبة</a></h3>
<p>ابنِ فترات ثقة لنسب المجتمع، وافهم شرط عدد النجاحات وحالات الفشل.</p>
<div class="lesson-card-tags"><span class="pill">النسبة</span><span class="pill"><span dir="ltr" style="white-space:nowrap">SE</span></span><span class="pill">الشروط</span></div>
<a class="btn btn-outline" href="/ar/inference/confidence-intervals/ci-for-proportion/">افتح الدرس</a>
</div>
<div class="card lesson-card lesson-block-card">
<h3><a href="/ar/inference/confidence-intervals/ci-for-difference-of-means-independent/">فترة الثقة للفرق بين متوسطين (عيّنتان مستقلتان)</a></h3>
<p>قارن متوسطي مجتمعين باستخدام فترات ثقة لعيّنتين مستقلتين.</p>
<div class="lesson-card-tags"><span class="pill">عيّنتان</span><span class="pill">المتوسطات</span><span class="pill">المقارنة</span></div>
<a class="btn btn-outline" href="/ar/inference/confidence-intervals/ci-for-difference-of-means-independent/">افتح الدرس</a>
</div>
<div class="card lesson-card lesson-block-card">
<h3><a href="/ar/inference/confidence-intervals/ci-for-difference-of-proportions/">فترة الثقة للفرق بين نسبتين</a></h3>
<p>قدّر الفروق بين نسبتي مجتمعين وفسّرها.</p>
<div class="lesson-card-tags"><span class="pill">النسب</span><span class="pill">عيّنتان</span><span class="pill">المقارنة</span></div>
<a class="btn btn-outline" href="/ar/inference/confidence-intervals/ci-for-difference-of-proportions/">افتح الدرس</a>
</div>
<div class="card lesson-card lesson-block-card">
<h3><a href="/ar/inference/confidence-intervals/ci-for-paired-mean-difference/">فترة الثقة لمتوسط الفروق الزوجية</a></h3>
<p>تعلّم كيف تُحلَّل التصاميم المزدوجة باستخدام فترات لدرجات الفروق.</p>
<div class="lesson-card-tags"><span class="pill">بيانات مزدوجة</span><span class="pill">الفروق</span><span class="pill">المتوسط</span></div>
<a class="btn btn-outline" href="/ar/inference/confidence-intervals/ci-for-paired-mean-difference/">افتح الدرس</a>
</div>
<div class="card lesson-card lesson-block-card">
<h3><a href="/ar/inference/confidence-intervals/width-and-precision-what-controls/">عرض فترة الثقة ودقتها — ما الذي يتحكم فيهما؟</a></h3>
<p>تعلّم كيف يؤثر حجم العيّنة والتباين ومستوى الثقة في عرض الفترة.</p>
<div class="lesson-card-tags"><span class="pill">الدقة</span><span class="pill">حجم العيّنة</span><span class="pill">العرض</span></div>
<a class="btn btn-outline" href="/ar/inference/confidence-intervals/width-and-precision-what-controls/">افتح الدرس</a>
</div>
<div class="card lesson-card lesson-block-card">
<h3><a href="/ar/inference/confidence-intervals/common-mistakes-and-interpretation/">أخطاء شائعة في تفسير فترات الثقة</a></h3>
<p>تعلّم التفسير الصحيح للفترات وتجنب المفاهيم الخاطئة الشائعة عن الثقة.</p>
<div class="lesson-card-tags"><span class="pill">التفسير</span><span class="pill">الأخطاء</span><span class="pill">إعداد التقارير</span></div>
<a class="btn btn-outline" href="/ar/inference/confidence-intervals/common-mistakes-and-interpretation/">افتح الدرس</a>
</div>
</div>
</section>

<section class="section section-slim"><div class="callout"><div class="callout-copy">
<h2>موقع هذه الوحدة في الاستدلال</h2>
<p>فترات الثقة أول أداة استدلالية كبرى. فهي تجمع التقدير وعدم اليقين في إطار واحد، وتقدّم معلومات عن قيم المعلمة المعقولة وعن دقة التقدير معًا.</p>
<div class="table-wrap"><table>
<caption>مفاهيم الوحدة وموضع استخدامها لاحقًا</caption>
<thead><tr><th scope="col">المفهوم</th><th scope="col">أهميته لاحقًا</th></tr></thead>
<tbody>
<tr><td>مستوى الثقة</td><td>يتحكم في تغطية إجراءات الفترات على المدى الطويل</td></tr>
<tr><td>هامش الخطأ</td><td>يقيس عدم اليقين حول التقديرات</td></tr>
<tr><td>القيم الحرجة</td><td>تربط توزيعات المعاينة بالاستدلال</td></tr>
<tr><td>الخطأ المعياري</td><td>يحدد عرض الفترة ودقتها</td></tr>
<tr><td>تفسير الفترة</td><td>أساس إعداد التقارير الإحصائية الصحيحة</td></tr>
</tbody>
</table></div>
</div></div></section>

<section class="section section-slim"><div class="callout"><div class="callout-copy">
<h2>هدف هذه الوحدة</h2>
<ul class="bullets">
<li>فهم فترات الثقة كإجراءات لها تغطية على المدى الطويل</li>
<li>استخدام الإطار العام: التقدير ± هامش الخطأ</li>
<li>اختيار القيم الحرجة المناسبة لتوزيعي <span dir="ltr" style="white-space:nowrap">z</span> و<span dir="ltr" style="white-space:nowrap">t</span></li>
<li>بناء فترات للمتوسطات والنسب والمقارنات</li>
<li>التحقق من الافتراضات اللازمة لفترات ثقة صالحة</li>
<li>تفسير عرض الفترة والدقة الإحصائية تفسيرًا صحيحًا</li>
<li>تجنب المفاهيم الخاطئة الشائعة عن فترات الثقة</li>
<li>الاستعداد لاختبار الفرضيات</li>
</ul>
</div>
<div class="callout-side">
<div class="mini"><div class="mini-title">الوحدة التالية</div><div class="mini-body">تابع إلى <strong>اختبار الفرضيات</strong></div></div>
<div class="mini"><div class="mini-title">الفكرة الجوهرية</div><div class="mini-body">تجمع كل فترة ثقة بين تقدير ومقياس لعدم اليقين.</div></div>
<div class="mini"><div class="mini-title">الانتقال الكبير</div><div class="mini-body">توزيعات المعاينة المستخدمة في الفترات هي نفسها أساس اختبارات الفرضيات.</div></div>
</div></div></section>

<section class="section section-slim"><div class="lesson-nav">
<a class="btn btn-outline" href="/ar/inference/foundations/">→ الوحدة السابقة: أسس الاستدلال</a>
<a class="btn" href="/ar/inference/hypothesis-testing/">الوحدة التالية: اختبار الفرضيات ←</a>
</div></section>
