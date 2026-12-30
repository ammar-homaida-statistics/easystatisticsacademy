---
layout: default
title: "الاحتمالات: ملخص للطباعة"
description: "الاحتمالات في ملخص قصير للطباعة: ست قواعد مع أمثلة مدقَّقة، واثنا عشر توزيعًا مع المتوسط والتباين، ونظريتان، وأخطاء شائعة، وشيفرة R."
permalink: /ar/probability/summary/
lang: ar
sidebar: false
learning_resource: true
translation_pair: probability-summary
math: true
---
<style>
#esa-print-summary[hidden]{display:none}
.esa-pb-cards .card{min-width:0}
.esa-pb-table :is(th,td){text-align:center!important}
.esa-pb-table :is(.esa-pb-f,th){white-space:nowrap}
@media print{@page{size:A4;margin:8mm 12mm}.esa-lesson-toc,noscript{display:none!important}.hero-card{padding:6px 12px!important}main{font-size:9.5pt!important;line-height:1.35!important}.lead{font-size:10pt!important}.esa-pb-table :is(th,td){padding:2px 6px!important}main li{margin:0!important}.esa-pb-cards{display:grid!important;grid-template-columns:1fr 1fr!important;gap:8px!important}.esa-pb-cards .card{break-inside:avoid;padding:8px!important}.esa-pb-cards .esa-math-ltr{overflow:visible!important}mjx-container[display]{margin:.1em 0!important}.hero-card a[lang]{display:none!important}main h1{font-size:18pt!important;margin:0!important}main h2{font-size:13pt!important}main pre,main pre code{line-height:1.25!important}main section.section{margin:0 0 .25em!important}.lesson-nav,.badge-row{display:none!important}main p,main ul,main h2,main h3{margin-top:.35em!important;margin-bottom:.35em!important}main section{padding:0!important;margin:0 0 .6em!important}main .table-wrap,main pre{break-inside:avoid}main h2{break-after:avoid}main pre,main pre code{background:#fff!important;color:#111!important}main pre{border:1px solid #999!important;padding:6px!important;margin:.3em 0!important}}
</style>
<section class="hero hero-lesson">
  <div class="hero-card">
    <div class="badge-row"><span class="badge">الاحتمالات</span><span class="badge">ملخص</span></div>
    <h1>الاحتمالات: ملخص</h1>
    <p><a href="/probability/summary/" lang="en" dir="ltr">English version</a></p>
    <p class="lead">ست قواعد واثنا عشر توزيعًا ونظريتان والأخطاء المعتادة. للمراجعة بعد الدروس أو للطباعة.</p>
    <div class="hero-actions">
      <button type="button" class="btn" id="esa-print-summary" hidden>اطبع هذا الملخص</button>
      <a class="btn btn-outline" href="/ar/probability/">جميع وحدات الاحتمالات</a>
    </div>
    <noscript><p class="muted-mini">للطباعة استخدم أمر الطباعة في المتصفح.</p></noscript>
  </div>
</section>

<section class="section">
  <h2>قبل الحساب</h2>
<ol class="bullets">
  <li>اكتب النتائج والحدث. هل النتائج متساوية الاحتمال؟</li>
  <li>هل يوجد شيء معلوم مسبقًا؟ إذن فالاحتمال <a href="/ar/probability/conditional/what-is-conditional-probability/">شرطي</a>.</li>
  <li>لعبارة «واحد على الأقل» استخدم المتمم: <span dir="ltr">P(at least one) = 1 − P(none)</span>.</li>
</ol>
</section>

<section class="section">
  <h2>ست قواعد مع أمثلة مدقَّقة</h2>
<div class="grid grid-2 esa-pb-cards">
  <div class="card">
    <h3><a href="/ar/probability/basics/union-intersection-and-venn-thinking/">A أو B</a></h3>
    <div class="esa-math-ltr" dir="ltr" style="max-width:100%;overflow-x:auto">\[ P(A\cup B)=P(A)+P(B)-P(A\cap B) \]</div>
    <p><strong>الاستخدام:</strong> اطرح التقاطع كي لا يُحسب مرتين.</p>
    <p><strong>مثال:</strong> ورقة واحدة، ملك أو قلب: <span dir="ltr">4/52 + 13/52 − 1/52 = 16/52 = 0.308</span>.</p>
  </div>
  <div class="card">
    <h3><a href="/ar/probability/conditional/multiplication-rule/">A وB</a></h3>
    <div class="esa-math-ltr" dir="ltr" style="max-width:100%;overflow-x:auto">\[ P(A\cap B)=P(A)\,P(B\mid A) \]</div>
    <p><strong>الاستخدام:</strong> للحدثين المستقلين يكون العامل الثاني <span dir="ltr" style="white-space:nowrap">P(B)</span>.</p>
    <p><strong>مثال:</strong> ورقتا آس دون إرجاع: <span dir="ltr" style="white-space:nowrap">4/52 × 3/51 = 0.0045</span>.</p>
  </div>
  <div class="card">
    <h3><a href="/ar/probability/conditional/law-of-total-probability/">الاحتمال الكلي</a></h3>
    <div class="esa-math-ltr" dir="ltr" style="max-width:100%;overflow-x:auto">\[ P(B)=\sum_i P(A_i)\,P(B\mid A_i) \]</div>
    <p><strong>الاستخدام:</strong> يجب ألا تتداخل الحالات A<sub>i</sub> وأن تغطي كل شيء.</p>
    <p><strong>مثال:</strong> اختبار بانتشار 1% وحساسية 95% ونوعية 95%: <span dir="ltr">P(+) = 0.0095 + 0.0495 = 0.059</span>.</p>
  </div>
  <div class="card">
    <h3><a href="/ar/probability/conditional/bayes-theorem/">نظرية بايز</a></h3>
    <div class="esa-math-ltr" dir="ltr" style="max-width:100%;overflow-x:auto">\[ P(A\mid B)=\frac{P(A)\,P(B\mid A)}{P(B)} \]</div>
    <p><strong>الاستخدام:</strong> تعكس اتجاه الشرط. والمعدل الأساسي <span dir="ltr" style="white-space:nowrap">P(A)</span> مهم.</p>
    <p><strong>مثال:</strong> الاختبار نفسه: <span dir="ltr" style="white-space:nowrap">0.0095/0.059 = 0.161</span>. فلا يصح إلا 16.1% من النتائج الموجبة.</p>
  </div>
  <div class="card">
    <h3><a href="/ar/probability/expectation-variance/variance-rules-and-sums/">تباين المجموع</a></h3>
    <div class="esa-math-ltr" dir="ltr" style="max-width:100%;overflow-x:auto">\[ \operatorname{Var}(X\pm Y)=\sigma_X^2+\sigma_Y^2\pm 2\operatorname{Cov}(X,Y) \]</div>
    <p><strong>الاستخدام:</strong> التغاير صفر للمتغيرين المستقلين. أما المتوسطات فتُجمع دائمًا.</p>
    <p><strong>مثال:</strong> انحرافان معياريان 3 و4 وارتباط 0.5: <span dir="ltr">Var(X + Y) = 9 + 16 + 12 = 37</span>، والانحراف المعياري 6.08. وللفرق <span dir="ltr" style="white-space:nowrap">X − Y</span>: التباين 13 والانحراف المعياري 3.61.</p>
  </div>
  <div class="card">
    <h3><a href="/ar/probability/lln-clt/normal-approximation/">متوسط n قيمة</a></h3>
    <div class="esa-math-ltr" dir="ltr" style="max-width:100%;overflow-x:auto">\[ \bar X\approx N\!\left(\mu,\ \frac{\sigma^2}{n}\right) \]</div>
    <p><strong>الاستخدام:</strong> قيم مستقلة بتباين منتهٍ، وn كبير بما يناسب شكل التوزيع.</p>
    <p><strong>مثال:</strong> <span dir="ltr" style="white-space:nowrap">μ = 170</span>، <span dir="ltr" style="white-space:nowrap">σ = 12</span>، <span dir="ltr" style="white-space:nowrap">n = 100</span>: الخطأ المعياري 1.2، و<span dir="ltr" style="white-space:nowrap">P(X̄ &gt; 172) = 0.048</span>.</p>
  </div>
</div>
</section>

<section class="section">
  <h2>اثنا عشر توزيعًا</h2>
<div class="table-wrap"><table class="esa-pb-table" style="white-space:normal"><caption>التوزيعات المنفصلة: أعداد</caption><thead><tr><th scope="col">التوزيع</th><th scope="col">ما يصفه</th><th scope="col">المتوسط</th><th scope="col">التباين</th></tr></thead><tbody><tr><th scope="row"><a href="/ar/probability/distributions/bernoulli-distribution/">برنولي</a> <span dir="ltr" style="white-space:nowrap">(p)</span></th><td>محاولة واحدة، 1 أو 0</td><td class="esa-pb-f" dir="ltr">p</td><td class="esa-pb-f" dir="ltr">p(1 − p)</td></tr><tr><th scope="row"><a href="/ar/probability/distributions/binomial-distribution/">ذو الحدين</a> <span dir="ltr" style="white-space:nowrap">(n, p)</span></th><td>عدد النجاحات في n محاولة مستقلة</td><td class="esa-pb-f" dir="ltr">np</td><td class="esa-pb-f" dir="ltr">np(1 − p)</td></tr><tr><th scope="row"><a href="/ar/probability/distributions/hypergeometric-distribution/">فوق الهندسي</a> <span dir="ltr" style="white-space:nowrap">(N, K, n)</span></th><td>عدد النجاحات في n سحبة دون إرجاع، حيث K من N نجاحات</td><td class="esa-pb-f" dir="ltr">nK/N</td><td class="esa-pb-f" dir="ltr">n(K/N)(1 − K/N)(N − n)/(N − 1)</td></tr><tr><th scope="row"><a href="/ar/probability/distributions/geometric-distribution/">الهندسي</a> <span dir="ltr" style="white-space:nowrap">(p)</span></th><td>عدد المحاولات حتى أول نجاح، بما فيها محاولة النجاح</td><td class="esa-pb-f" dir="ltr">1/p</td><td class="esa-pb-f" dir="ltr">(1 − p)/p²</td></tr><tr><th scope="row"><a href="/ar/probability/distributions/negative-binomial-distribution/">السالب ذو الحدين</a> <span dir="ltr" style="white-space:nowrap">(r, p)</span></th><td>عدد المحاولات حتى النجاح رقم r، بما فيها محاولة النجاح</td><td class="esa-pb-f" dir="ltr">r/p</td><td class="esa-pb-f" dir="ltr">r(1 − p)/p²</td></tr><tr><th scope="row"><a href="/ar/probability/distributions/poisson-distribution/">بواسون</a> <span dir="ltr" style="white-space:nowrap">(λ)</span></th><td>عدد الأحداث في مدة ثابتة بمعدل ثابت</td><td class="esa-pb-f" dir="ltr">λ</td><td class="esa-pb-f" dir="ltr">λ</td></tr></tbody></table></div>
<div class="table-wrap"><table class="esa-pb-table" style="white-space:normal"><caption>التوزيعات المتصلة: قياسات</caption><thead><tr><th scope="col">التوزيع</th><th scope="col">ما يصفه</th><th scope="col">المتوسط</th><th scope="col">التباين</th></tr></thead><tbody><tr><th scope="row"><a href="/ar/probability/distributions/uniform-distribution/">المنتظم</a> <span dir="ltr" style="white-space:nowrap">(a, b)</span></th><td>كثافة واحدة لكل القيم بين a وb</td><td class="esa-pb-f" dir="ltr">(a + b)/2</td><td class="esa-pb-f" dir="ltr">(b − a)²/12</td></tr><tr><th scope="row"><a href="/ar/probability/distributions/normal-distribution/">الطبيعي</a> <span dir="ltr" style="white-space:nowrap">(μ, σ²)</span></th><td>قياسات متماثلة؛ ومتوسطات قيم كثيرة</td><td class="esa-pb-f" dir="ltr">μ</td><td class="esa-pb-f" dir="ltr">σ²</td></tr><tr><th scope="row"><a href="/ar/probability/distributions/exponential-distribution/">الأسي</a> <span dir="ltr" style="white-space:nowrap">(λ)</span></th><td>زمن الانتظار حتى الحدث التالي بمعدل λ</td><td class="esa-pb-f" dir="ltr">1/λ</td><td class="esa-pb-f" dir="ltr">1/λ²</td></tr><tr><th scope="row"><a href="/ar/probability/distributions/gamma-distribution/">غاما</a> <span dir="ltr" style="white-space:nowrap">(α, λ)</span></th><td>زمن الانتظار حتى الحدث رقم α إذا كان α عددًا صحيحًا</td><td class="esa-pb-f" dir="ltr">α/λ</td><td class="esa-pb-f" dir="ltr">α/λ²</td></tr><tr><th scope="row"><a href="/ar/probability/distributions/beta-distribution/">بيتا</a> <span dir="ltr" style="white-space:nowrap">(α, β)</span></th><td>نسبة بين 0 و1</td><td class="esa-pb-f" dir="ltr">α/(α + β)</td><td class="esa-pb-f" dir="ltr">αβ/[(α + β)²(α + β + 1)]</td></tr><tr><th scope="row"><a href="/ar/probability/distributions/lognormal-distribution/">اللوغاريتمي الطبيعي</a> <span dir="ltr" style="white-space:nowrap">(μ, σ²)</span></th><td>قيم موجبة لوغاريتمها طبيعي</td><td class="esa-pb-f" dir="ltr">exp(μ + σ²/2)</td><td class="esa-pb-f" dir="ltr">[exp(σ²) − 1] exp(2μ + σ²)</td></tr></tbody></table></div>
<p>λ معدل: عدد الأحداث في وحدة الزمن. وتستخدم بعض الكتب بدلًا منه مقياس الزمن <span dir="ltr" style="white-space:nowrap">1/λ</span>. أما المعلمتان μ وσ² في التوزيع اللوغاريتمي الطبيعي فتخصان اللوغاريتم لا القيم نفسها.</p>
</section>

<section class="section">
  <h2>نظريتان عن المتوسطات</h2>
<ul class="bullets">
  <li><strong><a href="/ar/probability/lln-clt/law-of-large-numbers/">قانون الأعداد الكبيرة</a>:</strong> لقيم مستقلة من توزيع واحد له متوسط منتهٍ يقترب متوسط القيم من ذلك المتوسط. فالانحرافات السابقة تُخفَّف ولا تُعوَّض.</li>
  <li><strong><a href="/ar/probability/lln-clt/central-limit-theorem/">نظرية الحد المركزي</a>:</strong> إذا كان التباين منتهيًا أيضًا اقترب توزيع المتوسط من الطبيعي. ويعتمد حجم n اللازم على شكل التوزيع؛ فالعدد 30 ليس قانونًا.</li>
</ul>
</section>

<section class="section">
  <h2>أخطاء شائعة</h2>
<ul class="bullets">
  <li><strong><a href="/ar/probability/conditional/base-rate-neglect-and-fallacies/">قراءة <span dir="ltr" style="white-space:nowrap">P(A | B)</span> على أنها <span dir="ltr" style="white-space:nowrap">P(B | A)</span></a>:</strong> في مثال الاختبار الأولى 16.1% والثانية 95%.</li>
  <li><strong><a href="/ar/probability/basics/independence-vs-disjointness/">اعتبار المتنافي مستقلًا</a>:</strong> إذا كان A يستبعد B فمعرفة A تخبرك بالكثير عن B.</li>
  <li><strong><a href="/ar/probability/expectation-variance/correlation/">اعتبار الارتباط 0 استقلالًا</a>:</strong> إذا أخذ X القيم <span dir="ltr" style="white-space:nowrap">−1, 0, 1</span> باحتمالات متساوية وكان <span dir="ltr" style="white-space:nowrap">Y = X²</span> فالارتباط 0، مع أن X يحدد Y.</li>
  <li><strong><a href="/ar/probability/random-variables/continuous-random-variables/">قراءة الكثافة على أنها احتمال</a>:</strong> قد تتجاوز الكثافة 1. فالمساحات وحدها احتمالات.</li>
  <li><strong><a href="/ar/probability/expectation-variance/variance-rules-and-sums/">جمع الانحرافات المعيارية</a>:</strong> للمتغيرات المستقلة تُجمع التباينات: فمن 3 و4 نحصل على 5 لا على 7.</li>
</ul>
</section>

<section class="section">
  <h2>في R</h2>
<div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="شيفرة R">
<pre dir="ltr"><code>dbinom(3, 10, 0.2)                   # P(X = 3):  0.2013
pbinom(3, 10, 0.2)                   # P(X &lt;= 3): 0.8791
ppois(2, lambda = 4)                 # P(X &lt;= 2): 0.2381
1 - pnorm(172, mean = 170, sd = 1.2) # P(X &gt; 172): 0.0478
qnorm(0.975)                         # quantile:  1.96
dgeom(3 - 1, 0.5)                    # first success at trial 3: 0.125</code></pre>
</div>
<p>يعطي <code dir="ltr">d</code> الاحتمال أو الكثافة، و<code dir="ltr">p</code> الاحتمال حتى قيمة معينة، و<code dir="ltr">q</code> المئين. وتعدّ R مرات الإخفاق في التوزيع الهندسي والسالب ذي الحدين، فاطرح 1 (أو r) من عدد المحاولات.</p>
</section>

<section class="section section-slim">
  <div class="lesson-nav">
    <a class="btn btn-outline" href="/ar/probability/">→ جميع وحدات الاحتمالات</a>
    <a class="btn" href="/ar/inference/">التالي: الاستدلال الإحصائي ←</a>
  </div>
</section>

<script>
(function(){"use strict";const b=document.getElementById("esa-print-summary");if(!b)return;b.hidden=false;b.addEventListener("click",()=>window.print());})();
</script>
