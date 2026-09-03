---
layout: default
title: Drought Prediction Pipeline
---

<section class="page">
  <h1 class="grad">Drought Prediction Pipeline</h1>
  <p class="subtitle">SPEI · XGBoost / LSTM / CNN · Optuna + W&B</p>
  <h2>Problem</h2>
  <p>Forecast the Standardized Precipitation-Evapotranspiration Index (SPEI) for Nigerian regions to support drought early-warning.</p>
  <h2>Approach</h2>
  <ul>
    <li>Models: XGBoost, LSTM, CNN (Conv1D), and a stacking ensemble with KFold out-of-fold meta-learner.</li>
    <li>Wavelet-based feature engineering; Optuna + Weights & Biases experiment tracking.</li>
    <li>Spatial SPEI data for north/east/west/centre/south regions.</li>
  </ul>
  <h2>Result</h2>
  <p>Near-complete SPEI forecasting pipeline with XGBoost, LSTM, CNN, and a stacking ensemble, plus unit tests and a security report. Wavelet features and Optuna + W&B tracking included.</p>
  <a class="back-link" href="{{ '/projects/' | relative_url }}">← Back to projects</a>
</section>
