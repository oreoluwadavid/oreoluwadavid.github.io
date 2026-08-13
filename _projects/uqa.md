---
layout: page
title: UQA — Multi-Agent Market Analysis
---

# UQA — Multi-Agent Quantitative Market Analysis Framework

*LangGraph · RAG · Local LLM Inference*

## Problem
Automate multi-perspective quantitative market analysis (fundamentals, technicals, chart patterns,
and strategy validation) using **coordinated LLM agents** rather than a single monolithic model —
each perspective gets a specialist, and a validator checks the others.

## Architecture / Approach
- **LangGraph `StateGraph` orchestrator** (`AgentState` TypedDict) coordinating **four domain agents**:
  1. `FundamentalAnalystAgent`
  2. `TechnicalAnalystAgent`
  3. `VisualPatternRecognizerAgent`
  4. `StrategyDebuggerValidatorAgent`
- **Retrieval-augmented knowledge base** (ChromaDB) for domain context.
- **Backtrader-based backtesting** tool.
- **Local GGUF LLM provider** via llama.cpp (`n_ctx=4096`) — no external API dependency at inference.

## Results / Evidence
- Working framework with a populated `requirements.txt` **and test coverage** — the only project in
  the set with both traits simultaneously.
- A separate `PHI3` branch (food-shopping bot) is an unrelated proof-of-concept and is kept separate.

## Portfolio move
Keep the UQA branch canonical; add a CI step for TA-Lib; write an architecture diagram of the
4-agent graph — a strong "agentic systems" showcase distinct from the pure-ML flagships.

[← Back to projects]({{ '/projects' | relative_url }})
