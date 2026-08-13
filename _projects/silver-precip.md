---
layout: page
title: Satellite Precipitation Intercomparison (Akure)
---

# Satellite Precipitation Product Intercomparison — Akure, Nigeria

*Google Earth Engine · Remote Sensing*

## Problem
Determine which satellite precipitation product best represents ground-truth rainfall over Akure,
Nigeria — critical for climate monitoring where ground stations are sparse.

## Approach
- **Products compared:** GPM, CHIRPS, CMORPH, PERSIANN against a reference.
- **Metrics:** Kling-Gupta Efficiency (KGE), bias, MAE, RMSE, plus categorical skill scores
  (POD, FAR, ETS).
- **Bias correction:** additive, multiplicative, and quantile mapping.
- **Acquisition:** Google Earth Engine service-account (2001–2020).

## Results / Evidence
- Seasonal and overall comparison statistics across the four products.
- 10 supporting figures (time-series, scatter, categorical skill).
- Written up as thesis chapters (`CHAPTER_4.md` / `CHAPTER_5.md`).

## Portfolio move
Fix the sub-project's README (currently mismatched — describes an unrelated RL trading bot) and add a
`requirements.txt`. This study pairs with the [urban thermal-comfort study]({{ '/projects/silver-thermal' | relative_url }})
as the two halves of the `silver-happiness` repo.

[← Back to projects]({{ '/projects' | relative_url }})
