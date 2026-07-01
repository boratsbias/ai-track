---
title: Fine-Tuning Whisper
layout: default
---

# Fine-Tuning Whisper

[Home](/) · [Module 13](/13-speech-to-text-whisper/) · [Fine-Tuning Whisper](/13-speech-to-text-whisper/fine-tuning-whisper/)

---

## Overview

Whisper generalizes well across languages and domains, but specialized vocabulary, accents, or acoustic environments benefit from fine-tuning. This section covers dataset preparation and the fine-tuning workflow for custom Whisper models.

Domain-adapted Whisper models can significantly outperform the base model on targeted use cases.

## Key Concepts

- Prepare audio-text paired datasets for Whisper fine-tuning
- Format datasets with HuggingFace Datasets and proper audio feature extraction
- Configure Whisper fine-tuning hyperparameters for small domain datasets
- Apply data augmentation: speed perturbation, noise injection, spec augment
- Evaluate fine-tuned Whisper with WER on held-out domain test sets
- Compare fine-tuned vs base Whisper on domain-specific vocabulary and accents

## Topics

- [Dataset Preparation for Fine-Tuning](./whisper-dataset-preparation/)
- [Fine-Tuning Whisper on Custom Data](./fine-tuning-whisper-custom-data/)
