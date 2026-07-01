---
title: Agent CI/CD Pipelines
layout: default
---

# Agent CI/CD Pipelines

[Home](/) · [Module 24](/24-harness-engineering/) · [Prompt Regression, Trace-Based Testing & Agent CI/CD](/24-harness-engineering/prompt-regression-agent-cicd/) · **Agent CI/CD Pipelines**

---

## Overview

Agent CI/CD pipelines automate the build-test-deploy cycle for AI agents, with evaluation gates between stages. A typical pipeline: lint/typecheck → unit tests → prompt regression → agent eval suite → staging deploy → canary → production.

Unlike traditional CI/CD, agent pipelines must handle non-determinism (statistical pass thresholds, not binary), expensive eval runs (parallelize, cache, sample), and multiple artifact types (code, prompts, model configs, tool definitions).

Key gates: prompt regression must pass before merge, eval scores must meet thresholds before staging, and canary metrics (error rate, latency, user satisfaction) must be stable before full production rollout. Rollback triggers on metric degradation.

## Key Concepts

- Automated build-test-deploy with eval gates
- Stages: lint → unit test → prompt regression → agent eval → deploy
- Statistical pass thresholds for non-deterministic outputs
- Parallelize and cache expensive eval runs
- Multiple artifacts: code, prompts, models, tools
- Canary deployment with metric monitoring
- Automatic rollback on error rate or quality degradation

