---
title: Fine-tuning T5 with Custom Data
layout: default
---

# Fine-tuning T5 with Custom Data

[Home](/) · [Module 02](/02-fine-tuning-transformer-architectures/) · [Fine-Tuning Workflows](/02-fine-tuning-transformer-architectures/fine-tuning-workflows/) · **Fine-tuning T5 with Custom Data**

---

## Overview

Fine-tuning T5 (Text-to-Text Transfer Transformer) adapts Google's encoder-decoder model to specific tasks by framing them as text-to-text problems. Every task-classification, summarization, translation, QA-is cast as "input text → output text," allowing a single model architecture to handle diverse NLP tasks through fine-tuning alone.

The workflow uses `T5ForConditionalGeneration` with input-output text pairs. Inputs are prefixed with a task-specific prompt (e.g., `"summarize: "`, `"translate English to French: "`), and the model learns to generate the target text autoregressively. T5's SentencePiece tokenizer handles subword segmentation with a unified vocabulary for both encoder and decoder.

T5 fine-tuning requires paired (input, target) examples. The HuggingFace `Seq2SeqTrainer` handles the encoder-decoder training loop, including label shifting for the decoder and generation-based evaluation metrics like ROUGE for summarization tasks.

## Key Concepts

- **Text-to-text framework** - All tasks unified as input string → output string generation
- **`T5ForConditionalGeneration`** - HuggingFace encoder-decoder model with conditional generation head
- **Task prefixes** - Prepend task description to input (e.g., `"nli: premise: ... hypothesis: ..."`)
- **SentencePiece tokenizer** - Shared 32K subword vocabulary for encoder and decoder
- **`Seq2SeqTrainer`** - Specialized trainer handling encoder-decoder label creation and generation eval
- **Teacher forcing** - Decoder receives ground-truth target tokens during training for stable learning
- **Generation evaluation** - Use `model.generate()` with beam search for evaluation; compute ROUGE, BLEU, etc.
- **T5 variants** - Available from small (T5-small, 60M) to large (T5-11B); choose based on task complexity and compute budget

