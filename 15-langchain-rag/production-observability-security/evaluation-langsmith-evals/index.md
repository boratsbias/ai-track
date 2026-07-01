---
title: "Evaluation, Testing & LangSmith Evals"
layout: default
---

# Evaluation, Testing & LangSmith Evals

[Home](/) · [Module 15](/15-langchain-rag/) · [Production, Observability & Security](/15-langchain-rag/production-observability-security/) · **Evaluation, Testing & LangSmith Evals**

---

## Overview

Evaluation is essential for maintaining and improving RAG system quality over time. LangSmith provides built-in evaluation tools for creating datasets, running systematic evals, and tracking quality metrics across chain versions. Without evaluation, RAG quality degrades silently as data, models, and queries evolve.

LangSmith evaluation workflows start with datasets: collections of input-output pairs representing expected behavior. For RAG, datasets contain queries, expected answers, and optionally expected source documents. Create datasets manually, from production traces, or by generating synthetic examples with LLMs. Datasets serve as regression test suites for chain changes.

Evaluators score chain outputs against references. Built-in evaluators measure correctness (LLM-as-judge comparing output to reference), relevance (retrieved docs match query), and faithfulness (answer grounded in retrieved context). Custom evaluators implement domain-specific metrics. Run evaluations against datasets to produce aggregate scores and per-example results.

Continuous evaluation integrates into development workflows: run evals on every prompt change, model swap, or retrieval configuration update before deploying to production. Compare eval runs over time to detect quality regressions. Production feedback (user ratings, corrections) feeds back into datasets for ongoing improvement.

## Key Concepts

- **Evaluation datasets**: Query-answer pairs (with optional expected sources) serving as regression test suites
- **LLM-as-judge**: Use an LLM to score response quality, correctness, and faithfulness against criteria
- **Built-in evaluators**: Correctness, relevance, faithfulness, and conciseness evaluators in LangSmith
- **Custom evaluators**: Python functions scoring outputs on domain-specific criteria
- **Batch evaluation**: Run chain against entire dataset; aggregate scores and flag failing examples
- **Regression testing**: Compare eval scores before/after changes; block deployment on quality drops
- **Production trace mining**: Convert real user interactions into dataset examples for eval coverage
- **Feedback loop**: User corrections and ratings enrich datasets; periodic re-evaluation tracks improvement

