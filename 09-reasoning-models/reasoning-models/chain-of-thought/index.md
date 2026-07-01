---
title: Chain-of-Thought
layout: default
---

# Chain-of-Thought

[Home](/) · [Module 09](/09-reasoning-models/) · [Reasoning Models](/09-reasoning-models/reasoning-models/) · **Chain-of-Thought**

---

## Overview

Chain-of-thought (CoT) prompting asks a language model to explain its reasoning step by step before giving a final answer. Pioneered by Wei et al., the technique dramatically improved performance on arithmetic, commonsense, and symbolic reasoning tasks without changing model weights-simply by altering the prompt format.

CoT works because autoregressive models condition each token on prior context; intermediate steps provide a scaffold that reduces compounding errors. A model that writes intermediate calculations is effectively externalizing working memory, making partial computations visible and correctable.

Modern reasoning models bake CoT into training rather than relying on prompts alone. They learn to produce long internal monologues-sometimes wrapped in special tokens-where exploration, self-criticism, and verification happen before a concise user-facing answer.

CoT is not universally beneficial. For tasks where answers are obvious or speed matters, forcing verbose reasoning adds cost without gain. The art is matching reasoning depth to task difficulty and model capability.

## Key Concepts

- **Zero-shot CoT**: Adding phrases like "Let's think step by step" elicits reasoning without examples.
- **Few-shot CoT**: Demonstrations with worked solutions teach the desired reasoning format.
- **Automatic CoT**: Models or pipelines generate diverse reasoning chains to bootstrap training data.
- **Self-consistency**: Sampling multiple CoT paths and majority-voting final answers improves reliability.
- **Length-quality correlation**: Longer chains help hard problems but can include redundant or hallucinated steps.
- **Training integration**: SFT and RL on CoT data teach models to reason without prompt engineering.
- **Structured reasoning**: Some systems use outlines, code execution, or tool calls inside the chain.

## Subtopics

- [The Foundation](./cot-foundation/)

