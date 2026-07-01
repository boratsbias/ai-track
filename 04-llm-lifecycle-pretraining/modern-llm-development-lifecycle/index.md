---
title: Modern LLM Development Lifecycle
layout: default
---

# Modern LLM Development Lifecycle

[Home](/) · [Module 04](/04-llm-lifecycle-pretraining/) · [Modern LLM Development Lifecycle](/04-llm-lifecycle-pretraining/modern-llm-development-lifecycle/)

---

## Overview

Modern LLM development follows a two-phase mental model: pre-training builds general language understanding from raw text, and post-training (SFT + alignment) shapes behavior for useful, safe interaction. Base models from pre-training alone are powerful but not deployment-ready.

This section establishes the vocabulary and expectations for each lifecycle stage before diving into pre-training mechanics.

## Key Concepts

- Contrast pre-training and post-training goals, data, and outputs
- Explain what a base model contains after pre-training completes
- Articulate why base models fail at instruction following without post-training
- Compare CLM, MLM, and prefix-LM training objectives and their use cases
- Map training objectives to architecture choices (decoder-only vs encoder-only)
- Plan the transition from base model to instruction-tuned deployment

## Topics

- [Pre-training vs Post-training - the two-phase view](./pre-training-vs-post-training/)
- [What pre-training produces (base model)](./what-pre-training-produces/)
- [Why base models are not useful out of the box](./why-base-models-not-useful/)
- [Training objectives recap](./training-objectives/)
