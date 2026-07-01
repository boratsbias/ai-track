---
title: Secure Code Execution
layout: default
---

# Secure Code Execution

[Home](/) · [Module 24](/24-harness-engineering/) · [Execution Sandboxes, State Management & Agent Harness Patterns](/24-harness-engineering/execution-sandboxes-state-management/) · **Secure Code Execution**

---

## Overview

A secure code execution harness wraps code interpreter tools in production-grade sandboxing for agent evaluation and runtime. It ensures agent-generated code cannot escape isolation during both testing and live execution.

Harness requirements: ephemeral environments, no host filesystem access, network egress controls, CPU/memory/time limits, and output capture (stdout, stderr, files). The harness should destroy the environment after each execution.

For evaluation, the harness enables testing agents that write code against known-good execution environments. Scoring can verify code output correctness, not just that the agent produced syntactically valid code.

## Key Concepts

- Production-grade sandboxing for code interpreter tools
- Ephemeral environments destroyed after each execution
- No host filesystem; controlled network egress
- CPU, memory, and wall-clock time limits
- Captures stdout, stderr, and generated files
- Enables output-correctness scoring in evals
- Same harness config for eval and production

