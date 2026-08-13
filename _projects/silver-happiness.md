---
layout: page
title: Satellite Precipitation & Thermal Comfort
---

# Satellite Precipitation & Urban Thermal Comfort Studies

*Google Earth Engine · ERA5 · Remote Sensing*

Two finished, thesis-quality climate studies bundled in one repository (`silver-happiness`).

## (a) Satellite Precipitation Intercomparison — Akure, Nigeria
- **Products compared:** GPM, CHIRPS, CMORPH, PERSIANN against a reference.
- **Metrics:** Kling-Gupta Efficiency (KGE), bias, MAE, RMSE, plus categorical skill scores
  (POD, FAR, ETS).
- **Bias correction:** additive, multiplicative, and quantile mapping.
- **Acquisition:** Google Earth Engine service-account (2001–2020).
- **Deliverables:** seasonal/overall statistics + 10 supporting figures, written-up as thesis chapters.

## (b) Urban Thermal Comfort — Lagos & Abuja
- **Indices:** PMV/PPD (ISO, via `pythermalcomfort`), THI, adaptive comfort.
- **Data:** ERA5 reanalysis (zarr CLI fetcher), diurnal/seasonal trend analysis.
- **Findings:** warming trends of **+0.25°C/decade (Lagos)** and **+0.29°C/decade (Abuja)**,
  with adaptive-comfort-hour trends documented in `RESULTS.md`. 28 figures generated.

## Portfolio move
Fix the Akure sub-project's README (currently mismatched — describes an unrelated RL trading bot),
add a `requirements.txt`, and optionally merge the two studies into clearly labeled subdirectories.

[← Back to projects]({{ '/projects' | relative_url }})
