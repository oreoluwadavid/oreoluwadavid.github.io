---
layout: default
title: UQA — Multi-Agent Market Analysis
---

<section class="page">
  <h1 class="grad">UQA — Multi-Agent Quantitative Market Analysis Framework</h1>
  <p class="subtitle">LangGraph · RAG · Local LLM Inference</p>

  <h2>Problem</h2>
  <p>Automate multi-perspective quantitative market analysis (fundamentals, technicals, chart patterns, and strategy validation) using <strong>coordinated LLM agents</strong> rather than a single monolithic model — each perspective gets a specialist, and a validator checks the others.</p>

  <h2>Architecture / Approach</h2>
  <ul>
    <li><strong>LangGraph <code>StateGraph</code> orchestrator</strong> (<code>AgentState</code> TypedDict) coordinating <strong>four domain agents</strong>:
      <ul>
        <li><code>FundamentalAnalystAgent</code></li>
        <li><code>TechnicalAnalystAgent</code></li>
        <li><code>VisualPatternRecognizerAgent</code></li>
        <li><code>StrategyDebuggerValidatorAgent</code></li>
      </ul>
    </li>
    <li><strong>Retrieval-augmented knowledge base</strong> (ChromaDB) for domain context.</li>
    <li><strong>Backtrader-based backtesting</strong> tool.</li>
    <li><strong>Local GGUF LLM provider</strong> via llama.cpp (<code>n_ctx=4096</code>) — no external API at inference.</li>
  </ul>

  <h2>Results / Evidence</h2>
  <ul>
    <li>Working framework with a populated <code>requirements.txt</code> <strong>and test coverage</strong> — the only project in the set with both traits simultaneously.</li>
    <li>A separate <code>PHI3</code> branch (food-shopping bot) is an unrelated proof-of-concept and is kept separate.</li>
  </ul>

  <h2>Why it stands out</h2>
  <p>The only project in the set with a populated <code>requirements.txt</code> and test coverage simultaneously — a strong "agentic systems" showcase distinct from the pure-ML flagships. A separate <code>PHI3</code> branch (food-shopping bot) is an unrelated proof-of-concept and is kept separate.</p>

  <a class="back-link" href="{{ '/projects/' | relative_url }}">← Back to projects</a>
</section>
