---
title: "Tool-Calling & ReACT"
layout: default
---

# Tool-Calling & ReACT

[Home](/) · [Module 20](/20-langgraph/) · [LangGraph](/20-langgraph/langgraph/) · **Tool-Calling & ReACT**

---

## Overview

LangGraph implements the ReAct (Reasoning + Acting) agent pattern as a cyclic graph: an agent node calls the LLM with tools, a conditional edge checks if tool calls were requested, a tools node executes them, and an edge loops back to the agent node with results. This cycle repeats until the LLM produces a final answer without tool calls.

The prebuilt create_react_agent function constructs this graph from an LLM and a list of tools, handling the agent-tools loop, message state management, and termination logic. For custom behavior, you build the graph manually: define an agent node (LLM with bound tools), a tools node (ToolNode that executes tool calls), and conditional routing between them.

ReAct in LangGraph adds production capabilities over raw while-loop implementations: checkpointing (resume interrupted agents), streaming (token-by-token and node-by-node), parallel tool execution, and human-in-the-loop interrupts. The graph structure makes the agent's reasoning trace visible and debuggable.



## Code Example

```python
from langgraph.prebuilt import create_react_agent
from langchain_core.tools import tool

@tool
def multiply(a: int, b: int) -> int:
    """Multiply two numbers."""
    return a * b

agent = create_react_agent(ChatOpenAI(model="gpt-4o-mini"), [multiply])
agent.invoke({"messages": [("user", "What is 23 * 47?")]})
```

## Key Concepts

- **ReAct pattern**: Reasoning (LLM decides) + Acting (tool execution) in an iterative loop
- **create_react_agent()**: Prebuilt function constructing a ReAct agent graph from LLM and tools
- **Agent node**: Calls LLM with tools bound, appends AI message (with optional tool_calls) to state
- **ToolNode**: Prebuilt node that executes tool calls from the last AI message and returns tool results
- **Conditional routing**: should_continue checks for tool_calls in the last message to loop or terminate
- **Message state**: Agent graph state is primarily a messages list accumulating the conversation
- **Parallel tool execution**: ToolNode executes multiple tool calls concurrently when present
- **Custom ReAct graphs**: Manual graph construction for custom routing, validation, or middleware nodes

## Interview Questions

**Q: How does LangGraph implement the ReAct pattern?**
A: A cyclic graph with an agent node that calls the LLM with bound tools, a conditional edge that checks for tool calls, a tools node that executes them, and an edge back to the agent with results. The cycle repeats until the LLM produces a final answer without requesting more tools.

**Q: What does `create_react_agent` give you out of the box?**
A: It constructs the full ReAct graph from an LLM and a tool list—agent node, ToolNode, conditional routing, message state management, and termination logic. It's the fastest path to a working agent when you don't need custom middleware or routing between nodes.

**Q: When would you build a custom ReAct graph instead of using the prebuilt helper?**
A: When you need extra nodes for validation, logging, human approval, or custom routing logic between the agent and tools. Manual construction lets you insert middleware, change termination conditions, or branch to different tool sets based on state.

**Q: What production advantages does ReAct in LangGraph have over a raw while loop?**
A: LangGraph adds checkpointing to resume interrupted runs, streaming at token and node granularity, parallel tool execution via ToolNode, and human-in-the-loop interrupts. The graph structure also makes the reasoning trace visible for debugging.


