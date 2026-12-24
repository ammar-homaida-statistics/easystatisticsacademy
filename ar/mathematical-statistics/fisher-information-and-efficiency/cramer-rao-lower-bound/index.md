---
layout: default
title: حد كرامر–راو الأدنى ومعلومات فيشر
description: "حد كرامر–راو الأدنى بالعربية: الشروط، والبرهان الكامل، والمقدِّرات المتحيزة، وعدة معلمات، وأمثلة محلولة، وحالة لا ينطبق فيها الحد، مع مختبر تفاعلي."
permalink: /ar/mathematical-statistics/fisher-information-and-efficiency/cramer-rao-lower-bound/
lang: ar
sidebar: false
learning_resource: true
translation_pair: cramer-rao-lower-bound
math: true
---
<style>
  #esa-crlb-lab, #esa-delta-lab {max-width:100%;min-width:0;overflow-wrap:anywhere}
  @media (max-width:760px) {
    .content-narrow {max-width:100%;min-width:0;overflow-x:clip}
    .esa-math-ltr {max-width:100%;min-width:0;overflow-x:auto}
  }
</style>

<section class="hero hero-section"><div class="hero-card">
<div class="badge-row"><span class="badge">الإحصاء الرياضي</span><span class="badge">معلومات فيشر</span><span class="badge">كفاءة التقدير</span></div>
<h1>حد كرامر–راو الأدنى للتباين</h1>
{% include lab-noscript.html %}
<p><a href="/mathematical-statistics/fisher-information-and-efficiency/cramer-rao-lower-bound/" lang="en" dir="ltr">English — Cramér–Rao Lower Bound</a></p>
<p class="lead">في النموذج المنتظم يضع حد كرامر–راو الأدنى (<span dir="ltr">Cramér–Rao Lower Bound, CRLB</span>) قيمة لا يمكن أن يقل عنها تباين أي مقدِّر غير متحيز. يحتاج الحد إلى شروط انتظام، وقد لا يصح دونها.</p>
<div class="hero-actions"><a class="btn btn-outline" href="/mathematical-statistics/fisher-information-and-efficiency/" lang="en" dir="ltr">Fisher Information block (English)</a><a class="btn" href="/mathematical-statistics/fisher-information-and-efficiency/cramer-rao-lower-bound/" lang="en" dir="ltr">English version</a></div>
</div></section>
<section class="section"><div class="content-narrow">
<h2>الهدف التعليمي</h2>
<p>صياغة الحد مع شروطه، وبرهانه، وتوسيعه إلى المقدِّرات المتحيزة وإلى عدة معلمات، والتعرف على نموذج لا ينطبق عليه.</p>
<h2>1. نص الحد وشروطه</h2>
<p>ليكن <span dir="ltr" style="white-space:nowrap">T</span> مقدِّرًا غير متحيز للمعلمة <span dir="ltr" style="white-space:nowrap">θ</span> ذا تباين منتهٍ، ولتكن <span dir="ltr" style="white-space:nowrap">I(θ)</span> معلومات فيشر في العيّنة كلها. عندئذٍ:</p>
<div class="esa-math-ltr" dir="ltr">\[
\operatorname{Var}_\theta(T) \ge \frac{1}{I(\theta)}.
\]</div>
<p>يصح الحد بهذه الشروط:</p>
<ul class="bullets">
<li>مجموعة القيم الممكنة للبيانات لا تعتمد على <span dir="ltr" style="white-space:nowrap">θ</span>.</li>
<li>لوغاريتم الإمكان قابل للاشتقاق بالنسبة إلى <span dir="ltr" style="white-space:nowrap">θ</span>، و<span dir="ltr" style="white-space:nowrap">θ</span> نقطة داخلية في فضاء المعلمة.</li>
<li>المعلومات <span dir="ltr" style="white-space:nowrap">I(θ)</span> موجبة ومنتهية.</li>
<li>يجوز إدخال الاشتقاق بالنسبة إلى <span dir="ltr" style="white-space:nowrap">θ</span> تحت إشارة التكامل، للكثافة <span dir="ltr" style="white-space:nowrap">f</span> وللجداء <span dir="ltr" style="white-space:nowrap">T f</span> معًا.</li>
<li><span dir="ltr" style="white-space:nowrap">T</span> غير متحيز لكل <span dir="ltr" style="white-space:nowrap">θ</span> في جوار القيمة المدروسة، لا عند قيمة واحدة فقط.</li>
</ul>
<p>لمناقشة هذه الشروط انظر <a href="/mathematical-statistics/likelihood-and-log-likelihood/regularity-conditions-preview/" hreflang="en" lang="en" dir="ltr">Regularity Conditions (English)</a>.</p>
<h2>2. البرهان</h2>
<p>لتكن <span dir="ltr" style="white-space:nowrap">f(x; θ)</span> كثافة العيّنة كلها. دالة الدرجة (<span dir="ltr" style="white-space:nowrap">score</span>) هي:</p>
<div class="esa-math-ltr" dir="ltr">\[
U(\theta) = \frac{\partial}{\partial\theta}\log f(x;\theta).
\]</div>
<p><strong>الخطوة 1: متوسط الدرجة صفر.</strong> تكامل الكثافة يساوي 1 لكل <span dir="ltr" style="white-space:nowrap">θ</span>، إذن تكامل مشتقتها يساوي 0:</p>
<div class="esa-math-ltr" dir="ltr">\[
E_\theta[U] = \int \frac{\partial f}{\partial\theta}\,dx = \frac{\partial}{\partial\theta} 1 = 0.
\]</div>
<p>ومن ثم <span dir="ltr" style="white-space:nowrap">Var(U) = E[U²] = I(θ)</span>.</p>
<p><strong>الخطوة 2: التغاير مع الدرجة.</strong> ليكن <span dir="ltr" style="white-space:nowrap">m(θ) = E[T]</span>. وبما أن متوسط الدرجة صفر:</p>
<div class="esa-math-ltr" dir="ltr">\[
\operatorname{Cov}_\theta(T,U) = E_\theta[TU] = \int T\,\frac{\partial f}{\partial\theta}\,dx = m'(\theta).
\]</div>
<p>هذه هي متطابقة الدرجة في النماذج المنتظمة. إذا كان المقدِّر غير متحيز للمعلمة فإن <span dir="ltr" style="white-space:nowrap">m(θ) = θ</span>، فيكون التغاير 1 وليس صفرًا.</p>
<p><strong>الخطوة 3: متباينة كوشي–شفارتس.</strong></p>
<div class="esa-math-ltr" dir="ltr">\[
[m'(\theta)]^2 \le \operatorname{Var}_\theta(T)\,I(\theta).
\]</div>
<p>بوضع <span dir="ltr" style="white-space:nowrap">m′(θ) = 1</span> والقسمة على <span dir="ltr" style="white-space:nowrap">I(θ)</span> نحصل على الحد.</p>
<p>تتحقق المساواة في كوشي–شفارتس عندما يكون <span dir="ltr" style="white-space:nowrap">T − θ</span> مضاعفًا للدرجة. يستخدم <a href="/mathematical-statistics/fisher-information-and-efficiency/efficiency-and-achieving-the-bound/" hreflang="en" lang="en" dir="ltr">Lesson 3 (English)</a> ذلك لبيان متى يتحقق الحد.</p>
<h2>3. المقدِّرات المتحيزة ودوال <span dir="ltr" style="white-space:nowrap">θ</span></h2>
<p>لم تستخدم الخطوات 1 إلى 3 عدم التحيز إلا في السطر الأخير. فلأي مقدِّر متوسطه <span dir="ltr" style="white-space:nowrap">m(θ)</span>:</p>
<div class="esa-math-ltr" dir="ltr">\[
\operatorname{Var}_\theta(T) \ge \frac{[m'(\theta)]^2}{I(\theta)}.
\]</div>
<p><strong>مقدِّر متحيز.</strong> نقلّص نسبة العيّنة: <span dir="ltr" style="white-space:nowrap">T = w p̂</span>. متوسطه <span dir="ltr" style="white-space:nowrap">wp</span>، إذن <span dir="ltr" style="white-space:nowrap">m′(p) = w</span> والحد هو <span dir="ltr" style="white-space:nowrap">w² p(1 − p)/n</span>. عند <span dir="ltr" style="white-space:nowrap">w = 0.9</span> و<span dir="ltr" style="white-space:nowrap">p = 0.30</span> و<span dir="ltr" style="white-space:nowrap">n = 20</span>:</p>
<div class="table-wrap" tabindex="0" role="region" aria-label="مقارنة النسبة غير المتحيزة والنسبة المقلَّصة">
<table style="display:table;min-width:0;white-space:normal">
<caption><span dir="ltr" style="white-space:nowrap">p = 0.30, n = 20</span></caption>
<thead><tr><th scope="col">المقدِّر</th><th scope="col">التباين</th><th scope="col">مربع التحيز</th><th scope="col">متوسط مربع الخطأ</th></tr></thead>
<tbody>
<tr><th scope="row"><span dir="ltr" style="white-space:nowrap">p̂</span></th><td dir="ltr">0.010500</td><td dir="ltr">0</td><td dir="ltr">0.010500</td></tr>
<tr><th scope="row"><span dir="ltr" style="white-space:nowrap">0.9 p̂</span></th><td dir="ltr">0.008505</td><td dir="ltr">0.000900</td><td dir="ltr">0.009405</td></tr>
</tbody></table></div>
<p>التباين <span dir="ltr" style="white-space:nowrap">0.008505</span> أقل من <span dir="ltr" style="white-space:nowrap">1/I = 0.0105</span>، ومتوسط مربع الخطأ أصغر أيضًا. لا يناقض هذا المبرهنة، لأن <span dir="ltr" style="white-space:nowrap">0.9 p̂</span> متحيز. وقد تنعكس المقارنة عند قيم أخرى للاحتمال <span dir="ltr" style="white-space:nowrap">p</span>.</p>
<p><strong>دالة في المعلمة.</strong> لتقدير <span dir="ltr" style="white-space:nowrap">g(p) = p(1 − p)</span> دون تحيز نضع <span dir="ltr" style="white-space:nowrap">m(p) = g(p)</span> و<span dir="ltr" style="white-space:nowrap">g′(p) = 1 − 2p</span>. الحد هو:</p>
<div class="esa-math-ltr" dir="ltr">\[
\frac{(1-2p)^2\,p(1-p)}{n} = 0.00168.
\]</div>
<p>تباين المقدِّر غير المتحيز <span dir="ltr" style="white-space:nowrap">n p̂(1 − p̂)/(n − 1)</span> هنا <span dir="ltr" style="white-space:nowrap">0.00191</span>، فهو لا يحقق الحد. وعند <span dir="ltr" style="white-space:nowrap">p = 0.5</span> يساوي الحد 0 بينما التباين <span dir="ltr" style="white-space:nowrap">0.00033</span>. الحد صحيح هناك، لكنه لا يفيد شيئًا.</p>
<h2>4. عدة معلمات</h2>
<p>إذا كانت المعلمة متجهًا فالمعلومات مصفوفة عناصرها:</p>
<div class="esa-math-ltr" dir="ltr">\[
I_{jk}(\theta) = \operatorname{Cov}_\theta(U_j, U_k).
\]</div>
<p>إذا كانت هذه المصفوفة قابلة للعكس، وكان <span dir="ltr" style="white-space:nowrap">T</span> غير متحيز للمتجه <span dir="ltr" style="white-space:nowrap">θ</span>، فإن المصفوفة الآتية شبه موجبة التحديد:</p>
<div class="esa-math-ltr" dir="ltr">\[
\operatorname{Cov}_\theta(T) - I(\theta)^{-1}.
\]</div>
<p>وبوجه خاص، لا يقل تباين مقدِّر <span dir="ltr" style="white-space:nowrap">θ<sub>j</sub></span> عن العنصر القطري رقم <span dir="ltr" style="white-space:nowrap">j</span> في <em>معكوس</em> المصفوفة. ولا يقل هذا العنصر أبدًا عن 1 مقسومًا على <span dir="ltr" style="white-space:nowrap">I<sub>jj</sub></span>: فعدم معرفة المعلمات الأخرى لا يمكن إلا أن يُنقص الدقة أو يبقيها كما هي.</p>
<p><strong>مثال.</strong> في النموذج <span dir="ltr" style="white-space:nowrap">y = β₀ + β₁x + ε</span> بأخطاء طبيعية، مع <span dir="ltr" style="white-space:nowrap">σ = 1</span> و<span dir="ltr" style="white-space:nowrap">x = 1, 2, 3, 4, 5</span>، مصفوفة المعلومات هي:</p>
<div class="esa-math-ltr" dir="ltr">\[
I = \begin{pmatrix} 5 & 15 \\ 15 & 55 \end{pmatrix}.
\]</div>
<ul class="bullets">
<li>الحد الثابت معلوم: حد تباين الميل <span dir="ltr" style="white-space:nowrap">1/55 = 0.018</span>.</li>
<li>الحد الثابت مجهول: الحد <span dir="ltr" style="white-space:nowrap">5/(5 × 55 − 15²) = 0.100</span>، وهو يساوي <span dir="ltr" style="white-space:nowrap">σ²/S<sub>xx</sub></span>، أي تباين ميل المربعات الصغرى.</li>
</ul>
<p>عدم معرفة الحد الثابت يجعل الحد هنا أكبر <span dir="ltr" style="white-space:nowrap">5.5</span> مرات.</p>
<h2>5. مثال: نموذج برنولي</h2>
<p>لعدد <span dir="ltr" style="white-space:nowrap">n</span> من مشاهدات برنولي المستقلة باحتمال <span dir="ltr" style="white-space:nowrap">p</span>، حيث <span dir="ltr" style="white-space:nowrap">0 &lt; p &lt; 1</span>:</p>
<div class="esa-math-ltr" dir="ltr">\[
I(p) = \frac{n}{p(1-p)}, \qquad \operatorname{Var}(\hat p) \ge \frac{p(1-p)}{n}.
\]</div>
<p>كُتب الحد هنا لأي مقدِّر <span dir="ltr" style="white-space:nowrap">p̂</span> غير متحيز للاحتمال <span dir="ltr" style="white-space:nowrap">p</span>. ونسبة العيّنة تحققه تمامًا.</p>
<h2>6. متى لا ينطبق الحد؟</h2>
<p>لتكن <span dir="ltr" style="white-space:nowrap">X₁, …, Xₙ</span> منتظمة التوزيع على <span dir="ltr" style="white-space:nowrap">(0, θ)</span>. تعتمد القيم الممكنة على <span dir="ltr" style="white-space:nowrap">θ</span>، فالشرط الأول غير متحقق. لوغاريتم الإمكان على القيم الممكنة هو <span dir="ltr" style="white-space:nowrap">−n log θ</span>، ومشتقته <span dir="ltr" style="white-space:nowrap">−n/θ</span>:</p>
<ul class="bullets">
<li>المشتقة ثابتة، فمتوسطها <span dir="ltr" style="white-space:nowrap">−n/θ</span> وليس 0. تنهار الخطوة 1 من البرهان.</li>
<li>لو استُخدم <span dir="ltr" style="white-space:nowrap">E[U²] = n²/θ²</span> على أنه «معلومات» لأعطى الحد <span dir="ltr" style="white-space:nowrap">θ²/n²</span>.</li>
</ul>
<p>المقدِّر <span dir="ltr" style="white-space:nowrap">T = (n + 1) max(Xᵢ)/n</span> غير متحيز، وتباينه:</p>
<div class="esa-math-ltr" dir="ltr">\[
\operatorname{Var}(T) = \frac{\theta^2}{n(n+2)} < \frac{\theta^2}{n^2}.
\]</div>
<p>عند <span dir="ltr" style="white-space:nowrap">n = 10</span> و<span dir="ltr" style="white-space:nowrap">θ = 1</span> يكون التباين <span dir="ltr" style="white-space:nowrap">0.00833</span>، أي أقل من الحد الخاطئ <span dir="ltr" style="white-space:nowrap">0.01000</span>. لا خلل في المبرهنة، فشروطها غير متحققة. افحص دائمًا مجموعة القيم الممكنة قبل استخدام <span dir="ltr" style="white-space:nowrap">1/I(θ)</span>.</p>
<h2>7. التفسير</h2>
<div class="grid grid-2">
<div class="card"><h3>حدّ وليس وعدًا</h3><p style="margin:0;">قد يكون الحد أقل من أصغر تباين يمكن أن يبلغه أي مقدِّر غير متحيز.</p></div>
<div class="card"><h3>يعتمد على النموذج</h3><p style="margin:0;">نموذج آخر للبيانات نفسها له معلومات أخرى وحد آخر.</p></div>
<div class="card"><h3>أثر حجم العيّنة</h3><p style="margin:0;">في البيانات المستقلة المتماثلة التوزيع تساوي المعلومات <span dir="ltr" style="white-space:nowrap">n</span> مرة معلومات مشاهدة واحدة، فيتناقص الحد مثل <span dir="ltr" style="white-space:nowrap">1/n</span>.</p></div>
<div class="card"><h3>التباين وليس متوسط مربع الخطأ</h3><p style="margin:0;">للمقدِّرات المتحيزة استخدم الصيغة العامة، وقارن متوسطات مربع الخطأ.</p></div>
</div>
<h2>8. مختبر تفاعلي: حد كرامر–راو في نموذج برنولي</h2>
<section class="concept-box" id="esa-crlb-lab" aria-labelledby="esa-crlb-title" style="max-width:100%;min-width:0;overflow-x:clip;overflow-wrap:anywhere">
<h3 id="esa-crlb-title">استكشاف دقّة التقدير في نموذج برنولي</h3>
<p>غيّر احتمال النجاح وحجم العينة. تُحسب المعلومات والحد والتباينان مباشرة وفق الصيغ الدقيقة، دون محاكاة عشوائية، حتى تكون المقارنة قابلة للتكرار.</p>
<div style="display:flex;gap:1rem;flex-wrap:wrap;align-items:end">
<label for="esa-crlb-p">احتمال النجاح p (بين 0 و1 حصراً)
<input id="esa-crlb-p" type="number" min="0.001" max="0.999" step="0.01" value="0.30" inputmode="decimal" dir="ltr" style="display:block;width:100%;max-width:12rem"></label>
<label for="esa-crlb-n">عدد المشاهدات n (من 1 إلى 500)
<input id="esa-crlb-n" type="number" min="1" max="500" step="1" value="20" inputmode="numeric" dir="ltr" style="display:block;width:100%;max-width:12rem"></label>
<button class="btn" id="esa-crlb-run" type="button">احسب الحد الأدنى</button>
<button class="btn btn-outline" id="esa-crlb-reset" type="button">إعادة الضبط</button>
</div>
<p id="esa-crlb-status" role="status" aria-live="polite"></p>
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,190px),1fr));gap:1rem">
<div class="example-box" style="min-width:0;overflow-wrap:anywhere"><h3>المعلومات والحد</h3><p>معلومات فيشر: <output id="esa-crlb-information" dir="ltr">—</output></p><p>حد كرامر–راو: <output id="esa-crlb-crlb" dir="ltr">—</output></p></div>
<div class="example-box" style="min-width:0;overflow-wrap:anywhere"><h3>متوسط العينة (مقدّر كفؤ)</h3><p>التباين: <output id="esa-crlb-variance-mean" dir="ltr">—</output></p><p>الكفاءة: <output id="esa-crlb-efficiency-mean" dir="ltr">—</output></p></div>
<div class="example-box" style="min-width:0;overflow-wrap:anywhere"><h3>المشاهدة الأولى X₁ (غير متحيّز)</h3><p>التباين: <output id="esa-crlb-variance-first" dir="ltr">—</output></p><p>الكفاءة: <output id="esa-crlb-efficiency-first" dir="ltr">—</output></p><p>التباين نسبةً إلى الحد: <output id="esa-crlb-ratio" dir="ltr">—</output></p></div>
</div>
<div class="esa-math-ltr" dir="ltr">\[
\operatorname{Efficiency}(\bar X)=100\%,\qquad
\operatorname{Efficiency}(X_1)=\frac{1}{n}\times100\%.
\]</div>
<p>عند <span dir="ltr">p=0.30</span> و<span dir="ltr">n=20</span> تكون معلومات فيشر نحو <span dir="ltr">95.238095</span>، وحد التباين <span dir="ltr">0.010500</span>، وتباين المشاهدة الأولى <span dir="ltr">0.210000</span>، وكفاءتها <span dir="ltr">5%</span>. وعند <span dir="ltr">n=1</span> يتطابق المقدّران ويحقق كلاهما الحد.</p>
<p><strong>تنبيه:</strong> تُستبعد القيمتان <span dir="ltr">p=0</span> و<span dir="ltr">p=1</span> من تطبيق صيغة حد كرامر–راو المنتظمة. جميع النتائج هنا مشروطة بفرض استقلال المشاهدات وتماثل توزيعها. تُعرض نسب الكفاءة للمقدّرات غير المتحيّزة فقط.</p>
</section>
<div class="summary-box"><h2>الخلاصة</h2><ul class="bullets">
<li>صياغة حد كرامر–راو مع شروطه.</li>
<li>برهانه بالدرجة ومتباينة كوشي–شفارتس.</li>
<li>استخدام صيغتي المقدِّرات المتحيزة وعدة معلمات.</li>
<li>التعرف على نموذج لا ينطبق عليه الحد.</li>
</ul></div>
<div class="lesson-nav"><a class="btn btn-outline" href="/ar/">الصفحة العربية الرئيسية</a><a class="btn" href="/mathematical-statistics/fisher-information-and-efficiency/cramer-rao-lower-bound/" lang="en" dir="ltr">English version</a></div>
</div></section>
<script src="/js/bernoulli-crlb-explorer.js" defer></script>
