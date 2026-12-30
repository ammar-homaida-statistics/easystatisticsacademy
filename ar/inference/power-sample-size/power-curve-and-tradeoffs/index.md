---
layout: default
title: منحنيات القوة والمفاضلات
description: "شرح عربي لتغيّر القوة الإحصائية مع حجم الأثر وحجم العيّنة ومستوى الدلالة والتباين، مع جداول قوة دقيقة لاختبار z ثنائي الطرف ومختبر تفاعلي لمنحنى القوة."
permalink: /ar/inference/power-sample-size/power-curve-and-tradeoffs/
lang: ar
sidebar: false
math: true
learning_resource: true
translation_pair: power-curve-and-tradeoffs
---
<section class="hero hero-section"><div class="hero-card">
<div class="badge-row"><span class="badge">الاستدلال</span><span class="badge">القوة وحجم العيّنة</span><span class="badge">تصميم الدراسات</span></div>
<h1>منحنيات القوة والمفاضلات</h1>
{% include lab-noscript.html %}
<p class="lead">تعتمد القوة الإحصائية على عدة عوامل متفاعلة.</p>
<p class="lead">وفهم هذه العلاقات يساعد الباحثين على تصميم دراسات فعّالة وغنية بالمعلومات في آن واحد.</p>
<p><a href="/inference/power-sample-size/power-curve-and-tradeoffs/" lang="en" dir="ltr">English version</a> · <a href="/ar/inference/power-sample-size/effect-size-and-practical-importance/">الدرس السابق: حجم الأثر والأهمية العملية</a></p>
</div></section>
<section><div class="content-narrow">

<section class="concept-box" id="esa-power-curve-lab" data-locale="ar" aria-labelledby="esa-pcurve-heading" style="min-width:0;overflow-wrap:anywhere">
<h2 id="esa-pcurve-heading">مختبر تفاعلي لمنحنى القوة الإحصائية</h2>
<p>استكشف <strong>اختبار z ثنائي الطرف لعيّنة واحدة</strong> لمتوسط مجتمع مع <strong>انحراف معياري σ معلوم</strong>، ومشاهدات مستقلة، ومشاهدات طبيعية أو تقريب طبيعي مناسب. حجم الأثر الحقيقي المعياري هو <span dir="ltr">δ = (μ − μ₀)/σ</span>. يستخدم هذا التوضيح أثرًا مفترضًا وσ معلومًا، لا حسابات توزيع t.</p>
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,160px),1fr));gap:12px">
<label for="esa-pcurve-effect">حجم الأثر المعياري δ<input id="esa-pcurve-effect" type="number" step="0.1" min="-3" max="3" value="0.5" dir="ltr" style="width:100%"></label>
<label for="esa-pcurve-n">حجم العيّنة n<input id="esa-pcurve-n" type="number" min="2" max="10000" step="1" value="40" dir="ltr" style="width:100%"></label>
<label for="esa-pcurve-alpha">مستوى الدلالة α<select id="esa-pcurve-alpha" style="width:100%"><option value="0.01">0.01</option><option value="0.05" selected>0.05</option><option value="0.1">0.10</option></select></label></div>
<p role="alert" id="esa-pcurve-error" hidden></p><div id="esa-pcurve-results" aria-live="polite">
<p>القوة <span dir="ltr">(1 − β)</span>: <strong><output id="esa-pcurve-power" dir="ltr">—</output></strong> · احتمال الخطأ من النوع الثاني β: <output id="esa-pcurve-beta" dir="ltr">—</output> · القيمة الحرجة <span dir="ltr">|z|</span>: <output id="esa-pcurve-critical" dir="ltr">—</output> · الإزاحة <span dir="ltr">δ√n</span>: <output id="esa-pcurve-noncentrality" dir="ltr">—</output></p></div>
<svg id="esa-pcurve-chart" role="img" viewBox="0 0 630 235" style="display:block;width:100%;height:auto;direction:ltr" aria-label="منحنى القوة مقابل حجم العيّنة مع حجم العيّنة المختار"></svg>
<button class="btn btn-outline" type="button" id="esa-pcurve-reset">إعادة المثال</button>
<p class="muted-mini">تُحسب القوة بالصيغة <span dir="ltr">Φ(−z₁₋α/₂ − δ√n) + 1 − Φ(z₁₋α/₂ − δ√n)</span>. زيادة α تزيد القوة عمومًا لكنها تزيد معدل الخطأ من النوع الأول تحت الفرضية الصفرية. وعند <span dir="ltr">δ = 0</span> يساوي احتمال الرفض α. ولا تعوّض زيادة n عن الافتراضات المتحيزة أو عدم الاستقلال أو المقارنات المتعددة غير المحسوبة. والقوة احتمال تخطيطي قائم على نموذج، لا ضمان بأن تجد الدراسة دلالة.</p>
</section>
<script defer src="/js/z-test-power-curve.js"></script>

<h2>1. مراجعة: ما القوة؟</h2>
<p>القوة الإحصائية احتمال اكتشاف أثر حقيقي بشكل صحيح:</p>
<div class="esa-long-math" dir="ltr" tabindex="0" role="region" aria-label="تعريف القوة">\[\text{Power}=P(\text{reject }H_0\mid H_0\text{ false; specified alternative})=1-\beta\]</div>
<p>حيث β احتمال الخطأ من النوع الثاني، و<span dir="ltr">1 − β</span> احتمال اكتشاف أثر حقيقي عند بديل محدد.</p>

<h2>2. القوة ليست ثابتة</h2>
<p>القوة ليست خاصية متأصلة في الاختبار، بل تتغير بحسب ظروف الدراسة.</p>
<div class="concept-box"><strong>فكرة مهمة:</strong><p>قد يكون للاختبار نفسه قوة منخفضة جدًا في دراسة وقوة عالية جدًا في دراسة أخرى.</p></div>

<h2>3. المحددات الأربعة الرئيسية للقوة</h2>
<ul class="bullets">
<li>حجم الأثر؛</li>
<li>حجم العيّنة؛</li>
<li>مستوى الدلالة (α)؛</li>
<li>التباين (الضوضاء).</li>
</ul>
<p>وفي حالة اختبار z لمتوسط تجتمع هذه العوامل في الإزاحة \(\delta\sqrt n\) والقيمة الحرجة \(z_{1-\alpha/2}\):</p>
<div dir="ltr">\[\delta=\frac{\mu-\mu_0}{\sigma},\qquad \pi=\Phi(-c-\delta\sqrt n)+\Phi(\delta\sqrt n-c)\]</div>
<p>حيث \(c=z_{1-\alpha/2}\).</p>

<h2>4. ما منحنى القوة؟</h2>
<p>يبيّن منحنى القوة كيف تتغير القوة مع تغيّر أحد العوامل، مثل حجم الأثر الحقيقي أو حجم العيّنة. فالآثار الصغيرة تعطي قوة منخفضة، والكبيرة قوة عالية، ويرتفع المنحنى عادةً مع زيادة حجم الأثر. وعند الأثر الصفري يساوي ارتفاع المنحنى α بالضبط.</p>

<h2>5. حجم الأثر والقوة</h2>
<p>الآثار الكبيرة أسهل تمييزًا عن التباين العشوائي.</p>
<div class="concept-box"><strong>قاعدة عامة:</strong><p>زيادة حجم الأثر تزيد القوة.</p></div>

<h2>6. حجم العيّنة والقوة</h2>
<p>العيّنات الأكبر تقلّل تباين المعاينة، لأن الخطأ المعياري \(\sigma/\sqrt n\) يتناقص مع n، فيسهل اكتشاف الآثار الحقيقية.</p>
<div class="concept-box"><strong>قاعدة عامة:</strong><p>زيادة حجم العيّنة تزيد القوة.</p></div>

<h2>7. جدول محسوب</h2>
<p>القوة الدقيقة لاختبار z ثنائي الطرف (σ معلوم) عند تغيير عامل واحد في كل مرة؛ والصف المميَّز هو المثال الافتراضي في المختبر:</p>
<div class="table-wrap"><table>
<caption>القوة المحسوبة لقيم مختلفة من δ وn وα</caption>
<thead><tr><th scope="col">δ</th><th scope="col">n</th><th scope="col">α</th><th scope="col">القوة</th></tr></thead>
<tbody>
<tr><td dir="ltr">0.5</td><td>10</td><td dir="ltr">0.05</td><td dir="ltr">0.3526</td></tr>
<tr><td dir="ltr">0.5</td><td>20</td><td dir="ltr">0.05</td><td dir="ltr">0.6088</td></tr>
<tr><th scope="row" dir="ltr">0.5</th><th scope="row">40</th><th scope="row" dir="ltr">0.05</th><th scope="row" dir="ltr">0.8854</th></tr>
<tr><td dir="ltr">0.5</td><td>80</td><td dir="ltr">0.05</td><td dir="ltr">0.9940</td></tr>
<tr><td dir="ltr">0.5</td><td>40</td><td dir="ltr">0.01</td><td dir="ltr">0.7212</td></tr>
<tr><td dir="ltr">0.5</td><td>40</td><td dir="ltr">0.10</td><td dir="ltr">0.9354</td></tr>
<tr><td dir="ltr">0.2</td><td>40</td><td dir="ltr">0.05</td><td dir="ltr">0.2441</td></tr>
<tr><td dir="ltr">0.8</td><td>40</td><td dir="ltr">0.05</td><td dir="ltr">0.9990</td></tr>
<tr><td dir="ltr">0</td><td>40</td><td dir="ltr">0.05</td><td dir="ltr">0.0500</td></tr>
</tbody></table></div>
<p>لاحظ أن مضاعفة n من 10 إلى 20 ترفع القوة كثيرًا، بينما تعطي مضاعفتها من 40 إلى 80 مكسبًا أصغر لأن المنحنى يقترب من 1. وعند <span dir="ltr">δ = 0</span> لا توجد «قوة»، بل احتمال رفض خاطئ يساوي α.</p>

<h2>8. مستوى الدلالة والقوة، وثمن زيادة α</h2>
<p>يحدد مستوى الدلالة α مقدار الدليل المطلوب لرفض الفرضية الصفرية؛ وα الأكبر يعني قاعدة قرار أقل صرامة، فتزيد القوة. لكن رفع α يزيد أيضًا احتمال الخطأ من النوع الأول، وهذه من أهم المفاضلات في الاستدلال الإحصائي.</p>
<div class="table-wrap"><table>
<caption>أثر تغيير α في القوة وفي خطر الخطأ من النوع الأول</caption>
<thead><tr><th scope="col">التغيير</th><th scope="col">القوة</th><th scope="col">خطر الخطأ من النوع الأول</th></tr></thead>
<tbody>
<tr><td>زيادة α</td><td>أعلى</td><td>أعلى</td></tr>
<tr><td>إنقاص α</td><td>أقل</td><td>أقل</td></tr>
</tbody></table></div>

<h2>9. التباين والقوة</h2>
<p>التباين الأكبر يعني ضوضاء أكثر في البيانات، فيصعب تمييز الآثار الحقيقية عن التقلبات العشوائية. ولأن الأثر المعياري هو \((\mu-\mu_0)/\sigma\)، فإن مضاعفة σ مع ثبات الفرق الخام تنصّف δ.</p>
<div class="concept-box"><strong>قاعدة عامة:</strong><p>زيادة التباين تنقص القوة.</p></div>

<h2>10. الإشارة مقابل الضوضاء</h2>
<p>يتضمن الاستدلال الإحصائي غالبًا التمييز بين الإشارة (الأثر الحقيقي) والضوضاء (التباين العشوائي)، وتكون القوة عالية عندما تكون الإشارة كبيرة مقارنة بالضوضاء. ولهذا تُعدّ القياسات الأدق والتصاميم الزوجية أو المعدَّلة بمتغيرات مرافقة طرقًا لرفع القوة دون زيادة n.</p>

<h2>11. لماذا لا يمكن تعظيم كل شيء؟</h2>
<p>يواجه الباحثون قيودًا عملية: الميزانية، والوقت، وتوفر المشاركين، والاعتبارات الأخلاقية. ويريدون في الوقت نفسه قوة عالية، ومعدل خطأ من النوع الأول منخفضًا، وحجم عيّنة معقولًا، ونادرًا ما تتحقق الثلاثة معًا.</p>
<div class="concept-box"><strong>تحدّي التصميم:</strong><p>التخطيط الإحصائي في جوهره موازنة بين المخاطرة والدقة والموارد المتاحة.</p></div>

<h2>12. تحليل القوة قبل جمع البيانات</h2>
<p>يُجرى تحليل القوة عادةً قبل بدء الدراسة للإجابة عن أسئلة مثل: كم مشاركًا نحتاج؟ ما حجم الأثر الذي يمكن اكتشافه واقعيًا؟ ما مستوى القوة المستهدف؟ ويجب أن يُبنى الأثر المفترض على أصغر أثر ذي أهمية عملية أو على أدلة سابقة موثوقة، لا على نتيجة الدراسة نفسها؛ فـ«القوة اللاحقة» المحسوبة من الأثر المشاهَد لا تضيف معلومات تتجاوز القيمة الاحتمالية.</p>
<div class="table-wrap"><table>
<caption>أهداف القوة الشائعة</caption>
<thead><tr><th scope="col">القوة المستهدفة</th><th scope="col">التفسير الشائع</th></tr></thead>
<tbody>
<tr><td dir="ltr">0.80</td><td>هدف تخطيط شائع، وليس حدًّا أدنى عامًّا</td></tr>
<tr><td dir="ltr">0.90</td><td>حماية أقوى من الخطأ من النوع الثاني</td></tr>
<tr><td dir="ltr">0.95</td><td>قدرة اكتشاف عالية جدًا</td></tr>
</tbody></table></div>

<h2>13. الصورة الأكبر</h2>
<p>لا تتحدد القوة بكمية واحدة، بل تنشأ من تفاعل حجم الأثر وحجم العيّنة ومستوى الدلالة والتباين. ويجمع تحليل القوة مفاهيم الدروس السابقة: حجم الأثر، وتباين المعاينة، واختبار الفرضيات، والخطأين من النوعين الأول والثاني، وتصميم الدراسة.</p>
<div class="concept-box"><strong>الرسالة الأساسية:</strong><p>توضّح منحنيات القوة كيف يتغير احتمال اكتشاف أثر حقيقي مع تغيّر ظروف الدراسة. فالآثار الأكبر والعيّنات الأكبر ومستويات الدلالة الأعلى تزيد القوة عمومًا، بينما يقلّلها التباين الأكبر.</p></div>

<h2>14. ماذا بعد؟</h2>
<p>من أشهر تطبيقات تحليل القوة تحديد عدد المشاهدات اللازم للدراسة. يقدّم الدرس التالي حسابات حجم العيّنة لتقدير المتوسط واختباره، ومعه مختبر يحسب حجم العيّنة الدقيق لاختبار t.</p>

<div class="summary-box">
<h2>خلاصة الدرس</h2>
<ul class="bullets">
<li>تبيّن منحنيات القوة كيف تتغير القوة مع تغيّر حجم الأثر أو حجم العيّنة.</li>
<li>الآثار الأكبر تزيد القوة عمومًا.</li>
<li>العيّنات الأكبر تزيد القوة عمومًا، مع عوائد متناقصة قرب 1.</li>
<li>زيادة α تزيد القوة لكنها تزيد خطر الخطأ من النوع الأول.</li>
<li>التباين الأكبر يقلّل القوة.</li>
<li>القوة تعكس التوازن بين الإشارة والضوضاء.</li>
<li>تصميم الدراسة موازنة بين القوة ومعدلات الخطأ والموارد.</li>
<li>تحليل القوة أداة أساسية للتخطيط قبل جمع البيانات.</li>
</ul>
</div>

<div class="lesson-nav">
<a class="btn btn-outline" href="/ar/inference/power-sample-size/effect-size-and-practical-importance/">→ السابق: حجم الأثر والأهمية العملية</a>
<a class="btn" href="/ar/inference/power-sample-size/sample-size-for-mean/">التالي: حجم العيّنة لتقدير المتوسط واختباره ←</a>
</div>
</div></section>
