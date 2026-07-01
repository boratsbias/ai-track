---
title: Human-in-the-Loop
layout: default
---

# Human-in-the-Loop

[Home](/) · [Module 20](/20-langgraph/) · [LangGraph](/20-langgraph/langgraph/) · **Human-in-the-Loop**

---

## Overview

Human-in-the-loop (HITL) in LangGraph pauses graph execution at designated points to await human input before continuing. This is implemented via interrupt_before and interrupt_after parameters on graph.compile(), which halt execution before or after specified nodes. The graph state is checkpointed at the interrupt point, and execution resumes when the human provides input via graph.invoke() with updated state.

Common HITL patterns include: approving tool calls before execution (interrupt before tools node), reviewing LLM responses before delivery (interrupt after agent node), and collecting missing information from the user (interrupt at a dedicated input node). The LangGraph Platform and LangGraph Studio provide UI for reviewing and approving interrupted workflows.

HITL is essential for high-stakes agent applications-financial transactions, medical decisions, content publishing-where fully autonomous execution is unacceptable. LangGraph's checkpoint-based interrupts make HITL a first-class feature rather than a bolt-on.



## Key Concepts

- **interrupt_before / interrupt_after**: Compile parameters pausing execution before or after specified nodes
- **Checkpoint at interrupt**: Graph state saved at the interrupt point, enabling resume later
- **Resume with updated state**: Human modifies state (approves, edits, adds info) then invokes graph to continue
- **Tool approval pattern**: Interrupt before tools node; human reviews and approves/rejects tool calls
- **Response review pattern**: Interrupt after agent node; human edits LLM response before delivery
- **LangGraph Studio UI**: Visual interface for reviewing and approving interrupted workflows
- **Thread-based persistence**: Each conversation thread maintains its own checkpoint history
- **Conditional interrupts**: Combining interrupts with routing for dynamic HITL based on state (e.g., only high-value actions)

## Interview Questions

**Q: How does LangGraph implement human-in-the-loop pauses?**
A: You pass `interrupt_before` or `interrupt_after` node names to `graph.compile()`, which halts execution at those points and checkpoints state. A human reviews or edits the state, then invokes the graph again with the same thread ID to resume from where it stopped.

**Q: What is the tool approval pattern?**
A: Place an interrupt before the tools node so execution pauses after the LLM requests tool calls but before anything runs. A human reviews the proposed calls, approves or rejects them, optionally edits parameters, and then resumes the graph. This is essential for high-stakes actions like financial transactions.

**Q: Why is checkpointing critical for HITL workflows?**
A: Interrupts can last minutes or hours while a human reviews. Checkpointing persists the full graph state at the pause point so the agent resumes exactly where it left off without re-running prior steps or losing context. Thread-based persistence keeps each conversation's checkpoint history isolated.

**Q: When is human-in-the-loop non-negotiable in production agents?**
A: Any domain where fully autonomous execution is unacceptable—financial transactions, medical decisions, content publishing, or actions affecting external systems. HITL turns autonomous agents into supervised workflows without rebuilding the entire orchestration layer.


