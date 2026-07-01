---
title: Interrupts
layout: default
---

# Interrupts

[Home](/) · [Module 24](/24-harness-engineering/) · [Execution Sandboxes, State Management & Agent Harness Patterns](/24-harness-engineering/execution-sandboxes-state-management/) · **Interrupts**

---

## Overview

Interrupts pause agent execution at defined points to wait for external input-human approval, additional data, or a timeout. In LangGraph, interrupts are implemented via graph breakpoints that halt execution and persist state until resumed.

Harness engineering for interrupts: test that agents pause at the right steps, verify state is correctly saved during pause, simulate human responses, and confirm resume produces expected continuation. Interrupts are critical for human-in-the-loop workflows.

Production patterns: approve-before-execute (pause before dangerous tool calls), gather-input (pause when information is missing), and review-and-edit (pause for human to modify agent output before proceeding).

## Key Concepts

- Pause execution for external input at defined points
- LangGraph breakpoints halt and persist state
- Test: correct pause points, state preservation, resume behavior
- Approve-before-execute for dangerous tool calls
- Gather-input when information is missing
- Review-and-edit before proceeding with output
- Critical for human-in-the-loop agent workflows

