---
layout: default
title: "النتائج المتساوية الاحتمال وفكرة العدّ"
description: "متى يصح حساب الاحتمال بالعدّ؟ صيغة الاحتمال الكلاسيكية، ومثال حجري النرد، ومختبر تفاعلي يقارن 36 زوجًا مع 11 مجموعًا."
permalink: /ar/probability/basics/equally-likely-and-counting-intuition/
lang: ar
sidebar: false
learning_resource: true
translation_pair: basics-equally-likely-and-counting-intuition
---

<section class="hero hero-section">

  <div class="hero-card">

    <div class="badge-row">
      <span class="badge">الاحتمالات</span>
      <span class="badge">الوحدة 1</span>
      <span class="badge">الأساسيات</span>
      <span class="badge">العدّ</span>
    </div>

    <h1>النتائج المتساوية الاحتمال وفكرة العدّ</h1>

    {% include lab-noscript.html %}

    <p><a href="/probability/basics/equally-likely-and-counting-intuition/" lang="en" dir="ltr">English version</a></p>

    <p class="lead">يمكن حل كثير من مسائل الاحتمالات بالعدّ.</p>

    <p class="lead">عندما تكون كل النتائج متساوية الاحتمال، يصبح حساب الاحتمال مقارنة بين عدد النتائج الملائمة والعدد الكلي للنتائج الممكنة.</p>

    <div class="hero-actions">
      <a class="btn" href="/ar/probability/basics/union-intersection-and-venn-thinking/">→ الدرس السابق: الاتحاد والتقاطع ومخططات فن</a>
      <a class="btn btn-outline" href="/ar/probability/basics/independence-vs-disjointness/">التالي: الاستقلال والتنافي ←</a>
    </div>

  </div>

</section>

<section>

  <div class="content-narrow">

    <h2>لماذا يهمّ العدّ؟</h2>

    <p>تبدأ حسابات احتمالية كثيرة بسؤال بسيط:</p>

    <div class="example-box">

      <p>كم عدد النتائج الممكنة؟</p>
    </div>

    <p>بعد معرفة عدد النتائج الممكنة وعدد النتائج الملائمة، يصبح حساب الاحتمال غالبًا سهلًا.</p>

    <div class="concept-box">

      <strong>الفكرة الأساسية:</strong>

      <p>عندما تكون النتائج متساوية الاحتمال يكون حساب الاحتمال مسألة عدّ.</p>

    </div>

    <h2>ماذا تعني «متساوية الاحتمال»؟</h2>

    <p>تكون النتائج <strong>متساوية الاحتمال</strong> عندما يكون لكل نتيجة احتمال الوقوع نفسه.</p>

    <p>لا تُفضَّل أي نتيجة على غيرها.</p>

    <div class="example-box">

      <p>قطعة نقود متوازنة</p>

      <p>حجر نرد متوازن ذو ستة أوجه</p>

      <p>مجموعة ورق لعب مخلوطة جيدًا</p>

    </div>

    <p>هذه أمثلة شائعة على النتائج المتساوية الاحتمال.</p>

    <h2>صيغة الاحتمال الكلاسيكية</h2>

    <p>عندما تكون النتائج متساوية الاحتمال، يمكن حساب الاحتمال بصيغة بسيطة.</p>

    
    <div class="esa-math-ltr" dir="ltr">
    \[
    P(A)=\frac{\#A}{\#S}
    \]
    </div>

    <p>تُعرف هذه الصيغة بالتعريف الكلاسيكي للاحتمال. هنا <span dir="ltr" style="white-space:nowrap">#A</span> عدد النتائج الملائمة، و<span dir="ltr" style="white-space:nowrap">#S</span> عدد كل النتائج المتساوية الاحتمال.</p>

    <h2>مثال: رمي حجر نرد</h2>

    <p>لنفترض أننا رمينا حجر نرد متوازنًا ذا ستة أوجه.</p>

    <div class="example-box">

      <p>فضاء العيّنة:</p>

      <p><span dir="ltr" style="white-space:nowrap">S = {1,2,3,4,5,6}</span></p>

    </div>

    <p>ما احتمال ظهور العدد 4؟</p>

    <p>لدينا:</p>

    <ul class="bullets">

      <li>1 نتيجة ملائمة</li>

      <li>6 نتائج في المجموع</li>

    </ul>

    <p>إذن:</p>

    
    <div class="esa-math-ltr" dir="ltr">
    \[
    P(\{4\})=\frac16
    \]
    </div>

    <h2>مثال: ظهور عدد زوجي</h2>

    <p>الحدث:</p>

    <div class="example-box">

      <p><span dir="ltr" style="white-space:nowrap">E = {2,4,6}</span></p>

    </div>

    <p>يحتوي على:</p>

    <ul class="bullets">

      <li>3 نتائج ملائمة</li>

      <li>6 نتائج في المجموع</li>

    </ul>

    <p>إذن:</p>

    
    <div class="esa-math-ltr" dir="ltr">
    \[
    P(E)=\frac36=\frac12
    \]
    </div>

    <h2>مثال: سحب ورقة لعب</h2>

    <p>تحتوي مجموعة ورق اللعب القياسية على 52 ورقة.</p>

    <p>وفيها 4 أوراق آس.</p>

    <p>إذن:</p>

    
    <div class="esa-math-ltr" dir="ltr">
    \[
    P(A)=\frac4{52}=\frac1{13}
    \]
    </div>

    <p>يعطينا العدّ الجواب مباشرة.</p>

    <h2>التفكير في النتائج الملائمة</h2>

    <p>أهم خطوة غالبًا هي تحديد النتائج التي تحقق الحدث.</p>

    <p>تُسمى هذه النتائج النتائج الملائمة.</p>

    <div class="example-box">

      <p>الحدث:</p>

      <p>ظهور عدد أكبر من 4.</p>

    </div>

    <p>النتائج الملائمة:</p>

    <div class="example-box">

      <p><span dir="ltr" style="white-space:nowrap">{5,6}</span></p>

    </div>

    <p>بعد تحديد النتائج الملائمة يصبح العدّ سهلًا.</p>

    <h2>لماذا تنجح هذه الصيغة؟</h2>

    <p>إذا كانت كل النتائج متساوية الاحتمال، تحصل كل نتيجة على حصة متساوية من الاحتمال الكلي.</p>

    <p>بما أن احتمال فضاء العيّنة 1، يتوزع الاحتمال بالتساوي على النتائج.</p>

    <p>يخبرنا عدد النتائج الملائمة بمقدار الاحتمال الذي يخص الحدث.</p>

    <h2>عندما لا يكفي العدّ</h2>

    <p>تنطبق صيغة العدّ فقط عندما تكون النتائج متساوية الاحتمال.</p>

    <div class="example-box">

      <p>حجر نرد متوازن ← نتائج متساوية الاحتمال</p>

      <p>حجر نرد غير متوازن ← قد لا تكون النتائج متساوية الاحتمال</p>

    </div>

    <p>عندما لا تتساوى الاحتمالات لا يمكن تحديدها بالعدّ وحده.</p>

    <h2>حجرا نرد: أي النتائج متساوية الاحتمال؟</h2>

    <p>ارمِ حجري نرد متوازنين واجمع العددين. يمكن أن يكون المجموع 2 أو 3 أو … أو 12، أي 11 قيمة ممكنة. قد نظن أن احتمال كل مجموع 1/11. وهذا خطأ.</p>

    <p>النتائج المتساوية الاحتمال هي الأزواج المرتبة، وعددها <span dir="ltr" style="white-space:nowrap">6 × 6 = 36</span>. يختلف الزوج <span dir="ltr" style="white-space:nowrap">(1, 6)</span> عن الزوج <span dir="ltr" style="white-space:nowrap">(6, 1)</span>، لأن الحجرين شيئان منفصلان، حتى إن كانا متشابهين في الشكل.</p>

    <div class="example-box">

      <p>المجموع 2: الزوج <span dir="ltr" style="white-space:nowrap">(1, 1)</span> فقط، إذن <span dir="ltr" style="white-space:nowrap">1/36 ≈ 2.8%</span></p>

      <p>المجموع 7: <span dir="ltr" style="white-space:nowrap">(1, 6)</span> و<span dir="ltr" style="white-space:nowrap">(2, 5)</span> و<span dir="ltr" style="white-space:nowrap">(3, 4)</span> و<span dir="ltr" style="white-space:nowrap">(4, 3)</span> و<span dir="ltr" style="white-space:nowrap">(5, 2)</span> و<span dir="ltr" style="white-space:nowrap">(6, 1)</span>، إذن <span dir="ltr" style="white-space:nowrap">6/36 ≈ 16.7%</span></p>
    </div>

    <p>احتمال المجموع 7 ستة أمثال احتمال المجموع 2. اعدد النتائج المتساوية الاحتمال، لا القيم التي صادف أن كتبتها.</p>

    <div class="concept-box" id="esa-dice-lab" data-locale="ar" aria-labelledby="esa-dice-title" style="min-width:0;overflow-wrap:anywhere">
    <h3 id="esa-dice-title">مختبر تفاعلي: اعدد الأزواج</h3>
    <p>اختر حدثًا. تُبرز الشبكة الأزواج التي تنتمي إليه، وترمي المحاكاة حجري نرد متوازنين مرات كثيرة.</p>
    <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(200px,100%),1fr));gap:1rem">
    <label>الحدث
    <select id="esa-dice-event" style="display:block;width:100%"><option value="equal">المجموع يساوي k</option><option value="atleast">المجموع لا يقل عن k</option><option value="double">يظهر العدد نفسه على الحجرين</option><option value="six">يظهر العدد 6 على حجر واحد على الأقل</option></select></label>
    <label>المجموع k (من 2 إلى 12)
    <input dir="ltr" id="esa-dice-k" type="number" min="2" max="12" step="1" value="7" style="display:block;width:100%"></label>
    <label>عدد الرميات
    <input dir="ltr" id="esa-dice-n" type="number" min="10" max="100000" step="1" value="3600" style="display:block;width:100%"></label>
    <label>البذرة العشوائية
    <input dir="ltr" id="esa-dice-seed" type="number" min="1" max="2147483646" step="1" value="132" style="display:block;width:100%"></label>
    </div>
    <p style="display:flex;flex-wrap:wrap;gap:.6rem;margin-top:1rem"><button type="button" class="btn btn-outline" id="esa-dice-new">رميات جديدة</button> <button type="button" class="btn btn-outline" id="esa-dice-reset">إعادة الضبط</button></p>
    <p id="esa-dice-status" role="status" aria-live="polite"></p>
    <figure style="margin:0;max-width:360px">
    <svg id="esa-dice-grid" viewBox="0 0 260 260" role="img" aria-label="شبكة الأزواج الستة والثلاثين" style="width:100%;height:auto"></svg>
    <figcaption>الصفوف: الحجر الأول. الأعمدة: الحجر الثاني. تعرض كل خلية المجموع. الخلايا المبرزة ذات الإطار السميك تنتمي إلى الحدث.</figcaption>
    </figure>
    <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="احتمال كل مجموع">
    <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
    <caption>كل مجموع: الاحتمال الدقيق والمحاكاة</caption>
    <thead><tr><th scope="col">المجموع</th><th scope="col">الأزواج</th><th scope="col">الدقيق</th><th scope="col">الرميات</th></tr></thead>
    <tbody id="esa-dice-table"></tbody>
    </table>
    </div>
    <p>لو كانت المجاميع الـ 11 متساوية الاحتمال لأظهر كل صف 9.1%.</p>
    </div>
    <script src="/js/two-dice-lab.js" defer></script>

    <h2>خطأ شائع</h2>

    <p>يفترض الطلاب أحيانًا أن كل النتائج متساوية الاحتمال من دون تحقق.</p>

    <p>وهذا الافتراض ليس مبررًا دائمًا.</p>

    <div class="example-box">

      <p>نتائج الطقس ليست متساوية الاحتمال.</p>

      <p>نتائج سوق الأسهم ليست متساوية الاحتمال.</p>

    </div>

    <p>تحقق دائمًا من أن افتراض تساوي الاحتمال معقول.</p>

    <h2>العدّ وفضاء العيّنة</h2>

    <p>يبدأ العدّ بفضاء عيّنة كامل.</p>

    <p>إذا حُذفت نتائج أصبحت حسابات الاحتمال خاطئة.</p>

    <div class="example-box">

      <p><span dir="ltr" style="white-space:nowrap">S = {1,2,3,4,5,6}</span></p>
    </div>

    <p>يجب تمثيل كل نتيجة ممكنة.</p>

    <h2>الاحتمال كحصة من النتائج</h2>

    <p>عند تساوي الاحتمال يمكن تفسير الاحتمال كحصة من فضاء العيّنة.</p>

    <div class="example-box">

      <p>3 نتائج ملائمة من 6 نتائج في المجموع</p>
    </div>

    <p>وهذا يقابل:</p>

    
    <div class="esa-math-ltr" dir="ltr">
    \[
    P(A)=\frac36=0.5
    \]
    </div>

    <p>نصف النتائج الممكنة يحقق الحدث.</p>

    <h2>تنمية مهارة العدّ</h2>

    <p>مع ازدياد تعقيد مسائل الاحتمالات يبقى العدّ مهارة أساسية.</p>

    <p>تشمل الموضوعات القادمة:</p>

    <ul class="bullets">

      <li>التجارب المتعددة الخطوات</li>

      <li>التباديل</li>

      <li>التوافيق</li>

      <li>مبادئ العدّ</li>

    </ul>

    <p>تقوم كل هذه الطرق على أفكار عدّ بسيطة.</p>

    <h2>خطوات ذهنية مفيدة</h2>

    <p>في مسائل النتائج المتساوية الاحتمال:</p>

    <ol>

      <li>حدّد فضاء العيّنة.</li>

      <li>اعدد كل النتائج.</li>

      <li>حدّد الحدث.</li>

      <li>اعدد النتائج الملائمة.</li>

      <li>طبّق صيغة الاحتمال.</li>

    </ol>

    <p>تحل هذه الخطوات كثيرًا من أسئلة الاحتمالات التمهيدية.</p>

    <h2>مثال من الحياة اليومية</h2>

    <p>لنفترض أن في سحب على جائزة 100 تذكرة، وأنك تملك 5 منها. وتُسحب تذكرة رابحة واحدة.</p>

    <p>بافتراض أن لكل تذكرة احتمال السحب نفسه:</p>

    <ul class="bullets">

      <li>عدد النتائج الملائمة = 5</li>

      <li>العدد الكلي للنتائج = 100</li>

    </ul>

    <p>إذن:</p>

    
    <div class="esa-math-ltr" dir="ltr">
    \[
    P(A)=\frac5{100}=0.05
    \]
    </div>

    <p>احتمال فوزك 5%.</p>

    <h2>حدود العدّ</h2>

    <p>العدّ نقطة بداية قوية، لكن الاحتمال أوسع من العدّ وحده.</p>

    <p>تتناول الدروس اللاحقة مواقف تنشأ فيها الاحتمالات من التكرارات على المدى الطويل، ومن النماذج، ومن المعلومات الشرطية.</p>

    <p>ومع ذلك تبقى فكرة العدّ من أهم أسس الاحتمالات.</p>

    <h2>نظرة إلى الأمام</h2>

    <p>الاستقلال مفهوم مهم آخر كثيرًا ما يُخلط بينه وبين علاقات أخرى بين الأحداث.</p>

    <p>كثيرًا ما يظن الطلاب أن الأحداث المستقلة والأحداث المتنافية تعني الشيء نفسه.</p>

    <p>يشرح الدرس التالي لماذا يختلف هذان المفهومان اختلافًا جوهريًا.</p>

    
    <div class="summary-box">

      <h2>خلاصة الدرس</h2>

      <ul class="bullets">

        <li>للنتائج المتساوية الاحتمال احتمالات متطابقة</li>

        <li>يقوم الاحتمال الكلاسيكي على عدّ النتائج الملائمة وكل النتائج</li>

        <li>تنطبق صيغة العدّ فقط عندما تكون النتائج متساوية الاحتمال</li>

        <li>تحديد النتائج الملائمة هو غالبًا الخطوة الأساسية</li>

        <li>تقوم طرق احتمالية كثيرة على فكرة العدّ</li>

        <li>فضاء العيّنة الكامل ضروري لحساب صحيح</li>

        <li>طرق العدّ أساس لموضوعات احتمالية أكثر تقدمًا</li>

      </ul>

    </div>

    <div class="lesson-nav">
      <a class="btn btn-outline" href="/ar/probability/basics/union-intersection-and-venn-thinking/">→ السابق: الاتحاد والتقاطع ومخططات فن</a>
      <a class="btn" href="/ar/probability/basics/independence-vs-disjointness/">التالي: الاستقلال والتنافي ←</a>
    </div>

  </div>

</section>
