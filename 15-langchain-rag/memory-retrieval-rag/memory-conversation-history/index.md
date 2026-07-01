---
title: "Memory & Conversation History"
layout: default
---

# Memory & Conversation History

[Home](/) · [Module 15](/15-langchain-rag/) · [Memory, Retrieval & RAG](/15-langchain-rag/memory-retrieval-rag/) · **Memory & Conversation History**

---

## Overview

Memory in LangChain enables chains and agents to maintain context across multiple turns of conversation. Without memory, each invocation is stateless-the model sees only the current input. With memory, prior messages, retrieved documents, and intermediate results persist across calls, enabling coherent multi-turn interactions.

LangChain provides several memory types suited to different use cases. `ConversationBufferMemory` stores the full message history, simple but unbounded in growth. `ConversationBufferWindowMemory` keeps only the last k exchanges. `ConversationSummaryMemory` uses an LLM to summarize older messages, preserving context within token limits. `ConversationTokenBufferMemory` trims history when a token threshold is exceeded.

In modern LangChain (2025+), memory is increasingly managed through LangGraph's checkpointing system rather than chain-level memory classes. LangGraph persists full graph state-including message history-across invocations using checkpointers (in-memory, SQLite, PostgreSQL). This approach is more flexible and supports complex agent workflows with branching and human-in-the-loop.

For RAG applications, memory raises important design questions: should retrieved documents persist across turns? Should the system re-retrieve on each message or cache prior results? Conversation-aware RAG often re-retrieves with the full conversation context reformulated as a standalone query.

## Key Concepts

- **ConversationBufferMemory**: Stores complete message history; returns all prior messages on each invoke
- **ConversationSummaryMemory**: LLM summarizes older turns; keeps recent messages verbatim
- **ConversationBufferWindowMemory**: Retains only the last k message pairs; fixed memory footprint
- **MessagesPlaceholder**: Prompt template slot filled with conversation history at runtime
- **LangGraph checkpointers**: Persist full agent state (messages, retrieved docs, tool results) across turns
- **Thread ID**: Unique identifier per conversation; checkpointer loads/saves state by thread
- **Context window management**: Memory strategies prevent exceeding model context limits
- **RAG memory design**: Re-retrieve on each turn vs. cache; conversation-aware query reformulation

