---
title: Documents
layout: default
---

# Documents

[Home](/) · [Module 15](/15-langchain-rag/) · [Agents, Multimodal & Text-to-SQL](/15-langchain-rag/agents-multimodal-text-to-sql/) · **Documents**

---

## Overview

Document processing in LangChain handles the full spectrum of document formats-PDFs, Word files, HTML, Markdown, spreadsheets, and structured data-transforming them into standardized Document objects for downstream chunking, embedding, and retrieval. Complex documents with mixed content (text, tables, images, headers) require layout-aware parsing to preserve structure.

Unstructured.io is the primary parsing backend for complex documents in LangChain. It detects layout elements (titles, paragraphs, tables, images, lists) and extracts them with metadata about their structural role. This preserves the hierarchical organization that simple text extraction flattens. For PDFs with tables and figures, layout-aware parsing dramatically improves chunk quality and retrieval accuracy.

LangChain document loaders wrap various parsers: `PyPDFLoader` for simple PDFs, `UnstructuredPDFLoader` for complex layouts, `Docx2txtLoader` for Word documents, `BSHTMLLoader` for web pages. Each loader produces Documents with format-specific metadata (page numbers, section titles, source URLs) that enable filtered retrieval and accurate citation.

For multimodal documents, the processing pipeline extracts text content for embedding while preserving references to embedded images and tables. Vision-capable models can then analyze these visual elements during the generation step, enabling RAG over documents where critical information exists only in charts, diagrams, or formatted tables.

## Key Concepts

- **Unstructured.io parsing**: Layout-aware extraction detecting titles, paragraphs, tables, and images
- **Document loaders**: Format-specific loaders (PyPDF, Unstructured, Docx2txt) producing standard Document objects
- **Layout preservation**: Maintain headers, sections, and table structure rather than flattening to plain text
- **Table extraction**: Parse tabular data with row/column structure for accurate retrieval and generation
- **Multi-format support**: PDF, DOCX, HTML, Markdown, CSV, PPTX through dedicated loaders
- **Metadata enrichment**: Page numbers, section titles, file paths stored for citation and filtering
- **Image references**: Extract and store image references from documents for multimodal generation
- **Chunking strategy per format**: Tables may need intact chunking; prose uses standard text splitters

