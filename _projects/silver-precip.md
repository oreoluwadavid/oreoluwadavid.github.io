---
layout: default
title: Satellite Precipitation Intercomparison (Akure)
---

<section class="page">
  <h1 class="grad">Satellite Precipitation Product Intercomparison — Akure, Nigeria</h1>
  <p class="subtitle">Google Earth Engine · Remote Sensing</p>

  <h2>Problem</h2>
  <p>Determine which satellite precipitation product best represents ground-truth rainfall over Akure, Nigeria — critical for climate monitoring where ground stations are sparse.</p>

  <h2>Approach</h2>
  <ul>
    <li><strong>Products compared:</strong> GPM, CHIRPS, CMORPH, PERSIANN against a reference.</li>
    <li><strong>Metrics:</strong> Kling-Gupta Efficiency (KGE), bias, MAE, RMSE, plus categorical skill scores (POD, FAR, ETS).</li>
    <li><strong>Bias correction:</strong> additive, multiplicative, and quantile mapping.</li>
    <li><strong>Acquisition:</strong> Google Earth Engine service-account (2001–2020).</li>
  </ul>

  <h2>Results / Evidence</h2>
  <ul>
    <li>Seasonal and overall comparison statistics across the four products.</li>
    <li>10 supporting figures (time-series, scatter, categorical skill).</li>
    <li>Written up as thesis chapters (<code>CHAPTER_4.md</code> / <code>CHAPTER_5.md</code>).</li>
  </ul>

  <h2>Why it stands out</h2>
  <p>Compares four satellite precipitation products against a reference over Akure (2001–2020) using KGE, bias, MAE, RMSE, and categorical skill scores, with additive, multiplicative, and quantile-mapping bias correction. Pairs with the <a href="{{ '/projects/silver-thermal' | relative_url }}">urban thermal-comfort study</a> as the two halves of the <code>silver-happiness</code> repo.</p>

  <a class="back-link" href="{{ '/projects/' | relative_url }}">← Back to projects</a>
</section>
