---
title: Prefix-LM
layout: default
---

# Prefix-LM

[Home](/) · [Module 04](/04-llm-lifecycle-pretraining/) · [Modern LLM Development Lifecycle](/04-llm-lifecycle-pretraining/modern-llm-development-lifecycle/) · **Prefix-LM**

---

## Overview

**Prefix Language Modeling (Prefix-LM)** is a hybrid training objective where tokens in a **prefix** (prompt/context) use bidirectional attention, while tokens in the **suffix** (generation target) use causal attention. This allows the model to fully encode the prefix while generating the suffix autoregressively-combining understanding and generation in one architecture.

Prefix-LM is used by models like UL2, PaLM (during pretraining), and some instruction-tuned models. It is particularly suited for tasks where rich context encoding improves generation quality: summarization, question answering, and code generation from specifications.

The attention mask is the key mechanism: prefix tokens attend to all prefix tokens (bidirectional), suffix tokens attend to all prefix tokens plus previous suffix tokens (causal within suffix). This creates a natural fit for prompt-conditioned generation without requiring a separate encoder.

## Key Concepts

- **Hybrid attention mask** - Bidirectional within prefix; causal within suffix; suffix sees full prefix
- **Prefix-suffix split** - Input divided into context (prefix) and generation target (suffix) regions
- **Prompt conditioning** - Prefix acts as a rich prompt; model generates suffix conditioned on full prefix encoding
- **UL2 framework** - Uses Prefix-LM as one of multiple pretraining objectives in a mixture-of-denoisers setup
- **No separate encoder** - Single transformer stack handles both encoding and generation via attention masking
- **Training data format** - Natural text split at random points; prefix is context, suffix is continuation
- **Inference alignment** - At inference, user prompt maps to prefix; model generates suffix autoregressively
- **vs CLM** - CLM is a special case where prefix length = 0; Prefix-LM generalizes with explicit context encoding

