---
layout: default
title: "الوحدة 5 — التوزيعات الشائعة"
description: "وحدة عربية في التوزيعات الاحتمالية الشائعة: برنولي وذو الحدين والبواسوني والأسي وغاما وبيتا والطبيعي وغيرها، مع دليل لاختيار التوزيع المناسب."
permalink: /ar/probability/distributions/
lang: ar
sidebar: false
learning_resource: true
translation_pair: distributions-hub
---
<section class="hero hero-section"><div class="hero-card hero-split">
<div class="hero-copy">
<div class="badge-row"><span class="badge">الاحتمالات</span><span class="badge">الوحدة 5</span><span class="badge">التوزيعات</span><span class="badge">النمذجة</span></div>
<h1>الوحدة 5 — التوزيعات الشائعة</h1>
{% include lab-noscript.html %}
<p><a href="/probability/distributions/" lang="en" dir="ltr">English version</a></p>
<p class="lead">التوزيعات الاحتمالية نماذج لعدم اليقين يمكن استخدامها مرارًا.</p>
<p class="lead">تقدّم هذه الوحدة أهم التوزيعات الاحتمالية المنفصلة والمتصلة المستخدمة في الإحصاء وتعلّم الآلة والهندسة والاقتصاد والعلوم.</p>
<p class="muted-mini">12 درسًا • نمذجة احتمالية تطبيقية • تبني على التوقع والتباين • تمهّد لقانون الأعداد الكبيرة ومبرهنة النهاية المركزية</p>
<div class="hero-actions"><a class="btn" href="#lessons">افتح الدروس</a><a class="btn btn-outline" href="/ar/probability/">قسم الاحتمالات</a><a class="btn btn-outline" href="/ar/">فهرس الدروس العربية</a></div>
<div class="hero-highlight"><div class="hero-highlight-icon" aria-hidden="true">📊</div><div><strong>لماذا تهمّ هذه الوحدة؟</strong><p>تُحل معظم مسائل الاحتمالات الواقعية باستخدام التوزيعات الاحتمالية. والتعرّف على التوزيع المناسب من أكثر المهارات قيمة في الاحتمالات والإحصاء.</p></div></div>
</div>
<div class="hero-panel"><div class="panel-card">
<h2 class="panel-title">نظرة عامة على الوحدة</h2>
<div class="mini"><div class="mini-title">الدروس</div><div class="mini-body">12 درسًا مرتّبًا</div></div>
<div class="mini"><div class="mini-title">المستوى</div><div class="mini-body">احتمالات تطبيقية</div></div>
<div class="mini"><div class="mini-title">المهارة الأساسية</div><div class="mini-body">مطابقة التوزيعات مع المواقف الواقعية</div></div>
<div class="mini"><div class="mini-title">الوحدة التالية</div><div class="mini-body">قانون الأعداد الكبيرة ومبرهنة النهاية المركزية</div></div>
</div></div>
</div></section>

<section class="section" id="esa-distribution-guide" aria-labelledby="esa-distribution-guide-heading">
  <div class="content-narrow">
    <h2 id="esa-distribution-guide-heading">اعثر على توزيع لتدرسه</h2>
    <p>ابدأ بما يقيسه متغيرك العشوائي، ثم راجع افتراضات النموذج المقترح. لا يستنتج هذا الدليل التعليمي توزيعًا من البيانات، ولا يضمن أن يناسب أي نموذج موقفًا واقعيًا.</p>
    <div class="concept-box esa-distribution-guide-card">
      <label for="esa-distribution-scenario"><strong>ما أفضل وصف لنتيجتك العشوائية؟</strong></label>
      <select id="esa-distribution-scenario" aria-controls="esa-distribution-recommendation">
        <option value="">اختر موقفًا لترى نموذجًا ممكنًا</option>
        <optgroup label="نتائج منفصلة">
          <option value="bernoulli">مشاهدة واحدة نتيجتها نجاح أو فشل</option>
          <option value="binomial">عدد النجاحات في عدد ثابت من المحاولات</option>
          <option value="geometric">رقم محاولة أول نجاح</option>
          <option value="negative-binomial">رقم محاولة النجاح رقم ⁦r⁩</option>
          <option value="poisson">عدد الأحداث ضمن فترة أو تعرّض ثابت</option>
          <option value="hypergeometric">عدد النجاحات في معاينة من دون إرجاع</option>
        </optgroup>
        <optgroup label="نتائج متصلة">
          <option value="uniform">أي قيمة في مدى منتهٍ بكثافة ثابتة</option>
          <option value="exponential">الزمن حتى الحدث التالي بمعدل ثابت</option>
          <option value="gamma">زمن انتظار موجب حتى عدة أحداث بواسون</option>
          <option value="beta">نسبة متصلة بين 0 و1 تمامًا</option>
          <option value="normal">قياس غير محدود ومتماثل على شكل جرس</option>
          <option value="lognormal">قياس موجب ضربي ملتوٍ نحو اليمين</option>
        </optgroup>
      </select>
      <div id="esa-distribution-recommendation" role="status" aria-live="polite" aria-atomic="true">
        <h3 id="esa-distribution-model">اختر موقفًا</h3>
        <p id="esa-distribution-reason">اختر موقفًا من القائمة أعلاه لترى توزيعًا مرشحًا والافتراضات التي يجب أن تقيّمها.</p>
        <p><strong>الافتراضات اللازمة:</strong> <span id="esa-distribution-assumptions">لم تُقيَّم بعد.</span></p>
        <p><strong>المعلمات والاصطلاح:</strong> <span id="esa-distribution-parameters">اختر موقفًا.</span></p>
        <p id="esa-distribution-caveat">يمكن أن تصف نماذج مختلفة نتائج متشابهة. ادرس عملية توليد البيانات والاستقلال وتصميم المعاينة والنماذج البديلة قبل الاختيار.</p>
      </div>
      <a id="esa-distribution-lesson-link" class="btn btn-outline" href="#" hidden>افتح الدرس المناسب</a>
    </div>
  </div>
</section>
<style>
  #esa-distribution-guide .esa-distribution-guide-card{min-width:0;max-width:100%;overflow-wrap:anywhere}
  #esa-distribution-guide label{display:block;margin-bottom:8px}
  #esa-distribution-scenario{display:block;width:100%;max-width:100%;min-width:0;box-sizing:border-box;
    background:var(--surface);color:var(--text);border:1px solid var(--border-strong);
    border-radius:8px;padding:12px;font:inherit}
  #esa-distribution-scenario:focus-visible,#esa-distribution-lesson-link:focus-visible{outline:2px solid var(--accent);outline-offset:2px}
  #esa-distribution-recommendation{min-width:0;margin:16px 0;overflow-wrap:anywhere}
  #esa-distribution-guide #esa-distribution-model{margin:0 0 8px}
  #esa-distribution-guide [hidden]{display:none!important}
</style>

<section class="section" id="lessons">
<div class="section-head"><h2>الدروس</h2><p>تتكرر هذه التوزيعات في الاحتمالات والاستدلال الإحصائي وتعلّم الآلة وبحوث العمليات وتحليل البيانات التطبيقي.</p></div>
<h3>التوزيعات المنفصلة</h3>
<div class="grid grid-2">
<div class="card lesson-card lesson-block-card">
<h3><a href="/ar/probability/distributions/bernoulli-distribution/">توزيع برنولي</a></h3>
<p>نمذج محاولة واحدة نتيجتها نجاح أو فشل، وهي أساس نماذج احتمالية كثيرة.</p>
<div class="lesson-card-tags"><span class="pill">برنولي</span><span class="pill">ثنائي</span><span class="pill">النجاح</span></div>
<a class="btn btn-outline" href="/ar/probability/distributions/bernoulli-distribution/">افتح الدرس</a>
</div>
<div class="card lesson-card lesson-block-card">
<h3><a href="/ar/probability/distributions/binomial-distribution/">التوزيع ذو الحدين</a></h3>
<p>احسب عدد النجاحات في عدد ثابت من محاولات برنولي المستقلة.</p>
<div class="lesson-card-tags"><span class="pill">ذو الحدين</span><span class="pill">العدد</span><span class="pill">المحاولات</span></div>
<a class="btn btn-outline" href="/ar/probability/distributions/binomial-distribution/">افتح الدرس</a>
</div>
<div class="card lesson-card lesson-block-card">
<h3><a href="/ar/probability/distributions/geometric-distribution/">التوزيع الهندسي</a></h3>
<p>نمذج زمن الانتظار حتى أول نجاح.</p>
<div class="lesson-card-tags"><span class="pill">الهندسي</span><span class="pill">زمن الانتظار</span><span class="pill">انعدام الذاكرة</span></div>
<a class="btn btn-outline" href="/ar/probability/distributions/geometric-distribution/">افتح الدرس</a>
</div>
<div class="card lesson-card lesson-block-card">
<h3><a href="/ar/probability/distributions/negative-binomial-distribution/">التوزيع السالب ذو الحدين</a></h3>
<p>عمّم زمن الانتظار الهندسي إلى عدد من النجاحات.</p>
<div class="lesson-card-tags"><span class="pill">السالب ذو الحدين</span><span class="pill">زمن الانتظار</span><span class="pill">النجاح</span></div>
<a class="btn btn-outline" href="/ar/probability/distributions/negative-binomial-distribution/">افتح الدرس</a>
</div>
<div class="card lesson-card lesson-block-card">
<h3><a href="/ar/probability/distributions/poisson-distribution/">التوزيع البواسوني</a></h3>
<p>نمذج أعداد الأحداث التي تقع عشوائيًا في الزمن أو المسافة أو المساحة أو الحجم.</p>
<div class="lesson-card-tags"><span class="pill">البواسوني</span><span class="pill">العدد</span><span class="pill">المعدل</span></div>
<a class="btn btn-outline" href="/ar/probability/distributions/poisson-distribution/">افتح الدرس</a>
</div>
<div class="card lesson-card lesson-block-card">
<h3><a href="/ar/probability/distributions/hypergeometric-distribution/">التوزيع فوق الهندسي</a></h3>
<p>نمذج المعاينة من دون إرجاع، وقارنها بنموذج ذي الحدين.</p>
<div class="lesson-card-tags"><span class="pill">فوق الهندسي</span><span class="pill">المعاينة</span><span class="pill">من دون إرجاع</span></div>
<a class="btn btn-outline" href="/ar/probability/distributions/hypergeometric-distribution/">افتح الدرس</a>
</div>
</div>
<h3>التوزيعات المتصلة</h3>
<div class="grid grid-2">
<div class="card lesson-card lesson-block-card">
<h3><a href="/ar/probability/distributions/uniform-distribution/">التوزيع المنتظم</a></h3>
<p>نمذج المواقف التي تكون فيها الكثافة متساوية على فترة كاملة.</p>
<div class="lesson-card-tags"><span class="pill">المنتظم</span><span class="pill">كثافة متساوية</span><span class="pill">متصل</span></div>
<a class="btn btn-outline" href="/ar/probability/distributions/uniform-distribution/">افتح الدرس</a>
</div>
<div class="card lesson-card lesson-block-card">
<h3><a href="/ar/probability/distributions/exponential-distribution/">التوزيع الأسي</a></h3>
<p>نمذج أزمنة الانتظار بين الأحداث، واستكشف خاصية انعدام الذاكرة.</p>
<div class="lesson-card-tags"><span class="pill">الأسي</span><span class="pill">زمن الانتظار</span><span class="pill">انعدام الذاكرة</span></div>
<a class="btn btn-outline" href="/ar/probability/distributions/exponential-distribution/">افتح الدرس</a>
</div>
<div class="card lesson-card lesson-block-card">
<h3><a href="/ar/probability/distributions/gamma-distribution/">توزيع غاما</a></h3>
<p>وسّع النماذج الأسية إلى عائلة مرنة من توزيعات زمن الانتظار.</p>
<div class="lesson-card-tags"><span class="pill">غاما</span><span class="pill">مرن</span><span class="pill">زمن الانتظار</span></div>
<a class="btn btn-outline" href="/ar/probability/distributions/gamma-distribution/">افتح الدرس</a>
</div>
<div class="card lesson-card lesson-block-card">
<h3><a href="/ar/probability/distributions/beta-distribution/">توزيع بيتا</a></h3>
<p>نمذج الاحتمالات نفسها، وابنِ أساسًا للإحصاء البايزي.</p>
<div class="lesson-card-tags"><span class="pill">بيتا</span><span class="pill">الاحتمالات</span><span class="pill">بايزي</span></div>
<a class="btn btn-outline" href="/ar/probability/distributions/beta-distribution/">افتح الدرس</a>
</div>
<div class="card lesson-card lesson-block-card">
<h3><a href="/ar/probability/distributions/normal-distribution/">التوزيع الطبيعي</a></h3>
<p>ادرس أهم توزيع في الإحصاء، ومعه التوحيد المعياري والتقريب.</p>
<div class="lesson-card-tags"><span class="pill">الطبيعي</span><span class="pill">غاوسي</span><span class="pill">التوحيد المعياري</span></div>
<a class="btn btn-outline" href="/ar/probability/distributions/normal-distribution/">افتح الدرس</a>
</div>
<div class="card lesson-card lesson-block-card">
<h3><a href="/ar/probability/distributions/lognormal-distribution/">التوزيع اللوغاريتمي الطبيعي</a></h3>
<p>نمذج الكميات الموجبة الالتواء الناتجة عن عمليات ضربية.</p>
<div class="lesson-card-tags"><span class="pill">اللوغاريتمي الطبيعي</span><span class="pill">ملتوٍ</span><span class="pill">النمو</span></div>
<a class="btn btn-outline" href="/ar/probability/distributions/lognormal-distribution/">افتح الدرس</a>
</div>
</div>
</section>

<section class="section section-slim"><div class="callout"><div class="callout-copy">
<h2>موقع هذه الوحدة في الاحتمالات</h2>
<p>طوّرت الوحدات السابقة أدوات الاحتمالات. وتقدّم هذه الوحدة النماذج الاحتمالية التي تتكرر في الإحصاء التطبيقي والتحليل العلمي.</p>
<div class="table-wrap"><table>
<caption>عائلات التوزيعات واستخدامها المعتاد</caption>
<thead><tr><th scope="col">عائلة التوزيع</th><th scope="col">الاستخدام المعتاد</th></tr></thead>
<tbody>
<tr><td>برنولي / ذو الحدين</td><td>النجاح والفشل</td></tr>
<tr><td>الهندسي / السالب ذو الحدين</td><td>أزمنة الانتظار حتى النجاح</td></tr>
<tr><td>البواسوني</td><td>أعداد الأحداث</td></tr>
<tr><td>المنتظم</td><td>كثافة متساوية</td></tr>
<tr><td>الأسي / غاما</td><td>أزمنة انتظار متصلة</td></tr>
<tr><td>بيتا</td><td>نمذجة الاحتمالات</td></tr>
<tr><td>الطبيعي</td><td>التباين الطبيعي والاستدلال</td></tr>
<tr><td>اللوغاريتمي الطبيعي</td><td>عمليات النمو الضربية</td></tr>
</tbody>
</table></div>
</div></div></section>

<section class="section section-slim"><div class="callout"><div class="callout-copy">
<h2>هدف هذه الوحدة</h2>
<ul class="bullets">
<li>التعرّف على التوزيعات الاحتمالية الشائعة من السياق</li>
<li>تفسير المعلمات تفسيرًا صحيحًا</li>
<li>فهم عائلات التوزيعات المنفصلة والمتصلة</li>
<li>حساب الاحتمالات باستخدام دوال الكتلة والكثافة والتوزيع التراكمي</li>
<li>فهم العلاقات بين التوزيعات</li>
<li>التعرّف على أنماط التقريب بين النماذج</li>
<li>الاستعداد لقانون الأعداد الكبيرة ومبرهنة النهاية المركزية</li>
</ul>
</div>
<div class="callout-side">
<div class="mini"><div class="mini-title">الوحدة التالية</div><div class="mini-body">تابع إلى <strong>قانون الأعداد الكبيرة ومبرهنة النهاية المركزية</strong></div></div>
<div class="mini"><div class="mini-title">الفكرة الجوهرية</div><div class="mini-body">التوزيعات نماذج رياضية لعدم اليقين يمكن استخدامها مرارًا.</div></div>
<div class="mini"><div class="mini-title">الانتقال الكبير</div><div class="mini-body">تصبح هذه النماذج لبنات الاستدلال.</div></div>
</div></div></section>

<section class="section" id="self-check" aria-labelledby="esa-dist-check-heading">
  <div class="content-narrow esa-self-check" id="esa-dist-check" data-self-check>
    <h2 id="esa-dist-check-heading">اختبر فهمك: التوزيعات الشائعة</h2>
    <p>ستة أسئلة عن دروس هذه الوحدة. تحصل بعد كل إجابة على شرح، وعلى رابط الدرس لمراجعته. لا تُحفظ الإجابات ولا تُرسل.</p>
    <fieldset data-answer="b" data-lesson="/ar/probability/distributions/binomial-distribution/" data-title="التوزيع ذو الحدين (Binomial Distribution)">
      <legend>1. أي هذه الأعداد يتبع التوزيع ذا الحدين؟</legend>
      <label><input type="radio" name="esa-dist-check-1" value="a" data-why="تُسحب الأوراق من دون إرجاع، فالسحوبات غير مستقلة. وهذا العدد يتبع التوزيع فوق الهندسي."> <span>عدد الآسات بين 5 أوراق مسحوبة من رزمة واحدة.</span></label>
      <label><input type="radio" name="esa-dist-check-1" value="b" data-why="عدد المحاولات ثابت، والمحاولات مستقلة، والاحتمال نفسه في كل مرة."> <span>عدد القطع المعيبة بين 20 قطعة، إذا كانت كل قطعة معيبة باستقلال وباحتمال 0.05.</span></label>
      <label><input type="radio" name="esa-dist-check-1" value="c" data-why="عدد المحاولات هنا غير ثابت. وهذا العدد يتبع التوزيع الهندسي."> <span>عدد رميات قطعة نقد حتى ظهور أول صورة.</span></label>
      <p class="esa-check-feedback" role="status" aria-live="polite"></p>
    </fieldset>
    <fieldset data-answer="c" data-lesson="/ar/probability/distributions/hypergeometric-distribution/" data-title="التوزيع فوق الهندسي (Hypergeometric Distribution)">
      <legend>2. في صندوق 10 مصابيح، منها 4 معيبة. تأخذ مصباحين من دون إرجاع. ما احتمال أن يكون كلاهما معيبًا؟</legend>
      <label><input type="radio" name="esa-dist-check-2" value="a" data-why="هذا هو ⁦0.4 × 0.4⁩، ويصح فقط إذا أعدت المصباح الأول."> <span>0.16</span></label>
      <label><input type="radio" name="esa-dist-check-2" value="b" data-why="هذا احتمال أن يكون مصباح واحد بعينه معيبًا."> <span>0.40</span></label>
      <label><input type="radio" name="esa-dist-check-2" value="c" data-why="⁦4/10 × 3/9 = 12/90 = 0.133⁩. فبعد المصباح المعيب الأول تبقى 3 مصابيح معيبة من 9."> <span>0.133</span></label>
      <p class="esa-check-feedback" role="status" aria-live="polite"></p>
    </fieldset>
    <fieldset data-answer="a" data-lesson="/ar/probability/distributions/geometric-distribution/" data-title="التوزيع الهندسي (Geometric Distribution)">
      <legend>3. ترمي قطعة نقد متوازنة حتى ظهور أول صورة. كانت الرميات العشر الأولى كلها كتابة. كم رمية إضافية تتوقع؟</legend>
      <label><input type="radio" name="esa-dist-check-3" value="a" data-why="الرميات مستقلة، فلا أثر للماضي. ومتوسط التوزيع الهندسي ⁦1/p = 2⁩."> <span>2</span></label>
      <label><input type="radio" name="esa-dist-check-3" value="b" data-why="لا ذاكرة لقطعة النقد. وما زال احتمال الصورة 0.5."> <span>أقل من 2، لأن الصورة تأخرت.</span></label>
      <label><input type="radio" name="esa-dist-check-3" value="c" data-why="هذا هو العدد الكلي المتوقع مع الرميات العشر التي تمت. والسؤال عن الرميات الإضافية."> <span>12</span></label>
      <p class="esa-check-feedback" role="status" aria-live="polite"></p>
    </fieldset>
    <fieldset data-answer="c" data-lesson="/ar/probability/distributions/poisson-distribution/" data-title="التوزيع البواسوني (Poisson Distribution)">
      <legend>4. تصل المكالمات وفق عملية بواسون بمتوسط 3 في الساعة. ما احتمال ألا تصل أي مكالمة في ساعة؟</legend>
      <label><input type="radio" name="esa-dist-check-4" value="a" data-why="هذا احتمال مكالمة واحدة بالضبط، ⁦3e⁻³⁩."> <span>0.149</span></label>
      <label><input type="radio" name="esa-dist-check-4" value="b" data-why="لا يستبعد المتوسط القيم الأخرى. فقد تمر أي ساعة بلا مكالمات."> <span>0، لأن المتوسط 3.</span></label>
      <label><input type="radio" name="esa-dist-check-4" value="c" data-why="⁦P(X = 0) = e⁻³ = 0.050⁩، أي نحو ساعة من كل عشرين."> <span>0.050</span></label>
      <p class="esa-check-feedback" role="status" aria-live="polite"></p>
    </fieldset>
    <fieldset data-answer="b" data-lesson="/ar/probability/distributions/exponential-distribution/" data-title="التوزيع الأسي (Exponential Distribution)">
      <legend>5. زمن انتظار الحافلة أسي بمتوسط 10 دقائق. وقد انتظرت 10 دقائق. ما احتمال أن تنتظر 10 دقائق أخرى على الأقل؟</legend>
      <label><input type="radio" name="esa-dist-check-5" value="a" data-why="هذا احتمال الانتظار أكثر من 20 دقيقة محسوبًا من البداية: ⁦e⁻² = 0.135⁩."> <span>0.135</span></label>
      <label><input type="radio" name="esa-dist-check-5" value="b" data-why="لا ذاكرة للتوزيع الأسي، فالإجابة هي نفسها كما في البداية: ⁦e⁻¹ = 0.368⁩."> <span>0.368</span></label>
      <label><input type="radio" name="esa-dist-check-5" value="c" data-why="المتوسط ليس الوسيط. فالأزمنة الأطول من المتوسط ⁦36.8%⁩ فقط."> <span>0.5</span></label>
      <p class="esa-check-feedback" role="status" aria-live="polite"></p>
    </fieldset>
    <fieldset data-answer="a" data-lesson="/ar/probability/distributions/lognormal-distribution/" data-title="التوزيع اللوغاريتمي الطبيعي (Lognormal Distribution)">
      <legend>6. يتبع لوغاريتم X التوزيع الطبيعي بمتوسط 0 وانحراف معياري 1. أي عبارة عن X صحيحة؟</legend>
      <label><input type="radio" name="esa-dist-check-6" value="a" data-why="الوسيط ⁦e⁰ = 1⁩. ويرفع الذيل الأيمن الطويل المتوسط إلى ⁦e^(0 + 1/2) = 1.65⁩."> <span>وسيطه 1، ومتوسطه أكبر، نحو 1.65.</span></label>
      <label><input type="radio" name="esa-dist-check-6" value="b" data-why="القيمة ⁦e⁰⁩ هي الوسيط. ولا يعطي عكسُ تحويل متوسط اللوغاريتم متوسطَ X."> <span>متوسطه ⁦e⁰ = 1⁩.</span></label>
      <label><input type="radio" name="esa-dist-check-6" value="c" data-why="اللوغاريتم هو السالب في نصف الحالات. أما X نفسه فموجب دائمًا، وهو في هذه الحالات أصغر من 1."> <span>يكون سالبًا في نصف الحالات.</span></label>
      <p class="esa-check-feedback" role="status" aria-live="polite"></p>
    </fieldset>
    <p class="esa-check-score" role="status" aria-live="polite"></p>
    <button type="button" class="btn btn-outline esa-check-reset">ابدأ من جديد</button>
    <noscript><p class="esa-noscript" role="note">يحتاج التصحيح إلى JavaScript. الإجابات الصحيحة: 1: الخيار الثاني؛ 2: الخيار الثالث؛ 3: الخيار الأول؛ 4: الخيار الثالث؛ 5: الخيار الثاني؛ 6: الخيار الأول.</p></noscript>
  </div>
</section>
<script src="/js/self-check.js" defer></script>

<section class="section section-slim"><div class="lesson-nav">
<a class="btn btn-outline" href="/ar/probability/expectation-variance/">→ الوحدة السابقة: التوقع والتباين</a>
<a class="btn" href="/ar/probability/lln-clt/">الوحدة التالية: قانون الأعداد الكبيرة ومبرهنة النهاية المركزية ←</a>
</div></section>

<script>
(function () {
  const selector = document.getElementById("esa-distribution-scenario");
  const title = document.getElementById("esa-distribution-model");
  const reason = document.getElementById("esa-distribution-reason");
  const assumptions = document.getElementById("esa-distribution-assumptions");
  const parameters = document.getElementById("esa-distribution-parameters");
  const caveat = document.getElementById("esa-distribution-caveat");
  const link = document.getElementById("esa-distribution-lesson-link");
  if (!selector || !title || !reason || !assumptions || !parameters || !caveat || !link) return;
  const published = new Set(
    Array.from(document.querySelectorAll("#lessons .lesson-card h3 a[href]"),
      a => a.getAttribute("href"))
      .filter(url => typeof url === "string" &&
        /^\/ar\/probability\/distributions\/[a-z0-9-]+\/$/.test(url))
  );
  const models = Object.freeze({
    "bernoulli": {name:"توزيع برنولي",path:"/ar/probability/distributions/bernoulli-distribution/",
      why:"محاولة ثنائية واحدة تُرمَّز 1 للنجاح و0 للفشل.",
      assumptions:"نتيجتان فقط لمحاولة واحدة؛ حدّد أيهما النجاح. ولا يلزم أن تكون المشاهدات المتكررة مستقلة كي تتبع كل منها توزيع برنولي.",
      parameters:"\u2066p\u2069 هو احتمال النجاح، حيث \u20660 ≤ p ≤ 1\u2069.",
      caution:"إذا كنت تعدّ النجاحات عبر عدة محاولات، فانظر في توزيع ذي الحدين أو توزيع بواسون–ذي الحدين."},
    "binomial": {name:"التوزيع ذو الحدين",path:"/ar/probability/distributions/binomial-distribution/",
      why:"يعدّ النجاحات في عدد ثابت من المحاولات الثنائية.",
      assumptions:"عدد محاولات \u2066n\u2069 محدد مسبقًا؛ ونتائج برنولي مستقلة؛ واحتمال النجاح \u2066p\u2069 نفسه في كل محاولة.",
      parameters:"\u2066n\u2069 عدد المحاولات (صحيح موجب)، و\u2066p\u2069 احتمال النجاح المشترك، حيث \u20660 ≤ p ≤ 1\u2069.",
      caution:"قد تناسب المعاينة من دون إرجاع التوزيع فوق الهندسي؛ كما أن اختلاف احتمالات النجاح أو وجود الاعتماد يبطل عمومًا دالة كتلة ذي الحدين."},
    "geometric": {name:"التوزيع الهندسي",path:"/ar/probability/distributions/geometric-distribution/",
      why:"يعدّ رقم المحاولة التي يقع فيها أول نجاح.",
      assumptions:"محاولات ثنائية مستقلة باحتمال ثابت \u2066p > 0\u2069، تستمر حتى أول نجاح.",
      parameters:"\u2066p\u2069 احتمال النجاح في كل محاولة؛ ويعدّ \u2066X ∈ {1, 2, 3, …}\u2069 المحاولات ومنها المحاولة الناجحة.",
      caution:"يعدّ اصطلاح آخر حالات الفشل قبل أول نجاح ويبدأ من الصفر. ويستخدم هذا الدرس اصطلاح عدد المحاولات."},
    "negative-binomial": {name:"التوزيع السالب ذو الحدين",path:"/ar/probability/distributions/negative-binomial-distribution/",
      why:"يعدّ المحاولات اللازمة للوصول إلى النجاح رقم \u2066r\u2069.",
      assumptions:"محاولات ثنائية مستقلة باحتمال نجاح ثابت \u2066p > 0\u2069، تستمر حتى \u2066r\u2069 من النجاحات.",
      parameters:"\u2066r\u2069 عدد النجاحات المطلوب (صحيح موجب)، و\u2066p\u2069 احتمال النجاح في كل محاولة؛ ويعدّ \u2066X ≥ r\u2069 المحاولات ومنها محاولة النجاح رقم \u2066r\u2069.",
      caution:"تعدّ بعض المصادر حالات الفشل قبل \u2066r\u2069 من النجاحات، بينما يستخدم هذا الدرس عدد المحاولات. وقد تستخدم نماذج انحدار العدّ صيغة أخرى للمعلمات."},
    "poisson": {name:"التوزيع البواسوني",path:"/ar/probability/distributions/poisson-distribution/",
      why:"يعدّ الأحداث ضمن فترة أو مساحة أو تعرّض محدد.",
      assumptions:"يتطلب التفسير بعملية بواسون استقلال الأعداد في الفترات المنفصلة ومعدل أحداث ثابتًا؛ ولا تتجمع الأحداث أكثر مما يسمح به النموذج.",
      parameters:"\u2066λ ≥ 0\u2069 هو عدد الأحداث المتوقع في التعرّض المذكور؛ والقيم الممكنة هي \u2066X = 0, 1, 2, …\u2069.",
      caution:"قد يتطلب فرط التشتت أو الاعتماد الزمني أو تغير الشدة نموذج عدّ آخر. حدّد التعرّض دائمًا."},
    "hypergeometric": {name:"التوزيع فوق الهندسي",path:"/ar/probability/distributions/hypergeometric-distribution/",
      why:"يعدّ النجاحات المختارة في سحب ثابت الحجم من دون إرجاع من مجتمع منتهٍ.",
      assumptions:"يحتوي المجتمع المنتهي على \u2066N\u2069 عنصرًا، منها \u2066K\u2069 نجاحًا، وتُسحب عيّنة عشوائية بسيطة من \u2066n\u2069 عنصرًا من دون إرجاع.",
      parameters:"\u2066N\u2069 حجم المجتمع، و\u2066K\u2069 عدد النجاحات فيه، و\u2066n\u2069 عدد السحوبات، و\u2066X\u2069 عدد النجاحات في السحب.",
      caution:"من دون إرجاع تكون السحوبات غير مستقلة. ومع الإرجاع وثبات \u2066p\u2069 قد يكون توزيع ذي الحدين هو المناسب."},
    "uniform": {name:"التوزيع المنتظم المتصل",path:"/ar/probability/distributions/uniform-distribution/",
      why:"ينمذج قيمًا كثافتها الاحتمالية ثابتة على فترة محدودة.",
      assumptions:"النتيجة متصلة، وكثافتها ثابتة بين حدّين منتهيين \u2066a\u2069 و\u2066b\u2069.",
      parameters:"\u2066a < b\u2069؛ والمجال \u2066[a, b]\u2069؛ والكثافة داخل الفترة \u20661/(b − a)\u2069.",
      caution:"تساوي الكثافة لا يعني أن لكل قيمة مفردة احتمالًا موجبًا. واحتمال كل من الحدّين صفر في النماذج المتصلة."},
    "exponential": {name:"التوزيع الأسي",path:"/ar/probability/distributions/exponential-distribution/",
      why:"ينمذج زمن انتظار موجبًا حتى الحدث التالي في عملية بواسون متجانسة.",
      assumptions:"زمن انتظار متصل بمعدل ثابت، وخاصية انعدام الذاكرة مناسبة.",
      parameters:"\u2066λ > 0\u2069 هو معدل الأحداث؛ ومتوسط زمن الانتظار \u20661/λ\u2069.",
      caution:"يستدعي المعدل غير الثابت أو الشدة المتغيرة مع الزمن نماذج أخرى."},
    "gamma": {name:"توزيع غاما",path:"/ar/probability/distributions/gamma-distribution/",
      why:"ينمذج زمن انتظار موجبًا حتى تراكم عدد من الأحداث؛ وتعطي قيم الشكل الصحيحة أزمنة انتظار إرلنغ.",
      assumptions:"من المعقول أن تتبع النتيجة الموجبة شكل غاما؛ ويفترض انتظار عدة أحداث بواسون أيضًا الاستقلال والتجانس.",
      parameters:"\u2066α > 0\u2069 معلمة الشكل، و\u2066λ > 0\u2069 هي المعدل (لا المقياس)؛ والمتوسط \u2066α/λ\u2069. ويكون تفسير انتظار الأحداث مباشرًا عندما تكون \u2066α\u2069 عددًا صحيحًا.",
      caution:"معلمة المقياس البديلة هي \u2066θ = 1/λ\u2069؛ تحقق هل يستخدم المصدر المعدل أم المقياس قبل مقارنة الصيغ."},
    "beta": {name:"توزيع بيتا",path:"/ar/probability/distributions/beta-distribution/",
      why:"ينمذج نسبة أو احتمالًا متصلًا على الفترة من 0 إلى 1.",
      assumptions:"الكمية متصلة التوزيع بين 0 و1 (من دون كتل احتمالية عند 0 أو 1 تمامًا عادةً).",
      parameters:"\u2066α > 0\u2069 و\u2066β > 0\u2069 هما معلمتا الشكل.",
      caution:"قد تحتاج القيم المشاهدة التي تساوي 0 أو 1 تمامًا، أو الأعداد الفئوية المتكررة، أو النسب ذات المقامات المختلفة إلى نموذج آخر."},
    "normal": {name:"التوزيع الطبيعي",path:"/ar/probability/distributions/normal-distribution/",
      why:"ينمذج تباينًا متماثلًا تقريبًا على شكل جرس على خط الأعداد الحقيقية كله.",
      assumptions:"نموذج متصل متماثل غير محدود معقول؛ وينبغي فحص القياسات أو الأخطاء بحثًا عن الالتواء والقيم الشاذة والذيول السالبة غير المناسبة.",
      parameters:"\u2066μ\u2069 هو المتوسط؛ و\u2066σ > 0\u2069 هو الانحراف المعياري.",
      caution:"الطبيعية افتراض ينبغي تقييمه، لا نتيجة لكون المتغير المقيس متصلًا."},
    "lognormal": {name:"التوزيع اللوغاريتمي الطبيعي",path:"/ar/probability/distributions/lognormal-distribution/",
      why:"ينمذج كميات موجبة ذات التواء نحو اليمين وتباين ضربي.",
      assumptions:"القياس موجب تمامًا، ولوغاريتمه يتبع التوزيع الطبيعي تقريبًا.",
      parameters:"يتبع \u2066log(X)\u2069 التوزيع \u2066Normal(μ, σ²)\u2069 مع \u2066σ > 0\u2069؛ وتشير \u2066μ\u2069 و\u2066σ\u2069 إلى الموقع والتشتت على مقياس اللوغاريتم.",
      caution:"يمكن أن تبطل الأصفار أو القيم السالبة أو الذيول الموجبة الثقيلة جدًا نموذجًا لوغاريتميًا طبيعيًا بسيطًا."}
  });
  function render() {
    const model = Object.prototype.hasOwnProperty.call(models,selector.value)
      ? models[selector.value] : null;
    if (!model || !published.has(model.path)) {
      title.textContent = "اختر موقفًا";
      reason.textContent = "اختر موقفًا من القائمة أعلاه لترى توزيعًا مرشحًا والافتراضات التي يجب أن تقيّمها.";
      assumptions.textContent = "لم تُقيَّم بعد.";
      parameters.textContent = "اختر موقفًا.";
      caveat.textContent = "يمكن أن تصف نماذج مختلفة نتائج متشابهة. ادرس عملية توليد البيانات والاستقلال وتصميم المعاينة والنماذج البديلة قبل الاختيار.";
      link.hidden = true;
      link.removeAttribute("href");
      return;
    }
    title.textContent = model.name;
    reason.textContent = model.why;
    assumptions.textContent = model.assumptions;
    parameters.textContent = model.parameters;
    caveat.textContent = model.caution + "  هذا اقتراح مرشح، لا اختيار نموذج مُتحقَّق منه.";
    link.href = model.path;
    link.textContent = "اقرأ درس " + model.name;
    link.hidden = false;
  }
  selector.addEventListener("change",render);
  selector.addEventListener("input",render);
  render();
})();
</script>
