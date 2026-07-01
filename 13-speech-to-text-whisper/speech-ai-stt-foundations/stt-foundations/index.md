---
title: Speech-to-Text Foundations
layout: default
---

# Speech-to-Text Foundations

[Home](/) · [Module 13](/13-speech-to-text-whisper/) · [Speech AI & STT Foundations](/13-speech-to-text-whisper/speech-ai-stt-foundations/) · **Speech-to-Text Foundations**

---

## Overview

Speech-to-text (STT), also called automatic speech recognition (ASR), is the process of converting spoken language into written text. It sits at the intersection of signal processing, linguistics, and deep learning. A production STT system must handle the full variability of human speech: different speakers, accents, speaking rates, microphone quality, and acoustic environments.

Traditional ASR pipelines decomposed the problem into separate stages: an acoustic model mapped audio frames to phonemes, a pronunciation lexicon linked phonemes to words, and a language model scored word sequences for grammatical plausibility. This modular design was interpretable but brittle-errors propagated between stages and each component required separate training.

End-to-end neural approaches replaced this cascade with a single sequence-to-sequence model. The encoder processes audio features (typically log-mel spectrograms) into a latent representation, and the decoder autoregressively predicts text tokens. Models like Whisper, Wav2Vec 2.0, and Conformer further improved accuracy through self-supervised pretraining on massive unlabeled audio corpora followed by supervised fine-tuning.

Understanding STT foundations-feature extraction, sequence modeling, decoding strategies, and evaluation metrics-is prerequisite knowledge for working with Whisper and building reliable transcription pipelines.

## Key Concepts

- **Log-mel spectrogram**: Standard audio feature representation; mel scale approximates human hearing sensitivity
- **Encoder-decoder architecture**: Encoder compresses audio into context vectors; decoder generates text token by token
- **CTC (Connectionist Temporal Classification)**: Alignment-free loss allowing models to map variable-length audio to text without explicit frame-level alignment
- **Attention mechanism**: Lets the decoder focus on relevant audio frames when predicting each text token
- **Beam search decoding**: Explores multiple candidate transcriptions simultaneously rather than greedy one-token-at-a-time selection
- **Language model rescoring**: A separate LM can rerank decoder hypotheses to improve grammaticality and domain accuracy
- **Voice Activity Detection (VAD)**: Identifies speech segments in audio, skipping silence to reduce compute and hallucinations
- **Speaker diarization**: Determines who spoke when in multi-speaker recordings
- **Word Error Rate (WER)**: Computed as (substitutions + insertions + deletions) / total reference words

