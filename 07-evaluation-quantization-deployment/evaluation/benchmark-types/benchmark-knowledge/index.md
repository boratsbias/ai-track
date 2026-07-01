---
title: Knowledge Benchmarks
layout: default
---

# Knowledge Benchmarks

[Home](/) · [Module 07](/07-evaluation-quantization-deployment/) · [Evaluation](/07-evaluation-quantization-deployment/evaluation/) · **Knowledge Benchmarks**

---

## Overview

Knowledge benchmarks evaluate whether a model retains and can apply factual information across academic disciplines, current events, and specialized domains. MMLU (Massive Multitask Language Understanding) is the standard, covering 57 subjects from STEM to humanities with multiple-choice questions.

Knowledge benchmarks are primarily multiple-choice format, making them cheap to run and easy to score automatically. However, they test recognition over generation and may not reflect real-world knowledge application in open-ended settings.

Fine-tuning can improve or degrade knowledge benchmark scores depending on training data composition. Monitor MMLU during fine-tuning to detect catastrophic forgetting of pre-trained knowledge.

## Key Concepts

- **MMLU** - 57 subjects, 14K multiple-choice questions; standard knowledge benchmark
- **MMLU-Pro** - harder variant with more answer choices and reasoning required
- **TriviaQA** - open-domain trivia questions with evidence documents
- **Natural Questions** - real Google search queries with Wikipedia answers
- **Multiple-choice format** - cheap to evaluate; log-prob or generation-based scoring
- **Catastrophic forgetting** - fine-tuning may reduce pre-trained knowledge scores
- **Contamination** - verify benchmark questions not present in training data
- **Domain knowledge** - specialized benchmarks like MedQA for medical knowledge

