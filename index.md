---
layout: default
title: Home
---

<section class="hero">
  <div class="hero-grid">
    <div class="hero-text">
      <h1 class="grad">Karunwi Oreoluwa David</h1>
      <p class="tagline">Machine Learning Engineer · Geospatial ML · AI Systems</p>
      <p class="role-line">Open to roles · Freelance ML on Fiverr &amp; Upwork · Maintainer, nasaharvest-skills</p>
      <p class="lede">I build end-to-end ML systems — from data acquisition through evaluation and
      reporting — across graph neural networks, multi-agent LLM systems, and satellite-driven climate
      science. Comfortable across resource-constrained infrastructure and full ML stacks (PyTorch, TensorFlow, XGBoost).</p>
      <p class="hero-cta">
        <a href="{{ '/projects/' | relative_url }}">View projects →</a> ·
        <a href="{{ '/about/' | relative_url }}">About</a> ·
        <a href="mailto:karunwioreoluwadavid@gmail.com">Email</a>
      </p>
    </div>
    <div class="hero-photo">
      <img src="{{ '/assets/img/headshot.jpg' | relative_url }}" alt="Oreoluwa Karunwi" onerror="this.style.display='none'">
    </div>
  </div>
</section>

<div class="section-title">Selected Work</div>

<a class="row" href="{{ '/projects/bitcoin' | relative_url }}">
  <h3>Bitcoin Illicit-Transaction Detection</h3>
  <p class="result-line">1.4M-node transaction graph · GNN autoencoders vs classical baselines · 290+ figure forensic report</p>
  <p>Graph autoencoders (GCN/GAT/GraphSAGE/DOMINANT) for unsupervised anomaly detection on a 1.4M-node transaction graph.</p>
  <div class="tags"><span class="tag">Graph ML</span><span class="tag">PyTorch</span><span class="tag">BigQuery</span></div>
</a>

<a class="row" href="{{ '/projects/uqa' | relative_url }}">
  <h3>UQA — Multi-Agent Market Analysis</h3>
  <p class="result-line">4-agent LangGraph · RAG + local GGUF · test coverage across core modules</p>
  <p>4-agent LangGraph orchestration with RAG knowledge base and local GGUF inference for quantitative analysis.</p>
  <div class="tags"><span class="tag">Agentic AI</span><span class="tag">LangGraph</span><span class="tag">RAG</span></div>
</a>

<a class="row" href="{{ '/projects/silver-precip' | relative_url }}">
  <h3>Satellite Precipitation Intercomparison (Akure)</h3>
  <p class="result-line">GPM/CHIRPS/CMORPH/PERSIANN vs reference · KGE + bias correction (GEE)</p>
  <p>GPM/CHIRPS/CMORPH/PERSIANN vs reference via Kling-Gupta Efficiency and bias correction, acquired through Google Earth Engine.</p>
  <div class="tags"><span class="tag">Geospatial</span><span class="tag">Earth Engine</span><span class="tag">Climate</span></div>
</a>

<a class="row" href="{{ '/projects/silver-thermal' | relative_url }}">
  <h3>Urban Thermal Comfort (Lagos & Abuja)</h3>
  <p class="result-line">+0.25 / +0.29 °C per decade warming · PMV/THI adaptive comfort from ERA5</p>
  <p>PMV/THI/adaptive comfort trends from ERA5 reanalysis — warming of +0.25 / +0.29 °C per decade.</p>
  <div class="tags"><span class="tag">Climate</span><span class="tag">ERA5</span><span class="tag">Remote Sensing</span></div>
</a>

<a class="row" href="{{ '/projects/nasaharvest-skills' | relative_url }}">
  <h3>nasaharvest-skills</h3>
  <p class="result-line">45+ public, agent-compatible geospatial/ML skills · actively maintained</p>
  <p>Public, hardware-agnostic library of 45+ agent-compatible geospatial & meteorological AI skills.</p>
  <div class="tags"><span class="tag">Open Source</span><span class="tag">45+ Skills</span><span class="tag">NASA Harvest</span></div>
</a>

<p style="margin-top:2.5rem"><a href="{{ '/projects/' | relative_url }}">View all 14 projects →</a></p>
