---
title: Nodes
layout: default
---

# Nodes

[Home](/) · [Module 20](/20-langgraph/) · [LangGraph](/20-langgraph/langgraph/) · **Nodes**

---

## Overview

Nodes are the computation units in a LangGraph graph-Python functions (sync or async) that receive the current graph state and return partial state updates. Each node represents a discrete step in the agent workflow: calling an LLM, executing tools, retrieving documents, validating output, or transforming data.

Nodes are registered with the graph using add_node(name, function). The function signature accepts a state parameter (and optionally a RunnableConfig for runtime configuration). Nodes can call LLMs, execute tools, query databases, or perform any Python computation. They should be focused-one node per logical step rather than monolithic functions doing everything.

LangGraph supports parallel node execution when multiple nodes have no dependency on each other's output. Fan-out/fan-in patterns execute independent nodes concurrently and merge their state updates via reducers. Node names appear in streaming output, logs, and checkpoint metadata, making them the primary unit of observability.



## Key Concepts

- **add_node(name, function)**: Registering a Python function as a graph node with a string identifier
- **Sync and async nodes**: Both synchronous and async functions supported as node implementations
- **Partial state return**: Nodes return dicts with only the state fields they update
- **RunnableConfig access**: Nodes can access runtime configuration (thread_id, callbacks, tags) via config parameter
- **Single responsibility**: Each node performs one logical step (LLM call, tool execution, validation)
- **Parallel execution**: Independent nodes execute concurrently with state updates merged via reducers
- **Node naming for observability**: Node names appear in streaming events, logs, and checkpoint history
- **Error handling in nodes**: Exceptions in nodes can be caught by graph-level error handlers or retry policies


