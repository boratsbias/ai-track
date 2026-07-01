---
title: MT-Bench
layout: default
---

# MT-Bench

[Home](/) · [Module 07](/07-evaluation-quantization-deployment/) · [Evaluation](/07-evaluation-quantization-deployment/evaluation/) · **MT-Bench**

---

## Overview

MT-Bench (Multi-Turn Benchmark) evaluates LLMs on 80 open-ended questions across 8 categories: writing, roleplay, reasoning, math, coding, extraction, STEM, and humanities. Questions include both single-turn and multi-turn variants to test conversational ability.

GPT-4 scores each response on a 1–10 scale using category-specific rubrics. MT-Bench became the de facto standard for comparing chat model quality after release, powering the LMSYS Chatbot Arena leaderboard methodology.

MT-Bench scores correlate well with human preferences but are sensitive to judge model version changes. Always record the judge model version when reporting scores.

## Key Concepts

- **80 questions** - 8 categories × 10 questions with single and multi-turn variants
- **GPT-4 scoring** - 1–10 scale with category-specific evaluation rubrics
- **Multi-turn testing** - second-turn questions test context retention
- **Category scores** - separate scores per category reveal capability profiles
- **Standard metric** - widely reported for comparing open-source chat models
- **FastChat framework** - LMSYS open-source tool for running MT-Bench evaluation
- **Judge sensitivity** - scores vary with judge model version (GPT-4 vs GPT-4o)
- **Limitation** - 80 questions provide limited statistical power for fine-grained comparison

