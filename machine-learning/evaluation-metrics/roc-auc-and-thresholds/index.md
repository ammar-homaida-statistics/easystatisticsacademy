---
layout: default
title: "ROC, AUC and Choosing a Threshold"
description: "What the area under the ROC curve means, how the costs of errors set the threshold, and why calibration matters. With an interactive lab."
permalink: /machine-learning/evaluation-metrics/roc-auc-and-thresholds/
sidebar: false
learning_resource: true
translation_pair: roc-auc-and-thresholds
math: true
---
<section class="hero hero-section">
  <div class="hero-card">
    <div class="hero-copy">
      <div class="badge-row">
        <span class="badge">Machine Learning, Block 3</span>
        <span class="badge">Lesson 2</span>
        <span class="badge">Threshold</span>
        <span class="badge">Interactive lab</span>
      </div>
      <h1>ROC, AUC and Choosing a Threshold</h1>
{% include lab-noscript.html %}
      <p><a href="/ar/machine-learning/evaluation-metrics/roc-auc-and-thresholds/" lang="ar" dir="rtl">اقرأ بالعربية: منحنى ROC والمساحة AUC واختيار العتبة</a></p>
      <p class="lead">A score orders the cases. A threshold makes decisions. The two need different metrics.</p>
      <div class="hero-actions">
        <a class="btn btn-outline" href="/machine-learning/evaluation-metrics/">Back to the block</a>
        <a class="btn btn-outline" href="/machine-learning/">Machine Learning home</a>
      </div>
      <p class="muted-mini">The lesson uses sensitivity, specificity and precision from lesson 1.</p>
    </div>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>1) A score becomes a decision</h2>
  </div>

  <p>Most classifiers do not answer yes or no. They give a score or a probability, and a <strong>threshold</strong> turns it into a decision. A lower threshold flags more cases: the sensitivity rises or stays the same, and the specificity falls or stays the same.</p>

  <p>The <strong>ROC curve</strong> shows all thresholds at once. It plots the sensitivity against the false positive rate, which is 1 minus the specificity.</p>

</section>

<section class="section">
  <div class="section-head">
    <h2>2) What the AUC means</h2>
  </div>

  <p>The area under the ROC curve has a direct meaning: it is the probability that a randomly chosen case with the event gets a higher score than a randomly chosen case without it. Ties count as one half (Hanley and McNeil, 1982).</p>

  <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="Pairs of cases for calculating the AUC by hand">
    <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
      <caption>Scores without the event: 0.8, 0.5, 0.3, 0.2</caption>
      <thead><tr><th scope="col">Score with the event</th><th scope="col">Pairs won</th></tr></thead>
      <tbody>
        <tr><th scope="row">0.9</th><td>4 of 4</td></tr>
        <tr><th scope="row">0.7</th><td>3 of 4</td></tr>
        <tr><th scope="row">0.4</th><td>2 of 4</td></tr>
      </tbody>
    </table>
  </div>

  <p>In total 9 of 12 pairs are won, so the AUC is 9/12 = 0.75. A value of 0.5 means that the score does not order the cases better than chance.</p>

  <p>The AUC uses only the order of the scores. It does not depend on the prevalence, and it averages over thresholds that nobody would use. It therefore cannot tell you which threshold to choose or how many alarms will be false.</p>

</section>

<section class="section">
  <div class="section-head">
    <h2>3) Interactive lab</h2>
  </div>

  <p>The scores are normal with standard deviation 1. Their mean is 0 without the event and equals the separation with the event. A case is flagged if its score is above the threshold. A false alarm costs 1 unit, and a missed event costs as many units as you enter. All results are exact probabilities, not simulations.</p>

  <div class="card" id="esa-thr-lab" aria-labelledby="esa-thr-title" style="min-width:0;overflow-wrap:anywhere">
    <h3 id="esa-thr-title">Move the threshold</h3>
    <div style="display:flex;flex-wrap:wrap;gap:1rem;align-items:end">
      <label style="flex:1 1 130px">Separation (SD)
        <input id="esa-thr-d" type="number" min="0.1" max="5" step="any" value="2.12" style="display:block;width:100%;max-width:130px"></label>
      <label style="flex:1 1 130px">Prevalence (%)
        <input id="esa-thr-prev" type="number" min="0.1" max="99" step="any" value="5" style="display:block;width:100%;max-width:130px"></label>
      <label style="flex:1 1 130px">Threshold
        <input id="esa-thr-t" type="number" min="-4" max="9" step="any" value="1.28" style="display:block;width:100%;max-width:130px"></label>
      <label style="flex:1 1 130px">Cost of a missed event
        <input id="esa-thr-cost" type="number" min="1" max="1000" step="any" value="10" style="display:block;width:100%;max-width:130px"></label>
      <button type="button" class="btn" id="esa-thr-best">Cheapest threshold</button>
      <button type="button" class="btn btn-outline" id="esa-thr-reset">Reset</button>
    </div>
    <p id="esa-thr-status" role="status" aria-live="polite"></p>
    <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
      <caption>Expected counts per 10,000 cases</caption>
      <thead><tr><th scope="col">Truth</th><th scope="col">Flagged</th><th scope="col">Not flagged</th></tr></thead>
      <tbody>
        <tr><th scope="row">Event</th><td dir="ltr" id="esa-thr-tp">—</td><td dir="ltr" id="esa-thr-fn">—</td></tr>
        <tr><th scope="row">No event</th><td dir="ltr" id="esa-thr-fp">—</td><td dir="ltr" id="esa-thr-tn">—</td></tr>
      </tbody>
    </table>
    <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
      <caption>Metrics at this threshold</caption>
      <thead><tr><th scope="col">Metric</th><th scope="col">Value</th></tr></thead>
      <tbody id="esa-thr-table"></tbody>
    </table>
    <figure style="margin:0;max-width:340px">
      <svg id="esa-thr-chart" viewBox="0 0 280 274" role="img" aria-label="ROC curve with the chosen threshold" style="width:100%;height:auto"></svg>
      <figcaption>Blue: all thresholds. Orange point: the chosen one. Dashed: guessing.</figcaption>
    </figure>
    <p><strong>Try this:</strong></p>
      <ul class="bullets">
        <li>The default values are close to the example of lesson 1: sensitivity 80.0%, specificity 90.0%, precision 29.6%.</li>
        <li>Set the prevalence to 1. The precision falls to 7.5%, but the curve and the AUC of 0.933 do not change.</li>
        <li>Reset, set the cost to 50 and press “Cheapest threshold”. It moves to 0.60: more false alarms are accepted, and the sensitivity rises to 93.6%.</li>
        <li>Now set the cost to 1 and press the button again. The threshold is 2.45, the accuracy 96.2%, and only 37.1% of the events are found.</li>
      </ul>
  </div>
  <script src="/js/threshold-lab.js" defer></script>

</section>

<section class="section">
  <div class="section-head">
    <h2>4) Choosing the threshold by its costs</h2>
  </div>

  <p>Suppose the model gives a correct probability p of the event, a false alarm costs C<sub>FP</sub> and a missed event costs C<sub>FN</sub>. Correct decisions cost nothing. Flagging has the expected cost (1 − p) C<sub>FP</sub>, and not flagging has the expected cost p C<sub>FN</sub>. Flagging is cheaper if</p>

  <div class="card">
  \[
  p>\frac{C_{FP}}{C_{FP}+C_{FN}}
  \]
  </div>

  <div class="card"><strong>Example.</strong> If a missed event is 9 times as costly as a false alarm, the threshold is 1/(1 + 9) = 0.10. The familiar 0.50 is right only if both errors cost the same.</div>

  <p>The rule goes back to decision theory; Elkan (2001) discusses it for machine learning. If you instead search for the best threshold in the data, do it with validation data. Searching in the test set makes the result too optimistic.</p>

</section>

<section class="section">
  <div class="section-head">
    <h2>5) Are the probabilities right?</h2>
  </div>

  <p>The cost rule needs correct probabilities. A model is <strong>calibrated</strong> if, among cases with a predicted probability of 20%, about 20% really have the event. Here is a calibrated model, and a second one that reports the square of each probability:</p>

  <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="Predicted and observed shares of events in three groups">
    <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
      <caption>1,000 cases with 150 events</caption>
      <thead><tr><th scope="col">Cases</th><th scope="col">Events</th><th scope="col">Model 1</th><th scope="col">Model 2</th></tr></thead>
      <tbody>
        <tr><th scope="row">600</th><td>30 (5%)</td><td>5%</td><td>0.25%</td></tr>
        <tr><th scope="row">300</th><td>60 (20%)</td><td>20%</td><td>4%</td></tr>
        <tr><th scope="row">100</th><td>60 (60%)</td><td>60%</td><td>36%</td></tr>
      </tbody>
    </table>
  </div>

  <p>Both models order the cases in the same way, so both have the same AUC of 0.782. But the second model expects 49.5 events where 150 occur. The AUC cannot see this difference.</p>

  <p>The <strong>Brier score</strong> can. It is the mean squared difference between the predicted probability and the outcome, coded 1 or 0, and lower is better. It is 0.101 for the first model and 0.115 for the second. Predicting 15% for everyone gives 0.128.</p>

  <p>Van Calster and colleagues (2019) explain why calibration deserves as much attention as the AUC when a model supports decisions.</p>

</section>

<section class="section">
  <div class="section-head">
    <h2>References</h2>
  </div>

  <p class="muted-mini">Elkan, C. (2001). The foundations of cost-sensitive learning. Proceedings of the Seventeenth International Joint Conference on Artificial Intelligence.</p>

  <p class="muted-mini">Hanley, J. A. and McNeil, B. J. (1982). The meaning and use of the area under a receiver operating characteristic (ROC) curve. Radiology, 143(1), 29–36.</p>

  <p class="muted-mini">Van Calster, B., McLernon, D. J., van Smeden, M., Wynants, L. and Steyerberg, E. W. (2019). Calibration: the Achilles heel of predictive analytics. BMC Medicine, 17, 230.</p>

</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>Outcome of this lesson</h2>
      <ul class="bullets">
        <li>Explain the AUC as a probability</li>
        <li>Set a threshold from the costs of the two errors</li>
        <li>Check whether predicted probabilities are calibrated</li>
      </ul>
    </div>
  </div>
</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>Next</h2>
      <div class="pill-row" style="margin-top:1rem;">
        <a class="btn" href="/machine-learning/evaluation-metrics/mae-and-rmse/">Lesson 3: MAE and RMSE: Errors of Numerical Predictions</a>
      </div>
    </div>
    <div class="callout-side">
      <div class="mini">
        <div class="mini-title">Previous</div>
        <div class="mini-body"><a href="/machine-learning/evaluation-metrics/confusion-matrix/">Lesson 1: The Confusion Matrix and Prevalence</a></div>
      </div>
    </div>
  </div>
</section>
