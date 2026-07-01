---
title: The Foundation
layout: default
---

# The Foundation

[Home](/) · [Module 09](/09-reasoning-models/) · [Reasoning Models](/09-reasoning-models/reasoning-models/) · **The Foundation**

---

## Overview

The foundation of chain-of-thought reasoning lies in decomposing a problem into smaller, sequentially dependent sub-problems that a language model can solve with local correctness. Each step should follow logically from the previous one, reducing the need for a single giant leap of inference across many constraints.

Early CoT research showed that large models possess latent multi-step reasoning ability unlocked by appropriate prompting. Smaller models often fail zero-shot CoT unless fine-tuned on exemplars, suggesting that explicit step generation is a learned skill tied to scale and training data-not an automatic property of autoregression.

The foundation also includes understanding when CoT helps: tasks with clear intermediate structure (math word problems, multi-hop QA) benefit most; tasks requiring retrieval of isolated facts may not. CoT quality depends on faithful step-by-step logic rather than post-hoc rationalization after guessing an answer.

Building on this foundation, modern reasoning pipelines collect, filter, and train on high-quality reasoning traces-often from human annotators, stronger models, or RL rollouts-to instill reliable decomposition habits.

## Key Concepts

- **Problem decomposition**: Breaking questions into sub-goals (parse → plan → compute → verify).
- **Working memory externalization**: Writing intermediate values prevents silent arithmetic errors.
- **Step validity**: Each line should be checkable; invalid steps propagate errors downstream.
- **Scale dependence**: CoT prompting is far more effective on models above a certain capability threshold.
- **Supervision sources**: Human rationales, teacher model outputs, and RL-discovered traces all seed CoT.
- **Format consistency**: Stable delimiters and answer markers simplify parsing and reward assignment.
- **Failure modes**: Models may produce plausible-sounding but incorrect intermediate steps (unfaithful CoT).

