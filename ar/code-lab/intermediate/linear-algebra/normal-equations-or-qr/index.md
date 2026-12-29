---
layout: default
title: "الصيغة الصحيحة بأرقام خاطئة: المعادلات الطبيعية أم QR — مختبر البرمجة، التمرين 9.1"
seo_title: "تمرين 9.1 في R وPython: المعادلات الطبيعية أم QR"
description: "تمرين متوسط في R وPython: تعطي صيغة الكتاب للمربعات الصغرى حدًّا ثابتًا خاطئًا لاتجاه تربيعي في السنوات. لائم النموذج نفسه بأمان بتحليل QR."
permalink: /ar/code-lab/intermediate/linear-algebra/normal-equations-or-qr/
lang: ar
sidebar: false
learning_resource: true
translation_pair: codelab-normal-equations-or-qr
---
{% include code-lab-styles.html %}

<section class="hero hero-section">
  <div class="hero-card">
    <div class="badge-row">
      <span class="badge">مختبر البرمجة</span>
      <span class="badge">المستوى المتوسط</span>
      <span class="badge">المجموعة 9 · الجبر الخطي للانحدار</span>
      <span class="badge">التمرين 9.1</span>
    </div>
    <h1>التمرين 9.1 — الصيغة الصحيحة بأرقام خاطئة: المعادلات الطبيعية أم QR</h1>
    <p><a href="/code-lab/intermediate/linear-algebra/normal-equations-or-qr/" lang="en" dir="ltr">English version</a></p>
    <p class="lead">الصيغة <span dir="ltr" style="white-space:nowrap">(X′X)<sup>−1</sup>X′y</span> صحيحة جبريًا. لكنها حين تُكتب في الحاسوب قد تعيد حدًّا ثابتًا قدره 1.6 والحقيقة 1، ولا تنبّهك Python إلى ذلك.</p>
    <p class="muted-mini">الصعوبة: <span class="clab-stars" aria-label="2 من 3" dir="ltr">★★☆</span> · الزمن: 30 دقيقة · المتطلبات: التمرينان 1.3 و8.1</p>
    <ul class="clab-chips" aria-label="اللغات والمهارات">
      <li class="clab-chip-r">R</li>
      <li class="clab-chip-py" dir="ltr">Python · NumPy</li>
      <li>المربعات الصغرى</li>
      <li>تحليل QR</li>
      <li>عدد الشرط</li>
    </ul>
    <noscript><p class="muted-mini">من دون JavaScript تظهر نسختا R وPython إحداهما تحت الأخرى.</p></noscript>
    <div class="hero-actions">
      <a class="btn btn-outline" href="/ar/code-lab/intermediate/">تمارين المستوى المتوسط</a>
    </div>
  </div>
</section>

<nav class="esa-lesson-toc" aria-label="في هذه الصفحة"><details><summary>في هذه الصفحة</summary><ol>
  <li><a href="#goal">الهدف</a></li>
  <li><a href="#predict">توقّع أولًا</a></li>
  <li><a href="#idea">الفكرة</a></li>
  <li><a href="#task">مهمتك</a></li>
  <li><a href="#hints">تلميحات</a></li>
  <li><a href="#solution">الحل</a></li>
  <li><a href="#check">تحقق بنفسك</a></li>
  <li><a href="#why">لماذا يهمّ ذلك؟</a></li>
  <li><a href="#further">للتوسع</a></li>
  <li><a href="#references">المراجع</a></li>
</ol></details></nav>

<section>
<div class="content-narrow clab">
{% raw %}

<h2 id="goal">1 الهدف</h2>
<p>بعد هذا التمرين ستكون قادرًا على:</p>
<ol>
  <li>تفسير كيف يمكن لتكوين <span dir="ltr" style="white-space:nowrap">X′X</span> أن يفسد دقة الانحدار؛</li>
  <li>قراءة عدد الشرط بوصفه عدد الأرقام المفقودة؛</li>
  <li>حساب معاملات المربعات الصغرى بتحليل QR.</li>
</ol>

<h2 id="predict">2 توقّع أولًا</h2>
<div class="clab-box clab-box--predict">
  <p class="clab-box-title">اتجاه تربيعي في السنوات من 1980 إلى 2020. حُسبت النتيجة من دون أي خطأ، فالمعاملات الحقيقية 1 و1 و1. ماذا تعيد صيغة الكتاب؟</p>
  <div class="clab-tabs" data-label="لغة البرمجة">
    <div class="clab-panel" data-lang="r" data-title="R">
      <p class="clab-panel-label">R</p>
<pre class="r"><code>x &lt;- 1980:2020
X &lt;- cbind(1, x, x^2)
y &lt;- 1 + x + x^2                 # the true coefficients are 1, 1, 1
solve(t(X) %*% X, t(X) %*% y)</code></pre>
    </div>
    <div class="clab-panel" data-lang="py" data-title="Python">
      <p class="clab-panel-label">Python</p>
<pre class="python"><code>import numpy as np
x = np.arange(1980.0, 2021.0)
X = np.column_stack([np.ones(41), x, x**2])
y = 1 + x + x**2                 # the true coefficients are 1, 1, 1
print(np.linalg.solve(X.T @ X, X.T @ y))</code></pre>
    </div>
  </div>
  <details class="clab-answer">
    <summary>أظهر الإجابة</summary>
    <p>ترفض <strong>R</strong> الإجابة:</p>
<pre class="clab-output"><code>Error in solve.default(t(X) %*% X, t(X) %*% y) : 
  system is computationally singular: reciprocal condition number = 6.10388e-23</code></pre>
    <p>أما <strong>NumPy</strong> فتجيب من دون أي رسالة، والحد الثابت خاطئ:</p>
<pre class="clab-output"><code>[1.59962152 0.99940037 1.00000015]</code></pre>
    <p>تعتمد الأرقام الخاطئة على الحاسوب وعلى إصدار مكتبة الجبر الخطي. وستختلف أرقامك على الأرجح عن هذه، وهذا نفسه علامة على أنها بلا معنى.</p>
  </details>
</div>

<h2 id="idea">3 الفكرة</h2>
<p>تخزّن الحواسيب نحو 16 رقمًا معنويًا. ويخبرنا <strong>عدد الشرط</strong> κ للمصفوفة كم رقمًا منها قد يضيع في الحساب: نحو <span dir="ltr" style="white-space:nowrap">log<sub>10</sub> κ</span> من الأرقام. وهنا <span dir="ltr" style="white-space:nowrap">κ(X)</span> نحو <span dir="ltr" style="white-space:nowrap">1.3 × 10<sup>11</sup></span>، لأن السنة ومربعها يكادان يكونان العمود نفسه في هذا المدى. ويكلّف ذلك نحو 11 رقمًا ويبقي نحو 5.</p>
<p>تستعمل المعادلات الطبيعية <span dir="ltr" style="white-space:nowrap">X′X</span> بدلًا من X، و<span dir="ltr" style="white-space:nowrap">κ(X′X) = κ(X)²</span>. والمربع نحو <span dir="ltr" style="white-space:nowrap">10<sup>22</sup></span>. فقد يضيع من الأرقام أكثر مما يملكه الحاسوب، ولذلك لا يُضمن أي رقم في النتيجة. تقارن R عدد الشرط بحدّ معيّن وتتوقف. أما NumPy فلا تتوقف إلا إذا كانت المصفوفة شاذة تمامًا في حسابها.</p>
<p>يكتب <strong>تحليل QR</strong> المصفوفة على الصورة <span dir="ltr" style="white-space:nowrap">X = QR</span>، حيث أعمدة Q متعامدة ومعيّرة، وR مثلثية عليا. وتحل معاملات المربعات الصغرى المعادلة <span dir="ltr" style="white-space:nowrap">R b = Q′y</span>. لا نكوّن <span dir="ltr" style="white-space:nowrap">X′X</span> أبدًا، فلا يُربَّع عدد الشرط. وهذا ما تفعله <code dir="ltr">lm()</code> في R. وتستعمل <code dir="ltr">np.linalg.lstsq()</code> تحليل القيم المفردة، وهو يتجنب <span dir="ltr" style="white-space:nowrap">X′X</span> أيضًا.</p>

<h2 id="task">4 مهمتك</h2>
<div class="clab-box clab-box--task">
  <p class="clab-box-title">لائم النموذج نفسه من دون تكوين <span dir="ltr" style="white-space:nowrap">X′X</span></p>
  <p>احسب عدد الشرط للمصفوفة X. ثم احسب المعاملات بتحليل QR، واختبرها بالإجابة المعروفة: ينبغي أن يساوي كل معامل 1 بفارق لا يتجاوز 0.001.</p>
  <div class="clab-tabs" data-label="لغة البرمجة">
    <div class="clab-panel" data-lang="r" data-title="R">
      <p class="clab-panel-label">R — شيفرة البداية</p>
<pre class="r"><code>x &lt;- 1980:2020
X &lt;- cbind(1, x, x^2)
y &lt;- 1 + x + x^2                 # the true coefficients are 1, 1, 1

# Your code: condition number, then the coefficients through qr()</code></pre>
    </div>
    <div class="clab-panel" data-lang="py" data-title="Python">
      <p class="clab-panel-label">Python — شيفرة البداية</p>
<pre class="python"><code>import numpy as np
x = np.arange(1980.0, 2021.0)
X = np.column_stack([np.ones(41), x, x**2])
y = 1 + x + x**2                 # the true coefficients are 1, 1, 1

# Your code: condition number, then the coefficients through np.linalg.qr()</code></pre>
    </div>
  </div>
</div>

<h2 id="hints">5 تلميحات</h2>
<details class="clab-hint">
  <summary>التلميح 1</summary>
  <p>عدد الشرط: <code dir="ltr">kappa(X, exact = TRUE)</code> في R، و<code dir="ltr">np.linalg.cond(X)</code> في Python.</p>
</details>
<details class="clab-hint">
  <summary>التلميح 2</summary>
  <p>R: تنجز <code dir="ltr">qr.coef(qr(X), y)</code> كل ما يلي التحليل. Python: تعيد <code dir="ltr">np.linalg.qr(X)</code> المصفوفتين Q وR، ثم حُلّ النظام <span dir="ltr" style="white-space:nowrap">R b = Q′y</span>.</p>
</details>

<h2 id="solution">6 الحل</h2>
<details class="clab-solution">
  <summary>أظهر الحل</summary>
  <div class="clab-tabs" data-label="لغة البرمجة">
    <div class="clab-panel" data-lang="r" data-title="R">
      <p class="clab-panel-label">R</p>
<pre class="r"><code>x &lt;- 1980:2020
X &lt;- cbind(1, x, x^2)
y &lt;- 1 + x + x^2

signif(kappa(X, exact = TRUE), 3)          # condition number of X
q &lt;- qr(X)
b &lt;- qr.coef(q, y)                         # least squares through QR
signif(max(abs(b - 1)), 1) &lt; 1e-3          # known answer: all 1
round(unname(b), 3)</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output"><code>[1] 1.28e+11
[1] TRUE
[1] 1 1 1</code></pre>
    </div>
    <div class="clab-panel" data-lang="py" data-title="Python">
      <p class="clab-panel-label">Python</p>
<pre class="python"><code>import numpy as np
x = np.arange(1980.0, 2021.0)
X = np.column_stack([np.ones(41), x, x**2])
y = 1 + x + x**2

print(f"{np.linalg.cond(X):.3g}")          # condition number of X
Q, R = np.linalg.qr(X)
b = np.linalg.solve(R, Q.T @ y)            # least squares through QR
print(np.max(np.abs(b - 1)) &lt; 1e-3)        # known answer: all 1
print(np.round(b, 3))</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output"><code>1.28e+11
True
[1. 1. 1.]</code></pre>
    </div>
  </div>
  <p>المعاملات لا تساوي 1 تمامًا. ففي الحاسوب المستعمل هنا يخطئ الحد الثابت بنحو 0.00001 إلى 0.00002. ويتفق ذلك مع القاعدة السابقة: 16 رقمًا ناقص 11 يبقي نحو 5.</p>
</details>

<h2 id="check">7 تحقق بنفسك</h2>
<div class="clab-box clab-box--check">
  <p class="clab-box-title">إجابتك صحيحة إذا</p>
<ul>
  <li>كان عدد الشرط نحو <span dir="ltr" style="white-space:nowrap">1.28 × 10<sup>11</sup></span>؛</li>
  <li>اختلف كل من المعاملات الثلاثة عن 1 بأقل من 0.001؛</li>
  <li>لم تحتوِ شيفرتك على <code dir="ltr">t(X) %*% X</code> ولا على <code dir="ltr">X.T @ X</code>.</li>
</ul>
</div>

<h2 id="why">8 لماذا يهمّ ذلك؟</h2>
<div class="clab-box clab-box--ai">
  <p class="clab-box-title">الصيغة في الكتاب ليست خوارزمية</p>
  <p>تكتب الكتب <span dir="ltr" style="white-space:nowrap">(X′X)<sup>−1</sup>X′y</span> لأنها قصيرة ومناسبة للبراهين. والشيفرة المنقولة من الصيغة، بيد البشر أو أدوات الذكاء الاصطناعي، تعمل في الأمثلة الصغيرة المرتبة، وتفشل مع السنوات، ومع كثيرات الحدود من الدرجات العليا، ومع المتنبئات التي يكاد بعضها يكرر بعضًا. وقد وجد لونغلي <span dir="ltr">(Longley)</span> الأمر نفسه عام 1967 حين شغّل برامج الانحدار على مجموعة بيانات اقتصادية حقيقية.</p>
  <p>استعمل <code dir="ltr">lm()</code> أو دالة للمربعات الصغرى في تحليلاتك. وإذا اضطررت إلى كتابة دالتك فاختبرها على مسألة معروفة الإجابة، يكون عدد شرطها كبيرًا مثل بياناتك.</p>
</div>

<h2 id="further">9 للتوسع</h2>
<ul>
  <li><strong>كلتاهما:</strong> ضع الأعداد من 1 إلى 41 مكان السنوات، وشغّل صيغة الكتاب مرة أخرى. كم يبلغ عدد الشرط الآن، وكم يبلغ الخطأ؟</li>
  <li><strong>R:</strong> ابحث عن الوسيط <code dir="ltr">tol</code> في <code dir="ltr">solve()</code>، واجعله 0. ماذا تعيد R الآن، وهل هذا تحسّن؟</li>
  <li><strong>Python:</strong> قارن <code dir="ltr">np.linalg.solve(R, Q.T @ y)</code> مع <code dir="ltr">np.linalg.lstsq(X, y, rcond=None)[0]</code>.</li>
</ul>

<h2 id="references">10 المراجع</h2>
<ul>
  <li lang="en" dir="ltr">Higham, N. J. (2002). <em>Accuracy and Stability of Numerical Algorithms</em> (2nd ed.), Chapter 20. SIAM.</li>
  <li lang="en" dir="ltr">Longley, J. W. (1967). An appraisal of least squares programs for the electronic computer from the point of view of the user. <em>Journal of the American Statistical Association</em>, 62(319), 819–841.</li>
  <li lang="en" dir="ltr">R documentation: <code dir="ltr">?qr</code>, <code dir="ltr">?kappa</code> and <code dir="ltr">?solve</code>.</li>
</ul>

{% endraw %}
  <div class="lesson-nav">
    <a class="btn btn-outline" href="/ar/code-lab/intermediate/testing/reference-check/">→ السابق: التمرين 8.3، المقارنة بمرجع</a>
    <a class="btn" href="/ar/code-lab/intermediate/linear-algebra/redundant-columns/">التالي: التمرين 9.2، الأعمدة الزائدة ←</a>
  </div>
</div>
</section>

<script src="/js/code-lab.js" defer></script>
