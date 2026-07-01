---
title: Multi-Agent Systems
layout: default
---

# Multi-Agent Systems

[Home](/) · [Module 20](/20-langgraph/) · [LangGraph](/20-langgraph/langgraph/) · **Multi-Agent Systems**

---

## Overview

Multi-agent systems in LangGraph coordinate multiple specialized agents working together on complex tasks. Each agent is itself a compiled LangGraph subgraph with its own tools, prompts, and reasoning loop. A supervisor agent routes tasks to worker agents, collects results, and synthesizes final outputs.

Common multi-agent patterns include: supervisor (central router delegating to specialists), hierarchical (supervisors managing sub-supervisors), and collaborative (agents with shared state working in parallel). LangGraph's subgraph support embeds agent graphs as nodes in parent graphs, enabling nested multi-agent architectures.

Multi-agent systems excel when tasks require diverse expertise-research agents, coding agents, review agents-or when parallelization speeds up independent subtasks. The trade-off is increased complexity, higher token costs, and the need for clear agent boundaries and communication protocols to prevent agents from working at cross-purposes.



## Key Concepts

- **Subgraph composition**: Embedding compiled agent graphs as nodes in parent graphs
- **Supervisor pattern**: Central agent routing tasks to specialized worker agents based on task type
- **Agent specialization**: Each agent has its own tools, system prompt, and domain expertise
- **Shared state vs. private state**: Agents can share a common state or maintain isolated state with handoff messages
- **Hierarchical agents**: Supervisors managing sub-supervisors for complex organizational workflows
- **Parallel agent execution**: Independent agents running concurrently on separate subtasks
- **Handoff protocols**: Structured messages for transferring context and results between agents
- **create_react_agent as subgraph**: Prebuilt agents used as nodes in larger multi-agent graphs

## Interview Questions

**Q: How do multi-agent systems work in LangGraph?**
A: Each agent is a compiled subgraph with its own tools, prompts, and reasoning loop, embedded as a node in a parent graph. A supervisor or router agent delegates subtasks to specialists, collects their results, and synthesizes a final output. LangGraph's subgraph composition makes this nesting a first-class pattern.

**Q: What is the supervisor pattern?**
A: A central agent reads the incoming task, routes it to the appropriate specialist—research, coding, review—based on task type, and aggregates results. The supervisor doesn't do all the work itself; it orchestrates workers with domain-specific tools and system prompts.

**Q: When does a multi-agent architecture make sense versus a single agent?**
A: When tasks require diverse expertise, parallelizable independent subtasks, or clear separation of concerns—a research agent, a coding agent, and a review agent working together. Single agents suffice for simpler workflows; multi-agent adds complexity, token cost, and coordination overhead.

**Q: What are the main risks of multi-agent systems?**
A: Agents can work at cross-purposes without clear handoff protocols, token costs multiply with each agent loop, and debugging becomes harder across nested graphs. Define structured handoff messages, agent boundaries, and shared-vs-private state explicitly before scaling to multiple agents.


