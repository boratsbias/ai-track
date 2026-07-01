---
title: Multi-Agent Execution Harnesses
layout: default
---

# Multi-Agent Execution Harnesses

[Home](/) · [Module 24](/24-harness-engineering/) · [Execution Sandboxes, State Management & Agent Harness Patterns](/24-harness-engineering/execution-sandboxes-state-management/) · **Multi-Agent Execution Harnesses**

---

## Overview

Multi-agent execution harnesses coordinate testing of systems where multiple agents interact-supervisor-worker, handoff chains, or parallel agents. The harness manages agent lifecycle, message routing, and collective state across the agent graph.

Testing challenges: non-deterministic agent ordering, emergent behaviors from agent interaction, distributed failure modes, and compounded cost/latency. The harness must trace the full multi-agent trajectory, not just individual agent runs.

Patterns: orchestrated eval (harness controls agent sequencing), simulated multi-agent (mock agents with scripted responses for isolation), and end-to-end eval (all agents live, score on final outcome). Choose based on what interaction behavior you're testing.

## Key Concepts

- Coordinates testing of interacting agent systems
- Manages lifecycle, routing, and collective state
- Trace full multi-agent trajectory end-to-end
- Challenges: non-determinism, emergent behavior, compounded cost
- Orchestrated eval: harness controls sequencing
- Simulated multi-agent: mock agents for isolation
- End-to-end eval: all agents live, score final outcome

