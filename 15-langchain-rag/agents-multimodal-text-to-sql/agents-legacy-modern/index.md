---
title: "Agents - Legacy & Modern"
layout: default
---

# Agents - Legacy & Modern

[Home](/) · [Module 15](/15-langchain-rag/) · [Agents, Multimodal & Text-to-SQL](/15-langchain-rag/agents-multimodal-text-to-sql/) · **Agents - Legacy & Modern**

---

## Overview

LangChain's agent framework has evolved significantly from early ReAct-style agents to modern graph-based orchestration with LangGraph. Understanding both the legacy patterns and current best practices helps developers maintain existing systems and build new ones with the appropriate architecture.

Legacy agents (`AgentExecutor` with `create_react_agent`, `create_openai_tools_agent`) wrap an LLM, tools, and a prompt into a loop: the model reasons about which tool to call, the executor runs it, and results feed back until the model produces a final answer. These agents work but lack fine-grained control over flow, state management, and error recovery. They run as opaque loops with limited observability.

Modern agent architecture uses LangGraph: agents are defined as state graphs with explicit nodes (LLM call, tool execution, routing) and edges (conditional transitions). State is a typed dictionary persisted across steps. This enables cycles (retry retrieval), branching (route by query type), parallel execution (multiple tools simultaneously), and human-in-the-loop (pause for approval).

For new projects, LangGraph is the recommended approach. Legacy agents remain functional but are in maintenance mode. Migration involves decomposing the agent loop into explicit graph nodes, moving memory to checkpointers, and replacing implicit routing with conditional edges.

## Key Concepts

- **AgentExecutor (legacy)**: Opaque loop running LLM → tool → LLM until final answer; limited control
- **ReAct pattern**: Reasoning + Acting interleaved; model generates thought, action, observation cycles
- **create_react_agent**: Factory function building legacy ReAct agents with tool descriptions in prompt
- **LangGraph agents**: Explicit state graph with nodes, edges, and typed state for agent orchestration
- **StateGraph**: Define agent as graph; nodes are functions; edges control flow including conditional routing
- **ToolNode**: Prebuilt LangGraph node executing tool calls with error handling
- **Migration path**: Decompose legacy agent loop into LangGraph nodes; add checkpointer for memory
- **Observability**: LangGraph provides step-by-step tracing; legacy agents offer limited visibility into reasoning

