---
title: Benchmark Types
layout: default
---

# Benchmark Types

[Home](/) · [Module 07](/07-evaluation-quantization-deployment/) · [Evaluation](/07-evaluation-quantization-deployment/evaluation/) · **Benchmark Types**

---

## Overview

LLM benchmarks fall into three broad categories: knowledge benchmarks test factual recall and understanding, reasoning benchmarks test multi-step logical and mathematical inference, and instruction-following benchmarks test adherence to complex user directives and format constraints.

No single benchmark captures overall model quality. Production teams typically maintain a benchmark suite covering all three categories plus domain-specific tests. Leaderboard aggregation (Hugging Face Open LLM Leaderboard) provides convenient comparison but should not replace task-specific evaluation.

Benchmark selection should match your deployment use case: a coding assistant needs HumanEval/MBPP; a medical chatbot needs MedQA; a general assistant needs MMLU, GSM8K, and MT-Bench.

## Key Concepts

- **Knowledge benchmarks** - MMLU, TriviaQA, Natural Questions; test factual recall
- **Reasoning benchmarks** - GSM8K, MATH, BBH, ARC; test multi-step inference
- **Instruction following** - IFEval, MT-Bench, AlpacaEval; test directive compliance
- **Coding benchmarks** - HumanEval, MBPP, LiveCodeBench for code generation
- **Safety benchmarks** - TruthfulQA, ToxiGen, harm refusal rate evaluation
- **Leaderboard aggregation** - weighted average across categories for ranking
- **Contamination risk** - verify benchmark data not in training set
- **Custom benchmarks** - build domain-specific eval sets for production tasks

## Subtopics

- [Knowledge Benchmarks](./benchmark-knowledge/)
- [Reasoning Benchmarks](./benchmark-reasoning/)
- [Instruction-Following Benchmarks](./benchmark-instruction-following/)

