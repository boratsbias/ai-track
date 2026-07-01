---
title: Core Graph Concepts
layout: default
---

# Core Graph Concepts

[Home](/) · [Module 20](/20-langgraph/) · [LangGraph](/20-langgraph/langgraph/) · **Core Graph Concepts**

---

## Overview

LangGraph core concepts-State, Nodes, Edges, and Compilation-form the mental model for building agent workflows. State is a typed dictionary (TypedDict or Pydantic model) that flows through the graph, accumulating data as each node executes. Nodes are Python functions that receive the current state, perform computation (LLM calls, tool execution, data transformation), and return state updates. Edges connect nodes and define execution order.

Graphs can be simple linear sequences (A → B → C), conditional branches (if relevance > 0.5 go to generate, else go to retrieve), or cyclic (agent loop continues until done). Compilation transforms the graph definition into an executable Runnable that supports invoke, stream, batch, and async execution modes.

Understanding these four concepts-State, Nodes, Edges, Compilation-is sufficient to build any LangGraph workflow. Everything else (checkpointing, human-in-the-loop, multi-agent) builds on this foundation.



## Key Concepts

- **State**: Typed dictionary (TypedDict/Pydantic) flowing through the graph, accumulating data at each node
- **Nodes**: Python functions receiving state and returning partial state updates
- **Edges**: Connections between nodes defining execution order (fixed or conditional)
- **Compilation**: Transforming graph definition into an executable Runnable via graph.compile()
- **Linear graphs**: Simple A → B → C sequences for pipeline workflows
- **Cyclic graphs**: Nodes that loop back, enabling agent tool-calling loops until termination
- **Conditional edges**: Routing based on state values (if/else branching at runtime)
- **Runnable interface**: Compiled graphs support invoke(), stream(), batch(), and ainvoke() execution


