---
title: Tool Execution Sandboxes
layout: default
---

# Tool Execution Sandboxes

[Home](/) · [Module 24](/24-harness-engineering/) · [Execution Sandboxes, State Management & Agent Harness Patterns](/24-harness-engineering/execution-sandboxes-state-management/) · **Tool Execution Sandboxes**

---

## Overview

Tool execution sandboxes isolate agent tool calls from the host environment. When an agent invokes a shell command, API call, or code interpreter, the sandbox enforces resource limits, network policies, and filesystem boundaries.

Sandbox types: OS-level (containers, microVMs), language-level (restricted interpreters), and service-level (managed APIs like AgentCore Browser). The choice depends on tool risk profile-arbitrary code needs OS-level isolation; API calls need network policies.

Harness engineering for tools means testing in the same sandbox configuration as production. Eval environments that run tools without sandboxing produce misleading results and security gaps.

## Key Concepts

- Isolates tool calls from host environment
- Enforces resource limits, network policies, filesystem boundaries
- OS-level: containers, microVMs (for arbitrary code)
- Language-level: restricted interpreters
- Service-level: managed APIs (AgentCore Browser, etc.)
- Sandbox choice depends on tool risk profile
- Eval environments must match production sandbox config

