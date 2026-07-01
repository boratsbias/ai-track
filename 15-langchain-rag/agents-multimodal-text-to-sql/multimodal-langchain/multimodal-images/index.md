---
title: Images
layout: default
---

# Images

[Home](/) · [Module 15](/15-langchain-rag/) · [Agents, Multimodal & Text-to-SQL](/15-langchain-rag/agents-multimodal-text-to-sql/) · **Images**

---

## Overview

Image processing in LangChain leverages vision-capable LLMs to analyze, describe, and reason about visual content within chains and agents. Images are passed as content blocks in chat messages-typically base64-encoded or as URLs-and the model processes them alongside text instructions.

Common use cases include document understanding (extracting data from charts, diagrams, and forms in PDFs), visual question answering (answering questions about uploaded images), image captioning for indexing (generating text descriptions stored as searchable metadata), and multimodal RAG where retrieved documents contain figures that the model must interpret.

LangChain supports image inputs through `HumanMessage` content blocks: `{"type": "image_url", "image_url": {"url": "data:image/jpeg;base64,..."}}`. For RAG, a typical pipeline extracts images from documents, generates captions using a vision model, embeds captions for retrieval, and passes both text context and original images to the generation model for comprehensive answers.

Vision-language embedding models (CLIP, SigLIP, ColPali) enable direct image retrieval without captioning intermediaries. ColPali embeds document page images directly, preserving layout and visual information that text extraction loses.

## Key Concepts

- **Image content blocks**: Pass images in HumanMessage as base64 data URLs or hosted URLs
- **Vision LLM analysis**: GPT-4o/Claude analyze images for data extraction, description, and reasoning
- **Caption-based indexing**: Generate text captions from images; embed captions for text-based retrieval
- **Direct image embedding**: CLIP/ColPali embed images as vectors for visual similarity search
- **ColPali paradigm**: Embed document page images directly; no OCR or text extraction needed
- **Chart and diagram understanding**: Vision models extract data from bar charts, flowcharts, and tables
- **Image size limits**: Providers enforce max resolution/file size; resize before sending
- **Multimodal context**: Pass retrieved text + relevant images to generation model for comprehensive answers

