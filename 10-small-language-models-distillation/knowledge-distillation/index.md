---
title: Knowledge Distillation
layout: default
---

# Knowledge Distillation

[Home](/) · [Module 10](/10-small-language-models-distillation/) · [Knowledge Distillation](/10-small-language-models-distillation/knowledge-distillation/)

---

## Overview

Knowledge distillation compresses a large teacher model's behavior into a smaller student by training on soft probability distributions rather than hard labels. The student learns the teacher's uncertainty structure, often outperforming training on ground truth alone.

Distillation is the primary technique for building deployable models that retain teacher-level quality at a fraction of the size.

## Key Concepts

- Explain the student-teacher paradigm and when distillation outperforms direct training
- Define what constitutes transferable knowledge: logits, attention maps, intermediate representations
- Compare hard-label supervision against soft-label distillation with temperature scaling
- Derive the KL divergence loss for matching teacher and student output distributions
- Apply attention transfer to distill structural knowledge from teacher attention patterns
- Build end-to-end distillation pipelines with data generation, training, and evaluation
- Evaluate student model quality relative to teacher and independently trained baselines

## Topics

- [The Student-Teacher Paradigm](./student-teacher-paradigm/)
- [The Core Problem - What Is Knowledge?](./what-is-knowledge/)
- [Hard Labels vs Soft Labels](./hard-labels-vs-soft-labels/)
- [Temperature Scaling](./temperature-scaling/)
- [The KL Divergence Loss](./kl-divergence-loss/)
- [Attention Transfer](./attention-transfer/)
- [Building a Distillation Pipeline](./distillation-pipeline/)
