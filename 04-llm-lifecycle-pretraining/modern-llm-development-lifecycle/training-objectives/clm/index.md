---
title: CLM
layout: default
---

# CLM

[Home](/) · [Module 04](/04-llm-lifecycle-pretraining/) · [Modern LLM Development Lifecycle](/04-llm-lifecycle-pretraining/modern-llm-development-lifecycle/) · **CLM**

---

## Overview

**Causal Language Modeling (CLM)** is the dominant pre-training objective for modern LLMs. The model receives a sequence of tokens and predicts each token given all preceding tokens: `P(x_t | x_1, ..., x_{t-1})`. A causal (upper-triangular) attention mask ensures no token can attend to future positions, making the model autoregressive.

CLM is trained by maximizing the log-likelihood of each token in the training corpus. For a sequence of length `T`, the loss is the sum of cross-entropy losses at each position. This simple objective, applied at scale (trillions of tokens), produces models with emergent capabilities including reasoning, coding, and multilingual understanding.

Every major open-weight LLM-GPT-3/4, LLaMA, Mistral, Qwen, Gemma-uses CLM pre-training with decoder-only architectures. The objective's simplicity and scalability make it the foundation of the current LLM paradigm.

## Code Example

```python
# Causal Language Modeling - predict next token
from transformers import AutoModelForCausalLM, Trainer, TrainingArguments

model = AutoModelForCausalLM.from_pretrained("gpt2")
# Labels = input_ids shifted; model predicts token t given tokens 0..t-1
trainer = Trainer(model=model, args=TrainingArguments(output_dir="./clm"), train_dataset=dataset)
```

## Key Concepts

- **Next-token prediction** - `P(x_t | x_{<t})`; model predicts each token from its left context only
- **Causal attention mask** - Upper-triangular mask prevents attending to future tokens during training
- **Cross-entropy loss** - `-log P(x_t | x_{<t})` averaged over all token positions in the batch
- **Autoregressive property** - Training matches inference: model never sees future tokens in either phase
- **Decoder-only architecture** - CLM naturally pairs with decoder-only transformers (GPT, LLaMA)
- **Emergent capabilities** - Scale CLM training and capabilities like reasoning emerge without explicit supervision
- **Label creation** - Labels are input token IDs shifted right by one; no manual annotation needed
- **Fine-tuning compatibility** - SFT, RLHF, and DPO all build on CLM-trained base models

## Interview Questions

**Q: What is Causal Language Modeling and why is it the dominant pre-training objective?**
A: CLM trains the model to predict each token given all preceding tokens: P(x_t | x_1, ..., x_{t-1}). A causal attention mask prevents attending to future positions. It's dominant because it's simple, scales to trillions of tokens without manual labels, naturally pairs with decoder-only architectures, and produces emergent capabilities like reasoning and coding at scale.

**Q: How does CLM differ from masked language modeling (MLM)?**
A: CLM predicts the next token autoregressively with a causal mask—training matches inference for generation. MLM (used by BERT) randomly masks tokens and predicts them bidirectionally, which is great for understanding tasks but doesn't directly train generation. CLM is for generative models; MLM is for encoder-only understanding models.

**Q: Why does the causal mask matter during both training and inference?**
A: During training, the causal mask ensures the model never sees future tokens, matching the autoregressive generation process at inference. Without it, the model learns to depend on information it won't have when generating. This train-test consistency is why CLM-trained models generate coherently—they've never cheated by peeking ahead.

**Q: How are labels created for CLM training?**
A: Labels are simply the input token IDs shifted right by one position. No manual annotation is needed—the next token in the text is the label. The loss is cross-entropy averaged over all token positions in the batch. This self-supervised setup is what makes CLM scalable to web-scale corpora.

