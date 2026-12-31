---
layout: default
title: "قواعد التباين ومجموع المتغيرات"
description: "كيف يتغير التباين عند الإضافة والضرب والجمع، ومتى تُجمع التباينات مباشرة، مع مستكشف تفاعلي لتباين المجموع والفرق."
permalink: /ar/probability/expectation-variance/variance-rules-and-sums/
lang: ar
sidebar: false
learning_resource: true
translation_pair: ev-variance-rules
---

<section class="hero hero-section">

  <div class="hero-card">

    <div class="badge-row">
      <span class="badge">الاحتمالات</span> <span class="badge">الوحدة 4</span> <span class="badge">التوقع والتباين</span> <span class="badge">التشتت</span>
    </div>

    <h1>قواعد التباين ومجموع المتغيرات</h1>
    {% include lab-noscript.html %}

    <p><a href="/probability/expectation-variance/variance-rules-and-sums/" lang="en" dir="ltr">English version</a></p>

    <p class="lead">يُجمع التوقع بسلاسة مهما كان الاعتماد بين المتغيرات.</p>

    <p class="lead">أما التباين فيتصرف بطريقة مختلفة. وفهم تركيب التباينات ضروري لتحليل عدم اليقين في مجاميع المتغيرات العشوائية.</p>

    <div class="hero-actions">
      <a class="btn" href="/ar/probability/expectation-variance/linearity-of-expectation/">→ الدرس السابق</a>
      <a class="btn btn-outline" href="/ar/probability/expectation-variance/covariance/">التالي: التغاير ←</a>
    </div>

  </div>

</section>

<section>

  <div class="content-narrow">


    <h2>من التوقع إلى التباين</h2>

    <p>تعلمنا في الدرس السابق أن التوقعات تُجمع دائمًا.</p>

    <div class="esa-math-ltr" dir="ltr">
\[
\operatorname{E}(X+Y)=\operatorname{E}(X)+\operatorname{E}(Y)
\]
    </div>

    <p>التباين أكثر تعقيدًا، لأنه لا يعتمد على تشتت كل متغير وحده، بل يعتمد أيضًا على كيفية تغير المتغيرات معًا.</p>

    <div class="concept-box">

      <strong>الفكرة الأساسية:</strong>

      <p>يعتمد تباين المجموع على التباينات الفردية وعلى العلاقة بين المتغيرات.</p>

    </div>

    <h2>مراجعة: ماذا يقيس التباين؟</h2>

    <p>يقيس التباين متوسط مربع البعد عن المتوسط.</p>

    <div class="esa-math-ltr" dir="ltr">
\[
\operatorname{Var}(X)=\operatorname{E}\big[(X-\operatorname{E}X)^2\big]
\]
    </div>

    <p>تدل التباينات الأكبر على تشتت أكبر حول القيمة المتوقعة.</p>

    <h2>تباين الثابت</h2>

    <p>الثابت لا يتغير أبدًا.</p>

    <p>ولذلك ليس له تشتت.</p>

    <div class="esa-math-ltr" dir="ltr">
\[
\operatorname{Var}(c)=0
\]
    </div>

    <p>لأي ثابت <span dir="ltr" style="white-space:nowrap">c</span>.</p>

    <h2>إضافة ثابت</h2>

    <p>تنقل إضافة ثابت مركز التوزيع ولا تغير تشتته.</p>

    <div class="esa-math-ltr" dir="ltr">
\[
\operatorname{Var}(X+c)=\operatorname{Var}(X)
\]
    </div>

    <p>يبقى التشتت كما هو تمامًا.</p>

    <h2>الضرب في ثابت</h2>

    <p>يغير ضرب المتغير في ثابت تشتته.</p>

    <p>قاعدة التباين هي:</p>

    <div class="esa-math-ltr" dir="ltr">
\[
\operatorname{Var}(cX)=c^2\operatorname{Var}(X)
\]
    </div>

    <p>لاحظ التربيع.</p>

    <p>يستجيب التباين لتغيير المقياس بقوة أكبر من التوقع.</p>

    <h2>مثال: تغيير مقياس القياسات</h2>

    <p>لنفترض:</p>

    <div class="example-box">

      <p><span dir="ltr" style="white-space:nowrap">Var(X) = 4</span></p>

    </div>

    <p>ليكن:</p>

    <div class="example-box">

      <p><span dir="ltr" style="white-space:nowrap">Y = 3X</span></p>

    </div>

    <p>عندئذ:</p>

    <div class="esa-math-ltr" dir="ltr">
\[
\operatorname{Var}(Y)=\operatorname{Var}(3X)=3^2\cdot4=36
\]
    </div>

    <p>يزداد التباين تسعة أضعاف.</p>

    <h2>تباين المجموع</h2>

    <p>لننظر الآن إلى متغيرين عشوائيين:</p>

    <div class="example-box">

      <p><span dir="ltr" style="white-space:nowrap">X</span></p>

      <p><span dir="ltr" style="white-space:nowrap">Y</span></p>

    </div>

    <p>ما قيمة:</p>

    <div class="esa-math-ltr" dir="ltr">
\[
\operatorname{Var}(X+Y)
\]
    </div>

    <p>بخلاف التوقع، لا تكون الإجابة دائمًا مجموع التباينين.</p>

    <h2>الصيغة العامة</h2>

    <p>القاعدة الكاملة للتباين هي:</p>

    <div class="esa-math-ltr" dir="ltr">
\[
\operatorname{Var}(X+Y)=\operatorname{Var}(X)+\operatorname{Var}(Y)+2\operatorname{Cov}(X,Y)
\]
    </div>

    <p>يتضمن الحد الإضافي التغاير، وهو يقيس تغيرهما الخطي المشترك. وتحتاج هذه المتطابقة إلى عزوم ثانية منتهية، لا إلى الاستقلال.</p>

    <h2>لماذا يظهر الحد الإضافي؟</h2>

    <p>إذا مال <span dir="ltr" style="white-space:nowrap">X</span> و<span dir="ltr" style="white-space:nowrap">Y</span> إلى الزيادة معًا، يكبر التشتت الكلي.</p>

    <p>وإذا مال أحدهما إلى الزيادة عندما ينقص الآخر، يصغر التشتت الكلي.</p>

    <p>التغاير هو ما يعبّر عن هذه العلاقة.</p>

    <h2>الحالة الخاصة: الاستقلال</h2>

    <p>عندما يكون <span dir="ltr" style="white-space:nowrap">X</span> و<span dir="ltr" style="white-space:nowrap">Y</span> مستقلين:</p>

    <div class="esa-math-ltr" dir="ltr">
\[
\operatorname{Cov}(X,Y)=0
\]
    </div>

    <p>إذن:</p>

    <div class="esa-math-ltr" dir="ltr">
\[
\operatorname{Var}(X+Y)=\operatorname{Var}(X)+\operatorname{Var}(Y)
\]
    </div>

    <p>هذه قاعدة التباين الأكثر استعمالًا في مقررات الاحتمالات التمهيدية.</p>

    <div class="concept-box">

      <strong>مهم:</strong>

      <p>تُجمع التباينات عندما يكون تغاير المتغيرات صفرًا. والاستقلال شرط كافٍ لا ضروري: فقد تكون المتغيرات غير المستقلة عديمة الارتباط أيضًا.</p>

    </div>

    <h2>مثال: حجرا نرد مستقلان</h2>

    <p>ليكن:</p>

    <div class="example-box">

      <p><span dir="ltr" style="white-space:nowrap">X</span> = الحجر الأول</p>

      <p><span dir="ltr" style="white-space:nowrap">Y</span> = الحجر الثاني</p>

    </div>

    <p>تباين كل حجر هو:</p>

    <div class="esa-math-ltr" dir="ltr">
\[
\operatorname{Var}(X)=\operatorname{Var}(Y)=\frac{1^2+2^2+3^2+4^2+5^2+6^2}{6}-3.5^2=\frac{35}{12}
\]
    </div>

    <p>وبما أن الحجرين مستقلان:</p>

    <div class="esa-math-ltr" dir="ltr">
\[
\operatorname{Var}(X+Y)=\frac{35}{12}+\frac{35}{12}=\frac{35}{6}\approx5.8333
\]
    </div>

    <p>تُجمع التباينات ببساطة.</p>


        <section class="concept-box esa-variance-explorer" id="esa-variance-explorer" data-locale="ar"
             aria-labelledby="esa-variance-explorer-title">
      <h2 id="esa-variance-explorer-title">مستكشف تفاعلي لتباين المجموع والفرق</h2>
      <p>استكشف كيف يغير التغاير تباين المجموع أو الفرق. أدخل انحرافين معياريين موجبين ومعامل ارتباط بين <span dir="ltr" style="white-space:nowrap">−1</span> و<span dir="ltr" style="white-space:nowrap">+1</span>. والارتباط غير معرّف إذا كان أحد الانحرافين المعياريين صفرًا.</p>
      <form id="esa-variance-explorer-form" novalidate>
        <div class="esa-variance-input-grid">
          <div>
            <label for="esa-variance-sdx">الانحراف المعياري للمتغير <span dir="ltr" style="white-space:nowrap">X</span></label>
            <input dir="ltr" type="number" id="esa-variance-sdx" name="sdx" inputmode="decimal"
                   min="0.000001" max="1000000" step="any" value="2" required>
          </div>
          <div>
            <label for="esa-variance-sdy">الانحراف المعياري للمتغير <span dir="ltr" style="white-space:nowrap">Y</span></label>
            <input dir="ltr" type="number" id="esa-variance-sdy" name="sdy" inputmode="decimal"
                   min="0.000001" max="1000000" step="any" value="3" required>
          </div>
          <div class="esa-variance-correlation">
            <label for="esa-variance-rho">الارتباط <span dir="ltr" style="white-space:nowrap">ρ</span> (من <span dir="ltr" style="white-space:nowrap">−1</span> إلى <span dir="ltr" style="white-space:nowrap">+1</span>): <output id="esa-variance-rho-label" for="esa-variance-rho" dir="ltr">0.00</output></label>
            <input dir="ltr" type="range" id="esa-variance-rho" name="correlation"
                   min="-1" max="1" step="0.05" value="0" aria-describedby="esa-variance-rho-help">
            <p class="muted-mini" id="esa-variance-rho-help">استعمل مفتاحي السهمين الأيمن والأيسر للتغيير بمقدار 0.05، أو اختر مثالًا من الأزرار أدناه.</p>
          </div>
        </div>
        <div class="esa-variance-presets" aria-label="أمثلة على الارتباط">
          <button class="btn btn-outline" type="button" data-rho="-1"><span dir="ltr" style="white-space:nowrap">ρ = −1</span></button>
          <button class="btn btn-outline" type="button" data-rho="0"><span dir="ltr" style="white-space:nowrap">ρ = 0</span></button>
          <button class="btn btn-outline" type="button" data-rho="1"><span dir="ltr" style="white-space:nowrap">ρ = +1</span></button>
        </div>
        <p class="esa-variance-formula"><strong>الصيغة:</strong> <span dir="ltr">Cov(X,Y) = ρ × SD(X) × SD(Y)</span>؛ <span dir="ltr">Var(X ± Y) = SD(X)² + SD(Y)² ± 2Cov(X,Y)</span>.</p>
        <div class="example-box" id="esa-variance-results" role="status" aria-live="polite">
          <p><span dir="ltr" style="white-space:nowrap">Cov(X,Y): <strong><output id="esa-variance-cov">0</output></strong></span></p>
          <p><span dir="ltr" style="white-space:nowrap">Var(X + Y): <strong><output id="esa-variance-plus">13</output></strong></span></p>
          <p><span dir="ltr" style="white-space:nowrap">Var(X − Y): <strong><output id="esa-variance-minus">13</output></strong></span></p>
          <p id="esa-variance-explanation">الارتباط الصفري يعني تغايرًا صفريًا وتساوي تبايني المجموع والفرق. ولا يعني ذلك الاستقلال بالضرورة.</p>
        </div>
        <p id="esa-variance-error" role="alert" hidden></p>
      </form>
      <p class="muted-mini">هذه متطابقات لتباين المجتمع، لمتغيرات عشوائية ذات عزوم ثانية منتهية وانحرافات معيارية موجبة. ويغير الاعتماد حدّ التغاير. والاستقلال يستلزم تغايرًا صفريًا، لكن العكس غير صحيح عمومًا. وتصف القيمتان <span dir="ltr" style="white-space:nowrap">ρ = ±1</span> علاقتين خطيتين تامتين، لا متغيرات مستقلة نموذجية.</p>
    </section>
    <style>
      #esa-variance-explorer {max-width:100%;min-width:0;overflow-wrap:anywhere;}
      #esa-variance-explorer .esa-variance-input-grid {
        display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px;margin:16px 0;
      }
      #esa-variance-explorer .esa-variance-input-grid>div {min-width:0;}
      #esa-variance-explorer label {display:block;font-weight:650;margin-bottom:6px;}
      #esa-variance-explorer input[type="number"] {
        width:100%;max-width:100%;min-width:0;box-sizing:border-box;
        background:var(--surface);color:var(--text);border:1px solid var(--border-strong);
        border-radius:8px;padding:10px;font:inherit;
      }
      #esa-variance-explorer input:focus-visible,#esa-variance-explorer button:focus-visible {
        outline:2px solid var(--accent);outline-offset:2px;
      }
      #esa-variance-explorer .esa-variance-correlation {grid-column:1/-1;}
      #esa-variance-explorer input[type="range"] {display:block;width:100%;max-width:100%;box-sizing:border-box;margin:0;accent-color:var(--brand);}
      #esa-variance-explorer .esa-variance-presets {display:flex;flex-wrap:wrap;gap:8px;margin:10px 0;}
      #esa-variance-explorer .esa-variance-presets button {min-width:85px;}
      #esa-variance-explorer .esa-variance-formula {overflow-wrap:anywhere;}
      #esa-variance-error {font-weight:700;color:#b42318;}
      @media(max-width:600px) {
        #esa-variance-explorer .esa-variance-input-grid {grid-template-columns:minmax(0,1fr);}
      }
    </style>
    <script>
    (function () {
      const form = document.getElementById("esa-variance-explorer-form");
      if (!form) return;
      const sdX = document.getElementById("esa-variance-sdx");
      const sdY = document.getElementById("esa-variance-sdy");
      const rho = document.getElementById("esa-variance-rho");
      const rhoLabel = document.getElementById("esa-variance-rho-label");
      const cov = document.getElementById("esa-variance-cov");
      const plus = document.getElementById("esa-variance-plus");
      const minus = document.getElementById("esa-variance-minus");
      const explanation = document.getElementById("esa-variance-explanation");
      const error = document.getElementById("esa-variance-error");

      function format(value) {
        const rounded = Math.abs(value) < 1e-10 ? 0 : value;
        return Number(rounded.toPrecision(10)).toLocaleString("en-US",{maximumFractionDigits:10});
      }
      function render() {
        const x = Number(sdX.value);
        const y = Number(sdY.value);
        const r = Number(rho.value);
        rhoLabel.textContent = Number.isFinite(r) ? r.toFixed(2) : "—";
        let message = "";
        if (!sdX.value.trim() || !Number.isFinite(x) || x <= 0 || x > 1000000 ||
            !sdY.value.trim() || !Number.isFinite(y) || y <= 0 || y > 1000000) {
          message = "أدخل انحرافين معياريين موجبين لا يزيد أي منهما على 1,000,000.";
        } else if (!rho.value.trim() || !Number.isFinite(r) || r < -1 || r > 1) {
          message = "يجب أن يقع الارتباط بين \u2066−1\u2069 و\u2066+1\u2069.";
        }
        if (message) {
          cov.textContent = "—"; plus.textContent = "—"; minus.textContent = "—";
          explanation.textContent = "";
          error.textContent = message; error.hidden = false;
          return;
        }
        const c = r * x * y;
        const a = x*x + y*y;
        const variancePlus = a + 2*c;
        const varianceMinus = a - 2*c;
        error.textContent = ""; error.hidden = true;
        cov.textContent = format(c);
        plus.textContent = format(variancePlus);
        minus.textContent = format(varianceMinus);
        if (r === 0) {
          explanation.textContent = "عند \u2066ρ = 0\u2069 ينعدم التغاير، ويساوي كل من التباينين مجموع التباينين الفرديين. والارتباط الصفري لا يثبت الاستقلال.";
        } else if (r > 0) {
          explanation.textContent = "الارتباط الموجب يزيد تباين \u2066X + Y\u2069 وينقص تباين \u2066X − Y\u2069 مقارنة بالارتباط الصفري.";
        } else {
          explanation.textContent = "الارتباط السالب ينقص تباين \u2066X + Y\u2069 ويزيد تباين \u2066X − Y\u2069 مقارنة بالارتباط الصفري.";
        }
      }
      form.addEventListener("submit", event => { event.preventDefault(); render(); });
      form.addEventListener("input", render);
      form.addEventListener("change", render);
      form.querySelectorAll("[data-rho]").forEach(button => {
        button.addEventListener("click", () => {
          rho.value = button.dataset.rho;
          render();
        });
      });
      render();
    })();
    </script>

    <h2>تباين الفرق</h2>

    <p>تنطبق قاعدة مشابهة على الطرح.</p>

    <div class="esa-math-ltr" dir="ltr">
\[
\operatorname{Var}(X-Y)=\operatorname{Var}(X)+\operatorname{Var}(Y)-2\operatorname{Cov}(X,Y)
\]
    </div>

    <p>تتغير إشارة حدّ التغاير.</p>

    <h2>المتغيرات المستقلة والفروق</h2>

    <p>إذا كان <span dir="ltr" style="white-space:nowrap">X</span> و<span dir="ltr" style="white-space:nowrap">Y</span> مستقلين:</p>

    <div class="esa-math-ltr" dir="ltr">
\[
\operatorname{Var}(X-Y)=\operatorname{Var}(X)+\operatorname{Var}(Y)
\]
    </div>

    <p>والمفاجئ أن قاعدة الجمع نفسها تظهر هنا.</p>

    <p>عندما يكون التغاير صفرًا، يساوي كل من تباين المجموع وتباين الفرق مجموع التباينين. ومن دون هذا الشرط تكون لحدّي التغاير إشارتان متعاكستان.</p>

    <h2>التعميم على متغيرات كثيرة</h2>

    <p>للمتغيرات التي ينعدم التغاير بين كل زوج منها (ومنها المتغيرات المستقلة معًا):</p>

    <div class="esa-math-ltr" dir="ltr">
\[
\operatorname{Var}\!\left(\sum_{i=1}^{n}X_i\right)=\sum_{i=1}^{n}\operatorname{Var}(X_i)
\]
    </div>

    <p>هذه القاعدة أساسية في نظرية الاحتمالات والإحصاء وعلم البيانات.</p>

    <h2>لماذا يهمّ هذا؟</h2>

    <p>كثير من الكميات في الواقع مجاميع.</p>

    <div class="example-box">

      <p>مجموع المبيعات</p>

      <p>مجموع المطالبات</p>

      <p>مجموع الوافدين</p>

      <p>مجموع الأرباح</p>

    </div>

    <p>فهم كيفية تراكم التشتت ضروري لتقييم المخاطر والتوقعات المستقبلية.</p>

    <h2>التوقع مقابل التباين</h2>

    <div class="table-wrap">

      <table>
<caption>قاعدتا الجمع للتوقع والتباين</caption>

        <thead>

          <tr>
            <th scope="col">الكمية</th>
            <th scope="col">قاعدة الجمع</th>
          </tr>

        </thead>

        <tbody>

          <tr>
            <td>التوقع</td>
            <td>يُجمع دائمًا</td>
          </tr>

          <tr>
            <td>التباين</td>
            <td>يعتمد على التغاير</td>
          </tr>

        </tbody>

      </table>

    </div>

    <p>هذا التمييز من أهم أفكار نظرية الاحتمالات.</p>

    <h2>القطعة الناقصة</h2>

    <p>ذكرنا التغاير مرات عدة، لكننا لم نعرّفه بعد.</p>

    <p>يقيس التغاير كيف تتغير المتغيرات معًا تغيرًا خطيًا، لكن انعدامه لا يثبت الاستقلال عمومًا.</p>

    <p>وهو مفتاح فهم كيفية تركيب التباينات.</p>

    <h2>نظرة إلى الأمام</h2>

    <p>يقدم الدرس التالي التغاير، وهو مقياس للتغير المشترك بين المتغيرات العشوائية.</p>

    <p>يقدم التغاير الصلة الناقصة بين التوقع والتباين والاعتماد والارتباط.</p>

    
    <div class="summary-box">

      <h2>خلاصة الدرس</h2>

      <ul class="bullets">

        <li><span dir="ltr" style="white-space:nowrap">Var(c) = 0</span> لأي ثابت</li>

        <li><span dir="ltr" style="white-space:nowrap">Var(X + c) = Var(X)</span></li>

        <li><span dir="ltr" style="white-space:nowrap">Var(cX) = c²Var(X)</span></li>

        <li>يعتمد تباين المجموع على التغاير</li>

        <li><span dir="ltr">Var(X + Y) = Var(X) + Var(Y) + 2Cov(X,Y)</span></li>

        <li>تغاير المتغيرات المستقلة صفر</li>

        <li>لا تُجمع التباينات مباشرة إلا إذا كانت المتغيرات مستقلة أو عديمة الارتباط</li>

      </ul>

    </div>

    <div class="lesson-nav">
      <a class="btn btn-outline" href="/ar/probability/expectation-variance/linearity-of-expectation/">→ السابق: خطية التوقع</a>
      <a class="btn" href="/ar/probability/expectation-variance/covariance/">التالي: التغاير ←</a>
    </div>

  </div>

</section>
