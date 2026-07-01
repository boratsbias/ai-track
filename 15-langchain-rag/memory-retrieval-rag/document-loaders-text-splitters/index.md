---
title: "Document Loaders & Text Splitters"
layout: default
---

# Document Loaders & Text Splitters

[Home](/) · [Module 15](/15-langchain-rag/) · [Memory, Retrieval & RAG](/15-langchain-rag/memory-retrieval-rag/) · **Document Loaders & Text Splitters**

---

## Overview

Document loaders and text splitters are the ingestion layer of any RAG pipeline-the components responsible for reading source data and preparing it into chunks suitable for embedding and retrieval. LangChain provides 80+ document loaders covering PDFs, web pages, databases, cloud storage, SaaS platforms, and more.

Document loaders implement the `BaseLoader` interface, returning a list of `Document` objects-each containing `page_content` (text) and `metadata` (source, page number, author, etc.). Loaders handle format-specific parsing: PyPDFLoader extracts text page-by-page, UnstructuredLoader handles complex layouts, WebBaseLoader fetches and parses HTML. Metadata preservation is critical for citation and filtering in downstream retrieval.

Text splitters break loaded documents into chunks that fit embedding model context windows and retrieval granularity requirements. `RecursiveCharacterTextSplitter` is the most commonly used, splitting on hierarchical separators (paragraphs, sentences, words) while respecting a target chunk size and overlap. `TokenTextSplitter` splits by token count for precise context window management. Semantic splitters use embedding similarity to find natural break points.

The loader-splitter combination directly affects RAG quality. Chunks that are too large dilute relevance signals; chunks too small lose context. Metadata lost during splitting prevents source attribution. Production pipelines typically load → split → embed → store, with chunk size tuned empirically on domain-specific evaluation queries.

## Key Concepts

- **Document object**: Standard container with `page_content` (str) and `metadata` (dict) fields
- **BaseLoader interface**: `load()` returns list of Documents; `lazy_load()` for memory-efficient streaming
- **RecursiveCharacterTextSplitter**: Splits on paragraph → sentence → word boundaries; configurable size and overlap
- **Chunk overlap**: Overlapping text between adjacent chunks preserves context at boundaries (typically 10–20% of chunk size)
- **TokenTextSplitter**: Splits by token count using model tokenizer; precise control for context window limits
- **Metadata preservation**: Source URL, page number, section title stored in metadata for citation and filtering
- **UnstructuredLoader**: Handles PDFs, DOCX, HTML with layout-aware parsing for complex documents
- **Chunk size tuning**: 256–1024 tokens typical; evaluate retrieval recall at different sizes on domain queries

