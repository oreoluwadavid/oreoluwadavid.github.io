---
layout: default
title: Raspberry Pi Occupancy Detector
---

<section class="page">
  <h1 class="grad">Raspberry Pi Occupancy Detector</h1>
  <p class="subtitle">OpenCV · HOG · MobileNet-SSD · Firebase</p>
  <h2>Problem</h2>
  <p>Detect people/motion at the edge and report occupancy status in real time without cloud-dependent inference.</p>
  <h2>Approach</h2>
  <ul>
    <li>Staged detectors: HOG and MobileNet-SSD for people/motion.</li>
    <li>GPIO control + real-time status reporting to Firebase.</li>
    <li>Multiprocessing pipeline for live video.</li>
  </ul>
  <h2>Result</h2>
  <p>Substantial applied prototype with tests and cloud/GPIO integration. Hardware not locally verifiable — document wiring, privacy handling, and safe config to make it a strong edge-AI case study.</p>
  <a class="back-link" href="{{ '/projects/' | relative_url }}">← Back to projects</a>
</section>
