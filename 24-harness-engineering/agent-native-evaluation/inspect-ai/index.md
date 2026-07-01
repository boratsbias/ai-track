---
title: Inspect AI
layout: default
---

# Inspect AI

[Home](/) · [Module 24](/24-harness-engineering/) · [Agent-Native Evaluation & LLM-as-Judge](/24-harness-engineering/agent-native-evaluation/) · **Inspect AI**

---

## Overview

Inspect AI is a framework from the UK AI Safety Institute for evaluating AI systems-including agents-on capabilities, safety, and alignment. It provides a declarative Python API for defining evals with datasets, solvers, scorers, and epochs.

Inspect supports multi-turn agent evaluation: define a task environment, let the agent interact over multiple steps, and score the trajectory. This goes beyond single-prompt benchmarks to test tool use, planning, and multi-step reasoning.

Features include: sandboxed code execution for eval environments, parallel eval runs, detailed logging, and integration with Hugging Face datasets. It is increasingly used for pre-deployment agent capability assessment.

## Key Concepts

- UK AISI framework for AI system evaluation
- Declarative Python API: datasets, solvers, scorers
- Multi-turn agent evaluation with trajectory scoring
- Sandboxed code execution for eval environments
- Parallel runs and detailed per-sample logging
- Hugging Face dataset integration
- Pre-deployment agent capability assessment

