---
layout: default
title: Rainfall Onset Prediction (Nigeria)
---

<section class="page">
  <h1 class="grad">Rainfall Onset Prediction (Nigeria)</h1>
  <p class="subtitle">MetPy · JAX/Equinox · Physics-informed DL</p>
  <h2>Problem</h2>
  <p>Detect monsoon rainfall onset/cessation for Nigerian states using a physics-informed deep learning approach.</p>
  <h2>Approach</h2>
  <ul>
    <li>MetPy thermodynamics (theta-e / theta-es, wind shear) for feature engineering.</li>
    <li>20+ established onset definitions (cumulative threshold, ten-day period, water balance, etc.).</li>
    <li>Physics-informed JAX/Equinox models (EchoStateNetwork, SelfAttention, SACNNLSTM) benchmarked against classical Omotosho/Sivakumar baselines.</li>
    <li>ERA5 ARCO data acquisition via GCS, MLOps (wandb/DagsHub).</li>
  </ul>
  <h2>Result</h2>
  <p>Physics-informed deep learning (EchoStateNetwork, SelfAttention, SACNNLSTM) benchmarked against classical Omotosho/Sivakumar baselines across 20+ onset definitions, with ERA5 ARCO acquisition and MLOps tooling. Listed as a conditional revival — the v9 delivery is broken at the integration seam (missing <code>benchmarks.py</code>, no <code>requirements.txt</code>, two non-integrating code layouts).</p>
  <a class="back-link" href="{{ '/projects/' | relative_url }}">← Back to projects</a>
</section>
