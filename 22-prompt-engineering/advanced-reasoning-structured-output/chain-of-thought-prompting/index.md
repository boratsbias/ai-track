---
title: Chain-of-Thought Prompting
layout: default
---

# Chain-of-Thought Prompting

[Home](/) · [Module 22](/22-prompt-engineering/) · [Advanced Reasoning & Structured Output](/22-prompt-engineering/advanced-reasoning-structured-output/) · **Chain-of-Thought Prompting**

---

## Overview

Chain-of-thought (CoT) prompting encourages the model to show intermediate reasoning steps before producing a final answer. This dramatically improves performance on math, logic, multi-step reasoning, and complex decision tasks.

CoT can be zero-shot ("think step by step") or few-shot (examples include reasoning traces). The model's explicit reasoning chain makes outputs more debuggable and often more accurate, at the cost of additional output tokens.

For production, consider whether to expose the reasoning chain to users or extract only the final answer. Some models support hidden reasoning (extended thinking) that doesn't appear in the user-visible response.

## Code Example

```python
prompt = """Solve step by step.

Question: A store sells apples for $2 each. If I buy 3 apples
and pay with a $10 bill, how much change do I get?

Let's think step by step:
1. Cost of 3 apples = 3 x $2 = $6
2. Change = $10 - $6 = $4
Answer: $4"""
```

## Key Concepts

- Explicit intermediate reasoning before final answer
- Dramatically improves math, logic, and multi-step tasks
- Zero-shot CoT: "think step by step" trigger phrase
- Few-shot CoT: examples include reasoning traces
- Increases output token usage and latency
- Reasoning chain aids debugging and verification
- Hidden/extended thinking modes in some models

## Interview Questions

**Q: What is chain-of-thought prompting and why does it help?**
A: CoT encourages the model to show intermediate reasoning steps before giving a final answer. Explicit step-by-step reasoning dramatically improves accuracy on math, logic, and multi-step tasks because the model works through the problem rather than jumping to a conclusion.

**Q: What's the difference between zero-shot and few-shot CoT?**
A: Zero-shot CoT uses a trigger phrase like "think step by step" without examples—the model generates its own reasoning format. Few-shot CoT includes examples where both the reasoning trace and final answer are shown, which gives stronger control over reasoning style and output structure.

**Q: What are the trade-offs of using CoT in production?**
A: CoT increases output tokens and latency because the model generates a full reasoning chain. You also need to decide whether to expose that chain to users or strip it and return only the final answer. Some models offer hidden extended thinking that keeps reasoning internal.

**Q: When would you not use chain-of-thought?**
A: Skip it for simple lookups, classification with clear labels, or tasks where latency and token cost matter more than reasoning depth. CoT adds the most value when the task requires multi-step logic that benefits from explicit intermediate steps.


