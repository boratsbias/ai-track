---
title: Agentic RAG
layout: default
---

# Agentic RAG

[Home](/) · [Module 17](/17-advanced-rag/) · [Advanced RAG Systems](/17-advanced-rag/advanced-rag-systems/) · **Agentic RAG**

---

## Overview

Agentic RAG replaces the static retrieve-then-generate pipeline with an autonomous agent that decides what to retrieve, when to retrieve, and how to use retrieved information through multi-step reasoning. Instead of a single retrieval call, the agent iteratively searches, evaluates results, reformulates queries, and synthesizes answers across multiple tool-use cycles.

The agent typically has access to tools such as vector search, keyword search, SQL queries, web search, and document readers. It plans a retrieval strategy based on the question, executes searches, inspects results, and decides whether to search again with refined queries or proceed to synthesis. This loop continues until the agent has sufficient evidence or reaches a step limit.

Agentic RAG excels at complex questions requiring multi-hop reasoning, cross-document synthesis, and dynamic query refinement. Examples include "Compare our refund policy with industry standards and recommend changes" or "Find all contracts mentioning liability caps and summarize the terms." The trade-off is higher latency, cost, and the need for robust agent orchestration to prevent infinite loops or runaway tool calls.



## Code Example

```python
from langgraph.prebuilt import create_react_agent

tools = [retriever_tool, web_search_tool, calculator_tool]
agent = create_react_agent(llm, tools)

for step in agent.stream({"messages": [("user", "Find Q3 revenue and compare to Q2")]}):
    print(step)  # agent decides when/how to retrieve
```

## Key Concepts

- **Multi-step retrieval loop**: Agent iteratively searches, evaluates, and refines queries until sufficient evidence
- **Tool-augmented search**: Agent chooses among vector search, keyword search, SQL, web search, and document readers
- **Query reformulation**: Agent rewrites search queries based on intermediate results and knowledge gaps
- **Evidence accumulation**: Building working context across multiple retrieval steps before synthesis
- **ReAct pattern**: Reasoning and acting interleaved-think, act, observe, repeat
- **Termination conditions**: Step limits, confidence thresholds, or explicit completion decisions
- **Multi-hop reasoning**: Questions requiring information from multiple documents chained together
- **Orchestration frameworks**: LangGraph, CrewAI, or custom state machines managing the workflow
- **Observability**: Tracing each agent step for debugging and evaluation

## Interview Questions

**Q: How does agentic RAG differ from the standard retrieve-then-generate pipeline?**
A: Standard RAG makes a single retrieval call and generates an answer. Agentic RAG uses an autonomous agent that iteratively searches, evaluates results, reformulates queries, and accumulates evidence across multiple tool-use cycles. The agent decides what to retrieve, when to search again, and when it has enough information to synthesize an answer.

**Q: What types of questions benefit most from agentic RAG?**
A: Complex multi-hop questions that require information from multiple documents, cross-document synthesis, and dynamic query refinement. Examples include comparing policies across sources, finding all contracts matching certain criteria, or answering questions that require chaining facts from different retrieval steps. Simple factual lookups do not justify the added latency and cost.

**Q: What are the main risks and how do you mitigate them?**
A: Agents can enter infinite loops, make excessive tool calls, or hallucinate intermediate reasoning steps. Mitigate with hard step limits, confidence-based termination, and observability tracing every agent action. Frameworks like LangGraph provide state machines with explicit control flow, making it easier to enforce budgets and debug failure modes.

**Q: What tools does an agentic RAG agent typically have access to?**
A: Beyond vector search, agents often have keyword search, SQL queries against structured data, web search for real-time information, and document readers for deep inspection of specific files. The agent plans which tool to use based on the question, executes it, inspects results, and decides whether to refine its search or proceed to synthesis.

