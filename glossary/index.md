---
layout: default
title: "Statistics Glossary: English and Arabic Terms"
description: "A searchable glossary of 115 statistical terms in English and Arabic, each with a short definition and a link to the full lesson."
permalink: /glossary/
sidebar: false
learning_resource: true
translation_pair: glossary
---

<style>
.esa-gloss-tools{display:grid;gap:.75rem}
.esa-gloss-tools label{display:block;font-weight:700;margin-bottom:.25rem}
.esa-gloss-tools input,.esa-gloss-tools select{width:100%;box-sizing:border-box;min-height:44px;padding:.5rem .7rem;font:inherit;border:1px solid #5b6b7a;border-radius:8px;background:#fff;color:#102a43}
.esa-gloss-tools :focus-visible{outline:3px solid #0b6b67;outline-offset:2px}
.esa-gloss-list{display:grid;gap:.75rem;margin:1rem 0 0}
.esa-gloss-list>div{border:1px solid #dce7ec;border-radius:10px;padding:.8rem 1rem;background:#fff;scroll-margin-top:180px}
.esa-gloss-list>div:target{border-color:#087f7a;box-shadow:0 0 0 2px #087f7a}
.esa-gloss-list dt{font-weight:800;color:#102a43;overflow-wrap:anywhere}
.esa-gloss-list dt span{display:inline-block;font-weight:600;color:#40566b}
.esa-gloss-list dd{margin:.35rem 0 0}
.esa-gloss [hidden]{display:none!important}
@media(min-width:760px){.esa-gloss-tools{grid-template-columns:2fr 1fr}.esa-gloss-list{grid-template-columns:1fr 1fr}}
</style>

<section class="hero hero-section">
  <div class="hero-card">
    <div class="hero-copy">
      <div class="badge-row"><span class="badge">Glossary</span><span class="badge">English and Arabic</span><span class="badge">115 terms</span></div>
      <h1>Statistics Glossary</h1>
      <p><a href="/ar/glossary/" lang="ar" dir="rtl">اقرأ بالعربية: مسرد المصطلحات الإحصائية</a></p>
      <p class="lead">Short definitions of 115 statistical terms, each with its Arabic name and a link to the lesson that explains it.</p>
      <p class="muted-mini">Definitions are kept short. The lesson gives the conditions, formulas and examples.</p>
      <noscript><p class="muted-mini">The search needs JavaScript. Without it the full list is shown.</p></noscript>
    </div>
  </div>
</section>

<div class="esa-gloss" id="esa-gloss" data-none="No term matches. Try a shorter word or choose all topics.">
<section class="section" id="esa-gloss-controls" hidden>
  <div class="card esa-gloss-tools" role="search" aria-label="Search the glossary">
    <div><label for="esa-gloss-q">Find a term in English or Arabic</label><input id="esa-gloss-q" type="search" autocomplete="off" maxlength="60" aria-describedby="esa-gloss-status"></div>
    <div><label for="esa-gloss-topic">Topic</label><select id="esa-gloss-topic"><option value="">All topics</option><option value="foundations">Data and study design</option><option value="descriptive">Describing data</option><option value="probability">Probability</option><option value="inference">Statistical inference</option><option value="modeling">Regression and models</option><option value="theory">Estimation theory</option></select></div>
    <div><button class="btn btn-outline" type="button" id="esa-gloss-reset">Show all terms</button></div>
  </div>
  <p id="esa-gloss-status" role="status" aria-live="polite">115 terms shown</p>
</section>


<section class="section" id="topic-foundations" data-topic="foundations">
  <div class="section-head"><h2>Data and study design</h2></div>
  <dl class="esa-gloss-list">
    <div id="population"><dt>Population — <span lang="ar" dir="rtl">المجتمع الإحصائي</span></dt><dd>All the units the question is about. <a href="/foundations/populations/" aria-label="Lesson: Population">Lesson</a></dd></div>
    <div id="sample"><dt>Sample — <span lang="ar" dir="rtl">العيّنة</span></dt><dd>The units that are actually observed. <a href="/foundations/samples/" aria-label="Lesson: Sample">Lesson</a></dd></div>
    <div id="parameter"><dt>Parameter — <span lang="ar" dir="rtl">المعلمة</span></dt><dd>A fixed number that describes a population or a model. It is usually unknown. <a href="/foundations/parameters/" aria-label="Lesson: Parameter">Lesson</a></dd></div>
    <div id="statistic"><dt>Statistic — <span lang="ar" dir="rtl">الإحصاءة</span></dt><dd>A number calculated from sample data. <a href="/foundations/statistics/" aria-label="Lesson: Statistic">Lesson</a></dd></div>
    <div id="variable"><dt>Variable — <span lang="ar" dir="rtl">المتغير</span></dt><dd>A characteristic that can differ from unit to unit. <a href="/foundations/variables/" aria-label="Lesson: Variable">Lesson</a></dd></div>
    <div id="nominal"><dt>Nominal scale — <span lang="ar" dir="rtl">المقياس الاسمي</span></dt><dd>Categories without an order, such as blood type. <a href="/descriptive/data-variables/nominal-vs-ordinal/" aria-label="Lesson: Nominal scale">Lesson</a></dd></div>
    <div id="ordinal"><dt>Ordinal scale — <span lang="ar" dir="rtl">المقياس الرتبي</span></dt><dd>Categories with an order but no fixed distance between them. <a href="/descriptive/data-variables/nominal-vs-ordinal/" aria-label="Lesson: Ordinal scale">Lesson</a></dd></div>
    <div id="random-sampling"><dt>Random sampling — <span lang="ar" dir="rtl">المعاينة العشوائية</span></dt><dd>Selecting units by a chance process with known probabilities. <a href="/inference/foundations/independence-and-random-sampling/" aria-label="Lesson: Random sampling">Lesson</a></dd></div>
    <div id="random-assignment"><dt>Random assignment — <span lang="ar" dir="rtl">التوزيع العشوائي على المجموعات</span></dt><dd>Using chance to decide which treatment each unit receives. <a href="/foundations/experiments/" aria-label="Lesson: Random assignment">Lesson</a></dd></div>
    <div id="observational-study"><dt>Observational study — <span lang="ar" dir="rtl">الدراسة الرصدية</span></dt><dd>A study in which the researcher does not assign the treatments. <a href="/foundations/observational-studies/" aria-label="Lesson: Observational study">Lesson</a></dd></div>
    <div id="sampling-bias"><dt>Sampling bias — <span lang="ar" dir="rtl">تحيز المعاينة</span></dt><dd>A systematic difference between sample and population caused by how units enter the sample. <a href="/inference/foundations/sampling-bias-vs-statistical-bias/" aria-label="Lesson: Sampling bias">Lesson</a></dd></div>
    <div id="confounding"><dt>Confounding — <span lang="ar" dir="rtl">الإرباك</span></dt><dd>Mixing of the effect of interest with the effect of a common cause of exposure and outcome. <a href="/modeling/multiple-regression/confounding/" aria-label="Lesson: Confounding">Lesson</a></dd></div>
    <div id="missing-data"><dt>Missing data — <span lang="ar" dir="rtl">البيانات المفقودة</span></dt><dd>Values that were planned but not recorded. <a href="/foundations/missing-data/" aria-label="Lesson: Missing data">Lesson</a></dd></div>
  </dl>
</section>

<section class="section" id="topic-descriptive" data-topic="descriptive">
  <div class="section-head"><h2>Describing data</h2></div>
  <dl class="esa-gloss-list">
    <div id="mean"><dt>Mean — <span lang="ar" dir="rtl">المتوسط الحسابي</span></dt><dd>The sum of the values divided by their number. <a href="/descriptive/center/arithmetic-mean/" aria-label="Lesson: Mean">Lesson</a></dd></div>
    <div id="median"><dt>Median — <span lang="ar" dir="rtl">الوسيط</span></dt><dd>The middle value of the ordered data, or the mean of the two middle values. <a href="/descriptive/center/median/" aria-label="Lesson: Median">Lesson</a></dd></div>
    <div id="mode"><dt>Mode — <span lang="ar" dir="rtl">المنوال</span></dt><dd>The most frequent value. There can be more than one. <a href="/descriptive/center/mode/" aria-label="Lesson: Mode">Lesson</a></dd></div>
    <div id="trimmed-mean"><dt>Trimmed mean — <span lang="ar" dir="rtl">المتوسط المشذَّب</span></dt><dd>The mean after a fixed share of the smallest and largest values is removed. <a href="/descriptive/center/trimmed-mean/" aria-label="Lesson: Trimmed mean">Lesson</a></dd></div>
    <div id="variability"><dt>Variability — <span lang="ar" dir="rtl">التشتت</span></dt><dd>How much the values differ from each other. <a href="/descriptive/spread/what-is-variability/" aria-label="Lesson: Variability">Lesson</a></dd></div>
    <div id="variance"><dt>Variance — <span lang="ar" dir="rtl">التباين</span></dt><dd>The mean squared distance from the mean. The sample version divides by n − 1. <a href="/descriptive/spread/variance/" aria-label="Lesson: Variance">Lesson</a></dd></div>
    <div id="standard-deviation"><dt>Standard deviation — <span lang="ar" dir="rtl">الانحراف المعياري</span></dt><dd>The square root of the variance, in the units of the data. <a href="/descriptive/spread/standard-deviation/" aria-label="Lesson: Standard deviation">Lesson</a></dd></div>
    <div id="iqr"><dt>Interquartile range — <span lang="ar" dir="rtl">المدى الربيعي</span></dt><dd>The distance between the first and the third quartile. <a href="/descriptive/spread/interquartile-range/" aria-label="Lesson: Interquartile range">Lesson</a></dd></div>
    <div id="percentile"><dt>Percentile — <span lang="ar" dir="rtl">المئين</span></dt><dd>A value below which about a given percentage of the data lies. <a href="/descriptive/tabular-summaries/cumulative-frequency/" aria-label="Lesson: Percentile">Lesson</a></dd></div>
    <div id="skewness"><dt>Skewness — <span lang="ar" dir="rtl">الالتواء</span></dt><dd>Lack of symmetry: one tail is longer or heavier than the other. <a href="/descriptive/shape/symmetry-and-skewness/" aria-label="Lesson: Skewness">Lesson</a></dd></div>
    <div id="z-score"><dt>Z-score — <span lang="ar" dir="rtl">الدرجة المعيارية</span></dt><dd>The distance of a value from the mean, counted in standard deviations. <a href="/descriptive/shape/z-scores/" aria-label="Lesson: Z-score">Lesson</a></dd></div>
    <div id="outlier"><dt>Outlier — <span lang="ar" dir="rtl">القيمة الشاذة</span></dt><dd>A value far from the pattern of the other data. It is not necessarily an error. <a href="/foundations/outliers-conceptual-introduction/" aria-label="Lesson: Outlier">Lesson</a></dd></div>
    <div id="histogram"><dt>Histogram — <span lang="ar" dir="rtl">المدرّج التكراري</span></dt><dd>A graph that shows a numerical variable by bars over intervals. <a href="/descriptive/visualization/histograms/" aria-label="Lesson: Histogram">Lesson</a></dd></div>
    <div id="boxplot"><dt>Boxplot — <span lang="ar" dir="rtl">المخطط الصندوقي</span></dt><dd>A graph of the median, the quartiles and the more distant values. <a href="/descriptive/visualization/boxplots/" aria-label="Lesson: Boxplot">Lesson</a></dd></div>
    <div id="contingency-table"><dt>Contingency table — <span lang="ar" dir="rtl">جدول التوافق</span></dt><dd>A table of counts for the combinations of two categorical variables. <a href="/descriptive/tabular-summaries/contingency-tables/" aria-label="Lesson: Contingency table">Lesson</a></dd></div>
  </dl>
</section>

<section class="section" id="topic-probability" data-topic="probability">
  <div class="section-head"><h2>Probability</h2></div>
  <dl class="esa-gloss-list">
    <div id="sample-space"><dt>Sample space — <span lang="ar" dir="rtl">فضاء العيّنة</span></dt><dd>The set of all possible outcomes. <a href="/probability/basics/outcomes-sample-spaces-events/" aria-label="Lesson: Sample space">Lesson</a></dd></div>
    <div id="event"><dt>Event — <span lang="ar" dir="rtl">الحدث</span></dt><dd>A set of outcomes to which a probability is assigned. <a href="/probability/basics/outcomes-sample-spaces-events/" aria-label="Lesson: Event">Lesson</a></dd></div>
    <div id="independence"><dt>Independence — <span lang="ar" dir="rtl">الاستقلال</span></dt><dd>Knowing that one event occurred does not change the probability of the other. <a href="/probability/basics/independence-vs-disjointness/" aria-label="Lesson: Independence">Lesson</a></dd></div>
    <div id="conditional-probability"><dt>Conditional probability — <span lang="ar" dir="rtl">الاحتمال الشرطي</span></dt><dd>The probability of an event given that another event has occurred. <a href="/probability/conditional/what-is-conditional-probability/" aria-label="Lesson: Conditional probability">Lesson</a></dd></div>
    <div id="bayes-theorem"><dt>Bayes’ theorem — <span lang="ar" dir="rtl">نظرية بايز</span></dt><dd>A rule that turns P(B ∣ A) into P(A ∣ B) with the help of the prior probability of A. <a href="/probability/conditional/bayes-theorem/" aria-label="Lesson: Bayes’ theorem">Lesson</a></dd></div>
    <div id="random-variable"><dt>Random variable — <span lang="ar" dir="rtl">المتغير العشوائي</span></dt><dd>A rule that assigns a number to every outcome. <a href="/probability/random-variables/what-is-a-random-variable/" aria-label="Lesson: Random variable">Lesson</a></dd></div>
    <div id="cdf"><dt>Cumulative distribution function — <span lang="ar" dir="rtl">دالة التوزيع التراكمي</span></dt><dd>F(x) = P(X ≤ x), the probability of a value of at most x. <a href="/probability/random-variables/cumulative-distribution-function/" aria-label="Lesson: Cumulative distribution function">Lesson</a></dd></div>
    <div id="expected-value"><dt>Expected value — <span lang="ar" dir="rtl">القيمة المتوقعة</span></dt><dd>The probability-weighted mean of a random variable, if it exists. <a href="/probability/random-variables/expectation/" aria-label="Lesson: Expected value">Lesson</a></dd></div>
    <div id="covariance"><dt>Covariance — <span lang="ar" dir="rtl">التغاير</span></dt><dd>The expected product of the deviations of two variables from their means. <a href="/probability/expectation-variance/covariance/" aria-label="Lesson: Covariance">Lesson</a></dd></div>
    <div id="correlation"><dt>Correlation — <span lang="ar" dir="rtl">الارتباط</span></dt><dd>Covariance divided by both standard deviations. It measures linear association from −1 to 1. <a href="/probability/expectation-variance/correlation/" aria-label="Lesson: Correlation">Lesson</a></dd></div>
    <div id="normal-distribution"><dt>Normal distribution — <span lang="ar" dir="rtl">التوزيع الطبيعي</span></dt><dd>A symmetric, bell-shaped distribution fixed by its mean and variance. <a href="/probability/distributions/normal-distribution/" aria-label="Lesson: Normal distribution">Lesson</a></dd></div>
    <div id="binomial-distribution"><dt>Binomial distribution — <span lang="ar" dir="rtl">التوزيع ذو الحدين</span></dt><dd>The number of successes in a fixed number of independent trials with the same probability. <a href="/probability/distributions/binomial-distribution/" aria-label="Lesson: Binomial distribution">Lesson</a></dd></div>
    <div id="law-of-large-numbers"><dt>Law of large numbers — <span lang="ar" dir="rtl">قانون الأعداد الكبيرة</span></dt><dd>The mean of independent draws approaches the expected value as n grows, if that value exists. <a href="/probability/lln-clt/law-of-large-numbers/" aria-label="Lesson: Law of large numbers">Lesson</a></dd></div>
    <div id="central-limit-theorem"><dt>Central limit theorem — <span lang="ar" dir="rtl">نظرية النهاية المركزية</span></dt><dd>For independent draws with finite variance, the standardized sample mean becomes approximately normal as n grows. <a href="/probability/lln-clt/central-limit-theorem/" aria-label="Lesson: Central limit theorem">Lesson</a></dd></div>
  </dl>
</section>

<section class="section" id="topic-inference" data-topic="inference">
  <div class="section-head"><h2>Statistical inference</h2></div>
  <dl class="esa-gloss-list">
    <div id="estimator"><dt>Estimator — <span lang="ar" dir="rtl">المقدِّر</span></dt><dd>A rule that calculates an estimate from any possible sample. <a href="/inference/foundations/estimators-vs-estimates/" aria-label="Lesson: Estimator">Lesson</a></dd></div>
    <div id="estimate"><dt>Estimate — <span lang="ar" dir="rtl">التقدير</span></dt><dd>The number the rule gives for the observed sample. <a href="/inference/foundations/estimators-vs-estimates/" aria-label="Lesson: Estimate">Lesson</a></dd></div>
    <div id="sampling-distribution"><dt>Sampling distribution — <span lang="ar" dir="rtl">توزيع المعاينة</span></dt><dd>The distribution of a statistic over repeated samples of the same size. <a href="/probability/sampling-distributions/what-is-a-sampling-distribution/" aria-label="Lesson: Sampling distribution">Lesson</a></dd></div>
    <div id="standard-error"><dt>Standard error — <span lang="ar" dir="rtl">الخطأ المعياري</span></dt><dd>The standard deviation of a statistic’s sampling distribution, or an estimate of it. <a href="/inference/foundations/standard-error-unit-of-uncertainty/" aria-label="Lesson: Standard error">Lesson</a></dd></div>
    <div id="confidence-interval"><dt>Confidence interval — <span lang="ar" dir="rtl">فترة الثقة</span></dt><dd>An interval from a method that covers the parameter in a stated share of repeated samples. <a href="/inference/confidence-intervals/what-is-a-confidence-interval/" aria-label="Lesson: Confidence interval">Lesson</a></dd></div>
    <div id="margin-of-error"><dt>Margin of error — <span lang="ar" dir="rtl">هامش الخطأ</span></dt><dd>Half the width of a symmetric confidence interval. <a href="/inference/confidence-intervals/interval-blueprint-estimate-plus-minus/" aria-label="Lesson: Margin of error">Lesson</a></dd></div>
    <div id="confidence-level"><dt>Confidence level — <span lang="ar" dir="rtl">مستوى الثقة</span></dt><dd>The share of repeated samples in which the interval method covers the parameter, if its assumptions hold. <a href="/inference/confidence-intervals/critical-values-z-and-t/" aria-label="Lesson: Confidence level">Lesson</a></dd></div>
    <div id="null-hypothesis"><dt>Null hypothesis — <span lang="ar" dir="rtl">الفرضية الصفرية</span></dt><dd>The statement about the parameter that a test evaluates. <a href="/inference/hypothesis-testing/null-and-alternative/" aria-label="Lesson: Null hypothesis">Lesson</a></dd></div>
    <div id="p-value"><dt>P-value — <span lang="ar" dir="rtl">القيمة الاحتمالية</span></dt><dd>The probability, calculated under the null hypothesis and the model, of a result at least as extreme as the observed one. <a href="/inference/hypothesis-testing/p-value-meaning/" aria-label="Lesson: P-value">Lesson</a></dd></div>
    <div id="significance-level"><dt>Significance level — <span lang="ar" dir="rtl">مستوى الدلالة</span></dt><dd>The largest probability of a type I error that is accepted, chosen before the data are seen. <a href="/inference/hypothesis-testing/significance-level-alpha/" aria-label="Lesson: Significance level">Lesson</a></dd></div>
    <div id="type-1-error"><dt>Type I error — <span lang="ar" dir="rtl">الخطأ من النوع الأول</span></dt><dd>Rejecting a null hypothesis that is true. <a href="/inference/hypothesis-testing/type1-type2-errors/" aria-label="Lesson: Type I error">Lesson</a></dd></div>
    <div id="type-2-error"><dt>Type II error — <span lang="ar" dir="rtl">الخطأ من النوع الثاني</span></dt><dd>Not rejecting a null hypothesis that is false. <a href="/inference/hypothesis-testing/type1-type2-errors/" aria-label="Lesson: Type II error">Lesson</a></dd></div>
    <div id="power"><dt>Statistical power — <span lang="ar" dir="rtl">القوة الإحصائية</span></dt><dd>The probability of rejecting the null hypothesis when a stated alternative is true. <a href="/inference/power-sample-size/what-is-statistical-power/" aria-label="Lesson: Statistical power">Lesson</a></dd></div>
    <div id="effect-size"><dt>Effect size — <span lang="ar" dir="rtl">حجم الأثر</span></dt><dd>The magnitude of a difference or relationship, in original or standardized units. <a href="/inference/power-sample-size/effect-size-and-practical-importance/" aria-label="Lesson: Effect size">Lesson</a></dd></div>
    <div id="degrees-of-freedom"><dt>Degrees of freedom — <span lang="ar" dir="rtl">درجات الحرية</span></dt><dd>The number of independent pieces of information left for estimating variability. <a href="/probability/sampling-distributions/t-distribution-and-t-test/" aria-label="Lesson: Degrees of freedom">Lesson</a></dd></div>
    <div id="anova"><dt>Analysis of variance — <span lang="ar" dir="rtl">تحليل التباين</span></dt><dd>A comparison of several means through variation between and within groups. <a href="/inference/classical-tests/one-way-anova-f-test/" aria-label="Lesson: Analysis of variance">Lesson</a></dd></div>
    <div id="multiple-testing"><dt>Multiple testing — <span lang="ar" dir="rtl">الاختبارات المتعددة</span></dt><dd>Carrying out many tests, which raises the chance of at least one false positive. <a href="/inference/interpretation-reporting/multiple-testing-and-false-positives/" aria-label="Lesson: Multiple testing">Lesson</a></dd></div>
    <div id="false-discovery-rate"><dt>False discovery rate — <span lang="ar" dir="rtl">معدل الاكتشافات الكاذبة</span></dt><dd>The expected proportion of false rejections among all rejections, counted as 0 when nothing is rejected. <a href="/inference/interpretation-reporting/multiple-testing-and-false-positives/" aria-label="Lesson: False discovery rate">Lesson</a></dd></div>
    <div id="bootstrap"><dt>Bootstrap — <span lang="ar" dir="rtl">بوتستراب</span></dt><dd>Estimating uncertainty by resampling the observed data with replacement. <a href="/inference/assumptions-robustness/bootstrap-as-robust-tool/" aria-label="Lesson: Bootstrap">Lesson</a></dd></div>
    <div id="robustness"><dt>Robustness — <span lang="ar" dir="rtl">الحصانة</span></dt><dd>How little a method’s results change when its assumptions fail moderately. <a href="/inference/assumptions-robustness/assumptions-vs-robustness-mindset/" aria-label="Lesson: Robustness">Lesson</a></dd></div>
    <div id="risk-ratio"><dt>Risk ratio — <span lang="ar" dir="rtl">نسبة الخطر</span></dt><dd>The probability of an outcome in one group divided by its probability in another. <a href="/applied-statistics/reporting/reporting-effect-sizes-and-confidence-intervals/" aria-label="Lesson: Risk ratio">Lesson</a></dd></div>
    <div id="e-value"><dt>E-value — <span lang="ar" dir="rtl">القيمة E</span></dt><dd>The smallest risk ratio that an unmeasured common cause would need, with exposure and with outcome, to explain an observed association completely. <a href="/applied-statistics/practice/understanding-limitations/" aria-label="Lesson: E-value">Lesson</a></dd></div>
    <div id="reproducibility"><dt>Reproducibility — <span lang="ar" dir="rtl">قابلية إعادة الإنتاج</span></dt><dd>The same data and the same code give the same numbers. It does not show that the analysis is right. <a href="/applied-statistics/reporting/transparency-and-reproducibility/" aria-label="Lesson: Reproducibility">Lesson</a></dd></div>
  </dl>
</section>

<section class="section" id="topic-modeling" data-topic="modeling">
  <div class="section-head"><h2>Regression and models</h2></div>
  <dl class="esa-gloss-list">
    <div id="regression"><dt>Regression — <span lang="ar" dir="rtl">الانحدار</span></dt><dd>A model for how the mean of an outcome changes with predictors. <a href="/modeling/simple-linear-regression/what-is-regression/" aria-label="Lesson: Regression">Lesson</a></dd></div>
    <div id="slope"><dt>Slope — <span lang="ar" dir="rtl">الميل</span></dt><dd>The difference in the mean outcome for a one-unit difference in the predictor. <a href="/modeling/simple-linear-regression/slope/" aria-label="Lesson: Slope">Lesson</a></dd></div>
    <div id="intercept"><dt>Intercept — <span lang="ar" dir="rtl">الحد الثابت</span></dt><dd>The mean outcome when all predictors equal 0. <a href="/modeling/simple-linear-regression/intercept/" aria-label="Lesson: Intercept">Lesson</a></dd></div>
    <div id="residual"><dt>Residual — <span lang="ar" dir="rtl">البقية</span></dt><dd>The observed value minus the fitted value. <a href="/modeling/simple-linear-regression/residuals/" aria-label="Lesson: Residual">Lesson</a></dd></div>
    <div id="least-squares"><dt>Least squares — <span lang="ar" dir="rtl">المربعات الصغرى</span></dt><dd>Choosing the coefficients that minimize the sum of squared residuals. <a href="/modeling/simple-linear-regression/least-squares/" aria-label="Lesson: Least squares">Lesson</a></dd></div>
    <div id="r-squared"><dt>R-squared — <span lang="ar" dir="rtl">معامل التحديد</span></dt><dd>The share of the outcome’s variation in the sample that the fitted model accounts for. <a href="/modeling/simple-linear-regression/r-squared/" aria-label="Lesson: R-squared">Lesson</a></dd></div>
    <div id="prediction-interval"><dt>Prediction interval — <span lang="ar" dir="rtl">فترة التنبؤ</span></dt><dd>An interval for one new observation. It is wider than the confidence interval for the mean at the same point. <a href="/modeling/simple-linear-regression/prediction/" aria-label="Lesson: Prediction interval">Lesson</a></dd></div>
    <div id="homoscedasticity"><dt>Homoscedasticity — <span lang="ar" dir="rtl">تجانس التباين</span></dt><dd>The errors have the same variance at all predictor values. <a href="/modeling/assumptions/homoscedasticity/" aria-label="Lesson: Homoscedasticity">Lesson</a></dd></div>
    <div id="heteroscedasticity"><dt>Heteroscedasticity — <span lang="ar" dir="rtl">عدم تجانس التباين</span></dt><dd>The error variance changes with the predictors or the mean, so the usual tests and intervals can be wrong. <a href="/modeling/diagnostics/heteroscedasticity/" aria-label="Lesson: Heteroscedasticity">Lesson</a></dd></div>
    <div id="leverage"><dt>Leverage — <span lang="ar" dir="rtl">الرفع</span></dt><dd>How far an observation’s predictor values lie from the center of the others, and so how strongly it can pull its own fit. <a href="/modeling/diagnostics/leverage/" aria-label="Lesson: Leverage">Lesson</a></dd></div>
    <div id="cooks-distance"><dt>Cook’s distance — <span lang="ar" dir="rtl">مسافة كوك</span></dt><dd>A measure of how much all fitted values change when one observation is removed. <a href="/modeling/diagnostics/cooks-distance/" aria-label="Lesson: Cook’s distance">Lesson</a></dd></div>
    <div id="multicollinearity"><dt>Multicollinearity — <span lang="ar" dir="rtl">التعددية الخطية</span></dt><dd>Strong linear relationships among predictors, which make separate coefficients imprecise. <a href="/modeling/multiple-regression/multicollinearity/" aria-label="Lesson: Multicollinearity">Lesson</a></dd></div>
    <div id="variance-inflation-factor"><dt>Variance inflation factor — <span lang="ar" dir="rtl">عامل تضخم التباين</span></dt><dd>How many times larger the variance of a coefficient is than if its predictor were uncorrelated with the others. <a href="/modeling/multiple-regression/multicollinearity/" aria-label="Lesson: Variance inflation factor">Lesson</a></dd></div>
    <div id="dummy-variable"><dt>Dummy variable — <span lang="ar" dir="rtl">المتغير الصوري</span></dt><dd>A 0/1 variable that marks a category. A factor with k categories needs k minus one of them beside an intercept. <a href="/modeling/multiple-regression/dummy-variables/" aria-label="Lesson: Dummy variable">Lesson</a></dd></div>
    <div id="mediator"><dt>Mediator — <span lang="ar" dir="rtl">المتغير الوسيط</span></dt><dd>A variable on the path from cause to outcome. Adjusting for it removes the part of the effect that works through it. <a href="/modeling/multiple-regression/confounding/" aria-label="Lesson: Mediator">Lesson</a></dd></div>
    <div id="collider"><dt>Collider — <span lang="ar" dir="rtl">المتغير المصادم</span></dt><dd>A variable caused by both the predictor and the outcome. Adjusting for it can create a false association. <a href="/modeling/multiple-regression/confounding/" aria-label="Lesson: Collider">Lesson</a></dd></div>
    <div id="interaction"><dt>Interaction — <span lang="ar" dir="rtl">التفاعل</span></dt><dd>The effect of one predictor depends on the value of another. <a href="/modeling/multiple-regression/interactions/" aria-label="Lesson: Interaction">Lesson</a></dd></div>
    <div id="odds-ratio"><dt>Odds ratio — <span lang="ar" dir="rtl">نسبة الأرجحية</span></dt><dd>The odds in one group divided by the odds in another. <a href="/modeling/extensions/odds/" aria-label="Lesson: Odds ratio">Lesson</a></dd></div>
    <div id="logistic-regression"><dt>Logistic regression — <span lang="ar" dir="rtl">الانحدار اللوجستي</span></dt><dd>A model that is linear in the log-odds of a binary outcome. <a href="/modeling/extensions/logistic-regression/" aria-label="Lesson: Logistic regression">Lesson</a></dd></div>
    <div id="link-function"><dt>Link function — <span lang="ar" dir="rtl">دالة الربط</span></dt><dd>The function of the mean outcome that a generalized linear model sets equal to the linear predictor. <a href="/modeling/extensions/link-functions/" aria-label="Lesson: Link function">Lesson</a></dd></div>
    <div id="overdispersion"><dt>Overdispersion — <span lang="ar" dir="rtl">فرط التشتت</span></dt><dd>Counts vary more than the model allows, for example more than their mean in Poisson regression. <a href="/modeling/extensions/glm/" aria-label="Lesson: Overdispersion">Lesson</a></dd></div>
    <div id="robust-standard-error"><dt>Robust standard error — <span lang="ar" dir="rtl">الخطأ المعياري الحصين</span></dt><dd>A standard error that stays valid in large samples when the error variance is not constant. <a href="/modeling/diagnostics/heteroscedasticity/" aria-label="Lesson: Robust standard error">Lesson</a></dd></div>
    <div id="overfitting"><dt>Overfitting — <span lang="ar" dir="rtl">فرط الملاءمة</span></dt><dd>A model follows the noise of its data and predicts new data worse. <a href="/modeling/model-fit-comparison/overfitting/" aria-label="Lesson: Overfitting">Lesson</a></dd></div>
    <div id="underfitting"><dt>Underfitting — <span lang="ar" dir="rtl">نقص الملاءمة</span></dt><dd>A model is too simple and misses structure that the data could show. <a href="/modeling/model-fit-comparison/underfitting/" aria-label="Lesson: Underfitting">Lesson</a></dd></div>
    <div id="adjusted-r-squared"><dt>Adjusted R-squared — <span lang="ar" dir="rtl">معامل التحديد المعدَّل</span></dt><dd>R-squared with a correction for the number of coefficients. It rises only if a new predictor has an absolute t above 1. <a href="/modeling/model-fit-comparison/adjusted-r-squared/" aria-label="Lesson: Adjusted R-squared">Lesson</a></dd></div>
    <div id="aic"><dt>Akaike information criterion — <span lang="ar" dir="rtl">معيار أكايكي للمعلومات</span></dt><dd>AIC: a fit measure plus 2 for each parameter. It compares models by how well they would predict new data. <a href="/modeling/model-fit-comparison/aic-bic/" aria-label="Lesson: Akaike information criterion">Lesson</a></dd></div>
    <div id="bic"><dt>Bayesian information criterion — <span lang="ar" dir="rtl">معيار المعلومات البايزي</span></dt><dd>BIC: like AIC, but each parameter costs the logarithm of the sample size, so it prefers smaller models. <a href="/modeling/model-fit-comparison/aic-bic/" aria-label="Lesson: Bayesian information criterion">Lesson</a></dd></div>
    <div id="cross-validation"><dt>Cross-validation — <span lang="ar" dir="rtl">التحقق المتقاطع</span></dt><dd>Predicting each case with a model fitted without it, and averaging the errors. <a href="/machine-learning/cross-validation/k-fold-cross-validation/" aria-label="Lesson: Cross-validation">Lesson</a></dd></div>
    <div id="data-leakage"><dt>Data leakage — <span lang="ar" dir="rtl">تسرب البيانات</span></dt><dd>Information from the test data, or from after the time of prediction, enters the training of a model. <a href="/machine-learning/split-and-leakage/types-of-data-leakage/" aria-label="Lesson: Data leakage">Lesson</a></dd></div>
    <div id="prevalence"><dt>Prevalence — <span lang="ar" dir="rtl">الانتشار</span></dt><dd>The share of units that have the condition. <a href="/machine-learning/evaluation-metrics/confusion-matrix/" aria-label="Lesson: Prevalence">Lesson</a></dd></div>
    <div id="sensitivity"><dt>Sensitivity — <span lang="ar" dir="rtl">الحساسية</span></dt><dd>The share of units with the condition that a test or model marks as positive. <a href="/machine-learning/evaluation-metrics/confusion-matrix/" aria-label="Lesson: Sensitivity">Lesson</a></dd></div>
    <div id="specificity"><dt>Specificity — <span lang="ar" dir="rtl">النوعية</span></dt><dd>The share of units without the condition that a test or model marks as negative. <a href="/machine-learning/evaluation-metrics/confusion-matrix/" aria-label="Lesson: Specificity">Lesson</a></dd></div>
    <div id="positive-predictive-value"><dt>Positive predictive value — <span lang="ar" dir="rtl">القيمة التنبؤية الموجبة</span></dt><dd>The share of positive results that are correct, also called precision. It depends on the prevalence. <a href="/machine-learning/evaluation-metrics/confusion-matrix/" aria-label="Lesson: Positive predictive value">Lesson</a></dd></div>
    <div id="auc"><dt>Area under the ROC curve — <span lang="ar" dir="rtl">المساحة تحت منحنى ROC</span></dt><dd>The probability that a random case with the condition scores higher than a random case without it. Ties count as half. <a href="/machine-learning/evaluation-metrics/roc-auc-and-thresholds/" aria-label="Lesson: Area under the ROC curve">Lesson</a></dd></div>
    <div id="calibration"><dt>Calibration — <span lang="ar" dir="rtl">المعايرة</span></dt><dd>Predicted probabilities agree with observed shares: of the cases predicted at 20%, about 20% have the outcome. <a href="/machine-learning/evaluation-metrics/roc-auc-and-thresholds/" aria-label="Lesson: Calibration">Lesson</a></dd></div>
    <div id="rmse"><dt>Root mean squared error — <span lang="ar" dir="rtl">جذر متوسط مربع الخطأ</span></dt><dd>The square root of the mean squared prediction error, in the units of the outcome. <a href="/machine-learning/evaluation-metrics/mae-and-rmse/" aria-label="Lesson: Root mean squared error">Lesson</a></dd></div>
  </dl>
</section>

<section class="section" id="topic-theory" data-topic="theory">
  <div class="section-head"><h2>Estimation theory</h2></div>
  <dl class="esa-gloss-list">
    <div id="likelihood"><dt>Likelihood — <span lang="ar" dir="rtl">الإمكان</span></dt><dd>The probability or density of the observed data, viewed as a function of the parameter. <a href="/mathematical-statistics/likelihood-and-log-likelihood/likelihood-and-log-likelihood/" aria-label="Lesson: Likelihood">Lesson</a></dd></div>
    <div id="mle"><dt>Maximum likelihood estimate — <span lang="ar" dir="rtl">تقدير الإمكان الأعظم</span></dt><dd>The parameter value with the largest likelihood, if one exists. <a href="/mathematical-statistics/maximum-likelihood-estimation/definition-of-mle/" aria-label="Lesson: Maximum likelihood estimate">Lesson</a></dd></div>
    <div id="score-function"><dt>Score function — <span lang="ar" dir="rtl">دالة الدرجة</span></dt><dd>The derivative of the log-likelihood with respect to the parameter. <a href="/mathematical-statistics/likelihood-and-log-likelihood/score-function/" aria-label="Lesson: Score function">Lesson</a></dd></div>
    <div id="fisher-information"><dt>Fisher information — <span lang="ar" dir="rtl">معلومات فيشر</span></dt><dd>The variance of the score at the true parameter value, under regularity conditions. <a href="/mathematical-statistics/likelihood-and-log-likelihood/observed-vs-expected-information/" aria-label="Lesson: Fisher information">Lesson</a></dd></div>
    <div id="identifiability"><dt>Identifiability — <span lang="ar" dir="rtl">قابلية التحديد</span></dt><dd>Different parameter values give different distributions of the data. <a href="/mathematical-statistics/statistical-models/parameter-space-and-identifiability/" aria-label="Lesson: Identifiability">Lesson</a></dd></div>
    <div id="estimator-bias"><dt>Bias of an estimator — <span lang="ar" dir="rtl">تحيز المقدِّر</span></dt><dd>The expected value of the estimator minus the parameter. <a href="/inference/foundations/bias-and-variance-intuition/" aria-label="Lesson: Bias of an estimator">Lesson</a></dd></div>
    <div id="mean-squared-error"><dt>Mean squared error — <span lang="ar" dir="rtl">متوسط مربع الخطأ</span></dt><dd>The variance of an estimator plus the square of its bias. <a href="/inference/foundations/what-makes-good-estimator/" aria-label="Lesson: Mean squared error">Lesson</a></dd></div>
    <div id="consistency"><dt>Consistency — <span lang="ar" dir="rtl">الاتساق</span></dt><dd>The estimator converges in probability to the parameter as the sample size grows. <a href="/mathematical-statistics/estimator-properties/consistency-basic-idea/" aria-label="Lesson: Consistency">Lesson</a></dd></div>
    <div id="sufficiency"><dt>Sufficiency — <span lang="ar" dir="rtl">الكفاية</span></dt><dd>A statistic is sufficient if the distribution of the data given its value does not depend on the parameter. <a href="/mathematical-statistics/estimator-properties/sufficiency-preview/" aria-label="Lesson: Sufficiency">Lesson</a></dd></div>
    <div id="cramer-rao"><dt>Cramér–Rao lower bound — <span lang="ar" dir="rtl">حد كرامر–راو الأدنى</span></dt><dd>Under regularity conditions, no unbiased estimator has a variance below this bound. <a href="/mathematical-statistics/fisher-information-and-efficiency/cramer-rao-lower-bound/" aria-label="Lesson: Cramér–Rao lower bound">Lesson</a></dd></div>
    <div id="asymptotic"><dt>Asymptotic — <span lang="ar" dir="rtl">تقاربي</span></dt><dd>Describes the limit as the sample size grows without bound. For a finite sample it is an approximation. <a href="/mathematical-statistics/asymptotic-theory/modes-of-convergence-review/" aria-label="Lesson: Asymptotic">Lesson</a></dd></div>
    <div id="delta-method"><dt>Delta method — <span lang="ar" dir="rtl">طريقة دلتا</span></dt><dd>Approximates the variance of a smooth function of an estimator by the squared derivative times the estimator’s variance. <a href="/mathematical-statistics/asymptotic-theory/delta-method/" aria-label="Lesson: Delta method">Lesson</a></dd></div>
    <div id="method-of-moments"><dt>Method of moments — <span lang="ar" dir="rtl">طريقة العزوم</span></dt><dd>Estimates parameters by setting the theoretical moments equal to the sample moments. <a href="/mathematical-statistics/alternative-estimation-methods/method-of-moments/" aria-label="Lesson: Method of moments">Lesson</a></dd></div>
    <div id="shrinkage"><dt>Shrinkage — <span lang="ar" dir="rtl">الانكماش</span></dt><dd>Moving an estimate toward a target. The added bias can be repaid by a smaller variance. <a href="/mathematical-statistics/alternative-estimation-methods/shrinkage-intuition-preview/" aria-label="Lesson: Shrinkage">Lesson</a></dd></div>
  </dl>
</section>
</div>

<script src="/js/glossary.js" defer></script>
