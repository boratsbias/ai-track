---
title: State Management
layout: default
---

# State Management

[Home](/) · [Module 20](/20-langgraph/) · [LangGraph](/20-langgraph/langgraph/) · **State Management**

---

## Overview

State management in LangGraph defines how data flows through and accumulates in the graph. State is declared as a TypedDict or Pydantic BaseModel with typed fields. Each node receives the current state and returns a partial update-a dictionary with only the fields it modifies. LangGraph merges partial updates into the full state using reducers.

Reducers control how state updates merge when multiple nodes write to the same field or when parallel branches produce updates. The default reducer replaces the field value, but custom reducers can append to lists (operator.add), merge dictionaries, or implement custom logic. The Annotated type syntax (Annotated[list, operator.add]) declares reducer behavior inline in the state schema.

Proper state design is critical for agent reliability. State should contain everything needed for decision-making (messages, tool results, metadata) without carrying unnecessary data that bloats LLM context windows. Separate state fields for LLM-facing data (messages) and internal metadata (step count, flags) keep concerns clean.



## Code Example

```python
from langgraph.checkpoint.memory import MemorySaver

checkpointer = MemorySaver()
app = graph.compile(checkpointer=checkpointer)

config = {"configurable": {"thread_id": "user-123"}}
app.invoke({"messages": [("user", "Hello")]}, config)
# Resume same conversation thread on next invoke
app.invoke({"messages": [("user", "What did I just say?")]}, config)
```

## Key Concepts

- **TypedDict / Pydantic state schema**: Declaring typed state fields that flow through the graph
- **Partial state updates**: Nodes return only the fields they modify; LangGraph merges into full state
- **Reducers**: Functions controlling how concurrent or sequential updates merge (replace, append, merge)
- **Annotated reducers**: Annotated[list, operator.add] for append-only list fields updated by multiple nodes
- **Messages state**: Most agent graphs use a messages field (list of chat messages) as primary state
- **State channels**: Each state field is a "channel" with its own reducer and update semantics
- **Private vs. shared state**: Separating LLM-facing state (messages) from internal metadata (step count, flags)
- **State size management**: Trimming message history and metadata to prevent unbounded state growth

## Interview Questions

**Q: How does state flow through a LangGraph graph?**
A: Each node receives the current state and returns a partial update—only the fields it changed. LangGraph merges those partial updates into the full state using reducers defined per field. Nodes never mutate shared state directly; the merge step keeps updates predictable.

**Q: What are reducers and when do you need custom ones?**
A: Reducers control how updates combine when multiple nodes write the same field or parallel branches produce concurrent updates. The default replaces the value, but list fields often need `Annotated[list, operator.add]` to append messages rather than overwrite them. Custom reducers handle merge logic for dictionaries or counters.

**Q: How should you separate LLM-facing state from internal metadata?**
A: Keep messages and other content the model needs in dedicated fields, and put step counts, flags, and routing metadata in separate fields that never get sent to the LLM. That separation prevents internal bookkeeping from bloating the context window or confusing the model.

**Q: Why is state size management important in long-running agents?**
A: Message history and tool results accumulate with every turn, eventually exceeding context limits and increasing cost. Trimming old turns, summarizing history, or pruning stale tool results keeps state bounded while preserving what the agent still needs for decisions.


