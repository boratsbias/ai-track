---
title: MLM
layout: default
---

# MLM

[Home](/) · [Module 04](/04-llm-lifecycle-pretraining/) · [Modern LLM Development Lifecycle](/04-llm-lifecycle-pretraining/modern-llm-development-lifecycle/) · **MLM**

---

## Overview

**Masked Language Modeling (MLM)**, introduced by BERT, trains the model to predict randomly masked tokens using **bidirectional context**-both left and right surrounding tokens are visible. Typically 15% of tokens are masked: 80% replaced with `[MASK]`, 10% with random tokens, and 10% kept unchanged.

MLM produces rich contextual representations ideal for understanding tasks but cannot generate text autoregressically, because the `[MASK]` tokens used during training don't exist at inference time. This is why MLM is paired with encoder-only architectures (BERT, RoBERTa, DeBERTa) used for classification, NER, and embedding tasks.

MLM remains important for understanding encoder models and for hybrid approaches. Some modern models use MLM variants during pre-training (ELECTRA's replaced token detection) or combine MLM with CLM in multi-task setups.

## Key Concepts

- **Random token masking** - 15% of tokens masked; model predicts original token from bidirectional context
- **Bidirectional attention** - No causal mask; each token attends to all other tokens in the sequence
- **`[MASK]` token** - Special token replacing masked positions; only used during training, not inference
- **80/10/10 rule** - 80% masked with `[MASK]`, 10% random token, 10% unchanged (prevents `[MASK]` overfitting)
- **Encoder-only pairing** - MLM naturally pairs with encoder-only transformers (BERT architecture)
- **Not generative** - Cannot produce text autoregressively; designed for understanding and encoding
- **Downstream fine-tuning** - Add classification head on `[CLS]` or token representations for task-specific use
- **ELECTRA variant** - Replaced Token Detection: more compute-efficient alternative to MLM pretraining

