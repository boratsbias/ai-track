---
title: Training objectives recap
layout: default
---

# Training objectives recap

[Home](/) · [Module 04](/04-llm-lifecycle-pretraining/) · [Modern LLM Development Lifecycle](/04-llm-lifecycle-pretraining/modern-llm-development-lifecycle/) · **Training objectives recap**

---

## Overview

The **training objective** defines what a language model learns during pre-training by specifying the prediction target and loss function. Different objectives produce models with different capabilities: Causal Language Modeling (CLM) enables generation, Masked Language Modeling (MLM) enables bidirectional understanding, and Prefix-LM combines both for flexible conditioning.

The choice of training objective is the single most important architectural decision after model size. It determines whether the resulting model can generate text (CLM), understand context bidirectionally (MLM), or both (Prefix-LM). Modern LLMs overwhelmingly use CLM, but understanding all three objectives is essential for choosing the right base model and fine-tuning approach.

Each objective defines which tokens the model can attend to during training (causal mask vs bidirectional) and which tokens it must predict (next token vs masked token vs prefix-conditioned). These constraints directly map to downstream capabilities.

## Key Concepts

- **CLM (Causal Language Modeling)** - Predict next token; autoregressive; used by GPT, LLaMA, Mistral
- **MLM (Masked Language Modeling)** - Predict masked tokens bidirectionally; used by BERT, RoBERTa
- **Prefix-LM** - Bidirectional attention on prefix, causal on suffix; used by UL2, PaLM pretraining
- **Objective determines architecture** - CLM → decoder-only; MLM → encoder-only; Prefix-LM → flexible
- **Loss function** - Cross-entropy over vocabulary; computed only on target (predicted) tokens
- **Attention masking** - Each objective requires different attention patterns (causal, bidirectional, hybrid)
- **Downstream implications** - CLM models generate; MLM models classify/encode; Prefix-LM models do both
- **Modern dominance of CLM** - Decoder-only + CLM is the standard for LLMs due to generation capability

## Subtopics

- [CLM](./clm/)
- [MLM](./mlm/)
- [Prefix-LM](./prefix-lm/)

