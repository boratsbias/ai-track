---
title: A2A Task Model
layout: default
---

# A2A Task Model

[Home](/) · [Module 21](/21-production-agents/) · [A2A (Agent-to-Agent) Protocol](/21-production-agents/a2a-protocol/) · **A2A Task Model**

---

## Overview

The A2A task model defines how work is represented, tracked, and completed between agents. A task has a unique ID, a state machine (submitted, working, input-required, completed, failed, canceled), and associated artifacts and messages.

Tasks are long-lived: a client submits a task, polls or subscribes for updates, and receives incremental artifacts (files, text, structured data) as the server agent progresses. When human input is needed, the task enters an `input-required` state until the client supplies it.

Messages within a task carry role-tagged content (user, agent) and can include file references or structured parts. This model maps naturally to agent conversations while remaining machine-parseable for orchestration layers.

## Key Concepts

- Task ID and state machine lifecycle management
- States: submitted, working, input-required, completed, failed, canceled
- Artifacts: incremental outputs attached to a task
- Role-tagged messages within task context
- Support for file and structured content parts
- Human-in-the-loop via input-required state
- Polling and push-based status update patterns

