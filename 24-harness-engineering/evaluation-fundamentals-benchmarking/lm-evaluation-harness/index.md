---
title: lm-evaluation-harness
layout: default
---

# lm-evaluation-harness

[Home](/) · [Module 24](/24-harness-engineering/) · [Evaluation Fundamentals & LLM Benchmarking](/24-harness-engineering/evaluation-fundamentals-benchmarking/) · **lm-evaluation-harness**

---

## Overview

LM Evaluation Harness (lm-eval) is the standard open-source framework for benchmarking language models on standardized tasks-MMLU, HellaSwag, GSM8K, and hundreds more. It provides reproducible, comparable scores across models and configurations.

The harness handles: dataset loading, prompt formatting per task, model inference (local or API), metric computation, and result logging. Running `lm_eval --model hf --tasks mmlu` produces scores comparable to published benchmarks.

For practitioners, lm-eval is essential for model selection: before committing to a model for production, run relevant benchmarks to assess capability on your task types. Custom tasks can be added to evaluate domain-specific performance.

## Key Concepts

- Open-source standard for LLM benchmarking
- Hundreds of tasks: MMLU, HellaSwag, GSM8K, etc.
- Reproducible scores across models and configurations
- Handles dataset loading, prompting, inference, metrics
- Supports local models and API-based inference
- Custom task registration for domain-specific eval
- Essential for data-driven model selection

