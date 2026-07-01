---
title: Loss Masking
layout: default
---

# Loss Masking

[Home](/) · [Module 05](/05-data-preparation-synthetic-data/) · [Data Preparation for Fine-Tuning](/05-data-preparation-synthetic-data/data-preparation-for-fine-tuning/) · **Loss Masking**

---

## Overview

Loss masking controls which tokens contribute to the training objective during supervised fine-tuning. In chat and instruction tuning, you typically mask prompt tokens (system and user messages) and compute cross-entropy loss only on assistant response tokens.

Without correct loss masking, the model wastes capacity learning to predict user inputs and system prompts-tokens it will never need to generate at inference time. This dilutes the gradient signal for the actual task of producing helpful completions.

Implementation varies by framework: TRL's `DataCollatorForCompletionOnlyLM`, Axolotl's `train_on_inputs` flag, and LLaMA-Factory's template-aware masking all solve the same problem with different APIs. The underlying principle is universal.

## Key Concepts

- **Prompt vs completion** - only completion tokens should have `labels != -100`
- **Labels tensor** - PyTorch convention: `-100` ignores token in CrossEntropyLoss
- **Template-aware masking** - identify assistant spans after chat template rendering
- **Response template** - some collators match delimiter strings to locate assistant start
- **Train on inputs flag** - when True, all tokens receive loss (usually undesirable for chat)
- **Multi-turn masking** - mask loss on all assistant turns or only the final turn (configurable)
- **Completion-only collator** - TRL utility that masks everything before response template
- **Verification** - inspect a batch's labels tensor to confirm masking boundaries

## Subtopics

- [Why Loss Masking Matters](./why-it-matters/)
- [What Breaks Without Loss Masking](./what-breaks-without-it/)

