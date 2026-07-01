---
title: LLM-as-Judge Pipelines
layout: default
---

# LLM-as-Judge Pipelines

[Home](/) · [Module 24](/24-harness-engineering/) · [Agent-Native Evaluation & LLM-as-Judge](/24-harness-engineering/agent-native-evaluation/) · **LLM-as-Judge Pipelines**

---

## Overview

LLM-as-judge uses a language model to evaluate another model's outputs-scoring relevance, correctness, helpfulness, safety, or custom criteria. It is essential for tasks without deterministic correct answers: summarization, creative writing, open-ended QA.

Pipeline design: define evaluation criteria rubric → format input (question, candidate answer, reference if available) → judge model scores or ranks → aggregate scores across test set. Use a stronger model as judge than the model being evaluated.

Known biases: position bias (prefers first/last answer), self-preference (models favor their own style), verbosity bias (prefers longer answers), and leniency. Mitigate with swapped positions, multiple judges, and calibration against human ratings.

## Key Concepts

- LLM scores another model's outputs on defined criteria
- Essential for open-ended tasks without exact answers
- Pipeline: rubric → format → judge → aggregate
- Use stronger model as judge than evaluatee
- Biases: position, self-preference, verbosity, leniency
- Mitigate with position swapping and multiple judges
- Calibrate against human ratings for reliability

## Interview Questions

**Q: What is LLM-as-judge and when is it necessary?**
A: LLM-as-judge uses a language model to score another model's outputs on criteria like relevance, correctness, or helpfulness. It's essential for open-ended tasks—summarization, creative writing, open QA—where there is no single deterministic correct answer to compare against.

**Q: How do you design an LLM-as-judge pipeline?**
A: Define a rubric with clear criteria, format the input with the question, candidate answer, and reference if available, have a judge model score or rank outputs, then aggregate scores across the test set. Use a stronger model as judge than the one you're evaluating for reliable assessments.

**Q: What biases affect LLM judges and how do you mitigate them?**
A: Common biases include position bias (preferring first or last answers), self-preference (favoring their own style), verbosity bias (preferring longer answers), and leniency. Mitigate with swapped answer positions, multiple independent judges, and calibration against human ratings on a representative sample.

**Q: Why calibrate LLM judges against human ratings?**
A: Automated judges can drift from what humans actually consider good, especially on nuanced criteria. Calibrating on a human-labeled subset validates that judge scores correlate with human judgment before you trust them for regression detection or deployment gates.


