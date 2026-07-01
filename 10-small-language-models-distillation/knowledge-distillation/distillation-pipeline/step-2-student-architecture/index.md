---
title: "Step 2: Student Architecture Design"
layout: default
---

# Step 2: Student Architecture Design

[Home](/) · [Module 10](/10-small-language-models-distillation/) · [Knowledge Distillation](/10-small-language-models-distillation/knowledge-distillation/) · **Step 2: Student Architecture Design**

---

## Overview

Step 2 of a distillation pipeline selects and configures the student architecture-the compact model that will absorb teacher knowledge. Choices include starting from an existing pre-trained base (most common), designing a custom smaller architecture, or selecting a model family aligned with deployment hardware.

Key parameters are parameter count, layer depth, hidden dimension, attention head count, context length, and vocabulary. The student must be large enough to absorb target knowledge but small enough to meet latency and memory constraints. Starting from a pre-trained base (rather than random init) gives the student linguistic foundations so distillation focuses on capability transfer rather than learning language from scratch.

Architecture alignment with the teacher enables advanced distillation (hidden state matching, attention transfer) but is not required-response-only distillation works across heterogeneous architectures. Grouped-query attention, sliding window attention, and other efficiency features should be chosen with deployment target in mind.

Hardware profiling early prevents discovering at Step 3 that the chosen student exceeds device memory even at 4-bit quantization.

## Key Concepts

- **Parameter budget**: Set maximum size from deployment latency and memory requirements.
- **Pre-trained base**: Start from public checkpoint (Llama, Phi, Gemma) rather than random initialization.
- **Architecture family**: Match or differ from teacher depending on distillation technique planned.
- **Context length**: Must accommodate longest expected input plus output during deployment.
- **Efficiency features**: GQA, SWA, and other optimizations reduce inference cost at small scale.
- **Vocabulary alignment**: Shared tokenizer with teacher simplifies logit-level distillation.
- **Hardware profiling**: Verify student fits target device at planned quantization level before training.
- **Capacity estimation**: Pilot distillation runs reveal whether student size can absorb teacher knowledge.

