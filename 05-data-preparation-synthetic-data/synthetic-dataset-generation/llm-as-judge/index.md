---
title: LLM-as-Judge
layout: default
---

# LLM-as-Judge

[Home](/) · [Module 05](/05-data-preparation-synthetic-data/) · [Synthetic Dataset Generation](/05-data-preparation-synthetic-data/synthetic-dataset-generation/) · **LLM-as-Judge**

---

## Overview

LLM-as-judge uses a capable language model to evaluate, score, or rank outputs from another model. In synthetic data pipelines, judges filter low-quality examples, create preference labels, and assess factual correctness-tasks that would be prohibitively expensive with human annotators alone.

The judge model is typically stronger than the model being evaluated or fine-tuned (e.g., GPT-4 judging Llama outputs). Prompt design is critical: rubrics with explicit criteria, chain-of-thought reasoning before scoring, and structured output formats improve judge reliability.

LLM judges exhibit biases-position bias, self-preference, verbosity bias-and should be calibrated against human judgments on a validation set before deploying at scale.

## Key Concepts

- **Evaluation role** - judge scores or ranks candidate model outputs
- **Rubric design** - explicit criteria: helpfulness, accuracy, safety, format compliance
- **Chain-of-thought judging** - ask judge to reason before assigning score
- **Structured output** - JSON scores enable automated pipeline integration
- **Position bias** - swap candidate order and average scores to mitigate
- **Self-preference bias** - judges favor outputs from their own model family
- **Calibration** - compare judge scores to human ratings on held-out set
- **Cost tradeoff** - judge API calls vs human annotation; batch for efficiency

## Interview Questions

**Q: What is LLM-as-judge and where is it used in ML pipelines?**
A: LLM-as-judge uses a capable language model to evaluate, score, or rank outputs from another model. In synthetic data pipelines, judges filter low-quality examples, create preference labels for RLHF, and assess factual correctness. It scales evaluation tasks that would be prohibitively expensive with human annotators alone, though it requires careful calibration.

**Q: How do you design effective judge prompts?**
A: Use explicit rubrics with clear criteria like helpfulness, accuracy, safety, and format compliance. Ask the judge to reason through chain-of-thought before assigning a score, which improves reliability. Structure output as JSON scores so results integrate cleanly into automated pipelines without fragile parsing.

**Q: What biases do LLM judges exhibit and how do you mitigate them?**
A: Judges show position bias—favoring the first candidate presented—self-preference bias toward their own model family's outputs, and verbosity bias rewarding longer responses. Mitigate position bias by swapping candidate order and averaging scores. Always calibrate judge scores against human ratings on a held-out validation set before deploying at scale.

**Q: When should you trust LLM judges versus human annotators?**
A: LLM judges work well for initial filtering, preference ranking, and high-volume screening where human annotation is too slow or expensive. They are not a full replacement for human judgment on nuanced, safety-critical, or domain-specific evaluations. The best practice is using judges for scale and humans for calibration and edge cases, with periodic re-calibration as models evolve.

