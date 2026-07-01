---
title: Why ad-hoc testing fails
layout: default
---

# Why ad-hoc testing fails

[Home](/) · [Module 24](/24-harness-engineering/) · [Evaluation Fundamentals & LLM Benchmarking](/24-harness-engineering/evaluation-fundamentals-benchmarking/) · **Why ad-hoc testing fails**

---

## Overview

Ad-hoc testing-manually trying a few prompts and eyeballing outputs-fails for production AI systems because it is non-reproducible, non-comprehensive, and non-comparable. A prompt that "looks good" on three examples may fail on thousands of real inputs.

Specific failures: no baseline to detect regressions when models update, no coverage of edge cases or adversarial inputs, confirmation bias (testing only expected cases), and inability to compare approaches quantitatively. Teams ship broken prompts because manual testing gave false confidence.

The fix is systematic evaluation: curated datasets, automated scoring, CI integration, and tracked metrics. The upfront investment pays for itself the first time it catches a regression before production.

## Key Concepts

- Manual testing is non-reproducible and non-comprehensive
- "Looks good" on 3 examples ≠ works on thousands
- No regression detection when models or prompts change
- No edge case or adversarial input coverage
- Confirmation bias toward expected cases
- Cannot compare approaches quantitatively
- Systematic eval catches regressions before production

