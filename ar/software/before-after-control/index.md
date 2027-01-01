---
layout: default
title: "الدليل 8: قبل وبعد مع مجموعة ضابطة في R وPython"
description: "حلّل دراسة قبل/بعد مع مجموعة ضابطة في R وPython: التغيرات المزدوجة، وفروق التغير، وتحليل التغاير، وفحص النموذج، وفقرة للتقرير."
permalink: /ar/software/before-after-control/
lang: ar
sidebar: false
learning_resource: true
translation_pair: software-before-after-control
---
{% include code-lab-styles.html %}

<section class="hero hero-section">
  <div class="hero-card">
    <div class="badge-row">
      <span class="badge">البرمجيات</span>
      <span class="badge">الدليل 8</span>
      <span class="badge">R وPython</span>
    </div>
    <h1>قبل وبعد مع مجموعة ضابطة في R وPython</h1>
    <p><a href="/software/before-after-control/" lang="en" dir="ltr">English version</a></p>
    <p class="lead">يُقاس كل شخص مرتين، لكن مجموعة واحدة فقط تحصل على الدورة. قدّر أثرها تقديرًا صحيحًا، وانتهِ بفقرة للتقرير. تتبع اللغتان الخطوات الخمس نفسها وتعطيان الأعداد نفسها.</p>
    <p class="muted-mini">البيانات مبتكرة: 84 متطوعًا، ومجموعة كل منهم، وسرعة قراءته بعدد الكلمات في الدقيقة قبل ستة أسابيع وبعدها.</p>
    <noscript><p class="muted-mini">من دون JavaScript تظهر نسختا R وPython إحداهما تحت الأخرى.</p></noscript>
    <div class="hero-actions">
      <a class="btn btn-outline" href="/ar/software/">نظرة عامة على البرمجيات</a>
      <a class="btn btn-outline" href="/ar/software/logistic-regression/">الدليل 7: الانحدار اللوجستي</a>
    </div>
  </div>
</section>

<nav class="esa-lesson-toc" aria-label="في هذه الصفحة"><details><summary>في هذه الصفحة</summary><ol>
  <li><a href="#start">قبل أن تبدأ</a></li>
  <li><a href="#load">الخطوة 1: التحميل والنظر إلى البيانات</a></li>
  <li><a href="#within">الخطوة 2: التغير داخل كل مجموعة</a></li>
  <li><a href="#compare">الخطوة 3: مقارنة المجموعتين</a></li>
  <li><a href="#check">الخطوة 4: فحص النموذج</a></li>
  <li><a href="#report">الخطوة 5: التقرير</a></li>
  <li><a href="#not-random">من دون توزيع عشوائي</a></li>
  <li><a href="#differences">أين قد تفاجئك البرامج</a></li>
  <li><a href="#practice">اختبر نفسك</a></li>
  <li><a href="#references">المراجع</a></li>
</ol></details></nav>

<section>
<div class="content-narrow clab">

<h2 id="start">قبل أن تبدأ</h2>
<p>السؤال: هل ترفع دورة مدتها ستة أسابيع سرعة القراءة؟ قيس كل شخص قبل الدورة وبعدها. ووُزع نصف المتطوعين عشوائيًا على الدورة. أما الآخرون فكوّنوا المجموعة الضابطة، وحصلوا على الدورة لاحقًا.</p>
<p>لماذا نحتاج إلى مجموعة ضابطة؟ لأن الناس يتغيرون من دون دورة أيضًا. فهم يعرفون الاختبار في المرة الثانية، ومن يبدؤون بقيمة متطرفة يميلون إلى العودة نحو المتوسط (<a href="/ar/applied-statistics/common-mistakes/overinterpretation-of-results/">الانحدار نحو المتوسط</a>). والتغير في مجموعة واحدة يخلط كل ذلك بأثر الدورة. وتُظهر المجموعة الضابطة ما يحدث منه على أي حال.</p>
<p>التحليل الرئيس هو <strong>تحليل التغاير</strong>: انحدار القيمة البعدية على القيمة القبلية وعلى المجموعة. وهو حالة خاصة من <a href="/ar/software/multiple-linear-regression/">الانحدار الخطي المتعدد</a> (الدليل 6). ويفترض أن الأشخاص مستقلون، وأن العلاقة بالقيمة القبلية خط مستقيم له الميل نفسه في المجموعتين، وأن تباين الأخطاء ثابت.</p>
<p>تحتاج إلى <span dir="ltr" style="white-space:nowrap">R 4.0</span> أو أحدث، أو إلى <span dir="ltr" style="white-space:nowrap">Python 3</span> مع pandas و<span dir="ltr" style="white-space:nowrap">SciPy 1.11</span> أو أحدث وstatsmodels. المخرجات أدناه من <span dir="ltr" style="white-space:nowrap">R 4.3.3</span> و<span dir="ltr" style="white-space:nowrap">pandas 3.0.5</span> و<span dir="ltr" style="white-space:nowrap">SciPy 1.18.1</span> و<span dir="ltr" style="white-space:nowrap">statsmodels 0.15.0</span>.</p>
<ul>
  <li><a href="/software/before-after-control/reading.csv" download>البيانات: reading.csv</a></li>
  <li><a href="/software/before-after-control/before-after-control.R" download>نص R: before-after-control.R</a></li>
  <li><a href="/software/before-after-control/before-after-control.py" download>نص Python: before-after-control.py</a></li>
</ul>

<h2 id="load">الخطوة 1: التحميل والنظر إلى البيانات</h2>
<div class="clab-tabs" data-label="لغة البرمجة">
  <div class="clab-panel" data-lang="r" data-title="R">
    <p class="clab-panel-label">R</p>
<pre class="r" tabindex="0"><code>url &lt;- "https://easystatisticsacademy.com/software/before-after-control/reading.csv"
d &lt;- read.csv(url)
table(d$group, missing_after = is.na(d$after))
d &lt;- d[complete.cases(d), ]
d$group &lt;- factor(d$group, levels = c("control", "course"))
d$change &lt;- d$after - d$before
by_group &lt;- split(d, d$group)
columns &lt;- c("before", "after", "change")
round(t(sapply(by_group, function(g) colMeans(g[columns]))), 1)
round(t(sapply(by_group, function(g) sapply(g[columns], sd))), 1)
round(sapply(by_group, function(g) cor(g$before, g$after)), 2)</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output" tabindex="0"><code>         missing_after
          FALSE TRUE
  control    41    1
  course     40    2
        before after change
control  177.8 187.3    9.5
course   174.4 196.6   22.1
        before after change
control   19.4  21.7   19.2
course    26.8  24.2   20.8
control  course
   0.57    0.67</code></pre>
  </div>
  <div class="clab-panel" data-lang="py" data-title="Python">
    <p class="clab-panel-label">Python</p>
<pre class="python" tabindex="0"><code>import pandas as pd
import statsmodels.formula.api as smf
from scipy import stats

url = "https://easystatisticsacademy.com/software/before-after-control/reading.csv"
d = pd.read_csv(url)
print(d.groupby("group")["after"].agg(["size", "count"]))
d = d.dropna()
d["change"] = d["after"] - d["before"]
columns = ["before", "after", "change"]
print(d.groupby("group")[columns].mean().round(1))
print(d.groupby("group")[columns].std().round(1))
for name, g in d.groupby("group"):
    print(name, round(g["before"].corr(g["after"]), 2))</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output" tabindex="0"><code>         size  count
group
control    42     41
course     42     40
         before  after  change
group
control   177.8  187.3     9.5
course    174.4  196.6    22.1
         before  after  change
group
control    19.4   21.7    19.2
course     26.8   24.2    20.8
control 0.57
course 0.67</code></pre>
  </div>
</div>
<p>حضر 81 شخصًا من أصل 84 الاختبار الثاني: 41 من 42 في المجموعة الضابطة و40 من 42 في مجموعة الدورة. ونحلّل هؤلاء الـ 81 ونذكر الثلاثة المفقودين. ولو ترك إحدى المجموعتين أشخاص أكثر بكثير من الأخرى، فقد تكون المقارنة متحيزة.</p>
<p>يلفت النظر أمران. فالمجموعة الضابطة أيضًا قرأت أسرع في المرة الثانية، بمقدار 9.5 كلمات في الدقيقة. وبدأت مجموعة الدورة أقل بمقدار 3.4 كلمات، بالمصادفة. والقيمتان القبلية والبعدية مترابطتان (0.57 و0.67)، فالقيمة القبلية تحمل معلومات عن القيمة البعدية.</p>

<h2 id="within">الخطوة 2: التغير داخل كل مجموعة</h2>
<div class="clab-tabs" data-label="لغة البرمجة">
  <div class="clab-panel" data-lang="r" data-title="R">
    <p class="clab-panel-label">R</p>
<pre class="r" tabindex="0"><code>within &lt;- sapply(by_group, function(g) {
  t &lt;- t.test(g$after, g$before, paired = TRUE)
  c(change = mean(g$change), low = t$conf.int[1], high = t$conf.int[2], p = t$p.value)
})
round(t(within)[, 1:3], 2)
signif(within["p", ], 2)</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output" tabindex="0"><code>        change   low  high
control   9.51  3.45 15.58
course   22.12 15.47 28.78
control  course
2.9e-03 5.1e-08</code></pre>
  </div>
  <div class="clab-panel" data-lang="py" data-title="Python">
    <p class="clab-panel-label">Python</p>
<pre class="python" tabindex="0"><code>for name, g in d.groupby("group"):
    t = stats.ttest_rel(g["after"], g["before"])
    ci = t.confidence_interval()
    print(f"{name}: {g['change'].mean():.2f} ({ci.low:.2f} to {ci.high:.2f}), p = {t.pvalue:.1e}")</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output" tabindex="0"><code>control: 9.51 (3.45 to 15.58), p = 2.9e-03
course: 22.12 (15.47 to 28.78), p = 5.1e-08</code></pre>
  </div>
</div>
<p>ارتفعت السرعة في مجموعة الدورة بمقدار 22.1 كلمة في الدقيقة (فترة الثقة 95% من 15.5 إلى 28.8). ومن دون مجموعة ضابطة كان هذا سيبدو أثرًا للدورة. لكن المجموعة الضابطة ارتفعت أيضًا بمقدار 9.5 كلمات (من 3.4 إلى 15.6)، أي أعلى من الصفر بوضوح.</p>
<div class="concept-box"><p><strong>لا تقارن قيمتي p.</strong> فعبارة «دالّ في مجموعة الدورة وغير دالّ في المجموعة الضابطة» لا تُظهر أن الدورة تفيد، وهنا التغيران كلاهما دالّان. السؤال عن الفرق بين المجموعتين، فاختبر هذا الفرق.</p></div>

<h2 id="compare">الخطوة 3: مقارنة المجموعتين</h2>
<p>هناك ثلاث طرائق لمقارنة المجموعتين، وكل منها سطر واحد من الشيفرة:</p>
<div class="clab-tabs" data-label="لغة البرمجة">
  <div class="clab-panel" data-lang="r" data-title="R">
    <p class="clab-panel-label">R</p>
<pre class="r" tabindex="0"><code>after_only &lt;- lm(after ~ group, data = d)
change &lt;- lm(change ~ group, data = d)
ancova &lt;- lm(after ~ before + group, data = d)
effect &lt;- function(fit) c(coef(summary(fit))["groupcourse", 1:2],
                          confint(fit)["groupcourse", ], p = coef(summary(fit))["groupcourse", 4])
round(rbind(after_only = effect(after_only), change = effect(change), ancova = effect(ancova)), 3)
round(coef(ancova), 3)</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output" tabindex="0"><code>           Estimate Std. Error  2.5 % 97.5 %     p
after_only    9.258      5.105 -0.903 19.419 0.074
change       12.613      4.448  3.759 21.467 0.006
ancova       11.327      4.015  3.333 19.320 0.006
(Intercept)      before groupcourse
     77.676       0.617      11.327</code></pre>
  </div>
  <div class="clab-panel" data-lang="py" data-title="Python">
    <p class="clab-panel-label">Python</p>
<pre class="python" tabindex="0"><code>fits = {"after only": smf.ols("after ~ group", data=d).fit(),
        "change": smf.ols("change ~ group", data=d).fit(),
        "ancova": smf.ols("after ~ before + group", data=d).fit()}
term = "group[T.course]"
rows = {k: [f.params[term], f.bse[term], *f.conf_int().loc[term], f.pvalues[term]] for k, f in fits.items()}
print(pd.DataFrame(rows, index=["effect", "SE", "low", "high", "p"]).T.round(3))
ancova = fits["ancova"]
print(ancova.params.round(3).to_dict())</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output" tabindex="0"><code>            effect     SE    low    high      p
after only   9.258  5.105 -0.903  19.419  0.074
change      12.613  4.448  3.759  21.467  0.006
ancova      11.327  4.015  3.333  19.320  0.006
{'Intercept': 77.676, 'group[T.course]': 11.327, 'before': 0.617}</code></pre>
  </div>
</div>
<ul>
  <li><strong>القيمة البعدية وحدها:</strong> 9.3 كلمات (من <span dir="ltr" style="white-space:nowrap">−0.9</span> إلى 19.4). تهمل البداية الأقل لمجموعة الدورة والمعلومات الموجودة في الاختبار الأول.</li>
  <li><strong>التغير:</strong> 12.6 كلمة (من 3.8 إلى 21.5). يطرح القيمة القبلية كاملة.</li>
  <li><strong>تحليل التغاير:</strong> 11.3 كلمة (من 3.3 إلى 19.3). يقارن أشخاصًا لهم القيمة القبلية نفسها. وتحدد البيانات كم يُحسب من القيمة القبلية: 0.617 لكل كلمة.</li>
</ul>
<svg viewBox="0 0 340 236" role="img" aria-labelledby="bac-fig-t bac-fig-d" direction="ltr" style="display:block;width:100%;max-width:520px;height:auto;margin:1rem auto" font-size="13" fill="#102a43"><title id="bac-fig-t">القراءة بعد الأسابيع الستة مقابل القراءة قبلها</title><desc id="bac-fig-d">مخطط انتشار لـ 81 شخصًا. ترتفع النقاط مع القيمة السابقة. وخط مجموعة الدورة، المتقطع، يقع 11.3 كلمة فوق خط المجموعة الضابطة، والخطان متوازيان.</desc><text x="82" y="208" text-anchor="middle">100</text><text x="177" y="208" text-anchor="middle">150</text><text x="271" y="208" text-anchor="middle">200</text><line x1="44" x2="328" y1="150.8" y2="150.8" stroke="#dce7ec"/><text x="38" y="154.8" text-anchor="end">150</text><line x1="44" x2="328" y1="85.4" y2="85.4" stroke="#dce7ec"/><text x="38" y="89.4" text-anchor="end">200</text><line x1="44" x2="328" y1="20.0" y2="20.0" stroke="#dce7ec"/><text x="38" y="24.0" text-anchor="end">250</text><circle cx="240.9" cy="97.2" r="3" fill="none" stroke="#0f766e"/><circle cx="203.0" cy="170.4" r="3" fill="none" stroke="#0f766e"/><circle cx="227.7" cy="99.8" r="3" fill="none" stroke="#0f766e"/><path d="M217.1 74.9h6m-3 -3v6" stroke="#1d4ed8" fill="none"/><circle cx="199.3" cy="105.0" r="3" fill="none" stroke="#0f766e"/><circle cx="220.1" cy="81.5" r="3" fill="none" stroke="#0f766e"/><circle cx="193.6" cy="90.6" r="3" fill="none" stroke="#0f766e"/><path d="M253.1 101.1h6m-3 -3v6" stroke="#1d4ed8" fill="none"/><path d="M186.8 98.5h6m-3 -3v6" stroke="#1d4ed8" fill="none"/><path d="M268.2 30.5h6m-3 -3v6" stroke="#1d4ed8" fill="none"/><circle cx="239.0" cy="110.2" r="3" fill="none" stroke="#0f766e"/><circle cx="184.1" cy="115.5" r="3" fill="none" stroke="#0f766e"/><path d="M262.5 114.2h6m-3 -3v6" stroke="#1d4ed8" fill="none"/><circle cx="201.1" cy="89.3" r="3" fill="none" stroke="#0f766e"/><circle cx="182.2" cy="115.5" r="3" fill="none" stroke="#0f766e"/><path d="M226.5 84.1h6m-3 -3v6" stroke="#1d4ed8" fill="none"/><circle cx="189.8" cy="129.8" r="3" fill="none" stroke="#0f766e"/><path d="M253.1 52.7h6m-3 -3v6" stroke="#1d4ed8" fill="none"/><circle cx="239.0" cy="105.0" r="3" fill="none" stroke="#0f766e"/><circle cx="271.2" cy="107.6" r="3" fill="none" stroke="#0f766e"/><circle cx="250.4" cy="99.8" r="3" fill="none" stroke="#0f766e"/><path d="M201.9 84.1h6m-3 -3v6" stroke="#1d4ed8" fill="none"/><circle cx="225.8" cy="152.1" r="3" fill="none" stroke="#0f766e"/><circle cx="225.8" cy="57.9" r="3" fill="none" stroke="#0f766e"/><circle cx="167.1" cy="112.8" r="3" fill="none" stroke="#0f766e"/><path d="M207.6 55.3h6m-3 -3v6" stroke="#1d4ed8" fill="none"/><circle cx="138.7" cy="144.2" r="3" fill="none" stroke="#0f766e"/><path d="M230.3 67.1h6m-3 -3v6" stroke="#1d4ed8" fill="none"/><path d="M220.9 56.6h6m-3 -3v6" stroke="#1d4ed8" fill="none"/><circle cx="203.0" cy="127.2" r="3" fill="none" stroke="#0f766e"/><circle cx="237.1" cy="84.1" r="3" fill="none" stroke="#0f766e"/><circle cx="248.5" cy="85.4" r="3" fill="none" stroke="#0f766e"/><path d="M175.4 129.8h6m-3 -3v6" stroke="#1d4ed8" fill="none"/><circle cx="229.5" cy="111.5" r="3" fill="none" stroke="#0f766e"/><path d="M207.6 99.8h6m-3 -3v6" stroke="#1d4ed8" fill="none"/><path d="M184.9 103.7h6m-3 -3v6" stroke="#1d4ed8" fill="none"/><path d="M198.1 116.8h6m-3 -3v6" stroke="#1d4ed8" fill="none"/><circle cx="223.9" cy="64.5" r="3" fill="none" stroke="#0f766e"/><circle cx="237.1" cy="60.5" r="3" fill="none" stroke="#0f766e"/><circle cx="231.4" cy="108.9" r="3" fill="none" stroke="#0f766e"/><path d="M92.1 131.2h6m-3 -3v6" stroke="#1d4ed8" fill="none"/><path d="M139.5 103.7h6m-3 -3v6" stroke="#1d4ed8" fill="none"/><path d="M319.3 42.2h6m-3 -3v6" stroke="#1d4ed8" fill="none"/><circle cx="271.2" cy="110.2" r="3" fill="none" stroke="#0f766e"/><path d="M239.8 51.4h6m-3 -3v6" stroke="#1d4ed8" fill="none"/><path d="M166.0 123.3h6m-3 -3v6" stroke="#1d4ed8" fill="none"/><circle cx="212.5" cy="110.2" r="3" fill="none" stroke="#0f766e"/><circle cx="276.9" cy="77.5" r="3" fill="none" stroke="#0f766e"/><path d="M251.2 71.0h6m-3 -3v6" stroke="#1d4ed8" fill="none"/><path d="M283.3 44.8h6m-3 -3v6" stroke="#1d4ed8" fill="none"/><circle cx="263.6" cy="114.2" r="3" fill="none" stroke="#0f766e"/><circle cx="312.9" cy="67.1" r="3" fill="none" stroke="#0f766e"/><path d="M243.6 122.0h6m-3 -3v6" stroke="#1d4ed8" fill="none"/><path d="M258.7 77.5h6m-3 -3v6" stroke="#1d4ed8" fill="none"/><path d="M245.5 91.9h6m-3 -3v6" stroke="#1d4ed8" fill="none"/><circle cx="276.9" cy="72.3" r="3" fill="none" stroke="#0f766e"/><path d="M270.1 78.8h6m-3 -3v6" stroke="#1d4ed8" fill="none"/><circle cx="231.4" cy="63.2" r="3" fill="none" stroke="#0f766e"/><path d="M48.6 174.3h6m-3 -3v6" stroke="#1d4ed8" fill="none"/><circle cx="193.6" cy="118.1" r="3" fill="none" stroke="#0f766e"/><path d="M205.7 80.2h6m-3 -3v6" stroke="#1d4ed8" fill="none"/><path d="M253.1 95.8h6m-3 -3v6" stroke="#1d4ed8" fill="none"/><circle cx="193.6" cy="137.7" r="3" fill="none" stroke="#0f766e"/><path d="M226.5 86.7h6m-3 -3v6" stroke="#1d4ed8" fill="none"/><circle cx="299.6" cy="43.5" r="3" fill="none" stroke="#0f766e"/><path d="M253.1 115.5h6m-3 -3v6" stroke="#1d4ed8" fill="none"/><path d="M215.2 142.9h6m-3 -3v6" stroke="#1d4ed8" fill="none"/><path d="M186.8 136.4h6m-3 -3v6" stroke="#1d4ed8" fill="none"/><circle cx="261.7" cy="101.1" r="3" fill="none" stroke="#0f766e"/><circle cx="265.5" cy="59.2" r="3" fill="none" stroke="#0f766e"/><path d="M215.2 55.3h6m-3 -3v6" stroke="#1d4ed8" fill="none"/><circle cx="216.3" cy="139.0" r="3" fill="none" stroke="#0f766e"/><path d="M194.4 89.3h6m-3 -3v6" stroke="#1d4ed8" fill="none"/><circle cx="197.4" cy="145.5" r="3" fill="none" stroke="#0f766e"/><circle cx="282.6" cy="91.9" r="3" fill="none" stroke="#0f766e"/><path d="M220.9 76.2h6m-3 -3v6" stroke="#1d4ed8" fill="none"/><path d="M304.2 61.8h6m-3 -3v6" stroke="#1d4ed8" fill="none"/><path d="M196.3 122.0h6m-3 -3v6" stroke="#1d4ed8" fill="none"/><path d="M222.8 94.5h6m-3 -3v6" stroke="#1d4ed8" fill="none"/><path d="M247.4 56.6h6m-3 -3v6" stroke="#1d4ed8" fill="none"/><circle cx="231.4" cy="103.7" r="3" fill="none" stroke="#0f766e"/><line x1="51.6" y1="177.6" x2="324.2" y2="61.4" stroke="#0f766e" stroke-width="2.2"/><line x1="51.6" y1="162.8" x2="324.2" y2="46.6" stroke="#1d4ed8" stroke-width="2.2" stroke-dasharray="6 4"/><text x="52" y="100" fill="#1d4ed8">+ الدورة</text><ellipse cx="243" cy="166" rx="3.5" ry="3.5" fill="none" stroke="#0f766e" stroke-width="1.5"/><text x="252" y="170" fill="#0f766e">الضابطة</text><text x="186" y="228" text-anchor="middle">قبل (كلمات في الدقيقة)؛ عموديًا: بعد</text></svg>
<p>بعد التوزيع العشوائي تكون الطرائق الثلاث عادلة: ففي المتوسط على دراسات كثيرة تعطي الأثر الحقيقي (والثالثة تقريبًا). لكنها تختلف في الدقة. ليكن ρ معامل الارتباط بين القيمتين القبلية والبعدية، مع التشتت نفسه في المرتين. عندئذ تكون تباينات التقديرات الثلاثة في العيّنات الكبيرة بهذه النسب:</p>
<div style="max-width:100%;overflow-x:auto">
<table style="display:table;min-width:0;white-space:normal;overflow-wrap:anywhere">
<caption>تباين الأثر المقدَّر نسبةً إلى «القيمة البعدية وحدها»</caption>
<thead><tr><th scope="col">الارتباط ρ</th><th scope="col">البعدية وحدها</th><th scope="col">التغير: <span dir="ltr" style="white-space:nowrap">2(1 − ρ)</span></th><th scope="col">التغاير: <span dir="ltr" style="white-space:nowrap">1 − ρ²</span></th></tr></thead>
<tbody>
<tr><th scope="row">0.3</th><td>1</td><td>1.40</td><td>0.91</td></tr>
<tr><th scope="row">0.5</th><td>1</td><td>1.00</td><td>0.75</td></tr>
<tr><th scope="row">0.8</th><td>1</td><td>0.40</td><td>0.36</td></tr>
</tbody>
</table>
</div>
<p>التغير أقل دقة من القيمة البعدية وحدها إذا كان الارتباط أصغر من 0.5. وتحليل التغاير ليس أسوأ من الطريقتين الأخريين في أي صف من هذا الجدول، ولا يعتمد على أي مجموعة بدأت أعلى بالمصادفة (<span dir="ltr" style="white-space:nowrap">Vickers &amp; Altman, 2001</span>). لذلك هو خيار جيد يُثبَّت في خطة الدراسة. ولا تحسب الطرائق الثلاث ثم تعرض أجملها نتيجة.</p>

<h2 id="check">الخطوة 4: فحص النموذج</h2>
<div class="clab-tabs" data-label="لغة البرمجة">
  <div class="clab-panel" data-lang="r" data-title="R">
    <p class="clab-panel-label">R</p>
<pre class="r" tabindex="0"><code>slopes &lt;- lm(after ~ before * group, data = d)
round(coef(summary(slopes))["before:groupcourse", c(1, 2, 4)], 3)
round(tapply(residuals(ancova), d$group, sd), 1)
round(range(rstudent(ancova)), 2)</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output" tabindex="0"><code>  Estimate Std. Error   Pr(&gt;|t|)
    -0.027      0.183      0.882
control  course
   17.9    18.0
[1] -2.55  1.99</code></pre>
  </div>
  <div class="clab-panel" data-lang="py" data-title="Python">
    <p class="clab-panel-label">Python</p>
<pre class="python" tabindex="0"><code>slopes = smf.ols("after ~ before * group", data=d).fit()
term2 = "before:group[T.course]"
print(round(slopes.params[term2], 3), round(slopes.bse[term2], 3), round(slopes.pvalues[term2], 3))
print(ancova.resid.groupby(d["group"]).std().round(1).to_dict())
t = ancova.get_influence().resid_studentized_external
print(round(t.min(), 2), round(t.max(), 2))</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output" tabindex="0"><code>-0.027 0.183 0.882
{'control': 17.9, 'course': 18.0}
-2.55 1.99</code></pre>
  </div>
</div>
<ul>
  <li><strong>هل الميل واحد في المجموعتين؟</strong> يختلف الميلان بمقدار <span dir="ltr" style="white-space:nowrap">−0.027</span> (بخطأ معياري 0.183، و<span dir="ltr" style="white-space:nowrap">p = 0.88</span>). فلا تُظهر البيانات علامة على ميلين مختلفين، لكنها لا تستطيع استبعاد فرق متوسط.</li>
  <li><strong>هل التشتت واحد؟</strong> الانحرافان المعياريان للبواقي 17.9 و18.0.</li>
  <li><strong>هل هناك أشخاص غير معتادين؟</strong> تقع البواقي المعيارية الخارجية بين <span dir="ltr" style="white-space:nowrap">−2.55</span> و1.99. ومع 81 شخصًا هذا أمر عادي.</li>
</ul>
<p>وانظر إلى مخطط الانتشار أيضًا. فالمنحنى أو مجموعة النقاط البعيدة عن الخط تظهر هناك أولًا.</p>

<h2 id="report">الخطوة 5: التقرير</h2>
<div class="clab-tabs" data-label="لغة البرمجة">
  <div class="clab-panel" data-lang="r" data-title="R">
    <p class="clab-panel-label">R</p>
<pre class="r" tabindex="0"><code>at &lt;- data.frame(before = mean(d$before), group = c("control", "course"))
round(cbind(before = at$before, predict(ancova, at, interval = "confidence")), 1)
e &lt;- effect(ancova)
sprintf("difference %.1f words per minute (95%% CI %.1f to %.1f), p = %.3f", e[1], e[3], e[4], e[5])</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output" tabindex="0"><code>  before   fit   lwr   upr
1  176.1 186.3 180.7 191.9
2  176.1 197.6 191.9 203.3
[1] "difference 11.3 words per minute (95% CI 3.3 to 19.3), p = 0.006"</code></pre>
  </div>
  <div class="clab-panel" data-lang="py" data-title="Python">
    <p class="clab-panel-label">Python</p>
<pre class="python" tabindex="0"><code>at = pd.DataFrame({"before": d["before"].mean(), "group": ["control", "course"]})
pred = ancova.get_prediction(at).summary_frame()
print(at["before"].round(1).tolist(), pred[["mean", "mean_ci_lower", "mean_ci_upper"]].round(1).to_string(), sep="\n")
e = rows["ancova"]
print(f"difference {e[0]:.1f} words per minute (95% CI {e[2]:.1f} to {e[3]:.1f}), p = {e[4]:.3f}")</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output" tabindex="0"><code>[176.1, 176.1]
    mean  mean_ci_lower  mean_ci_upper
0  186.3          180.7          191.9
1  197.6          191.9          203.3
difference 11.3 words per minute (95% CI 3.3 to 19.3), p = 0.006</code></pre>
  </div>
</div>
<p>القيمتان المتنبأ بهما لشخص يبدأ عند المتوسط، وهو 176.1 كلمة في الدقيقة. وتُسميان المتوسطين المعدَّلين. والفرق بينهما هو الأثر المقدَّر.</p>
<div class="concept-box"><strong>فقرة للتقرير:</strong><p>وُزع أربعة وثمانون متطوعًا عشوائيًا على دورة قراءة مدتها ستة أسابيع أو على مجموعة ضابطة في قائمة انتظار. وقيست سرعة القراءة قبل الدورة وبعدها لدى 81 منهم (الدورة 40، والضابطة 41). وفي تحليل تغاير يضم السرعة قبل الدورة كانت السرعة بعد ستة أسابيع أعلى في مجموعة الدورة بمقدار 11.3 كلمة في الدقيقة (فترة الثقة 95% من 3.3 إلى 19.3، <span dir="ltr" style="white-space:nowrap">p = 0.006</span>). وكان المتوسطان المعدَّلان 197.6 و186.3. وارتفعت السرعة داخل المجموعة الضابطة بمقدار 9.5 كلمات في الدقيقة.</p></div>
<p>تمتد الفترة من مكسب صغير إلى مكسب كبير. وهل تستحق 11 كلمة في الدقيقة دورة مدتها ستة أسابيع؟ هذا سؤال عن الفائدة والكلفة، لا عن قيمة p.</p>

<h2 id="not-random">من دون توزيع عشوائي</h2>
<p>إذا اختار الناس مجموعتهم بأنفسهم، فقد تختلف المجموعتان من البداية في أمور مهمة. عندئذ قد تعطي الطريقتان إجابتين مختلفتين، ولا يخبرك أي اختبار أيهما الصحيحة. فالتغير يسأل هل كسبت المجموعتان مقدارين مختلفين. وتحليل التغاير يسأل هل ينتهي الأشخاص الذين لهم القيمة القبلية نفسها نهايتين مختلفتين. وقد بيّن <span dir="ltr" style="white-space:nowrap">Lord (1967)</span> بمثال واحد أن الإجابة الأولى قد تكون «لا» والثانية «نعم».</p>
<p>في دراسة كهذه قرر من معرفتك بالأسباب ما الذي يجب التعديل له، كما يشرح درس <a href="/ar/modeling/multiple-regression/confounding/">الإرباك</a>، وصف النتيجة بأنها ارتباط.</p>

<h2 id="differences">أين قد تفاجئك البرامج</h2>
<div style="max-width:100%;overflow-x:auto">
<table style="display:table;min-width:0;white-space:normal;overflow-wrap:anywhere">
<caption>الفروق والفخاخ في اللغتين</caption>
<thead><tr><th scope="col">الموضوع</th><th scope="col">R</th><th scope="col">Python</th></tr></thead>
<tbody>
<tr><th scope="row">إشارة التغير</th><td><code dir="ltr">t.test(after, before, paired = TRUE)</code>: البعدية ناقص القبلية</td><td><code dir="ltr">ttest_rel(after, before)</code>: البعدية ناقص القبلية</td></tr>
<tr><th scope="row">القيم المفقودة</th><td>يحذف <code dir="ltr">lm</code> الصف من دون تنبيه</td><td>دوال الصيغ تفعل الشيء نفسه؛ ويعيد <code dir="ltr">ttest_rel</code> القيمة <code dir="ltr">nan</code></td></tr>
<tr><th scope="row">المجموعة المرجعية</th><td>المستوى الأول بالترتيب الأبجدي، وهو هنا control؛ اضبطه باستخدام <code dir="ltr">factor(levels = )</code></td><td>أبجدي أيضًا؛ اضبطه باستخدام <code dir="ltr">C(group, Treatment("control"))</code></td></tr>
<tr><th scope="row">الاختبار المزدوج بصيغة</th><td>منذ <span dir="ltr" style="white-space:nowrap">R 4.4.0</span> يتوقف <code dir="ltr">t.test(y ~ g, paired = TRUE)</code> برسالة خطأ؛ أعطه متجهين</td><td>يلزم عمودان دائمًا</td></tr>
</tbody>
</table>
</div>

<h2 id="practice">اختبر نفسك</h2>
<details class="clab-answer">
  <summary>1. لماذا يقع تقدير تحليل التغاير (11.3) بين التقديرين الآخرين (9.3 و12.6)؟</summary>
  <p>بدأت مجموعة الدورة أقل بمقدار 3.4 كلمات. و«القيمة البعدية وحدها» لا تعوّض شيئًا من ذلك، والتغير يعوّضه كله، أما تحليل التغاير فيعوّض <span dir="ltr" style="white-space:nowrap">0.617 × 3.35 = 2.07</span> كلمة: <span dir="ltr" style="white-space:nowrap">9.26 + 2.07 = 11.33</span>.</p>
</details>
<details class="clab-answer">
  <summary>2. أضفت القيمة القبلية إلى نموذج التغير. ماذا يحدث للأثر المقدَّر؟</summary>
  <p>لا شيء: فهو مرة أخرى 11.3 بالخطأ المعياري نفسه. ولا يتغير إلا معامل القيمة القبلية، من 0.617 إلى <span dir="ltr" style="white-space:nowrap">−0.383</span>. فبعد التعديل للقيمة القبلية تسأل النتيجتان السؤال نفسه.</p>
</details>
<details class="clab-answer">
  <summary>3. تعرض دراسة من دون مجموعة ضابطة «<span dir="ltr" style="white-space:nowrap">+22.1</span> كلمة، و<span dir="ltr" style="white-space:nowrap">p &lt; 0.001</span>» بوصفه أثر الدورة. ما الخطأ؟</summary>
  <p>في بياناتنا تظهر 9.5 من هذه الكلمات من دون الدورة أيضًا. وسيكون تقدير الأثر نحو ضعفي 11.3، ولا تقول قيمة p الصغيرة شيئًا عن هذا الخطأ.</p>
</details>

<h2 id="references">المراجع</h2>
<ul>
  <li><span dir="ltr">Lord, F. M. (1967). A paradox in the interpretation of group comparisons. <em>Psychological Bulletin</em>, 68(5), 304–305.</span></li>
  <li><span dir="ltr">Vickers, A. J., &amp; Altman, D. G. (2001). Analysing controlled trials with baseline and follow up measurements. <em>BMJ</em>, 323(7321), 1123–1124.</span></li>
  <li>وثائق R: ‏<code dir="ltr">?t.test</code> و<code dir="ltr">?lm</code> و<code dir="ltr">?predict.lm</code>. ووثائق SciPy: ‏<code dir="ltr">scipy.stats.ttest_rel</code>. ووثائق statsmodels: ‏<code dir="ltr">statsmodels.formula.api.ols</code>.</li>
  <li>الدروس التي يعتمد عليها الدليل: <a href="/ar/inference/classical-tests/paired-t-test/">اختبار t المزدوج</a>، <a href="/ar/modeling/multiple-regression/adjusted-effects/">الآثار المعدَّلة</a>، <a href="/ar/modeling/multiple-regression/interactions/">التفاعلات</a>، <a href="/ar/applied-statistics/effect-sizes/common-interpretation-mistakes/">أخطاء شائعة في التفسير</a>.</li>
</ul>

  <div class="lesson-nav">
    <a class="btn btn-outline" href="/ar/software/logistic-regression/">→ الدليل 7: الانحدار اللوجستي</a>
    <a class="btn" href="/ar/software/">جميع أدلة البرمجيات ←</a>
  </div>
</div>
</section>

<script src="/js/code-lab.js" defer></script>
