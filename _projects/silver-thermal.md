---
layout: default
title: Urban Thermal Comfort (Lagos & Abuja)
---

<section class="page">
  <h1 class="grad">Urban Thermal Comfort Trends — Lagos & Abuja</h1>
  <p class="subtitle">ERA5 · Remote Sensing · Climate</p>

  <h2>Problem</h2>
  <p>Quantify how urban thermal comfort is trending in Lagos and Abuja under a changing climate — relevant for public-health and urban-planning adaptation.</p>

  <h2>Approach</h2>
  <ul>
    <li><strong>Indices:</strong> PMV/PPD (ISO, via <code>pythermalcomfort</code>), THI, adaptive comfort.</li>
    <li><strong>Data:</strong> ERA5 reanalysis fetched via a zarr-based CLI fetcher; diurnal/seasonal trend analysis.</li>
    <li><strong>Outputs:</strong> comfort-index time series, trend fits, and adaptive-comfort-hour calculations.</li>
  </ul>

  <h2>Results / Evidence</h2>
  <ul>
    <li>Warming trends of <strong>+0.25°C/decade (Lagos)</strong> and <strong>+0.29°C/decade (Abuja)</strong>.</li>
    <li>Adaptive-comfort-hour trends documented in <code>RESULTS.md</code>.</li>
    <li>28 generated figures.</li>
  </ul>

  <h2>Why it stands out</h2>
  <p>Quantifies urban thermal-comfort trends in Lagos and Abuja from ERA5 reanalysis using PMV/PPD (ISO), THI, and adaptive-comfort indices. Pairs with the <a href="{{ '/projects/silver-precip' | relative_url }}">satellite-precipitation intercomparison</a> as the two halves of the <code>silver-happiness</code> repo.</p>

  <a class="back-link" href="{{ '/projects/' | relative_url }}">← Back to projects</a>
</section>
