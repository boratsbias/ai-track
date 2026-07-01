---
title: Speech-to-Text with Whisper API
layout: default
---

# Speech-to-Text with Whisper API

[Home](/) · [Module 13](/13-speech-to-text-whisper/) · [Whisper API & STT Pipelines](/13-speech-to-text-whisper/whisper-api-stt-pipelines/) · **Speech-to-Text with Whisper API**

---

## Overview

The Whisper API provides hosted speech-to-text inference, eliminating the need to manage GPU infrastructure for transcription workloads. OpenAI's API accepts audio files in common formats (mp3, mp4, wav, webm, etc.) and returns text transcripts with optional timestamp granularities at the word or segment level.

The API wraps Whisper large-v2 (and updated models) behind a simple REST interface. Clients upload audio via multipart form data, specify parameters like language hint, response format (json, text, srt, vtt), and temperature, then receive structured transcription results. This makes it straightforward to integrate transcription into web apps, mobile clients, and backend services without deploying models locally.

Compared to self-hosted Whisper, the API trades control for convenience: you cannot fine-tune the model, customize architecture, or guarantee data residency without enterprise agreements. Latency depends on file size and queue load. For high-volume or privacy-sensitive workloads, self-hosted inference via Hugging Face Transformers or faster-whisper may be more appropriate.

Understanding the API's parameters, response formats, and rate limits is essential for building reliable production transcription features and deciding when hosted vs. self-hosted inference is the right choice.

## Key Concepts

- **REST endpoint**: POST audio to `/v1/audio/transcriptions` with model, file, and optional parameters
- **Response formats**: JSON (with segments/timestamps), plain text, SRT subtitles, VTT captions, or verbose JSON with word-level timestamps
- **Language parameter**: Optional ISO-639-1 language hint improves accuracy when the spoken language is known
- **Temperature**: Controls decoding randomness; lower values (0) produce deterministic, conservative transcriptions
- **Prompt parameter**: Optional text prefix guides style, spelling of names, or continuation of prior context
- **Timestamp granularities**: `segment` or `word` level timestamps enable subtitle generation and audio-text alignment
- **File size limits**: API enforces maximum upload size; large files must be chunked client-side
- **Rate limits and pricing**: Billed per minute of audio; throughput limits apply per account tier

