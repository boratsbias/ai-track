---
title: The Student-Teacher Paradigm
layout: default
---

# The Student-Teacher Paradigm

[Home](/) · [Module 10](/10-small-language-models-distillation/) · [Knowledge Distillation](/10-small-language-models-distillation/knowledge-distillation/) · **The Student-Teacher Paradigm**

---

## Overview

Knowledge distillation, introduced by Hinton et al., compresses knowledge from a large "teacher" neural network into a smaller "student" by training the student to match the teacher's outputs-not just ground-truth labels. In language models, this paradigm enables frontier capabilities to reach deployable scale.

The student-teacher framework generalizes beyond classification: for LLMs, teachers generate text, provide token probability distributions, or expose intermediate representations that students learn to approximate. The student is always smaller or cheaper; the teacher is always more capable but impractical for target deployment.

Distillation differs from mere fine-tuning on teacher outputs because it explicitly leverages the teacher's soft predictions-probability mass on incorrect classes or tokens carries relational information ("this token is almost as likely as that one") that hard labels discard.

For SLMs, distillation is often the central training stage after initial pre-training, lifting a compact base model to near-teacher quality on targeted tasks without proportional parameter growth.

## Key Concepts

- **Teacher model**: Large, capable network providing supervision signal-often frozen during distillation.
- **Student model**: Smaller network trained to mimic teacher behavior within its capacity limits.
- **Soft targets**: Teacher probability distributions encode richer inter-class relationships than one-hot labels.
- **Dark knowledge**: Information in soft labels about similarity between outputs Hinton's original insight.
- **Response vs feature distillation**: Match outputs only, or also intermediate hidden states and attentions.
- **Offline distillation**: Generate teacher outputs once, then train student on stored data-simplest LLM workflow.
- **Online distillation**: Teacher runs during student training-flexible but computationally expensive.
- **Capacity mismatch**: Student cannot replicate all teacher behavior; prioritize critical tasks in data mix.

## Interview Questions

**Q: What is knowledge distillation and how does it differ from fine-tuning on teacher outputs?**
A: Knowledge distillation trains a smaller student model to match a larger teacher's soft probability distributions, not just hard ground-truth labels. The teacher's probability mass on incorrect tokens carries relational information—"this token is almost as likely as that one"—that hard labels discard. This "dark knowledge" in soft targets is Hinton's key insight and what makes distillation more effective than simply training on teacher-generated text.

**Q: What is the difference between offline and online distillation?**
A: Offline distillation generates teacher outputs once, stores them, and trains the student on that fixed dataset—simplest for LLM workflows. Online distillation runs the teacher during student training, which is more flexible but computationally expensive since the teacher forward pass happens every training step. Most production LLM distillation uses offline because teacher inference is costly at scale.

**Q: What is response distillation versus feature distillation?**
A: Response distillation matches only the teacher's output distributions or generated text—the most common approach for LLMs. Feature distillation also aligns intermediate hidden states and attention patterns between teacher and student layers. Feature distillation can transfer more knowledge but requires architectural compatibility and adds training complexity.

**Q: How do you handle capacity mismatch between teacher and student?**
A: A smaller student cannot replicate all teacher behavior, so you must prioritize critical tasks in your training data mix. Focus distillation data on the domains and capabilities that matter most for deployment rather than trying to match the teacher everywhere. Evaluating student performance against teacher on held-out tasks helps identify where capacity limits cause the biggest quality gaps.

