---
title: TRL ORPO Trainer
layout: default
---

# TRL ORPO Trainer

[Home](/) · [Module 07](/07-evaluation-quantization-deployment/) · [Tooling & Frameworks](/07-evaluation-quantization-deployment/tooling-frameworks/) · **TRL ORPO Trainer**

---

## Overview

ORPOTrainer implements Odds Ratio Preference Optimization, combining SFT and preference alignment in a single training stage. ORPO adds a preference odds ratio term to the standard SFT loss, eliminating the need for a separate SFT pre-training stage before alignment.

This single-stage approach reduces total training time and avoids the distribution shift between SFT and DPO stages. ORPO works well when you have preference-labeled data and want to skip the separate SFT step, or when adding alignment to an existing base model checkpoint.

ORPO's combined loss balances imitation (SFT term) and preference optimization (odds ratio term) with a lambda hyperparameter controlling their relative weight.

## Key Concepts

- **Single-stage training** - SFT + alignment combined; no separate SFT stage needed
- **Odds ratio loss** - preference term derived from odds ratio of chosen vs rejected
- **Lambda parameter** - controls SFT vs preference loss weight balance
- **Preference dataset** - same (prompt, chosen, rejected) format as DPO
- **No reference model** - ORPO does not require a frozen reference model
- **Time savings** - one training run instead of SFT → DPO pipeline
- **Use case** - when preference data available and separate SFT stage is undesirable
- **Tradeoff** - may not reach same quality as dedicated SFT + DPO two-stage pipeline

