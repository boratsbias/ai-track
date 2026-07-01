---
title: Callbacks
layout: default
---

# Callbacks

[Home](/) · [Module 15](/15-langchain-rag/) · [Production, Observability & Security](/15-langchain-rag/production-observability-security/) · **Callbacks**

---

## Overview

Callbacks in LangChain provide hooks into the execution lifecycle of chains, models, retrievers, and tools, enabling logging, monitoring, streaming UI updates, and custom instrumentation without modifying core chain logic. Every Runnable accepts callback handlers that fire events at key execution points.

The callback system defines events for chain start/end, LLM start/end/token, retriever start/end, tool start/end, and error events. Custom handlers extend `BaseCallbackHandler` and override methods for the events they care about. Multiple handlers can run simultaneously-a logging handler, a streaming handler, and a metrics handler on the same chain.

Built-in handlers include `StreamingStdOutCallbackHandler` (prints tokens to stdout), `ConsoleCallbackHandler` (structured console logging), and LangSmith's automatic tracing (enabled via environment variables). For production, custom callbacks typically capture latency per step, token counts, retrieval results, and error rates.

Callbacks propagate through LCEL chains automatically: when a chain invokes a model, the model's callbacks include handlers passed to the chain. The `config={"callbacks": [handler]}` parameter on `invoke()` and `stream()` attaches handlers at runtime. Async handlers (`AsyncCallbackHandler`) support non-blocking instrumentation.

## Key Concepts

- **BaseCallbackHandler**: Base class with methods for chain, LLM, retriever, and tool lifecycle events
- **Event types**: on_chain_start/end, on_llm_start/end/new_token, on_retriever_start/end, on_tool_start/end
- **Runtime attachment**: Pass handlers via config: `chain.invoke(input, config={"callbacks": [handler]})`
- **StreamingStdOutCallbackHandler**: Built-in handler printing LLM tokens to stdout in real time
- **Multiple handlers**: Attach logging, metrics, and streaming handlers simultaneously
- **Callback propagation**: Handlers passed to parent chain propagate to all child runnables
- **Custom metrics**: Capture latency, token counts, and retrieval stats in custom handler methods
- **LangSmith integration**: Automatic tracing when LANGCHAIN_TRACING_V2=true; no custom handler needed

