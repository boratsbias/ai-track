---
title: "Edges & Routing"
layout: default
---

# Edges & Routing

[Home](/) · [Module 20](/20-langgraph/) · [LangGraph](/20-langgraph/langgraph/) · **Edges & Routing**

---

## Overview

Edges define the control flow between nodes in a LangGraph graph, determining which node executes next based on the current state. LangGraph supports three edge types: normal edges (unconditional A → B), conditional edges (route based on a function's return value), and entry/finish points (START → first node, node → END).

Conditional edges are the primary routing mechanism in agent graphs. A routing function receives the current state and returns the name of the next node to execute. For example, a should_continue function checks if the LLM requested tool calls-if yes, route to the tool execution node; if no, route to END. This pattern implements the core agent loop.

Entry points define where execution begins (typically START → agent_node). Finish points define where execution ends (any node → END). Multiple edges from a single node enable branching, and cycles (node A → node B → node A) enable iterative agent loops. Conditional edge functions must return valid node names defined in the graph.



## Key Concepts

- **Normal edges**: Unconditional connections (add_edge("A", "B")) defining fixed execution order
- **Conditional edges**: Routing functions returning the next node name based on current state
- **START and END**: Special nodes marking graph entry and exit points
- **add_conditional_edges()**: Registering a routing function with a mapping of return values to target nodes
- **Agent loop routing**: should_continue function checking for tool calls to route between agent and tools nodes
- **Cycles**: Edges that loop back to earlier nodes, enabling iterative agent behavior
- **Parallel fan-out**: One node connecting to multiple nodes that execute in parallel
- **Routing function contract**: Must return a string matching a registered node name or END


