---
title: Dataset Preparation for Fine-Tuning
layout: default
---

# Dataset Preparation for Fine-Tuning

[Home](/) · [Module 13](/13-speech-to-text-whisper/) · [Fine-Tuning Whisper](/13-speech-to-text-whisper/fine-tuning-whisper/) · **Dataset Preparation for Fine-Tuning**

---

## Overview

Fine-tuning Whisper on custom data requires carefully prepared datasets that match the target domain's acoustic and linguistic characteristics. Unlike general-purpose pretraining on web-scale data, fine-tuning datasets are smaller but must be high quality: accurate transcriptions, consistent formatting, and representative audio conditions.

Each training example pairs an audio file with its ground-truth transcript. Audio should be resampled to 16 kHz mono to match Whisper's expected input. Transcripts must use Whisper's tokenizer vocabulary-special characters, punctuation, and casing conventions should be consistent across the dataset. For non-English languages, ensure sufficient coverage of domain-specific vocabulary and speaker diversity.

Data augmentation improves robustness: speed perturbation, background noise injection, and volume variation simulate real-world conditions without collecting additional labeled data. However, augmentation strength must be tuned-excessive distortion can degrade fine-tuning results. Train/validation splits should avoid speaker leakage, where the same speaker appears in both sets, inflating validation metrics.

Hugging Face Datasets and the `datasets` library provide efficient loading, preprocessing, and feature extraction pipelines. The `WhisperFeatureExtractor` converts raw audio to log-mel spectrograms, while `WhisperTokenizer` handles text tokenization with special task and language tokens prepended during training.

## Key Concepts

- **Audio-transcript pairs**: Each sample needs aligned audio (16 kHz mono WAV/FLAC) and exact reference transcription
- **WhisperFeatureExtractor**: Computes 80-bin log-mel spectrograms with 30-second max input length
- **WhisperTokenizer**: Byte-pair encoding tokenizer handling multilingual text and special control tokens
- **Data quality**: Transcription errors in training labels directly propagate to model errors; manual review is critical
- **Speaker-disjoint splits**: Separate train/validation by speaker to measure true generalization, not speaker memorization
- **Speed perturbation**: Time-stretching audio by ±10% improves robustness to varying speaking rates
- **SpecAugment**: Masking time and frequency bands in spectrograms acts as regularization during training
- **Dataset size guidelines**: Hundreds to low thousands of hours for domain adaptation; even 10–100 hours can help niche domains
- **Common Voice / custom corpora**: Public datasets provide baselines; domain-specific data (medical, legal) requires custom collection

