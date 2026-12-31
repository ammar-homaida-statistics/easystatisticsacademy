---
layout: default
title: "الاستقلال والتنافي"
description: "الفرق بين الأحداث المستقلة والأحداث المتنافية، ومثال على الاستقلال داخل رمية واحدة، ومختبر تفاعلي لاستكشاف التقاطع الممكن."
permalink: /ar/probability/basics/independence-vs-disjointness/
lang: ar
sidebar: false
learning_resource: true
translation_pair: basics-independence-vs-disjointness
---

<section class="hero hero-section">

  <div class="hero-card">

    <div class="badge-row">
      <span class="badge">الاحتمالات</span>
      <span class="badge">الوحدة 1</span>
      <span class="badge">الأساسيات</span>
      <span class="badge">مفاهيم أساسية</span>
    </div>

    <h1>الاستقلال والتنافي</h1>

    {% include lab-noscript.html %}

    <p><a href="/probability/basics/independence-vs-disjointness/" lang="en" dir="ltr">English version</a></p>

    <p class="lead">من أكثر الأخطاء شيوعًا في الاحتمالات الخلط بين الأحداث المستقلة والأحداث المتنافية.</p>

    <p class="lead">يصف المفهومان علاقات بين الأحداث، لكن معناهما مختلف جوهريًا، ويؤديان إلى حسابات مختلفة جدًا.</p>

    <div class="hero-actions">
      <a class="btn" href="/ar/probability/basics/equally-likely-and-counting-intuition/">→ الدرس السابق: النتائج المتساوية الاحتمال وفكرة العدّ</a>
      <a class="btn btn-outline" href="/ar/probability/basics/conditional-language-traps/">التالي: فخاخ اللغة الشرطية ←</a>
    </div>

  </div>

</section>

<section>

  <div class="content-narrow">

    <h2>لماذا يهمّ هذا الموضوع؟</h2>

    <p>كثيرًا ما يستخدم الطلاب كلمتي «مستقل» و«متنافٍ» كأن معناهما واحد.</p>

    <p>لكنهما يصفان في الاحتمالات موقفين مختلفين تمامًا.</p>

    <p>فهم الفرق ضروري لأن موضوعات لاحقة كثيرة تعتمد عليه، ومنها الاحتمال الشرطي ونظرية بايز والاستدلال الإحصائي.</p>

    <div class="concept-box">

      <strong>الفكرة الأساسية:</strong>

      <p>يكون الحدثان مستقلين عندما لا تغيّر معرفة وقوع أحدهما احتمال الآخر. أما الحدثان المتنافيان فلا يمكن أن يقعا معًا.</p>

    </div>

    <h2>ماذا يعني «مستقل»؟</h2>

    <p>يكون الحدثان مستقلين (independent) إذا كان وقوع أحدهما لا يغيّر احتمال الآخر.</p>

    <p>معرفة وقوع أحد الحدثين لا تعطي أي معلومة عن الآخر.</p>

    <div class="example-box">

      <p>الحدث A: تظهر الصورة في الرمية الأولى</p>

      <p>الحدث B: تظهر الصورة في الرمية الثانية</p>

    </div>

    <p>لا تؤثر نتيجة الرمية الأولى في نتيجة الرمية الثانية.</p>

    <p>إذن الحدثان مستقلان.</p>

    <h2>قاعدة الاستقلال</h2>

    <p>للأحداث المستقلة:</p>

    
    <div class="esa-math-ltr" dir="ltr">
    \[
    P(A\cap B)=P(A)P(B)
    \]
    </div>

    <p>احتمال وقوع الحدثين معًا يساوي حاصل ضرب احتماليهما.</p>

    <h2>مثال على الاستقلال</h2>

    <p>لنفترض أننا رمينا قطعة نقود متوازنة مرتين.</p>

    <div class="example-box">

      <p>احتمال الصورة في الرمية الأولى = 0.5</p>

      <p>احتمال الصورة في الرمية الثانية = 0.5</p>

    </div>

    <p>بما أن الحدثين مستقلان:</p>

    
    <div class="esa-math-ltr" dir="ltr">
    \[
    P(A\cap B)=0.5\times0.5=0.25
    \]
    </div>

    <p>احتمال ظهور الصورة في الرميتين 0.25.</p>

    <h2>ماذا يعني «متنافٍ»؟</h2>

    <p>يكون الحدثان متنافيين (mutually exclusive) عندما لا يمكن أن يقعا في الوقت نفسه.</p>

    <p>إذا وقع أحد الحدثين فلا يمكن أن يقع الآخر.</p>

    <div class="example-box">

      <p>الحدث A: ظهور العدد 2</p>

      <p>الحدث B: ظهور العدد 5</p>

    </div>

    <p>لا يمكن أن تعطي رمية واحدة العدد 2 والعدد 5 معًا.</p>

    <p>إذن الحدثان متنافيان.</p>

    <h2>قاعدة التنافي</h2>

    <p>للأحداث المتنافية:</p>

    
    <div class="esa-math-ltr" dir="ltr">
    \[
    A\cap B=\varnothing\quad\Longrightarrow\quad P(A\cap B)=0
    \]
    </div>

    <p>لا يوجد جزء مشترك بين الحدثين.</p>

    <p>تقاطعهما خالٍ.</p>

    <h2>تصور الأحداث المتنافية</h2>

    <p>تظهر الأحداث المتنافية في مخطط فن كدائرتين منفصلتين لا تتداخلان.</p>

    <p>لا تنتمي أي نتيجة إلى الحدثين معًا.</p>

    <div class="example-box">

      <p><span dir="ltr" style="white-space:nowrap">A ∩ B = ∅</span></p>

    </div>

    <h2>تصور الأحداث المستقلة</h2>

    <p>يمكن أن تتداخل الأحداث المستقلة.</p>

    <p>إذا كان احتمال كل منهما موجبًا فلا بد أن يكون وقوعهما معًا ممكنًا، لأن <span dir="ltr" style="white-space:nowrap">P(A)P(B)</span> يكون عندئذ أكبر من 0.</p>

    <p>يقارن الاستقلال بين احتمالات، ولا يخبرنا هل يسبب أحد الحدثين الآخر.</p>

    <div class="concept-box">

      <strong>مهم:</strong>

      <p>الاستقلال يخص الاحتمالات، والتنافي يخص النتائج.</p>

    </div>

    <h2>الفرق الجوهري</h2>

    <div class="table-wrap">

      <table>
<caption>مقارنة الأحداث المستقلة والأحداث المتنافية</caption>

        <thead>

          <tr>
            <th scope="col">الأحداث المستقلة</th>
            <th scope="col">الأحداث المتنافية</th>
          </tr>

        </thead>

        <tbody>

          <tr>
            <td>يمكن أن تقع معًا</td>
            <td>لا يمكن أن تقع معًا</td>
          </tr>

          <tr>
            <td>قد تتداخل</td>
            <td>لا تتداخل</td>
          </tr>

          <tr>
            <td>لا يغيّر أحدها احتمال الآخر</td>
            <td>وقوع أحدها يمنع وقوع الآخر</td>
          </tr>

          <tr>
            <td><span dir="ltr" style="white-space:nowrap">P(A ∩ B) = P(A)P(B)</span></td>
            <td><span dir="ltr" style="white-space:nowrap">P(A ∩ B) = 0</span></td>
          </tr>

        </tbody>

      </table>

    </div>

    <h2>هل يمكن أن يجتمع الاستقلال والتنافي؟</h2>

    <p>هنا يتفاجأ كثير من الطلاب.</p>

    <p>باستثناء حالات خاصة، لا يمكن أن يكون الحدثان مستقلين ومتنافيين معًا.</p>

    <h2>لماذا لا؟</h2>

    <p>لنفترض أن A وB متنافيان.</p>

    <p>إذن:</p>

    
    <div class="esa-math-ltr" dir="ltr">
    \[
    P(A\cap B)=0
    \]
    </div>

    <p>لكن إذا كانا مستقلين أيضًا:</p>

    
    <div class="esa-math-ltr" dir="ltr">
    \[
    P(A\cap B)=P(A)P(B)
    \]
    </div>

    <p>بالجمع بين العبارتين نحصل على:</p>

    
    <div class="esa-math-ltr" dir="ltr">
    \[
    P(A)P(B)=0
    \]
    </div>

    <p>إذن يجب أن يكون احتمال أحد الحدثين على الأقل صفرًا. والحدث الذي احتماله صفر مستقل عن كل حدث، لكن الاستقلال لا يعني أن تقاطعه مع حدث آخر خالٍ. فالتنافي يتطلب أن يكون التقاطع خاليًا.</p>

    <p>وفيما عدا ذلك لا يمكن أن يتحقق الشرطان معًا.</p>

    <!-- EVENT RELATIONSHIP EXPLORER: independent, disjoint, both or neither -->
    <div class="concept-box esa-basics-event-lab" id="esa-basics-event-lab" data-locale="ar"
         role="group" aria-labelledby="esa-basics-lab-heading">
      <h2 id="esa-basics-lab-heading">استكشف الاستقلال والتنافي</h2>
      <p>حرّك المؤشرات لتحديد حدثين A وB في نموذج توضيحي من 100 نتيجة أولية متساوية الاحتمال. تمثل كل 0.01 نتيجة واحدة، ولذلك تكون المنطقة التي احتمالها صفر خالية في هذا النموذج. يبقى التقاطع ضمن المجال الممكن رياضيًا، ومجموع المناطق الأربع غير المتداخلة يساوي 1 دائمًا. الاستقلال علاقة بين احتمالات، والتنافي علاقة بين مجموعات.</p>
      <div class="esa-basics-lab-fields">
        <div>
          <label for="esa-basics-p-a"><strong>احتمال A:
            <output for="esa-basics-p-a" id="esa-basics-p-a-value" dir="ltr">0.50</output></strong></label>
          <input type="range" min="0" max="1" step="0.05" value="0.5" id="esa-basics-p-a">
        </div>
        <div>
          <label for="esa-basics-p-b"><strong>احتمال B:
            <output for="esa-basics-p-b" id="esa-basics-p-b-value" dir="ltr">0.50</output></strong></label>
          <input type="range" min="0" max="1" step="0.05" value="0.5" id="esa-basics-p-b">
        </div>
        <div>
          <label for="esa-basics-p-ab"><strong>احتمال A وB معًا:
            <output for="esa-basics-p-ab" id="esa-basics-p-ab-value" dir="ltr">0.25</output></strong></label>
          <input type="range" min="0" max="0.5" step="0.01" value="0.25"
                 id="esa-basics-p-ab" aria-describedby="esa-basics-lab-range">
        </div>
      </div>
      <p class="muted-mini" id="esa-basics-lab-range">التقاطع الممكن: من <output id="esa-basics-overlap-min" dir="ltr">0.00</output> إلى <output id="esa-basics-overlap-max" dir="ltr">0.50</output>. الحدّان هما <span dir="ltr" style="white-space:nowrap">max(0, P(A) + P(B) − 1)</span> و<span dir="ltr" style="white-space:nowrap">min(P(A), P(B))</span>.</p>
      <h3>تجزئة فضاء العيّنة</h3>
      <div class="esa-basics-regions" dir="ltr" id="esa-basics-region-bars"
           role="img" aria-label="أربع مناطق لا تتداخل: A وB معًا 0.25، A فقط 0.25، B فقط 0.25، لا هذا ولا ذاك 0.25">
        <span id="esa-basics-bar-both" class="esa-basics-bar esa-basics-bar-both" style="width:25%"></span>
        <span id="esa-basics-bar-only-a" class="esa-basics-bar esa-basics-bar-a" style="width:25%"></span>
        <span id="esa-basics-bar-only-b" class="esa-basics-bar esa-basics-bar-b" style="width:25%"></span>
        <span id="esa-basics-bar-neither" class="esa-basics-bar esa-basics-bar-neither" style="width:25%"></span>
      </div>
      <dl class="esa-basics-lab-legend">
        <div><dt><span class="esa-basics-swatch esa-basics-bar-both"></span>A وB معًا</dt>
          <dd><output dir="ltr" id="esa-basics-both">0.25</output></dd></div>
        <div><dt><span class="esa-basics-swatch esa-basics-bar-a"></span>A فقط</dt>
          <dd><output dir="ltr" id="esa-basics-only-a">0.25</output></dd></div>
        <div><dt><span class="esa-basics-swatch esa-basics-bar-b"></span>B فقط</dt>
          <dd><output dir="ltr" id="esa-basics-only-b">0.25</output></dd></div>
        <div><dt><span class="esa-basics-swatch esa-basics-bar-neither"></span>لا هذا ولا ذاك</dt>
          <dd><output dir="ltr" id="esa-basics-neither">0.25</output></dd></div>
      </dl>
      <div class="esa-basics-lab-results" role="status" aria-live="polite" aria-atomic="true">
        <p><strong>تحقق من الاستقلال:</strong> <span dir="ltr" style="white-space:nowrap">P(A)P(B) = <output id="esa-basics-product">0.2500</output></span>؛ والقيمة الفعلية <span dir="ltr" style="white-space:nowrap">P(A ∩ B) = <output id="esa-basics-joint">0.2500</output></span>. <strong id="esa-basics-independent">الاستقلال: نعم</strong>.</p>
        <p><strong>تحقق من التنافي:</strong> يجب أن يكون <span dir="ltr" style="white-space:nowrap">P(A ∩ B) = 0</span>. <strong id="esa-basics-disjoint">التنافي: لا</strong>.</p>
        <p><strong id="esa-basics-verdict">الحدثان مستقلان لكنهما غير متنافيين.</strong></p>
      </div>
      <div class="esa-basics-lab-presets">
        <button type="button" class="btn btn-outline" id="esa-basics-preset-independent">مثال مستقل</button>
        <button type="button" class="btn btn-outline" id="esa-basics-preset-disjoint">مثال متنافٍ</button>
        <button type="button" class="btn btn-outline" id="esa-basics-preset-both">كلاهما (حدث احتماله صفر)</button>
        <button type="button" class="btn btn-outline" id="esa-basics-preset-neither">مثال لا هذا ولا ذاك</button>
      </div>
      <p class="muted-mini">لكي يكون الحدثان مستقلين ومتنافيين معًا يجب أن يكون احتمال أحدهما على الأقل صفرًا. في هذا النموذج المنفصل من 100 نتيجة متساوية الاحتمال يعني الاحتمال الصفري منطقة خالية. أما في فضاءات الاحتمال العامة فقد يكون احتمال الحدث صفرًا من دون أن يكون خاليًا؛ ولذلك لا يكفي خارج هذا النموذج المنتهي أن يكون احتمال التقاطع صفرًا لإثبات التنافي.</p>
    </div>
    <style>
      #esa-basics-event-lab {box-sizing:border-box;width:100%;max-width:100%;min-width:0;overflow-wrap:anywhere}
      #esa-basics-event-lab .esa-basics-lab-fields {
        display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,220px),1fr));
        gap:14px;margin:18px 0
      }
      #esa-basics-event-lab .esa-basics-lab-fields>div {min-width:0}
      #esa-basics-event-lab label {display:block;margin-bottom:9px}
      #esa-basics-event-lab input[type="range"] {
        display:block;box-sizing:border-box;width:100%;max-width:100%;min-width:0;
        margin:0;padding:0
      }
      #esa-basics-event-lab h3 {font-size:1.05em;margin:15px 0 10px}
      #esa-basics-event-lab .esa-basics-regions {
        display:flex;box-sizing:border-box;width:100%;max-width:100%;height:35px;
        border-radius:5px;overflow:hidden;margin:8px 0 12px
      }
      #esa-basics-event-lab .esa-basics-bar {box-sizing:border-box;display:block;height:100%;min-width:0}
      #esa-basics-event-lab .esa-basics-bar-both {background-color:#0d9488}
      #esa-basics-event-lab .esa-basics-bar-a {background-color:#64748b}
      #esa-basics-event-lab .esa-basics-bar-b {background-color:#a3a3a3}
      #esa-basics-event-lab .esa-basics-bar-neither {background-color:#d4d4d8}
      #esa-basics-event-lab .esa-basics-lab-legend {
        display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,190px),1fr));gap:10px;margin:0
      }
      #esa-basics-event-lab .esa-basics-lab-legend>div {
        display:flex;justify-content:space-between;align-items:center;gap:10px;min-width:0
      }
      #esa-basics-event-lab .esa-basics-lab-legend dt,
      #esa-basics-event-lab .esa-basics-lab-legend dd {margin:0}
      #esa-basics-event-lab .esa-basics-swatch {
        display:inline-block;width:12px;height:12px;margin-right:7px;border-radius:2px;vertical-align:middle
      }
      #esa-basics-event-lab .esa-basics-lab-results {margin:15px 0}
      #esa-basics-event-lab .esa-basics-lab-results p {margin:10px 0}
      #esa-basics-event-lab .esa-basics-lab-presets {
        display:flex;flex-wrap:wrap;gap:8px;margin:15px 0
      }
    </style>
    <script src="/js/event-relationship-lab.js" defer></script>

    <h2>مثال رمي قطعة نقود</h2>

    <p>لنأخذ رمية واحدة لقطعة نقود.</p>

    <div class="example-box">

      <p><span dir="ltr" style="white-space:nowrap">A</span> = صورة</p>

      <p><span dir="ltr" style="white-space:nowrap">B</span> = كتابة</p>

    </div>

    <p>هذان الحدثان متنافيان.</p>

    <p>إذا ظهرت الصورة فلا يمكن أن تظهر الكتابة.</p>

    <p>إذن:</p>

    
    <div class="esa-math-ltr" dir="ltr">
    \[
    P(A\cap B)=P(\varnothing)=0
    \]
    </div>

    <p>لكن:</p>

    
    <div class="esa-math-ltr" dir="ltr">
    \[
    P(A)P(B)=0.5\times0.5=0.25
    \]
    </div>

    <p>القيمتان غير متساويتين.</p>

    <p>إذن الحدثان غير مستقلين.</p>

    <h2>مثال حقيقي على الاستقلال</h2>

    <p>لنفترض أننا رمينا قطعتي نقود متوازنتين.</p>

    <div class="example-box">

      <p><span dir="ltr" style="white-space:nowrap">A</span> = تظهر الصورة على القطعة الأولى</p>

      <p><span dir="ltr" style="white-space:nowrap">B</span> = تظهر الصورة على القطعة الثانية</p>

    </div>

    <p>يمكن أن يقع هذان الحدثان معًا.</p>

    <p>تنتمي النتيجة HH (صورة ثم صورة) إلى الحدثين معًا.</p>

    <p>بما أن رمية إحدى القطعتين لا تؤثر في الأخرى، فالحدثان مستقلان.</p>

    <h2>الاستقلال في رمية واحدة</h2>

    <p>لا تحتاج الأحداث المستقلة إلى تجارب منفصلة. ارمِ حجر نرد متوازنًا واحدًا:</p>

    <div class="example-box">

      <p><span dir="ltr" style="white-space:nowrap">A</span> = عدد زوجي = <span dir="ltr" style="white-space:nowrap">{2, 4, 6}</span>، إذن <span dir="ltr" style="white-space:nowrap">P(A) = 1/2</span></p>

      <p><span dir="ltr" style="white-space:nowrap">B</span> = عدد لا يزيد على 4 = <span dir="ltr" style="white-space:nowrap">{1, 2, 3, 4}</span>، إذن <span dir="ltr" style="white-space:nowrap">P(B) = 2/3</span></p>

      <p><span dir="ltr" style="white-space:nowrap">A ∩ B = {2, 4}</span>، إذن <span dir="ltr" style="white-space:nowrap">P(A ∩ B) = 1/3</span></p>
    </div>

    <p>بما أن <span dir="ltr" style="white-space:nowrap">1/2 × 2/3 = 1/3</span> فالحدثان مستقلان، مع أن الرمية نفسها تحددهما معًا. ومعرفة أن العدد لا يزيد على 4 تُبقي احتمال العدد الزوجي 1/2.</p>

    <p>غيّر الآن B إلى «لا يزيد على 3». عندئذ <span dir="ltr" style="white-space:nowrap">P(A ∩ B) = 1/6</span>، لكن <span dir="ltr" style="white-space:nowrap">P(A)P(B) = 1/2 × 1/2 = 1/4</span>. هذان الحدثان غير مستقلين. والحساب وحده يبيّن الفرق.</p>

    <h2>طريقة أخرى للتفكير</h2>

    <p>اطرح سؤالين:</p>

    <ul class="bullets">

      <li>هل يمكن أن يقع الحدثان معًا؟</li>

      <li>هل تغيّر معرفة وقوع أحد الحدثين احتمال الآخر؟</li>

    </ul>

    <p>يخص السؤال الأول التنافي.</p>

    <p>ويخص السؤال الثاني الاستقلال.</p>

    <h2>اختبار عملي للاستقلال</h2>

    <p>إذا غيّرت معرفة وقوع الحدث A احتمال الحدث B، فالحدثان غير مستقلين.</p>

    <p>وإذا بقي الاحتمال كما هو، فالحدثان مستقلان. تتطلب هذه المقارنة أن يكون <span dir="ltr" style="white-space:nowrap">P(A) &gt; 0</span>.</p>

    <p>تصوغ الدروس اللاحقة هذه الفكرة رسميًا باستخدام الاحتمال الشرطي.</p>

    <h2>لماذا يخلط الطلاب بين المفهومين؟</h2>

    <p>يخص المفهومان العلاقات بين الأحداث، لكنهما يركزان على جانبين مختلفين منها.</p>

    <ul class="bullets">

      <li>التنافي يخص التداخل.</li>

      <li>الاستقلال يخص الاحتمالات.</li>

    </ul>

    <p>الفصل بين الفكرتين يمنع كثيرًا من الأخطاء.</p>

    <h2>نظرة إلى الأمام</h2>

    <p>يرتبط الاستقلال ارتباطًا وثيقًا بالاحتمال الشرطي.</p>

    <p>بل يمكن تعريف الاستقلال باستخدام الاحتمالات الشرطية.</p>

    <p>قبل تقديم الاحتمال الشرطي رسميًا، علينا أن نفهم كيف يمكن أن تكون لغة الاحتمالات مضللة أحيانًا.</p>

    <p>يتناول الدرس التالي فخاخ اللغة الشرطية الشائعة، وكيفية قراءة العبارات الاحتمالية بعناية.</p>

    
    <div class="summary-box">

      <h2>خلاصة الدرس</h2>

      <ul class="bullets">

        <li>معرفة وقوع أحد حدثين مستقلين لا تغيّر احتمال الآخر</li>

        <li>لا يمكن أن تقع الأحداث المتنافية معًا</li>

        <li>نتحقق من الاستقلال بالحساب، لا بالحكم على أن الحدثين يبدوان مترابطين</li>

        <li>التنافي يعني أنه لا توجد نتيجة تنتمي إلى الحدثين معًا</li>

        <li>تحقق الأحداث المستقلة <span dir="ltr" style="white-space:nowrap">P(A ∩ B) = P(A)P(B)</span></li>

        <li>تحقق الأحداث المتنافية <span dir="ltr" style="white-space:nowrap">P(A ∩ B) = 0</span></li>

        <li>باستثناء حالات الاحتمال الصفري، لا يمكن أن يكون الحدثان مستقلين ومتنافيين معًا</li>

      </ul>

    </div>

    <div class="lesson-nav">
      <a class="btn btn-outline" href="/ar/probability/basics/equally-likely-and-counting-intuition/">→ السابق: النتائج المتساوية الاحتمال وفكرة العدّ</a>
      <a class="btn" href="/ar/probability/basics/conditional-language-traps/">التالي: فخاخ اللغة الشرطية ←</a>
    </div>

  </div>

</section>
