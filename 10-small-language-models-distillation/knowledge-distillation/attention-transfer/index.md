---
title: Attention Transfer
layout: default
---

# Attention Transfer

[Home](/) · [Module 10](/10-small-language-models-distillation/) · [Knowledge Distillation](/10-small-language-models-distillation/knowledge-distillation/) · **Attention Transfer**

---

## Overview

Attention transfer distills structural knowledge from a teacher's attention maps into a student, teaching the student where to focus when processing inputs. Attention patterns encode relational information-which tokens attend to which-often reflecting syntactic structure, coreference, and task-relevant input regions.

Zagoruyko and Komodakis introduced attention transfer for CNNs; the idea extends to transformers where multi-head attention maps are high-dimensional. Student loss adds a term matching student attention matrices to teacher attention matrices at corresponding layers, typically using L2 distance after normalization.

For language model distillation, attention transfer is less common than output-level distillation because layer alignment between different-sized architectures is non-trivial-teacher and student may have different layer counts and head counts. When architectures align (same family, different width), attention transfer can improve student performance beyond logit matching alone.

Feature-based distillation (matching hidden states) often substitutes for attention transfer in LLM pipelines where attention map alignment is impractical across heterogeneous teacher-student pairs.

## Key Concepts

- **Attention maps**: Softmax-weighted query-key products showing token-to-token focus patterns.
- **Structural knowledge**: Attention encodes which input parts the model deems relevant to each output.
- **Layer alignment**: Teacher and student layers must correspond for meaningful attention matching.
- **Multi-head complexity**: Multiple attention heads per layer require per-head or aggregated transfer losses.
- **L2 matching loss**: Minimize distance between normalized teacher and student attention matrices.
- **Architecture constraint**: Works best when teacher and student share similar transformer topology.
- **Feature distillation alternative**: Hidden state matching when attention alignment is infeasible.
- **Diminishing returns**: Output-level distillation often sufficient; attention transfer adds incremental gains.

