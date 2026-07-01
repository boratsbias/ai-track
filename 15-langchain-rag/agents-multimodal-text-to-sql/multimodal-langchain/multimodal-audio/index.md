---
title: Audio
layout: default
---

# Audio

[Home](/) · [Module 15](/15-langchain-rag/) · [Agents, Multimodal & Text-to-SQL](/15-langchain-rag/agents-multimodal-text-to-sql/) · **Audio**

---

## Overview

Audio processing in LangChain typically follows a speech-to-text pipeline: audio files are transcribed into text using STT models (Whisper, cloud APIs), and the resulting transcripts are processed through standard text-based chains and RAG pipelines. LangChain integrates with OpenAI Whisper API and other transcription services.

The primary pattern converts audio to text before further processing. A document loader or custom tool accepts audio files (mp3, wav, m4a), calls a transcription API, and returns the text as a Document object. This text can then be chunked, embedded, and indexed like any other text content, enabling audio content search and question answering.

For real-time applications, streaming transcription feeds partial text into chains as it becomes available. LangChain's streaming infrastructure supports this pattern when paired with streaming STT services. Audio metadata (duration, speaker, timestamp segments) can be preserved in Document metadata for citation.

Multimodal agents can combine audio with other tools: transcribe a voice message, search the knowledge base with the transcription, and respond with both text and synthesized speech. The audio modality extends RAG to meeting recordings, podcasts, customer calls, and voice notes.

## Key Concepts

- **Speech-to-text pipeline**: Audio → transcription API (Whisper) → text → standard text processing
- **OpenAI Whisper integration**: LangChain wrapper for Whisper API transcription
- **Audio as Document**: Transcribed text stored as Document with audio metadata (duration, timestamps)
- **Streaming transcription**: Partial transcripts fed into chains for real-time voice interaction
- **Timestamp preservation**: Segment-level timestamps enable citation to specific audio moments
- **Speaker diarization**: Identify who spoke when; store speaker labels in metadata
- **Voice agent pattern**: Transcribe input → process with agent → text-to-speech response
- **Audio RAG indexing**: Transcribe audio corpus → chunk → embed → enable search over spoken content

