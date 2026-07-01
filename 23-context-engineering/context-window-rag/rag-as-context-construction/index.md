---
title: Retrieval-Augmented Generation as Context Construction
layout: default
---

# Retrieval-Augmented Generation as Context Construction

[Home](/) · [Module 23](/23-context-engineering/) · [Context Window Anatomy & RAG as Context Construction](/23-context-engineering/context-window-rag/) · **Retrieval-Augmented Generation as Context Construction**

---

## Overview

Retrieval-Augmented Generation (RAG) is a context construction strategy: instead of fitting all knowledge into the prompt, retrieve the most relevant chunks at query time and inject them into the context window. This scales knowledge beyond model parameters.

RAG pipeline: embed documents into chunks → store in vector database → at query time, embed the question → retrieve top-k similar chunks → append to prompt → model generates answer grounded in retrieved context.

RAG quality depends on chunking, embedding model, retrieval strategy, and reranking-not just the generation model. Poor retrieval sends irrelevant context, causing hallucination or "I don't know" responses even with a capable model.

## Code Example

```python
def build_context(query: str, retriever, max_tokens: int = 4000) -> str:
    docs = retriever.invoke(query)
    context_parts, token_count = [], 0
    for doc in docs:
        chunk_tokens = len(tokenizer.encode(doc.page_content))
        if token_count + chunk_tokens > max_tokens:
            break
        context_parts.append(doc.page_content)
        token_count += chunk_tokens
    return "\n\n---\n\n".join(context_parts)
```

## Key Concepts

- Retrieve relevant chunks at query time, inject into prompt
- Scales knowledge beyond model parameter memory
- Pipeline: chunk → embed → store → retrieve → generate
- Quality depends on chunking, embeddings, and retrieval
- Poor retrieval causes hallucination or missed answers
- Reranking improves precision over raw vector search
- Core context construction pattern for knowledge-intensive apps

## Interview Questions

**Q: How is RAG best understood—as retrieval or as context construction?**
A: RAG is fundamentally a context construction strategy. Instead of stuffing all knowledge into the prompt upfront, you retrieve the most relevant chunks at query time and inject them into the context window. That lets you scale knowledge far beyond what fits in model parameters or a single static prompt.

**Q: Walk through a basic RAG pipeline.**
A: Chunk documents, embed them, and store vectors in a database. At query time, embed the user's question, retrieve the top-k similar chunks, append them to the prompt, and let the model generate an answer grounded in that retrieved context. The generation model is only as good as the retrieval feeding it.

**Q: Why does poor retrieval cause hallucination even with a strong model?**
A: If retrieved chunks are irrelevant or miss the answer entirely, the model either fabricates from parametric knowledge or says it doesn't know. Capable generation cannot fix bad retrieval—you're giving the model the wrong evidence. Chunking, embeddings, and reranking often matter more than upgrading the LLM.

**Q: What role does reranking play in RAG quality?**
A: Raw vector search returns approximate neighbors that may not be the most relevant passages. A reranker—often a cross-encoder or LLM—re-scores candidates against the query for better precision. Reranking is one of the highest-leverage improvements in production RAG pipelines.


