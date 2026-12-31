---
layout: default
title: "دراسة حالة: الوفيات بركلات الخيل ونموذج بواسون"
description: "دراسة حالة كاملة في الاحتمالات ببيانات حقيقية: وفيات ركلات الخيل في بروسيا، وتكرارات بواسون المتوقعة، واختبار التشتت، والفروق بين المجموعات، والتقرير، في R وPython."
permalink: /ar/probability/case-study/
lang: ar
sidebar: false
learning_resource: true
translation_pair: probability-case-study
---
{% include code-lab-styles.html %}

<section class="hero hero-section">
  <div class="hero-card">
    <div class="badge-row">
      <span class="badge">الاحتمالات</span>
      <span class="badge">دراسة حالة</span>
      <span class="badge">R وPython</span>
    </div>
    <h1>دراسة حالة: الوفيات بركلات الخيل ونموذج بواسون</h1>
    <p><a href="/probability/case-study/" lang="en" dir="ltr">English version</a></p>
    <p class="lead">بيانات مشهورة ونموذج مشهور، وفحص يسهل نسيانه: هل يناسب معدل واحد كل مجموعة وكل سنة؟</p>
    <p class="muted-mini">البيانات حقيقية: 14 فيلقًا من الجيش البروسي، من 1875 إلى 1894.</p>
    <noscript><p class="muted-mini">دون JavaScript تظهر نسختا R وPython إحداهما تحت الأخرى.</p></noscript>
    <div class="hero-actions">
      <a class="btn btn-outline" href="/ar/probability/">قسم الاحتمالات</a>
    </div>
  </div>
</section>

<nav class="esa-lesson-toc" aria-label="في هذه الصفحة"><details><summary>في هذه الصفحة</summary><ol>
  <li><a href="#question">الخطوة 1: السؤال</a></li>
  <li><a href="#data">الخطوة 2: البيانات</a></li>
  <li><a href="#look">الخطوة 3: المتوسط والتباين</a></li>
  <li><a href="#model">الخطوة 4: النموذج</a></li>
  <li><a href="#fit">الخطوة 5: التكرارات المتوقعة</a></li>
  <li><a href="#check">الخطوة 6: هل التشتت أكبر من اللازم؟</a></li>
  <li><a href="#groups">الخطوة 7: هل المعدل واحد في كل مكان؟</a></li>
  <li><a href="#ten">الخطوة 8: النسخة المعروفة</a></li>
  <li><a href="#use">الخطوة 9: فيمَ يفيد النموذج؟</a></li>
  <li><a href="#report">الخطوة 10: التقرير</a></li>
  <li><a href="#limits">الخطوة 11: ما الذي لا تبيّنه النتيجة؟</a></li>
  <li><a href="#practice">اختبر نفسك</a></li>
  <li><a href="#references">المراجع</a></li>
</ol></details></nav>

<section>
<div class="content-narrow clab">

<h2 id="question">الخطوة 1: السؤال</h2>
<p>في القرن التاسع عشر كان عدد قليل من الجنود يموت كل سنة بركلة حصان. وفي عام 1898 استخدم لاديسلاوس فون بورتكيفيتش هذه الوفيات ليبيّن مدى انتظام الأحداث النادرة. وجدوله من أشهر الأمثلة على توزيع بواسون. ونحن نسأل:</p>
<p><strong>هل يستطيع توزيع بواسون واحد، بالمعدل نفسه لكل فيلق وكل سنة، أن يصف عدد الوفيات؟</strong></p>
<p>للسؤال جزآن. هل <em>تشبه</em> الأعداد توزيع بواسون؟ وهل تتحقق <em>شروطه</em>؟ والجواب الجيد عن الجزء الأول لا يحسم الثاني.</p>

<h2 id="data">الخطوة 2: البيانات</h2>
<p>كل صف هو فيلق واحد في سنة واحدة، ونسميه «سنة فيلق». وهناك 14 فيلقًا و20 سنة، فعدد صفوف الملف 280. ويميّز العمود <code dir="ltr">standard</code> الفيالق العشرة ذات التركيب المتشابه، وسنحتاج إليه في الخطوة 8.</p>
  <ul>
    <li><a href="/probability/case-study/horse-kicks.csv" download>البيانات: <span dir="ltr">horse-kicks.csv</span></a></li>
    <li><a href="/probability/case-study/case-study.R" download>نص R البرمجي: <span dir="ltr">case-study.R</span></a></li>
    <li><a href="/probability/case-study/case-study.py" download>نص Python البرمجي: <span dir="ltr">case-study.py</span></a></li>
  </ul>
<div class="clab-tabs" data-label="اللغة">
  <div class="clab-panel" data-lang="r" data-title="R">
    <p class="clab-panel-label">R</p>
<pre class="r" tabindex="0"><code>url &lt;- "https://easystatisticsacademy.com/probability/case-study/horse-kicks.csv"
d &lt;- read.csv(url)
dim(d)
sum(d$deaths)
table(d$deaths)</code></pre>
<p class="clab-output-label">الناتج</p>
<pre class="clab-output" tabindex="0"><code>[1] 280   4
[1] 196

  0   1   2   3   4 
144  91  32  11   2 </code></pre>
  </div>
  <div class="clab-panel" data-lang="py" data-title="Python">
    <p class="clab-panel-label">Python</p>
<pre class="python" tabindex="0"><code>import numpy as np
import pandas as pd
from scipy import stats

url = "https://easystatisticsacademy.com/probability/case-study/horse-kicks.csv"
d = pd.read_csv(url)
print(d.shape)
print(d["deaths"].sum())
print(d["deaths"].value_counts().sort_index())</code></pre>
<p class="clab-output-label">الناتج</p>
<pre class="clab-output" tabindex="0"><code>(280, 4)
196
deaths
0    144
1     91
2     32
3     11
4      2
Name: count, dtype: int64</code></pre>
  </div>
</div>
<p>بلغ عدد الوفيات 196. ولم يمت أحد في 144 من سنوات الفيالق الـ 280، ولم تتجاوز الوفيات أربعًا في أي فيلق في سنة واحدة.</p>

<h2 id="look">الخطوة 3: المتوسط والتباين</h2>
<p>في <a href="/ar/probability/distributions/poisson-distribution/">توزيع بواسون</a> يساوي التباين المتوسط. وهذا فحص أول سريع.</p>
<div class="clab-tabs" data-label="اللغة">
  <div class="clab-panel" data-lang="r" data-title="R">
    <p class="clab-panel-label">R</p>
<pre class="r" tabindex="0"><code>m &lt;- mean(d$deaths)
round(c(mean = m, variance = var(d$deaths), ratio = var(d$deaths) / m), 3)</code></pre>
<p class="clab-output-label">الناتج</p>
<pre class="clab-output" tabindex="0"><code>    mean variance    ratio 
   0.700    0.763    1.090 </code></pre>
  </div>
  <div class="clab-panel" data-lang="py" data-title="Python">
    <p class="clab-panel-label">Python</p>
<pre class="python" tabindex="0"><code>m = d["deaths"].mean()
v = d["deaths"].var()
print(f"mean {m:.3f}, variance {v:.3f}, ratio {v / m:.3f}")</code></pre>
<p class="clab-output-label">الناتج</p>
<pre class="clab-output" tabindex="0"><code>mean 0.700, variance 0.763, ratio 1.090</code></pre>
  </div>
</div>
<p>التباين أكبر من المتوسط بنسبة 9%. فهل هذا كثير؟ حتى بيانات بواسون الحقيقية لا تعطي نسبة تساوي 1 تمامًا. وتقيس الخطوة 6 مقدار الفرق الذي يمكن أن تنتجه المصادفة.</p>

<h2 id="model">الخطوة 4: النموذج</h2>
<p>يتبع عدد الوفيات في سنة الفيلق توزيع بواسون إذا جاءت الوفيات من عملية بواسون بمعدل ثابت:</p>
  <ul>
    <li>لا تجعل وفاةٌ وفاةً أخرى أكثر احتمالًا أو أقل.</li>
    <li>لا تقع وفاتان في اللحظة نفسها.</li>
    <li>لكل سنة فيلق <strong>العدد المتوقع نفسه</strong> من الوفيات، λ.</li>
  </ul>
<p>الشرط الثالث قوي. فهو يقول إن الفيالق كلها متساوية في الحجم وفي التعرض للخطر، وإن شيئًا لم يتغير خلال 20 سنة. وإذا اختلف المعدل بين المجموعات كان تباين الأعداد المجمّعة أكبر من المتوسط. ويسمى هذا <strong>فرط التشتت</strong>.</p>
<p>نقدّر λ بالمتوسط: 0.70 وفاة لكل سنة فيلق.</p>

<h2 id="fit">الخطوة 5: التكرارات المتوقعة</h2>
<div class="clab-tabs" data-label="اللغة">
  <div class="clab-panel" data-lang="r" data-title="R">
    <p class="clab-panel-label">R</p>
<pre class="r" tabindex="0"><code>n &lt;- nrow(d)
expected &lt;- n * c(dpois(0:3, m), 1 - ppois(3, m))
data.frame(deaths = c("0", "1", "2", "3", "4+"),
           observed = as.vector(table(d$deaths)),
           expected = round(expected, 1))</code></pre>
<p class="clab-output-label">الناتج</p>
<pre class="clab-output" tabindex="0"><code>  deaths observed expected
1      0      144    139.0
2      1       91     97.3
3      2       32     34.1
4      3       11      7.9
5     4+        2      1.6</code></pre>
  </div>
  <div class="clab-panel" data-lang="py" data-title="Python">
    <p class="clab-panel-label">Python</p>
<pre class="python" tabindex="0"><code>n = len(d)
expected = n * np.append(stats.poisson.pmf(range(4), m), stats.poisson.sf(3, m))
print(pd.DataFrame({"deaths": ["0", "1", "2", "3", "4+"],
                    "observed": np.bincount(d["deaths"]),
                    "expected": expected.round(1)}).to_string(index=False))</code></pre>
<p class="clab-output-label">الناتج</p>
<pre class="clab-output" tabindex="0"><code>deaths  observed  expected
     0       144     139.0
     1        91      97.3
     2        32      34.1
     3        11       7.9
    4+         2       1.6</code></pre>
  </div>
</div>
<svg viewBox="0 0 360 262" role="img" aria-labelledby="cs3-t cs3-d" direction="ltr" style="display:block;width:100%;max-width:560px;height:auto;margin:1rem auto" font-size="12" fill="#102a43"><title id="cs3-t">سنوات الفيالق المشاهدة والمتوقعة</title><desc id="cs3-d">تعرض الأعمدة عدد سنوات الفيالق المشاهدة التي فيها 0 و1 و2 و3 و4 وفيات أو أكثر: 144 و91 و32 و11 و2. وتعرض الدوائر توقع بواسون: 139.0 و97.3 و34.1 و7.9 و1.6.</desc><line x1="46" x2="342" y1="190.0" y2="190.0" stroke="#102a43"/><text x="40" y="194.0" text-anchor="end">0</text><line x1="46" x2="342" y1="138.4" y2="138.4" stroke="#dce7ec"/><text x="40" y="142.4" text-anchor="end">50</text><line x1="46" x2="342" y1="86.9" y2="86.9" stroke="#dce7ec"/><text x="40" y="90.9" text-anchor="end">100</text><line x1="46" x2="342" y1="35.3" y2="35.3" stroke="#dce7ec"/><text x="40" y="39.3" text-anchor="end">150</text><rect x="54" y="41.5" width="42" height="148.5" fill="#0f766e" fill-opacity=".8"/><circle cx="75" cy="46.6" r="5" fill="#fff" stroke="#b45309" stroke-width="2.4"/><text x="75" y="207" text-anchor="middle">0</text><rect x="112" y="96.2" width="42" height="93.8" fill="#0f766e" fill-opacity=".8"/><circle cx="133" cy="89.6" r="5" fill="#fff" stroke="#b45309" stroke-width="2.4"/><text x="133" y="207" text-anchor="middle">1</text><rect x="170" y="157.0" width="42" height="33.0" fill="#0f766e" fill-opacity=".8"/><circle cx="191" cy="154.9" r="5" fill="#fff" stroke="#b45309" stroke-width="2.4"/><text x="191" y="207" text-anchor="middle">2</text><rect x="228" y="178.7" width="42" height="11.3" fill="#0f766e" fill-opacity=".8"/><circle cx="249" cy="181.8" r="5" fill="#fff" stroke="#b45309" stroke-width="2.4"/><text x="249" y="207" text-anchor="middle">3</text><rect x="286" y="187.9" width="42" height="2.1" fill="#0f766e" fill-opacity=".8"/><circle cx="307" cy="188.3" r="5" fill="#fff" stroke="#b45309" stroke-width="2.4"/><text x="307" y="207" text-anchor="middle">4+</text><text x="194" y="226" text-anchor="middle">الوفيات في سنة فيلق واحدة</text><text x="12" y="108" text-anchor="middle" transform="rotate(-90 12 108)">سنوات الفيالق</text><rect x="92" y="244" width="11" height="11" fill="#0f766e" fill-opacity=".8"/><text x="108" y="254">المشاهد</text><circle cx="207" cy="250" r="5" fill="#fff" stroke="#b45309" stroke-width="2.4"/><text x="218" y="254">بواسون</text></svg>
<p>التوافق قوي. وكتب كثيرة تتوقف هنا. لكن الجدول فقد معلومات: فلم يعد يبيّن في <em>أي</em> فيلق و<em>أي</em> سنة وقعت الوفيات.</p>

<h2 id="check">الخطوة 6: هل التشتت أكبر من اللازم؟</h2>
<p>إذا جاءت الأعداد كلها من توزيع بواسون واحد، كان للإحصاءة D تقريبًا <a href="/ar/probability/sampling-distributions/chi-square-and-variance/">توزيع كاي تربيع</a> بعدد <span dir="ltr" style="white-space:nowrap">n − 1</span> من درجات الحرية:</p>
<p style="text-align:center">D = مجموع (العدد − المتوسط)² / المتوسط = <span dir="ltr" style="white-space:nowrap">(n − 1)</span> × التباين / المتوسط</p>
<p>هذا هو <strong>اختبار التشتت</strong>. ويسأل الجزء الثاني من الشيفرة كم مرة سيكتشف الاختبار تباينًا أكبر فعلًا من المتوسط بنسبة 10% أو 20% أو 30%.</p>
<div class="clab-tabs" data-label="اللغة">
  <div class="clab-panel" data-lang="r" data-title="R">
    <p class="clab-panel-label">R</p>
<pre class="r" tabindex="0"><code>D &lt;- sum((d$deaths - m)^2) / m
round(c(D = D, df = n - 1, p = 1 - pchisq(D, n - 1)), 3)
set.seed(157)
power &lt;- function(ratio) {
  y &lt;- matrix(rnbinom(10000 * n, size = m / (ratio - 1), mu = m), ncol = n)
  mean(apply(y, 1, var) * (n - 1) / rowMeans(y) &gt; qchisq(0.95, n - 1))
}
round(sapply(c(1.1, 1.2, 1.3), power), 2)</code></pre>
<p class="clab-output-label">الناتج</p>
<pre class="clab-output" tabindex="0"><code>      D      df       p 
304.000 279.000   0.145 
[1] 0.32 0.67 0.89</code></pre>
  </div>
  <div class="clab-panel" data-lang="py" data-title="Python">
    <p class="clab-panel-label">Python</p>
<pre class="python" tabindex="0"><code>D = ((d["deaths"] - m)**2).sum() / m
print(f"D = {D:.1f}, df = {n - 1}, p = {stats.chi2.sf(D, n - 1):.3f}")
rng = np.random.default_rng(157)
for ratio in (1.1, 1.2, 1.3):
    y = rng.negative_binomial(m / (ratio - 1), 1 / ratio, (10000, n))
    D_new = y.var(axis=1, ddof=1) * (n - 1) / y.mean(axis=1)
    print(ratio, round(np.mean(D_new &gt; stats.chi2.ppf(0.95, n - 1)), 2))</code></pre>
<p class="clab-output-label">الناتج</p>
<pre class="clab-output" tabindex="0"><code>D = 304.0, df = 279, p = 0.145
1.1 0.32
1.2 0.67
1.3 0.89</code></pre>
  </div>
</div>
  <ul>
    <li><strong>لا علامة واضحة على فرط التشتت.</strong> <span dir="ltr" style="white-space:nowrap">D = 304.0</span> مع 279 درجة حرية، و<span dir="ltr" style="white-space:nowrap">p = 0.145</span>.</li>
    <li><strong>هذا ليس برهانًا على ثبات المعدل.</strong> فلو كانت النسبة الحقيقية 1.1 لاكتشفها الاختبار في 32% فقط من مجموعات بيانات كهذه. وتبلغ القوة 67% للنسبة 1.2 و89% للنسبة 1.3.</li>
  </ul>

<h2 id="groups">الخطوة 7: هل المعدل واحد في كل مكان؟</h2>
<p>يبحث اختبار التشتت عن أي نوع من التشتت الزائد. والأفضل أن نطرح السؤالين اللذين يوحي بهما التصميم. هل تختلف <strong>الفيالق</strong>؟ وهل تختلف <strong>السنوات</strong>؟ فتحت معدل مشترك واحد يُفترض أن تكون في كل فيلق <span dir="ltr" style="white-space:nowrap">196/14 = 14</span> وفاة وفي كل سنة <span dir="ltr" style="white-space:nowrap">196/20 = 9.8</span>، باستثناء أثر المصادفة.</p>
<div class="clab-tabs" data-label="اللغة">
  <div class="clab-panel" data-lang="r" data-title="R">
    <p class="clab-panel-label">R</p>
<pre class="r" tabindex="0"><code>part &lt;- function(data, group) {
  total &lt;- tapply(data$deaths, data[[group]], sum)
  x &lt;- sum((total - mean(total))^2) / mean(total)
  c(chisq = x, df = length(total) - 1, p = 1 - pchisq(x, length(total) - 1))
}
tapply(d$deaths, factor(d$corps, unique(d$corps)), sum)
round(rbind(corps = part(d, "corps"), year = part(d, "year")), 3)</code></pre>
<p class="clab-output-label">الناتج</p>
<pre class="clab-output" tabindex="0"><code>   G    I   II  III   IV    V   VI  VII VIII   IX    X   XI  XIV   XV 
  16   16   12   12    8   11   17   12    7   13   15   25   24    8 
       chisq df     p
corps 27.286 13 0.011
year  37.469 19 0.007</code></pre>
  </div>
  <div class="clab-panel" data-lang="py" data-title="Python">
    <p class="clab-panel-label">Python</p>
<pre class="python" tabindex="0"><code>print(d.groupby("corps", sort=False)["deaths"].sum().to_string())

def part(data, group):
    total = data.groupby(group)["deaths"].sum()
    x = ((total - total.mean())**2).sum() / total.mean()
    df = len(total) - 1
    print(f"{group}: chi-square {x:.2f}, df {df}, p {stats.chi2.sf(x, df):.3f}")

part(d, "corps")
part(d, "year")</code></pre>
<p class="clab-output-label">الناتج</p>
<pre class="clab-output" tabindex="0"><code>corps
G       16
I       16
II      12
III     12
IV       8
V       11
VI      17
VII     12
VIII     7
IX      13
X       15
XI      25
XIV     24
XV       8
corps: chi-square 27.29, df 13, p 0.011
year: chi-square 37.47, df 19, p 0.007</code></pre>
  </div>
</div>
<p>يشير الاختباران كلاهما إلى فروق. فمجاميع الفيالق تتراوح بين 7 و25. والأجزاء الثلاثة ينتمي بعضها إلى بعض، لأن لكل خلية العدد المتوقع نفسه: فقيمة D الكلية هي مجموع الجزء بين الفيالق والجزء بين السنوات والباقي.</p>
  <div style="max-width:100%;overflow-x:auto">
    <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
      <caption>أجزاء D</caption>
      <thead><tr><th scope="col">الجزء</th><th scope="col">كاي تربيع</th><th scope="col">درجات الحرية</th><th scope="col">القيمة p</th></tr></thead>
      <tbody>
        <tr><th scope="row">بين الفيالق</th><td>27.3</td><td>13</td><td>0.011</td></tr>
        <tr><th scope="row">بين السنوات</th><td>37.5</td><td>19</td><td>0.007</td></tr>
        <tr><th scope="row">الباقي</th><td>239.2</td><td>247</td><td>0.63</td></tr>
        <tr><th scope="row">المجموع</th><td>304.0</td><td>279</td><td>0.145</td></tr>
      </tbody>
    </table>
  </div>
<p>الباقي بالحجم الذي تنتجه المصادفة وحدها. وقد خلطه الاختبار الكلي بالجزأين المهمين فأضعف أثرهما. <strong>الاختبار الموجَّه إلى نوع واحد من الفروق يكون عادةً أقوى في كشفه من اختبار يبحث عن كل شيء دفعة واحدة.</strong></p>
<p>تنبيه: لدينا الآن ثلاثة اختبارات لا اختبار واحد، وقد جاء اختيار الاختبارين الإضافيين من التصميم لا من البيانات. أما إذا بحثت في تقسيمات كثيرة فستظهر قيم p صغيرة بالمصادفة. انظر <a href="/ar/inference/interpretation-reporting/multiple-testing-and-false-positives/">تعدد الاختبارات</a>.</p>

<h2 id="ten">الخطوة 8: النسخة المعروفة</h2>
<p>كان لأربعة فيالق (G وI وVI وXI) تركيب مختلف عن غيرها، مثل عدد أكبر من السرايا أو فرقة ثالثة. ولذلك عرض بورتكيفيتش جدولًا ثانيًا من دونها. وفيه 200 سنة فيلق، وهو النسخة التي تطبعها كتب كثيرة.</p>
<div class="clab-tabs" data-label="اللغة">
  <div class="clab-panel" data-lang="r" data-title="R">
    <p class="clab-panel-label">R</p>
<pre class="r" tabindex="0"><code>ten &lt;- subset(d, standard == "yes")
m10 &lt;- mean(ten$deaths)
table(ten$deaths)
round(c(mean = m10, variance = var(ten$deaths)), 3)
round(200 * c(dpois(0:3, m10), 1 - ppois(3, m10)), 1)
round(rbind(corps = part(ten, "corps"), year = part(ten, "year")), 3)</code></pre>
<p class="clab-output-label">الناتج</p>
<pre class="clab-output" tabindex="0"><code>
  0   1   2   3   4 
109  65  22   3   1 
    mean variance 
   0.610    0.611 
[1] 108.7  66.3  20.2   4.1   0.7
       chisq df     p
corps 17.344  9 0.044
year  25.213 19 0.154</code></pre>
  </div>
  <div class="clab-panel" data-lang="py" data-title="Python">
    <p class="clab-panel-label">Python</p>
<pre class="python" tabindex="0"><code>ten = d[d["standard"] == "yes"]
m10 = ten["deaths"].mean()
print(np.bincount(ten["deaths"]))
print(f"mean {m10:.3f}, variance {ten['deaths'].var():.3f}")
print((200 * np.append(stats.poisson.pmf(range(4), m10), stats.poisson.sf(3, m10))).round(1))
part(ten, "corps")
part(ten, "year")</code></pre>
<p class="clab-output-label">الناتج</p>
<pre class="clab-output" tabindex="0"><code>[109  65  22   3   1]
mean 0.610, variance 0.611
[108.7  66.3  20.2   4.1   0.7]
corps: chi-square 17.34, df 9, p 0.044
year: chi-square 25.21, df 19, p 0.154</code></pre>
  </div>
</div>
<p>الآن يكاد المتوسط والتباين يتساويان، 0.610 و0.611، وتتوافق الأعداد توافقًا شبه تام. ونتعلم من ذلك أمرين:</p>
  <ul>
    <li><strong>يجب أن تكون الوحدات قابلة للمقارنة.</strong> فالعدد يحتاج إلى مقدار تعرّض: كم شخصًا وحصانًا ويومًا وراءه. والتعرّض غير المتساوي يعطي معدلات غير متساوية. وكان سبب استبعاد الفيالق الأربعة تركيبها لا نتائجها.</li>
    <li><strong>والجدول التام ليس برهانًا أيضًا.</strong> فحتى بين الفيالق العشرة تتراوح المجاميع بين 7 و24، ويعطي الاختبار بين الفيالق <span dir="ltr" style="white-space:nowrap">p = 0.044</span>.</li>
  </ul>

<h2 id="use">الخطوة 9: فيمَ يفيد النموذج؟</h2>
<p>في عام 1882 وقعت في الفيلق XIV أربع وفيات. فهل كان هناك خلل؟ مع <span dir="ltr" style="white-space:nowrap">λ = 0.70</span> يكون وقوع أربع وفيات أو أكثر في سنة فيلق معيّنة نادرًا.</p>
<div class="clab-tabs" data-label="اللغة">
  <div class="clab-panel" data-lang="r" data-title="R">
    <p class="clab-panel-label">R</p>
<pre class="r" tabindex="0"><code>p4 &lt;- 1 - ppois(3, m)
round(c(one = p4, any = 1 - (1 - p4)^n), 4)
round(as.numeric(poisson.test(sum(d$deaths), n)$conf.int), 2)</code></pre>
<p class="clab-output-label">الناتج</p>
<pre class="clab-output" tabindex="0"><code>   one    any 
0.0058 0.8012 
[1] 0.61 0.81</code></pre>
  </div>
  <div class="clab-panel" data-lang="py" data-title="Python">
    <p class="clab-panel-label">Python</p>
<pre class="python" tabindex="0"><code>p4 = stats.poisson.sf(3, m)
print(f"one {p4:.4f}, any {1 - (1 - p4)**n:.4f}")
total = d["deaths"].sum()
low, high = stats.chi2.ppf(0.025, 2 * total) / 2 / n, stats.chi2.ppf(0.975, 2 * total + 2) / 2 / n
print(f"{low:.2f} to {high:.2f}")</code></pre>
<p class="clab-output-label">الناتج</p>
<pre class="clab-output" tabindex="0"><code>one 0.0058, any 0.8012
0.61 to 0.81</code></pre>
  </div>
</div>
<p>الاحتمال 0.58% فقط. لكننا لم نختر هذا الفيلق وهذه السنة مسبقًا. فبين 280 سنة فيلق يبلغ احتمال أن تكون في <strong>واحدة على الأقل</strong> أربع وفيات أو أكثر 80%. فظهور سنة كهذه في مكان ما متوقع حتى لو لم يكن هناك أي خلل. وهذا أنفع درس في النموذج: أنه يبيّن ما تستطيع المصادفة وحدها أن تفعله.</p>
<p>يعطي السطر الأخير فترة ثقة 95% للمعدل المشترك: من 0.61 إلى 0.81 وفاة لكل سنة فيلق. وهي تفترض معدلًا مشتركًا واحدًا، وقد شككت الخطوة 7 في ذلك.</p>

<h2 id="report">الخطوة 10: التقرير</h2>
<div class="clab-box clab-box--task">
  <p class="clab-box-title">الطرائق والنتيجة في فقرة واحدة</p>
  <p>حللنا الوفيات بركلات الخيل في 14 فيلقًا من الجيش البروسي من 1875 إلى 1894 (280 سنة فيلق، و196 وفاة). كان المتوسط 0.70 وفاة لكل سنة فيلق والتباين 0.76. وكان توزيع الأعداد قريبًا من توزيع بواسون، ولم يكتشف اختبار التشتت تباينًا زائدًا (<span dir="ltr" style="white-space:nowrap">D = 304.0</span>، <span dir="ltr" style="white-space:nowrap">df = 279</span>، <span dir="ltr" style="white-space:nowrap">p = 0.145</span>)، مع أن قوته أمام تباين يزيد على المتوسط بنسبة 10% كانت 32% فقط. واختلفت المجاميع بين الفيالق (كاي تربيع 27.3، <span dir="ltr" style="white-space:nowrap">df = 13</span>، <span dir="ltr" style="white-space:nowrap">p = 0.011</span>) وبين السنوات (37.5، <span dir="ltr" style="white-space:nowrap">df = 19</span>، <span dir="ltr" style="white-space:nowrap">p = 0.007</span>)، فالمعدل المشترك الواحد ليس وصفًا كاملًا. وفي الفيالق العشرة ذات التركيب المتشابه (200 سنة فيلق) كان المتوسط 0.610 والتباين 0.611.</p>
</div>

<h2 id="limits">الخطوة 11: ما الذي لا تبيّنه النتيجة؟</h2>
  <ul>
    <li><strong>لماذا تختلف الفيالق.</strong> لا يحتوي الملف على أعداد الجنود أو الخيل. فلا يمكن فصل اختلاف الحجم عن اختلاف الخطر.</li>
    <li><strong>لماذا تختلف السنوات.</strong> فالتغيرات في الجيش أو في التدريب أو في تسجيل الوفيات ستبدو كلها متشابهة هنا.</li>
    <li><strong>أن الوفيات كانت مستقلة.</strong> فمجاميع السنة لا تبيّن هل جاءت وفاتان من الحادثة نفسها.</li>
    <li><strong>أن الأحداث النادرة الأخرى تتبع بواسون.</strong> فالعدوى تنتشر، وقد تأتي الحوادث في مجموعات. افحص التباين والمجموعات في كل مرة. وإذا كان المعدل يعتمد على متغيرات معروفة فاستخدم نموذجًا فيه متنبئات: انظر <a href="/ar/modeling/extensions/glm/">النماذج الخطية المعمَّمة</a>.</li>
  </ul>

<h2 id="practice">اختبر نفسك</h2>
<details class="clab-answer">
  <summary>1. يعدّ مستشفى حالات السقوط في كل جناح وكل شهر. المتوسط 2.0 والتباين 5.0. بماذا يوحي ذلك؟</summary>
  <p>التباين يعادل 2.5 مرة المتوسط، فتوزيع بواسون واحد موضع شك. قد تختلف الأجنحة في الحجم أو الخطر، أو قد تأتي حالات السقوط في مجموعات. قارن حالات السقوط لكل يوم مريض، جناحًا جناحًا.</p>
</details>
<details class="clab-answer">
  <summary>2. يعطي النموذج مع <span dir="ltr" style="white-space:nowrap">λ = 0.70</span> الاحتمال 0.497 لسنة فيلق بلا وفيات. كم سنة فيلق كهذه تتوقع بين 280؟</summary>
  <p><span dir="ltr" style="white-space:nowrap">280 × 0.4966 = 139.0</span>. وقد شاهدنا 144.</p>
</details>
<details class="clab-answer">
  <summary>3. يقول أحدهم: «أعطى اختبار التشتت <span dir="ltr" style="white-space:nowrap">p = 0.145</span>، إذن تتبع الوفيات توزيع بواسون.» ما الخطأ؟</summary>
  <p>القيمة p الكبيرة لا تبرهن النموذج. فقوة الاختبار ضعيفة أمام الفروق الصغيرة، وقد وجد الاختباران الخاصان بالفيالق والسنوات فروقًا.</p>
</details>

<h2 id="references">المراجع</h2>
<ul>
  <li><span lang="en" dir="ltr">Bortkiewicz L von (1898). <em>Das Gesetz der kleinen Zahlen</em>. Leipzig: Teubner. § 12, example 4.</span></li>
  <li><span lang="en" dir="ltr">Preece DA, Ross GJS, Kirby SPJ (1988). Bortkewitsch’s horse-kicks and the generalised linear model. <em>The Statistician</em> 37(3), 313–318. doi:10.2307/2348169</span></li>
  <li>البيانات: الجدول <span dir="ltr">VonBort</span> في حزمة R المسماة <span dir="ltr">vcd</span>. وتتفق أعداد الفيالق العشرة مع نسخة الفقرة 12 التي نشرتها جامعة يورك. وقد غيّرنا ترتيب الأعمدة وأسماءها.</li>
</ul>

  <div class="lesson-nav">
    <a class="btn btn-outline" href="/ar/probability/distributions/poisson-distribution/">→ توزيع بواسون</a>
    <a class="btn" href="/ar/probability/summary/">ملخص الاحتمالات ←</a>
  </div>
</div>
</section>

<script src="/js/code-lab.js" defer></script>
