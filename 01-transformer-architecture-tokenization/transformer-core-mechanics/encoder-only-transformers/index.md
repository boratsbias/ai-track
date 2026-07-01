---
title: Encoder-Only Transformers
layout: default
---

# Encoder-Only Transformers

[Home](/) · [Module 01](/01-transformer-architecture-tokenization/) · [Transformer Core Mechanics](/01-transformer-architecture-tokenization/transformer-core-mechanics/) · **Encoder-Only Transformers**

---

## Overview

Encoder-only transformers use bidirectional self-attention to build **deep contextual representations** of input text. Every token can attend to every other token in both directions, producing representations that encode full-sentence context. These models excel at understanding tasks: classification, named entity recognition, question answering, and semantic similarity.

BERT is the canonical encoder-only model. It is pretrained with **Masked Language Modeling (MLM)**-randomly masking 15% of tokens and training the model to predict them using bidirectional context. This produces representations where each token embedding captures information from the entire sentence.

Encoder-only models are not designed for open-ended generation because their bidirectional attention has no causal structure. Instead, a classification head or span prediction head is added on top for downstream tasks. DistilBERT, RoBERTa, and DeBERTa are popular encoder-only variants.

## Key Concepts

- **Bidirectional attention** - All tokens attend to all other tokens; no causal mask applied
- **BERT architecture** - Stacked encoder layers with MLM pretraining objective
- **Masked Language Modeling** - Pretraining task: predict randomly masked tokens using full context
- **Classification head** - `[CLS]` token or pooled representation fed to a linear layer for classification tasks
- **Token-level tasks** - NER, POS tagging use per-token representations with task-specific output heads
- **Fine-tuning paradigm** - Pretrain on large corpus, then fine-tune on labeled task data with small learning rate
- **Not generative** - Cannot produce text autoregressively; designed for understanding, not generation
- **Embedding quality** - Bidirectional context produces richer token representations than unidirectional models

