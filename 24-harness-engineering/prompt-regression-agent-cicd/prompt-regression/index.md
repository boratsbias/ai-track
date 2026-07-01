---
title: Prompt Regression
layout: default
---

# Prompt Regression

[Home](/) · [Module 24](/24-harness-engineering/) · [Prompt Regression, Trace-Based Testing & Agent CI/CD](/24-harness-engineering/prompt-regression-agent-cicd/) · **Prompt Regression**

---

## Overview

Prompt regression testing detects when a prompt change-however small-degrades output quality on previously passing test cases. Like code regression tests, prompt regressions run automatically on every change and block deployment if scores drop.

Implementation: maintain a golden dataset of inputs with expected behaviors, run the current prompt version against it, score outputs, and compare to baseline scores. Any statistically significant drop triggers a failure.

Key metrics to track: accuracy, format compliance, safety, latency, and token usage. A prompt change that improves accuracy but breaks format compliance is still a regression if format is a requirement.

## Key Concepts

- Detects quality degradation from prompt changes
- Golden dataset with expected behaviors per input
- Run on every prompt change; block deploy on score drop
- Compare against baseline scores statistically
- Track: accuracy, format, safety, latency, tokens
- Format regression is regression even if accuracy improves
- Prompts are versioned configuration requiring CI gates

