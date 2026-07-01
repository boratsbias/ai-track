---
title: Evaluation
layout: default
---

# Evaluation

[Home](/) · [Module 07](/07-evaluation-quantization-deployment/) · [Evaluation](/07-evaluation-quantization-deployment/evaluation/)

---

## Overview

Evaluation must be continuous and task-specific-not a one-time leaderboard check. This section covers benchmark taxonomy, LLM-as-judge evaluation, and designing metrics that reflect real deployment requirements.

Rigorous evaluation prevents shipping models that score well on MMLU but fail on your actual use case.

## Key Concepts

- Embed evaluation checkpoints throughout the fine-tuning workflow
- Classify benchmarks: knowledge, reasoning, instruction-following, domain-specific
- Use LLM-as-judge for scalable, nuanced quality assessment
- Design domain-specific evaluation suites with representative test cases
- Detect evaluation gaming and benchmark contamination
- Compare automated metrics against human evaluation baselines
- Track evaluation regressions across fine-tuning and alignment stages

## Topics

- [Why evaluation is part of the fine-tuning workflow](./why-evaluation-in-workflow/)
- [Benchmark types](./benchmark-types/)
- [LLM-as-judge](./llm-as-judge-eval/)
- [Domain-specific evaluation design](./domain-specific-evaluation/)
