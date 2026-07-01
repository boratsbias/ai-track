---
title: Robustness Testing
layout: default
---

# Robustness Testing

[Home](/) · [Module 22](/22-prompt-engineering/) · [Prompt Testing, Chaining & Self-Refinement](/22-prompt-engineering/prompt-testing-chaining-refinement/) · **Robustness Testing**

---

## Overview

Robustness testing systematically evaluates prompt performance across diverse inputs, perturbations, and edge cases-not just happy-path examples. It answers: "Will this prompt hold up when real users interact with it?"

Test categories include: paraphrased inputs, adversarial injections, out-of-distribution queries, multilingual inputs, very long/short inputs, and ambiguous requests. For each category, measure accuracy, format compliance, and safety.

Build robustness suites as datasets with expected behaviors, run them on every prompt change, and track metrics over time. Combine automated checks (schema validation, keyword presence) with LLM-as-judge evaluation for semantic correctness.

## Key Concepts

- Systematic testing beyond happy-path examples
- Categories: paraphrase, adversarial, OOD, multilingual
- Measure accuracy, format compliance, and safety
- Build datasets with expected behaviors per test case
- Run on every prompt change (regression testing)
- Automated checks + LLM-as-judge for semantics
- Track robustness metrics over time and model versions

