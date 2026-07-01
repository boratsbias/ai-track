---
title: Pre-training vs Post-training - the two-phase view
layout: default
---

# Pre-training vs Post-training - the two-phase view

[Home](/) · [Module 04](/04-llm-lifecycle-pretraining/) · [Modern LLM Development Lifecycle](/04-llm-lifecycle-pretraining/modern-llm-development-lifecycle/) · **Pre-training vs Post-training - the two-phase view**

---

## Overview

The modern LLM development pipeline has two distinct phases: **pre-training** and **post-training**. Pre-training teaches the model general language understanding and generation by predicting tokens on massive unlabeled text corpora (trillions of tokens). Post-training adapts this general capability to be useful, safe, and aligned with human intent through supervised fine-tuning (SFT), reward modeling, and reinforcement learning (RLHF/DPO).

Pre-training is compute-intensive (millions of GPU-hours) but produces a "base model" that can complete text but doesn't follow instructions or refuse harmful requests. Post-training is relatively cheap (thousands of GPU-hours) but transforms the base model into a conversational assistant that follows prompts, adheres to safety guidelines, and produces helpful responses.

Understanding this split is critical for AI engineers: pre-training builds capability, post-training builds utility. Most application developers interact with post-trained models, but decisions about domain adaptation (continued pre-training vs fine-tuning) require understanding both phases.

## Key Concepts

- **Pre-training** - Unsupervised learning on massive text corpora; builds general language modeling capability
- **Post-training** - Supervised and reinforcement learning phases that make models useful and aligned
- **Base model** - Output of pre-training; strong at text completion but poor at following instructions
- **Instruct/chat model** - Output of post-training; follows prompts, refuses harmful requests, conversational
- **SFT (Supervised Fine-Tuning)** - Train on instruction-response pairs to teach instruction following
- **RLHF/DPO** - Reinforcement learning from human feedback or Direct Preference Optimization for alignment
- **Compute asymmetry** - Pre-training costs 100–1000× more compute than post-training
- **Capability vs alignment** - Pre-training adds knowledge/capability; post-training adds behavior control

## Interview Questions

**Q: What's the difference between pre-training and post-training?**
A: Pre-training teaches general language understanding by predicting tokens on massive unlabeled corpora—it builds capability but produces a base model that doesn't follow instructions. Post-training adapts that base model through SFT, reward modeling, and RLHF/DPO to make it useful, safe, and aligned. Pre-training costs 100–1000× more compute but post-training transforms behavior.

**Q: When would you do continued pre-training vs supervised fine-tuning?**
A: Continued pre-training on domain-specific corpora (medical, legal, code) adds knowledge and adapts the model's distribution to your domain—it requires significant compute and data. SFT teaches instruction following and task formatting on labeled examples—much cheaper and sufficient when the base model already has the knowledge. Use continued pre-training when domain knowledge is missing; SFT when you need behavior change.

**Q: What is a base model vs an instruct/chat model?**
A: A base model is the raw output of pre-training—strong at text completion but poor at following instructions, refusing harmful requests, or conversational formatting. An instruct model has been post-trained with SFT and alignment (RLHF/DPO) to follow prompts, be helpful, and adhere to safety guidelines. Most application developers interact with instruct models, not base models.

**Q: Why is the compute asymmetry between pre-training and post-training important for practitioners?**
A: Most AI engineers work with post-trained models and focus on fine-tuning, which costs thousands—not millions—of GPU hours. Understanding that pre-training builds capability while post-training builds utility helps you choose the right adaptation strategy. You can't easily add fundamental capabilities via SFT alone—that requires either a better base model or continued pre-training.

