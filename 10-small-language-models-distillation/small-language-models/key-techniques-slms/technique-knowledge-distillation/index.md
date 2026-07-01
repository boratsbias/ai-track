---
title: Knowledge Distillation
layout: default
---

# Knowledge Distillation

[Home](/) · [Module 10](/10-small-language-models-distillation/) · [Small Language Models](/10-small-language-models-distillation/small-language-models/) · **Knowledge Distillation**

---

## Overview

Knowledge distillation for SLMs trains a smaller student model to mimic a larger teacher's outputs and internal representations. For language models, this typically means generating responses from a frontier teacher on diverse prompts, then supervised fine-tuning the student on those pairs-or matching the teacher's token-level probability distributions via KL divergence loss.

Distillation is often the highest-leverage technique for SLM quality: a 1B student trained on outputs from a 70B teacher can outperform a 1B model trained only on raw web text, because the teacher encodes reasoning, formatting, and factual patterns in its responses. Reasoning distillation extends this by preserving chain-of-thought traces, not just final answers.

The technique appears in both Module 10's SLM context and Module 09's reasoning context-the underlying student-teacher paradigm is identical, though objectives differ (general capability vs procedural reasoning). Distillation data quality, prompt diversity, and filtering incorrect teacher outputs are the main success factors.

Distillation does not violate the student's capacity ceiling-it transfers what the student can absorb. Architectural mismatches between teacher and student may require output-only distillation rather than hidden-state matching.

## Key Concepts

- **Response distillation**: SFT on teacher-generated text is the simplest and most common SLM approach.
- **Logit distillation**: KL divergence on token distributions transfers richer signal than hard labels alone.
- **Data generation at scale**: Teachers produce millions of synthetic instruction-response pairs.
- **Filtering**: Remove incorrect, toxic, or low-quality teacher outputs before student training.
- **Reasoning trace transfer**: Include chain-of-thought in distillation data for reasoning-capable SLMs.
- **Capacity limit**: Students cannot learn patterns requiring more parameters than they possess.
- **Multi-teacher ensembles**: Combining outputs from several teachers improves distillation diversity.
- **Iterative distillation**: Successive rounds of teacher upgrade and re-distillation lift student ceilings.

