---
title: Multimodal
layout: default
---

# Multimodal

[Home](/) · [Module 15](/15-langchain-rag/) · [Agents, Multimodal & Text-to-SQL](/15-langchain-rag/agents-multimodal-text-to-sql/) · **Multimodal**

---

## Overview

Multimodal capabilities in LangChain extend the framework beyond text-only processing to handle images, audio, and documents with visual layouts. Modern LLMs (GPT-4o, Claude, Gemini) accept multimodal inputs natively, and LangChain provides abstractions to integrate these capabilities into chains and agents.

Multimodal chains pass images, audio, or structured documents alongside text prompts to vision-capable chat models. LangChain's message format supports content blocks: a HumanMessage can contain text and image_url parts. Document loaders for PDFs with figures, charts, and tables preserve visual content for model consumption.

Multimodal RAG extends retrieval to non-text content: embed image captions alongside text chunks, use vision-language models to answer questions about charts and diagrams in retrieved documents, and process audio transcripts as additional retrieval sources. ColPali and similar vision-language embedding models enable direct image retrieval without OCR preprocessing.

LangChain's multimodal support is evolving rapidly. The core pattern-load multimodal content, format as message content blocks, pass to capable models-applies across providers with provider-specific content type handling.

## Key Concepts

- **Content blocks**: Messages contain typed parts (text, image_url, audio) not just strings
- **Vision-capable models**: GPT-4o, Claude 3+, Gemini accept image inputs in chat messages
- **Multimodal document loaders**: Extract text, images, and tables from PDFs and complex documents
- **Multimodal RAG**: Retrieve and reason over text, images, and audio in unified pipelines
- **Image embedding**: Vision-language models (CLIP, ColPali) enable image-based retrieval
- **Audio processing**: Whisper transcription → text chunks → standard text RAG pipeline
- **Provider differences**: Image format, size limits, and content block syntax vary by LLM provider
- **Layout-aware parsing**: Preserve document structure (headers, tables, figures) for multimodal understanding

## Subtopics

- [Images](./multimodal-images/)
- [Audio](./multimodal-audio/)
- [Documents](./multimodal-documents/)

