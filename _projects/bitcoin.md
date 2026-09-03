---
layout: default
title: Bitcoin Illicit-Transaction Detection
---

<section class="page">
  <h1 class="grad">Unsupervised Illicit-Transaction Detection on the Bitcoin Network</h1>
  <p class="subtitle">Graph Neural Networks · PyTorch · Google BigQuery</p>

  <h2>Problem</h2>
  <p>Detect illicit transactions in the Bitcoin network <strong>without labeled training data</strong>, using only graph structure. Traditional supervised approaches fail on the long tail of unseen illicit behavior; an unsupervised, reconstruction-based approach surfaces anomalies structurally.</p>

  <h2>Architecture / Approach</h2>
  <ul>
    <li><strong>Graph-autoencoder family</strong> built in PyTorch over a <strong>1.4M-node</strong> Bitcoin transaction graph, sourced and processed via <strong>Google BigQuery</strong>:
      <ul>
        <li><code>GCN_GAE</code> (Graph Convolutional Autoencoder)</li>
        <li><code>GAT_AE</code> (Graph Attention Autoencoder, 4 heads)</li>
        <li><code>GraphSAGE_AE</code></li>
        <li><code>DOMINANT</code> (attribute+structure reconstruction)</li>
      </ul>
    </li>
    <li><strong>Classical baselines</strong> for comparison: One-Class SVM, Isolation Forest.</li>
    <li><strong>Custom metric — mean Dual-Evaluation (mDE):</strong> assesses the intersection of <em>user-graph</em> and <em>transaction-graph</em> reconstruction error, a stricter separability check than single-graph metrics.</li>
  </ul>

  <h2>Results / Evidence</h2>
  <ul>
    <li>GNN autoencoders benchmarked against classical baselines (One-Class SVM, Isolation Forest), with results documented in the project's <code>mDE_results.csv</code>.</li>
    <li>Full <strong>forensic report</strong> delivered in LaTeX/Word/docx with <strong>290+ supporting visualizations</strong>.</li>
    <li>Approach corroborated by current literature (Mul-GAD, DOMINANT-family methods).</li>
  </ul>
  <blockquote>The project uses a custom mean Dual-Evaluation (mDE) metric assessing the intersection of user-graph and transaction-graph reconstruction error — a stricter separability check than single-graph metrics. Independent replication on a held-out split is recommended before any SOTA claim.</blockquote>

  <h2>Why it stands out</h2>
  <p>Strongest flagship in the portfolio: unsupervised detection on a 1.4M-node graph with classical baselines, custom mDE metric, and a 290+ figure forensic report. Independent replication on a held-out split is recommended before any SOTA claim.</p>

  <a class="back-link" href="{{ '/projects/' | relative_url }}">← Back to projects</a>
</section>
