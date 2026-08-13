---
layout: page
title: Urban Thermal Comfort (Lagos & Abuja)
---

# Urban Thermal Comfort Trends — Lagos & Abuja

*ERA5 · Remote Sensing · Climate*

## Problem
Quantify how urban thermal comfort is trending in Lagos and Abuja under a changing climate — relevant
for public-health and urban-planning adaptation.

## Approach
- **Indices:** PMV/PPD (ISO, via `pythermalcomfort`), THI, adaptive comfort.
- **Data:** ERA5 reanalysis fetched via a zarr-based CLI fetcher; diurnal/seasonal trend analysis.
- **Outputs:** comfort-index time series, trend fits, and adaptive-comfort-hour calculations.

## Results / Evidence
- Warming trends of **+0.25°C/decade (Lagos)** and **+0.29°C/decade (Abuja)**.
- Adaptive-comfort-hour trends documented in `RESULTS.md`.
- 28 generated figures.

## Portfolio move
This study pairs with the [satellite-precipitation intercomparison]({{ '/projects/silver-precip' | relative_url }})
as the two halves of the `silver-happiness` repo. Both are finished, thesis-quality work; optionally
merge into one repo with clearly labeled subdirectories.

[← Back to projects]({{ '/projects' | relative_url }})
