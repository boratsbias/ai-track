---
title: "Streaming & Observability"
layout: default
---

# Streaming & Observability

[Home](/) · [Module 20](/20-langgraph/) · [LangGraph](/20-langgraph/langgraph/) · **Streaming & Observability**

---

## Overview

Streaming and observability in LangGraph provide real-time visibility into agent execution as it happens. LangGraph supports multiple streaming modes: stream_mode="updates" (state changes per node), stream_mode="values" (full state after each node), stream_mode="messages" (LLM tokens as they're generated), and stream_mode="debug" (detailed execution traces).

Streaming enables responsive UIs that show agent progress node-by-node and token-by-token, rather than waiting for the entire graph to complete. Observability integrations with LangSmith (LangChain's tracing platform) automatically trace every node execution, LLM call, and tool invocation with timing, inputs, outputs, and error details.

Production agent systems require observability to debug failures, monitor latency, track costs, and evaluate quality. LangGraph's streaming API and LangSmith integration provide this out of the box, while also supporting custom callbacks and event handlers for integration with Datadog, OpenTelemetry, and other monitoring platforms.



## Key Concepts

- **stream_mode="updates"**: Streaming partial state updates as each node completes
- **stream_mode="values"**: Streaming full graph state after each node execution
- **stream_mode="messages"**: Streaming LLM tokens as they're generated within nodes
- **stream_mode="debug"**: Detailed execution traces with node inputs, outputs, and timing
- **LangSmith integration**: Automatic tracing of all node executions, LLM calls, and tool invocations
- **Custom callbacks**: RunnableConfig callbacks for integrating with Datadog, OpenTelemetry, or custom logging
- **Real-time UI updates**: Streaming enables progressive display of agent reasoning and results
- **Cost and latency tracking**: Per-node timing and token usage for performance optimization


