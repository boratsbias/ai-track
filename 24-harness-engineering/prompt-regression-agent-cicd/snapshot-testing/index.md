---
title: Snapshot Testing
layout: default
---

# Snapshot Testing

[Home](/) · [Module 24](/24-harness-engineering/) · [Prompt Regression, Trace-Based Testing & Agent CI/CD](/24-harness-engineering/prompt-regression-agent-cicd/) · **Snapshot Testing**

---

## Overview

Snapshot testing captures agent outputs (or traces) for a fixed set of inputs and compares future runs against saved snapshots. Any diff-changed wording, different tool calls, altered reasoning-flags a potential regression for review.

Unlike scored regression tests, snapshot tests don't require defining expected behavior numerically. They catch unexpected changes, which is valuable for non-deterministic agents where exact output matching is too strict but zero monitoring is too loose.

Workflow: generate snapshots on approved baseline → on change, run again and diff → human or automated review of diffs → accept (update snapshot) or reject (fix regression). Tools like Syrupy and custom trace diff utilities support this pattern.

## Key Concepts

- Capture outputs/traces for fixed inputs as baselines
- Diff future runs against snapshots to catch changes
- No numeric scoring required-diff-based detection
- Valuable for non-deterministic agent outputs
- Catches unexpected tool call or reasoning changes
- Workflow: baseline → diff → review → accept or reject
- Balance strictness: too strict = noise; too loose = missed regressions

