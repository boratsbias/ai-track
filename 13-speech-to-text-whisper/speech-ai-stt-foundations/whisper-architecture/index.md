---
title: Whisper Architecture
layout: default
---

# Whisper Architecture

[Home](/) · [Module 13](/13-speech-to-text-whisper/) · [Speech AI & STT Foundations](/13-speech-to-text-whisper/speech-ai-stt-foundations/) · **Whisper Architecture**

---

## Overview

Whisper is an open-source speech recognition model released by OpenAI, trained on 680,000 hours of multilingual and multitask supervised data collected from the web. It uses a standard Transformer encoder-decoder architecture but distinguishes itself through scale, robustness, and zero-shot generalization to languages and domains not seen during fine-tuning.

The Whisper encoder ingests 30-second chunks of log-mel spectrogram features (80 mel bins, 16 kHz audio). Transformer blocks with self-attention process the audio sequence, producing hidden states that the decoder attends to when generating text tokens. Special tokens control task behavior: language identification, transcription vs. translation, and timestamp prediction.

Whisper comes in multiple sizes-tiny, base, small, medium, and large-trading off accuracy against latency and memory. The large-v3 model achieves state-of-the-art results on many benchmarks while smaller variants run efficiently on edge devices and CPUs. Its multitask training means a single model handles transcription, speech translation, and language detection without task-specific fine-tuning.

Whisper's main limitations include hallucination on silent or noisy segments, lack of native streaming support, and fixed 30-second window processing. Understanding its architecture helps practitioners choose model sizes, configure inference parameters, and know when fine-tuning is warranted.

## Key Concepts

- **Transformer encoder-decoder**: Both encoder and decoder use multi-head self-attention and feed-forward layers
- **30-second audio windows**: Audio is padded or trimmed to 30 seconds; longer files are processed in overlapping chunks
- **Special tokens**: `<|startoftranscript|>`, language tokens, task tokens, and timestamp tokens control decoding behavior
- **Multitask format**: Training examples include language ID, task type, and optional timestamp tokens as prefix conditioning
- **Cross-attention**: Decoder layers attend to encoder outputs, linking text tokens to relevant audio frames
- **Model variants**: tiny (39M params) through large-v3 (1.5B+ params) with corresponding accuracy/speed tradeoffs
- **Temperature fallback**: Multiple decoding passes at increasing temperature recover from low-confidence failures
- **Hallucination**: Model may generate plausible but incorrect text during silence; mitigated by VAD and no-speech threshold tuning
- **Cross-lingual transfer**: Training on 99 languages enables transcription of low-resource languages with limited labeled data

