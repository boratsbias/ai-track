---
title: Model Collapse
layout: default
---

# Model Collapse

[Home](/) · [Module 05](/05-data-preparation-synthetic-data/) · [Synthetic Dataset Generation](/05-data-preparation-synthetic-data/synthetic-dataset-generation/) · **Model Collapse**

---

## Overview

Model collapse occurs when models are trained recursively on AI-generated data, causing progressive degradation of output diversity and quality. Each generation round amplifies statistical artifacts, mode collapse, and errors present in the training distribution.

Research shows that purely synthetic training loops lose tail distributions-rare but important patterns-and converge toward homogenized, low-entropy outputs. This is especially problematic for fine-tuning pipelines that regenerate and retrain iteratively without fresh human or web data.

Mitigation strategies include mixing synthetic data with human-curated or web-scraped real data, limiting synthetic fraction per training run, and monitoring diversity metrics (distinct-n-grams, embedding spread) across iterations.

## Key Concepts

- **Recursive training** - training on model outputs degrades distribution over rounds
- **Mode collapse** - output diversity shrinks; responses become repetitive
- **Tail erosion** - rare patterns and edge cases disappear from learned distribution
- **Error amplification** - factual mistakes and biases compound across generations
- **Synthetic fraction** - cap AI-generated data at 30–50% of training mix
- **Human data anchor** - retain real human-written examples in every training round
- **Diversity monitoring** - track distinct-n-grams, self-BLEU, embedding variance
- **Fresh data injection** - periodically add new human or web data to break collapse cycles

