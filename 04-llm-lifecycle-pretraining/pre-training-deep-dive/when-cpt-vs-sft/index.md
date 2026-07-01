---
title: When CPT is needed vs jumping straight to SFT
layout: default
---

# When CPT is needed vs jumping straight to SFT

[Home](/) · [Module 04](/04-llm-lifecycle-pretraining/) · [Pre-Training Deep Dive](/04-llm-lifecycle-pretraining/pre-training-deep-dive/) · **When CPT is needed vs jumping straight to SFT**

---

## Overview

Choosing between **Continued Pre-Training (CPT)** and **Supervised Fine-Tuning (SFT)** depends on what gap you're trying to fill. CPT addresses **knowledge gaps**-when the model lacks domain-specific facts, terminology, or patterns. SFT addresses **behavior gaps**-when the model needs to learn task formats, instruction following, or output styles.

Use CPT when: the domain is specialized and underrepresented in pre-training data (medical, legal, internal docs), you have large amounts of unlabeled domain text, and the task requires factual accuracy in the domain. Use SFT when: the model already has sufficient domain knowledge, you have labeled input-output examples, and the task is about format/behavior (classification, extraction, structured output).

In practice, the best results often come from **both**: CPT first to inject domain knowledge, then SFT to teach task-specific behavior. Skipping CPT when knowledge is lacking means SFT must compensate by memorizing facts from limited labeled examples-a fragile approach.

## Key Concepts

- **CPT for knowledge** - Unlabeled domain text + CLM objective → model learns domain facts and patterns
- **SFT for behavior** - Labeled input-output pairs → model learns task format and instruction following
- **Knowledge gap test** - Ask the base model domain questions; poor answers indicate CPT is needed
- **Behavior gap test** - Ask the model to perform the task; wrong format/style indicates SFT is needed
- **CPT then SFT pipeline** - Standard best practice: CPT on domain corpus, then SFT on labeled task data
- **SFT-only shortcut** - Works when domain is well-represented in pre-training and task is format-focused
- **Data requirements** - CPT: 1–10B unlabeled tokens; SFT: 1K–100K labeled examples
- **Cost comparison** - CPT is more compute-intensive but addresses fundamental knowledge gaps SFT cannot

