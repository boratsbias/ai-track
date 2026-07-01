---
title: Multi-Token Prediction (MTP)
layout: default
---

# Multi-Token Prediction (MTP)

[Home](/) · [Module 04](/04-llm-lifecycle-pretraining/) · [Pre-Training Deep Dive](/04-llm-lifecycle-pretraining/pre-training-deep-dive/) · **Multi-Token Prediction (MTP)**

---

## Overview

**Multi-Token Prediction (MTP)**, introduced in DeepSeek-V3, is a training objective where the model predicts multiple future tokens simultaneously at each position, rather than just the next token. Auxiliary prediction heads attached to intermediate layers predict tokens at offsets +2, +3, ..., +k, providing denser training signal and improving representation quality.

MTP serves dual purposes: it acts as an auxiliary training objective that improves model quality (similar to BERT's MLM providing additional signal), and it enables **speculative decoding** at inference time where the MTP heads draft multiple tokens that the main model verifies in parallel.

Standard CLM predicts one token per forward pass during training. MTP adds prediction heads that look ahead 2–4 tokens, increasing the effective training signal per sample without requiring additional data. This can improve sample efficiency and final model quality at minimal architectural cost.

## Key Concepts

- **Multiple prediction heads** - Main head predicts t+1; auxiliary heads predict t+2, t+3, ..., t+k
- **Denser training signal** - More prediction targets per token position improves gradient quality
- **Speculative decoding** - MTP heads draft candidate tokens; main model verifies in parallel at inference
- **DeepSeek-V3** - Primary model using MTP; reports improved quality and faster inference
- **Auxiliary loss weighting** - MTP losses weighted lower than main CLM loss (e.g., 0.1–0.3 coefficient)
- **Intermediate layer attachment** - MTP heads attached to middle transformer layers, not just the final layer
- **Sample efficiency** - More learning signal per training example without additional data collection
- **Inference acceleration** - Speculative decoding with MTP can reduce latency by 1.5–2× for generation tasks

