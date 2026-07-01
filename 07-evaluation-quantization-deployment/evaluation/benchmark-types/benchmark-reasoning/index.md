---
title: Reasoning Benchmarks
layout: default
---

# Reasoning Benchmarks

[Home](/) · [Module 07](/07-evaluation-quantization-deployment/) · [Evaluation](/07-evaluation-quantization-deployment/evaluation/) · **Reasoning Benchmarks**

---

## Overview

Reasoning benchmarks test a model's ability to perform multi-step logical, mathematical, and commonsense inference. Unlike knowledge benchmarks that test recall, reasoning benchmarks require the model to combine facts and apply procedures to reach novel conclusions.

GSM8K (grade school math word problems) and MATH (competition-level mathematics) are standard math reasoning benchmarks. BBH (BIG-Bench Hard) covers diverse reasoning tasks including logical deduction, causal inference, and algorithmic reasoning.

Reasoning performance often improves significantly with chain-of-thought prompting and CoT fine-tuning. Always evaluate with and without CoT triggers to understand the model's reasoning capabilities.

## Key Concepts

- **GSM8K** - 8K grade-school math word problems; standard math reasoning test
- **MATH** - competition-level mathematics across algebra, geometry, number theory
- **BBH** - 23 challenging tasks from BIG-Bench requiring multi-step reasoning
- **ARC** - science exam questions requiring scientific reasoning
- **Chain-of-thought** - 'Let's think step by step' dramatically improves scores
- **CoT fine-tuning** - training with reasoning traces improves benchmark performance
- **Pass@k metric** - generate k samples; success if any is correct (for code/math)
- **Reasoning vs memorization** - ensure benchmarks test inference, not pattern matching

