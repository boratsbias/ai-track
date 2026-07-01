---
title: LLM-as-Judge Scoring
layout: default
---

# LLM-as-Judge Scoring

[Home](/) · [Module 05](/05-data-preparation-synthetic-data/) · [Synthetic Dataset Generation](/05-data-preparation-synthetic-data/synthetic-dataset-generation/) · **LLM-as-Judge Scoring**

---

## Overview

Scoring is the most common LLM-as-judge output format: assign a numeric rating (typically 1–10 or 1–5) to a response along one or more dimensions. Scores enable threshold-based filtering in data pipelines-keep examples scoring above 7, discard below 4.

Multi-dimensional scoring evaluates helpfulness, correctness, coherence, and safety separately rather than a single holistic score. This granularity helps identify specific failure modes and tune filtering thresholds per dimension.

Score distributions should be monitored across pipeline runs. Judge drift (model updates), prompt changes, or temperature settings can shift score baselines and silently change dataset composition.

## Key Concepts

- **Likert scales** - 1–10 or 1–5 ratings with anchor descriptions per level
- **Multi-dimensional** - separate scores for accuracy, helpfulness, safety, style
- **Threshold filtering** - retain examples above score cutoff for training
- **Normalization** - z-score or percentile rank across batches for consistency
- **Pairwise derivation** - compare scores of two candidates to infer preferences
- **Anchor examples** - include scored reference responses in judge prompt
- **Score aggregation** - mean, min, or weighted combination across dimensions
- **Monitoring** - track score histograms over time to detect pipeline drift

