---
layout: page
title: Bitcoin Illicit-Transaction Detection
---

# Unsupervised Illicit-Transaction Detection on the Bitcoin Network

*Graph Neural Networks · PyTorch · Google BigQuery*

## Problem
Detect illicit transactions in the Bitcoin network **without labeled training data**, using only
graph structure. Traditional supervised approaches fail on the long tail of unseen illicit behavior;
an unsupervised, reconstruction-based approach can surface anomalies structurally.

## Architecture / Approach
- **Graph-autoencoder family** built in PyTorch over a **1.4M-node** Bitcoin transaction graph,
  sourced and processed via **Google BigQuery**:
  - `GCN_GAE` (Graph Convolutional Autoencoder)
  - `GAT_AE` (Graph Attention Autoencoder, 4 heads)
  - `GraphSAGE_AE`
  - `DOMINANT` (attribute+structure reconstruction)
- **Classical baselines** for comparison: One-Class SVM, Isolation Forest.
- **Custom metric — mean Dual-Evaluation (mDE):** assesses the intersection of *user-graph* and
  *transaction-graph* reconstruction error, a stricter separability check than single-graph metrics.

## Results / Evidence
- GNN autoencoders benchmarked against classical baselines (One-Class SVM, Isolation Forest),
  with results documented in the project's `mDE_results.csv`.
- Full **forensic report** delivered in LaTeX/Word/docx with **290+ supporting visualizations**.
- Approach corroborated by current literature (Mul-GAD, DOMINANT-family methods).

> **Note:** The project uses a custom mean Dual-Evaluation (mDE) metric assessing the intersection of
> user-graph and transaction-graph reconstruction error — a stricter separability check than
> single-graph metrics. Independent replication on a held-out split is recommended before any SOTA claim.

## Portfolio move
Consolidate the 83 development branches into a single tagged release; write a README with the mDE
definition, an architecture diagram, and headline results — this is the strongest flagship case study.

[← Back to projects]({{ '/projects' | relative_url }})
