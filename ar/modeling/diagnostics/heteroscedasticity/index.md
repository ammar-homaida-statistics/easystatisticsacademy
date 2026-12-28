---
layout: default
title: "تشخيص عدم تجانس التباين"
description: "درس عربي في تشخيص عدم تجانس التباين في الانحدار: النمط القِمعي، والاختبارات الرسمية، والأخطاء المعيارية الحصينة HC0 وHC3 مع مستكشف تفاعلي للتغطية."
permalink: /ar/modeling/diagnostics/heteroscedasticity/
lang: ar
sidebar: false
math: true
learning_resource: true
translation_pair: diagnosing-heteroscedasticity
---
<section class="hero hero-section"><div class="hero-card">
<div class="badge-row"><span class="badge">النمذجة</span><span class="badge">الوحدة 5</span><span class="badge">التشخيص</span><span class="badge">التباين</span></div>
<h1>تشخيص عدم تجانس التباين</h1>
{% include lab-noscript.html %}
<p class="lead">من افتراضات الانحدار الرئيسة أن يكون للأخطاء التباين نفسه عند كل قيم المتنبئات.</p>
<p class="lead">وحين يتغير انتشار البواقي على نحو منتظم قد يظل النموذج ملائمًا للبيانات إلى حد معقول، لكن الاستدلال الإحصائي قد يصبح غير موثوق.</p>
<p><a href="/modeling/diagnostics/heteroscedasticity/" lang="en" dir="ltr">English version</a> · <a href="/ar/modeling/diagnostics/nonlinearity/">الدرس السابق: تشخيص اللاخطية</a></p>
</div></section>
<section><div class="content-narrow">

<h2>1. ما عدم تجانس التباين؟</h2>
<p>يحدث عدم تجانس التباين (heteroscedasticity) حين يتغير تباين الأخطاء مع المتنبئات أو مع متوسط النتيجة. ولا يمكن مشاهدة الأخطاء، فنبحث عن هذا التغير في البواقي: يتسع انتشارها أو يضيق في مناطق معينة من البيانات. والفروق الصغيرة طبيعية؛ فحتى مع ثبات تباين الأخطاء يكون تباين البقية <span dir="ltr" style="white-space:nowrap">σ²(1 − h)</span>، وهو أصغر في الحالات ذات الرفع <span dir="ltr">h</span> الكبير.</p>
<div class="concept-box"><strong>الفكرة الأساسية:</strong><p>يعني عدم تجانس التباين أن تباين الأخطاء ليس ثابتًا. وانتشار البواقي دليل عليه وليس تعريفًا له.</p></div>

<h2>2. تجانس التباين مقابل عدم تجانسه</h2>
<p>الوضع المثالي في الانحدار هو تجانس التباين (homoscedasticity)، وفيه:</p>
<ul class="bullets">
<li>يبقى انتشار البواقي ثابتًا نسبيًا؛</li>
<li>يتشابه تشتت أخطاء التنبؤ على امتداد مدى النموذج.</li>
</ul>
<p>أما عند عدم التجانس:</p>
<ul class="bullets">
<li>فيتغير انتشار البواقي على نحو منتظم؛</li>
<li>ويكون التشتت في بعض المناطق أكبر بكثير منه في غيرها.</li>
</ul>

<h2>3. لماذا يهمّ؟</h2>
<p>يؤثر عدم تجانس التباين أساسًا في تقديرات عدم اليقين، وقد يشوّه:</p>
<ul class="bullets">
<li>الأخطاء المعيارية؛</li>
<li>فترات الثقة؛</li>
<li>القيم الاحتمالية؛</li>
<li>اختبارات الفرضيات.</li>
</ul>
<p>وتبقى تقديرات المعاملات نفسها معقولة في الغالب. والهمّ الأكبر هو هل يمكن الوثوق بعدم اليقين المعروض.</p>
<div class="concept-box"><strong>نقطة جوهرية:</strong><p>يؤثر عدم تجانس التباين غالبًا في الاستدلال أكثر مما يؤثر في تقدير المعاملات.</p></div>

<h2>4. مثال عملي</h2>
<p>لنفترض أننا نتنبأ بالإنفاق السنوي من الدخل. قد تتشابه أنماط الإنفاق نسبيًا لدى الأسر المنخفضة الدخل، وقد تتفاوت كثيرًا لدى الأسر المرتفعة الدخل. فكلما ازداد الدخل ازداد تشتت البواقي، وهذا مثال معروف على عدم تجانس التباين.</p>

<h2>5. مخططات البواقي تكشف المشكلة</h2>
<p>الأداة التشخيصية الأولى لكشف عدم تجانس التباين هي مخطط البواقي. ويفحص المحلل هل يبقى انتشار البواقي ثابتًا تقريبًا عبر القيم الملائَمة. والتغيرات الظاهرة في الانتشار علامات تحذير.</p>

<h2>6. النمط القِمعي</h2>
<p>من أسهل الأنماط التشخيصية تمييزًا شكل القِمع، وفيه قد:</p>
<ul class="bullets">
<li>تبدأ البواقي متقاربة جدًا؛</li>
<li>ثم تتباعد مع ازدياد القيم الملائَمة.</li>
</ul>
<p>وقد يحدث النمط المعاكس. وكلاهما يدل على تباين متغير.</p>

<h2>7. مثال على النمط القِمعي</h2>
<p>يعرض المخطط بواقي ملاءمة خط مستقيم لستين مشاهدة محاكاة يزداد انحراف أخطائها المعياري مع x.</p>
<figure style="margin:1rem 0;max-width:420px">
<svg viewBox="0 0 360 230" role="img" id="esa-funnel-figure" aria-label="البواقي مقابل القيم الملائَمة: الانتشار ضيق عند القيم المنخفضة وواسع عند القيم المرتفعة" style="width:100%;height:auto">
<line x1="42" y1="10" x2="42" y2="192" stroke="currentColor" stroke-opacity=".4"/>
<line x1="42" y1="101.0" x2="350" y2="101.0" stroke="currentColor" stroke-dasharray="5 4" stroke-opacity=".7"/>
<text x="38" y="14.0" text-anchor="end" font-size="12" fill="currentColor">5.6</text>
<text x="38" y="105.0" text-anchor="end" font-size="12" fill="currentColor">0.0</text>
<text x="38" y="196.0" text-anchor="end" font-size="12" fill="currentColor">−5.6</text>
<text x="42.0" y="207" text-anchor="start" font-size="12" fill="currentColor">2.1</text>
<text x="350.0" y="207" text-anchor="end" font-size="12" fill="currentColor">7.6</text>
<text x="196" y="225" text-anchor="middle" font-size="12" fill="currentColor">القيمة الملائَمة</text>
<text x="11" y="101" text-anchor="middle" font-size="12" fill="currentColor" transform="rotate(-90 11 101)">البقية</text>
<g fill="#2563eb" fill-opacity=".65"><circle cx="178.8" cy="103.5" r="2.8"/><circle cx="196.5" cy="94.3" r="2.8"/><circle cx="285.0" cy="111.9" r="2.8"/><circle cx="297.3" cy="87.7" r="2.8"/><circle cx="190.7" cy="37.3" r="2.8"/><circle cx="197.5" cy="106.6" r="2.8"/><circle cx="293.8" cy="97.1" r="2.8"/><circle cx="340.1" cy="147.5" r="2.8"/><circle cx="237.4" cy="134.6" r="2.8"/><circle cx="82.8" cy="107.9" r="2.8"/><circle cx="190.2" cy="96.9" r="2.8"/><circle cx="341.2" cy="52.9" r="2.8"/><circle cx="205.6" cy="122.6" r="2.8"/><circle cx="220.1" cy="95.7" r="2.8"/><circle cx="60.0" cy="105.8" r="2.8"/><circle cx="204.8" cy="45.5" r="2.8"/><circle cx="154.7" cy="130.9" r="2.8"/><circle cx="314.8" cy="27.6" r="2.8"/><circle cx="142.8" cy="127.7" r="2.8"/><circle cx="72.6" cy="99.4" r="2.8"/><circle cx="83.7" cy="103.9" r="2.8"/><circle cx="334.4" cy="117.3" r="2.8"/><circle cx="277.3" cy="109.6" r="2.8"/><circle cx="348.5" cy="183.5" r="2.8"/><circle cx="346.1" cy="144.3" r="2.8"/><circle cx="181.6" cy="74.7" r="2.8"/><circle cx="51.6" cy="105.4" r="2.8"/><circle cx="228.5" cy="69.1" r="2.8"/><circle cx="341.7" cy="14.3" r="2.8"/><circle cx="295.2" cy="88.8" r="2.8"/><circle cx="77.9" cy="107.2" r="2.8"/><circle cx="145.7" cy="93.2" r="2.8"/><circle cx="93.9" cy="104.2" r="2.8"/><circle cx="248.7" cy="59.6" r="2.8"/><circle cx="199.9" cy="125.5" r="2.8"/><circle cx="81.2" cy="84.5" r="2.8"/><circle cx="277.1" cy="93.2" r="2.8"/><circle cx="127.5" cy="84.1" r="2.8"/><circle cx="64.9" cy="100.9" r="2.8"/><circle cx="243.4" cy="78.7" r="2.8"/><circle cx="110.1" cy="141.5" r="2.8"/><circle cx="172.0" cy="108.0" r="2.8"/><circle cx="42.0" cy="103.2" r="2.8"/><circle cx="136.4" cy="94.4" r="2.8"/><circle cx="227.7" cy="72.3" r="2.8"/><circle cx="315.6" cy="67.0" r="2.8"/><circle cx="61.8" cy="97.6" r="2.8"/><circle cx="106.5" cy="107.6" r="2.8"/><circle cx="307.5" cy="165.0" r="2.8"/><circle cx="350.0" cy="143.6" r="2.8"/><circle cx="202.3" cy="94.1" r="2.8"/><circle cx="279.8" cy="126.6" r="2.8"/><circle cx="64.3" cy="114.2" r="2.8"/><circle cx="285.9" cy="130.4" r="2.8"/><circle cx="300.4" cy="105.7" r="2.8"/><circle cx="46.6" cy="104.3" r="2.8"/><circle cx="135.9" cy="113.0" r="2.8"/><circle cx="70.5" cy="99.2" r="2.8"/><circle cx="216.6" cy="94.3" r="2.8"/><circle cx="53.2" cy="102.5" r="2.8"/></g></svg>
<figcaption>قِمع محاكى. الانحراف المعياري للبواقي 0.44 في أدنى خُمس من القيم الملائَمة و3.41 في أعلى خُمس. وهذه بيانات السيناريو القِمعي (البذرة 114) في مستكشف <a href="/ar/modeling/diagnostics/residual-plots/">مخططات البواقي</a>.</figcaption>
</figure>
<p>ويدل اتساع الانتشار على أن تشتت البواقي يزداد كلما كبرت التنبؤات.</p>

<h2>8. علامات أخرى على عدم تجانس التباين</h2>
<p>قد تكشف مخططات البواقي أنماطًا عدة:</p>
<ul class="bullets">
<li>أشكال قِمعية؛</li>
<li>أشكال مروحية؛</li>
<li>سحب بواقٍ آخذة في الاتساع؛</li>
<li>سحب بواقٍ آخذة في الضيق؛</li>
<li>مجموعات متمايزة مختلفة التباين.</li>
</ul>
<p>وأي تغير منتظم في انتشار البواقي يستحق الانتباه.</p>

<h2>9. لماذا يتغير انتشار البواقي؟</h2>
<p>قد تنشئ عدمَ تجانس التباين عوامل عدة:</p>
<ul class="bullets">
<li>ازدياد طبيعي في التشتت؛</li>
<li>متنبئات ناقصة؛</li>
<li>اختلافات في القياس؛</li>
<li>شكل غير صحيح للنموذج؛</li>
<li>عدم تجانس المجتمع.</li>
</ul>
<p>وفهم المصدر يساعد غالبًا على تحديد أفضل حل.</p>

<h2>10. عدم تجانس التباين والتنبؤ</h2>
<p>قد يظل النموذج مفيدًا في التنبؤ مع وجود عدم تجانس التباين. لكن فترات التنبؤ قد تصبح غير دقيقة إذا أُهمل تغيّر التباين، فالمناطق ذات التشتت الأكبر تنطوي بطبيعتها على عدم يقين أكبر.</p>

<h2>11. الاختبارات الإحصائية الرسمية</h2>
<p>يُكمل المحللون التشخيص البصري أحيانًا باختبارات رسمية، من أشهرها:</p>
<ul class="bullets">
<li>اختبار بروش–باغان (Breusch–Pagan)؛</li>
<li>اختبار وايت (White)؛</li>
<li>اختبار غولدفلد–كوانت (Goldfeld–Quandt).</li>
</ul>
<p>وهي تقدّم دليلًا إحصائيًا على تغيّر التباين.</p>

<h2>12. التشخيص البصري يبقى مهمًا</h2>
<p>الاختبارات الرسمية مفيدة، لكن الفحص البصري يبقى ضروريًا؛ فقد تكشف العيّنات الكبيرة مخالفات طفيفة لا أهمية عملية لها، ومخططات البواقي تساعد على تقييم الأهمية العملية لا الدلالة الإحصائية وحدها.</p>
<div class="concept-box"><strong>منظور مهم:</strong><p>ينبغي أن يركّز التشخيص على ما إذا كان عدم تجانس التباين يؤثر فعلًا في الاستنتاجات، لا على مجرد وجوده.</p></div>

<h2>13. كيف يستجيب المحللون؟</h2>
<p>عند اكتشاف عدم تجانس التباين تتاح خيارات عدة:</p>
<ul class="bullets">
<li>تحويل المتغيرات؛</li>
<li>استعمال الانحدار الموزون؛</li>
<li>استعمال أخطاء معيارية حصينة؛</li>
<li>تعديل بنية النموذج.</li>
</ul>
<p>وتعتمد الاستجابة المناسبة على سبب المشكلة وشدتها.</p>

<h2>14. الأخطاء المعيارية الحصينة</h2>
<p>من الحلول الشائعة استعمال أخطاء معيارية حصينة من عدم تجانس التباين. وهي تُبقي تقديرات المعاملات كما هي وتحسّن تقديرات عدم اليقين، وتُستعمل على نطاق واسع في البحوث التطبيقية.</p>
<p>لميل الانحدار البسيط نكتب \(d_i=x_i-\bar x\) و\(S_{xx}=\sum d_i^2\)، ونرمز بـ \(e_i\) إلى البواقي وبـ \(h_i\) إلى قيم <a href="/ar/modeling/diagnostics/leverage/">الرفع</a>. تستعمل الصيغة الكلاسيكية تباين خطأ واحدًا مشتركًا \(s^2\):</p>
<div class="esa-math-ltr">
\[
\mathrm{SE_{classical}} = \sqrt{s^2/S_{xx}}
\]
</div>
<p>أما الصيغ الحصينة فتجعل كل مشاهدة تسهم بمربع بقيتها:</p>
<div class="esa-math-ltr">
\[
\mathrm{SE_{HC0}} = \frac{\sqrt{\sum d_i^2 e_i^2}}{S_{xx}}
\]
</div>
<div class="esa-math-ltr">
\[
\mathrm{SE_{HC3}} = \frac{\sqrt{\sum d_i^2 e_i^2 / (1-h_i)^2}}{S_{xx}}
\]
</div>
<p>HC0 هو مقدِّر وايت الأصلي. وهو مبرَّر في العيّنات الكبيرة، لكنه يميل إلى أن يكون أصغر من اللازم في العيّنات الصغيرة، لأن المربعات الصغرى تجذب الخط نحو النقاط عالية الرفع فتقلّص بواقيها. ويعوّض HC3 ذلك بقسمة كل بقية على \(1-h_i\). وبناءً على محاكاتهما يوصي لونغ وإرفن (Long &amp; Ervin, 2000) باستعمال HC3 حين يكون n مساويًا 250 أو أقل.</p>
<p>في R تستعمل الدالة <code dir="ltr">sandwich::vcovHC(fit)</code> الصيغة HC3 افتراضيًا، أما خيار robust في Stata فيستعمل HC1، وهو HC0 مع تصحيح لدرجات الحرية. فاذكر الصيغة التي استعملتها.</p>

<div class="concept-box" id="esa-rse-lab" data-locale="ar" aria-labelledby="esa-rse-title" style="min-width:0;overflow-wrap:anywhere">
<h3 id="esa-rse-title">مستكشف تفاعلي: الأخطاء المعيارية الكلاسيكية والحصينة</h3>
<p>يحاكي المستكشف 2,000 عيّنة من الخط <span dir="ltr" style="white-space:nowrap">y = 1 + 0.5x</span> بأخطاء طبيعية يعتمد انحرافها المعياري على x. ويلائم كل عيّنة بالمربعات الصغرى ثم يبني ثلاث فترات ثقة 95% للميل: <span dir="ltr" style="white-space:nowrap">b₁ ± t × SE</span>، بالخطأ المعياري الكلاسيكي أو HC0 أو HC3، وبدرجات حرية <span dir="ltr" style="white-space:nowrap">n − 2</span>. والطريقة الجيدة تغطي الميل الحقيقي 0.5 في نحو 95% من العيّنات. وتبقى قيم x ثابتة، فالانحراف المعياري الحقيقي للميل معروف بدقة.</p>
<div style="display:flex;flex-wrap:wrap;gap:1rem;align-items:end">
<label style="flex:1 1 180px">الانحراف المعياري للخطأ
<select id="esa-rse-pattern" style="width:100%;max-width:260px">
<option value="constant">ثابت: 1</option>
<option value="funnel">قِمعي: يزداد مع x</option>
<option value="ends" selected>الأكبر عند طرفي x</option>
<option value="middle">الأكبر في وسط x</option>
</select></label>
<label style="flex:1 1 180px">قيم x
<select id="esa-rse-design" style="width:100%;max-width:260px">
<option value="even" selected>متساوية التباعد</option>
<option value="skewed">ملتوية (بضع قيم كبيرة)</option>
</select></label>
<label style="flex:1 1 110px">حجم العيّنة n
<input id="esa-rse-n" type="number" min="10" max="300" step="1" value="50" dir="ltr" style="width:100%;max-width:130px"></label>
<label style="flex:1 1 110px">البذرة
<input id="esa-rse-seed" type="number" min="1" max="999999" step="1" value="117" dir="ltr" style="width:100%;max-width:130px"></label>
<button type="button" class="btn" id="esa-rse-run">احسب</button>
<button type="button" class="btn btn-outline" id="esa-rse-new">بذرة جديدة</button>
<button type="button" class="btn btn-outline" id="esa-rse-reset">إعادة ضبط</button>
</div>
<p id="esa-rse-status" role="status" aria-live="polite"></p>
<div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="نتائج المحاكاة للأخطاء المعيارية الثلاثة">
<table style="min-width:400px;width:100%">
<caption>2,000 عيّنة محاكاة</caption>
<thead><tr><th scope="col">الخطأ المعياري</th><th scope="col">المتوسط</th><th scope="col">المتوسط ÷ الانحراف المعياري الحقيقي</th><th scope="col">تغطية فترة 95%</th></tr></thead>
<tbody id="esa-rse-sim" dir="ltr"></tbody>
</table>
</div>
<figure style="margin:0;max-width:420px">
<svg id="esa-rse-chart" viewBox="0 0 360 220" role="img" aria-label="العيّنة المحاكاة الأولى وخطها الملائَم" dir="ltr" style="width:100%;height:auto"></svg>
<figcaption>العيّنة الأولى من العيّنات الألفين مع خط المربعات الصغرى.</figcaption>
</figure>
<div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="نتائج العيّنة المحاكاة الأولى">
<table style="min-width:300px;width:100%">
<caption>العيّنة الأولى: ميل واحد وثلاث فترات</caption>
<thead><tr><th scope="col">الخطأ المعياري</th><th scope="col">القيمة</th><th scope="col">فترة الثقة 95% للميل</th></tr></thead>
<tbody id="esa-rse-one" dir="ltr"></tbody>
</table>
</div>
<p><strong>الإعدادات الافتراضية</strong> (الأخطاء أكبر عند الطرفين، <span dir="ltr" style="white-space:nowrap">n = 50</span>، البذرة 117): لا يتجاوز متوسط الخطأ المعياري الكلاسيكي 0.77 من الانحراف المعياري الحقيقي، وتغطي فتراته الميل في 87.1% من العيّنات. ويغطي HC0 بنسبة 92.8% وHC3 بنسبة 94.3%. وزيادة العيّنة لا تصلح الفترة الكلاسيكية: فعند <span dir="ltr" style="white-space:nowrap">n = 200</span> تبقى تغطيتها 87.9% فقط.</p>
<p><strong>قد يكون الخطأ الكلاسيكي أكبر من اللازم أيضًا.</strong> فحين تكون الأخطاء أكبر في وسط x يبلغ متوسطه 1.55 ضعف الانحراف المعياري الحقيقي عند <span dir="ltr" style="white-space:nowrap">n = 50</span> وتغطي فتراته 99.7%: فهي صحيحة لكنها أوسع مما يلزم.</p>
<p><strong>الحصين لا يعني الدقيق تمامًا.</strong> فمع القِمع وقيم x الملتوية و<span dir="ltr" style="white-space:nowrap">n = 20</span> تكون التغطية 68.0% (الكلاسيكي) و75.6% (HC0) و88.8% (HC3). وHC3 أفضل الثلاثة لكنه يظل دون المطلوب، لأن بضع نقاط عالية الرفع تحمل معظم المعلومات عن الميل.</p>
<p>الخطأ المعياري لمونت كارلو في التغطية المحسوبة من 2,000 عيّنة نحو 0.5 نقطة مئوية قرب 95%. وقد قورنت الأخطاء المعيارية بحساب مصفوفي في NumPy، وقورنت التغطيات بمحاكاة مستقلة من 100,000 عيّنة لكل إعداد.</p>
</div>
<script src="/js/robust-se-lab.js" defer></script>
<p>تصلح الأخطاء المعيارية الحصينة تقدير عدم اليقين لا النموذج نفسه. فإذا كان الانتشار يتغير لأن المتوسط موصَّف توصيفًا خاطئًا فأصلح النموذج أولًا. وحين يكون نمط التباين معروفًا قد يعطي الانحدار الموزون معاملات أدق أيضًا.</p>
<p><small>المرجع: <span lang="en" dir="ltr">Long, J. S., &amp; Ervin, L. H. (2000). Using heteroscedasticity consistent standard errors in the linear regression model. <em>The American Statistician</em>, 54, 217–224.</span></small></p>

<h2>15. التحويلات</h2>
<p>قد تثبّت التحويلات التباين أحيانًا. ومن الأمثلة الشائعة:</p>
<ul class="bullets">
<li>التحويل اللوغاريتمي؛</li>
<li>تحويل الجذر التربيعي؛</li>
<li>تحويلات أخرى مثبّتة للتباين.</li>
</ul>
<p>وكثيرًا ما تخفف هذه المقاربات أنماط البواقي القِمعية.</p>

<h2>16. متى يكون عدم تجانس التباين خطيرًا؟</h2>
<p>يمكن التعامل غالبًا مع عدم التجانس الطفيف. أما الشديد فيثير قلقًا أكبر لأن:</p>
<ul class="bullets">
<li>الاستدلال يصبح غير موثوق؛</li>
<li>فترات الثقة قد تكون مضللة؛</li>
<li>القيم الاحتمالية قد تتشوّه.</li>
</ul>
<p>وينبغي أن توجّه شدةُ العواقب نوعَ الاستجابة.</p>

<h2>17. تحليل البواقي هو المفتاح</h2>
<p>نادرًا ما يُكتشف عدم تجانس التباين من مخرجات الانحدار وحدها؛ فتشخيص البواقي يكشف أنماطًا تخفيها الإحصاءات الملخصة. ولهذا تبقى مخططات البواقي من أثمن أدوات تقييم النماذج.</p>

<h2>18. الصورة الأشمل</h2>
<p>ثبات تباين الأخطاء افتراض مهم يدعم موثوقية الاستدلال الإحصائي. وحين يتغير الانتشار على نحو منتظم قد تصبح الأخطاء المعيارية وفترات الثقة غير موثوقة. وتساعد المخططات التشخيصية على كشف ذلك واختيار التصحيح المناسب.</p>
<div class="concept-box"><strong>الرسالة الأساسية:</strong><p>يحدث عدم تجانس التباين حين يتغير تباين الأخطاء على امتداد مدى التنبؤات، وعلامته المعتادة تغيّر انتشار البواقي. وقد تبقى تقديرات المعاملات معقولة، لكن تقديرات عدم اليقين قد تصبح غير موثوقة، ولذلك يلزم التقييم التشخيصي.</p></div>

<h2>19. ما التالي؟</h2>
<p>ليس انتشار البواقي السمة الوحيدة التي تُفحص في التشخيص؛ فقد تكون لمشاهدات مفردة بواقٍ كبيرة على غير المعتاد أو تأثير مفرط في النموذج. ويتناول الدرس التالي <a href="/ar/modeling/diagnostics/outliers/">القيم الشاذة والمشاهدات المؤثرة</a>.</p>

<div class="summary-box">
<h2>خلاصات الدرس</h2>
<ul class="bullets">
<li>يعني عدم تجانس التباين أن تباين الأخطاء يتغير، والبواقي تُظهر ذلك؛</li>
<li>مخططات البواقي هي الأداة التشخيصية الأولى لكشفه؛</li>
<li>الأنماط القِمعية علامات تحذير شائعة؛</li>
<li>يؤثر أساسًا في الأخطاء المعيارية والاستدلال؛</li>
<li>تبقى تقديرات المعاملات معقولة الدقة في الغالب؛</li>
<li>يمكن أن تُكمل الاختبارات الرسمية التشخيص البصري؛</li>
<li>الأخطاء المعيارية الحصينة حل شائع؛</li>
<li>تقييم تشتت البواقي ضروري لتحليل انحدار جدير بالثقة.</li>
</ul>
</div>

<div class="lesson-nav">
<a class="btn btn-outline" href="/ar/modeling/diagnostics/nonlinearity/">→ السابق: تشخيص اللاخطية</a>
<a class="btn" href="/ar/modeling/diagnostics/outliers/">التالي: القيم الشاذة والمشاهدات المؤثرة ←</a>
</div>
</div></section>
