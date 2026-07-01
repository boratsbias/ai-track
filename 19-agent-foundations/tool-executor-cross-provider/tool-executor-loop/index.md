---
title: Building a Tool Executor Loop from Scratch
layout: default
---

# Building a Tool Executor Loop from Scratch

[Home](/) · [Module 19](/19-agent-foundations/) · [Tool Executor Loop & Cross-Provider Support](/19-agent-foundations/tool-executor-cross-provider/) · **Building a Tool Executor Loop from Scratch**

---

## Overview

The tool executor loop is the runtime engine that drives agent behavior: send messages and tools to the LLM, check if the response contains tool calls, execute them, append results to the conversation, and repeat until the LLM produces a final answer. This loop is the core execution pattern shared by all LLM agents regardless of framework.

A robust tool executor handles validation failures (retry with error feedback), execution errors (return error messages to the LLM), timeouts (prevent hung tools from blocking the agent), parallel execution (run independent tool calls concurrently), and iteration limits (prevent infinite loops). The executor is application code-you own the loop, not the LLM provider.

Frameworks like LangGraph, Instructor, and custom implementations wrap this loop with state management, observability, and error recovery. Understanding the raw loop is essential before adopting frameworks, because every framework implements this same pattern with different abstractions.



## Code Example

```python
messages = [{"role": "user", "content": "What's the weather in NYC?"}]

while True:
    response = client.chat.completions.create(model="gpt-4o", messages=messages, tools=tools)
    msg = response.choices[0].message
    messages.append(msg)

    if not msg.tool_calls:
        break

    for call in msg.tool_calls:
        result = execute_tool(call.function.name, json.loads(call.function.arguments))
        messages.append({"role": "tool", "tool_call_id": call.id, "content": result})
```

## Key Concepts

- **Core loop pattern**: messages + tools → LLM → tool calls? → execute → append results → repeat
- **Iteration limit**: Maximum number of tool call rounds to prevent infinite loops (typically 5–25)
- **Validation before execution**: Parsing and validating tool call parameters before running tools
- **Error feedback loop**: Returning validation and execution errors to the LLM for self-correction
- **Parallel tool execution**: Running multiple independent tool calls concurrently within one loop iteration
- **Timeout handling**: Per-tool and per-loop timeouts to prevent hung agents
- **Conversation history management**: Appending tool calls and results to the message list each iteration
- **Termination detection**: Loop exits when LLM response contains no tool calls (final answer)

## Interview Questions

**Q: What is the core pattern of a tool executor loop?**
A: Send messages and tool definitions to the LLM, check whether the response contains tool calls, execute any calls, append results back to the conversation, and repeat. The loop exits when the model returns a final answer with no tool calls. Every agent framework implements this same pattern with different abstractions.

**Q: Why do you need an iteration limit?**
A: Models can get stuck calling tools repeatedly without converging on an answer. A cap—typically five to twenty-five rounds—prevents runaway token spend and hung agents. When the limit is hit, you fail gracefully or return partial results rather than looping forever.

**Q: How should the executor handle tool execution errors?**
A: Return structured error messages as tool results so the LLM can read what went wrong and retry with corrected parameters. The same applies to validation failures—feed them back into the conversation rather than silently dropping the call. That error feedback loop is what makes agents self-correcting.

**Q: When should you run tool calls in parallel within one iteration?**
A: When the LLM requests multiple independent calls in a single response—like fetching weather for three cities—execute them concurrently to reduce latency. Dependent calls where one result feeds the next should still run sequentially across loop iterations.


