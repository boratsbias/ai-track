---
title: Vanilla RAG
layout: default
---

# Vanilla RAG

[Home](/) · [Module 16](/16-foundations-of-rag/) · [Foundations of RAG](/16-foundations-of-rag/foundations-of-rag/) · **Vanilla RAG**

---

## Overview

Vanilla RAG (Retrieval-Augmented Generation) is the foundational pattern for grounding LLM responses in external knowledge. The pipeline has three stages: index documents by chunking and embedding them into a vector store, retrieve the most relevant chunks for a user query at inference time, and generate an answer by passing the retrieved context along with the query to an LLM.

The indexing stage processes a corpus offline. Documents are split into chunks (typically 256–512 tokens), each chunk is embedded into a dense vector using an embedding model, and vectors are stored in a vector database with metadata linking back to source documents. This index is built once and updated periodically as documents change.

At query time, the user's question is embedded with the same model, and the vector store returns the top-k most similar chunks via approximate nearest neighbor search. These chunks are formatted into a prompt context, and the LLM generates an answer conditioned on both the question and retrieved evidence. The system prompt typically instructs the model to answer based on provided context and acknowledge when context is insufficient.

Vanilla RAG solves the knowledge cutoff and hallucination problems of standalone LLMs but introduces its own failure modes: retrieving irrelevant chunks, missing relevant information due to poor chunking, and generating answers not faithful to retrieved context. Advanced RAG techniques (hybrid search, reranking, query transformation) address these limitations.

## Code Example

```python
from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain_community.vectorstores import Chroma
from langchain_core.prompts import ChatPromptTemplate

docs = loader.load()
splits = RecursiveCharacterTextSplitter(chunk_size=500).split_documents(docs)
vectorstore = Chroma.from_documents(splits, OpenAIEmbeddings())
retriever = vectorstore.as_retriever(search_kwargs={"k": 4})

prompt = ChatPromptTemplate.from_template(
    "Context:\n{context}\n\nQuestion: {question}"
)
chain = {"context": retriever, "question": RunnablePassthrough()} | prompt | llm
```

## Key Concepts

- **Index stage**: Chunk documents → embed chunks → store vectors in vector database (offline)
- **Retrieve stage**: Embed query → similarity search → return top-k relevant chunks (online)
- **Generate stage**: Format context + query into prompt → LLM produces grounded answer
- **Chunking**: Split documents into passages sized for embedding quality and retrieval precision
- **Embedding model**: Bi-encoder mapping text to dense vectors; same model for indexing and querying
- **Top-k retrieval**: Return k most similar chunks; typical k=3–10 for generation context
- **Context window**: Total retrieved text must fit within LLM context alongside prompt and query
- **Faithfulness**: Generated answer should be supported by retrieved context, not parametric LLM knowledge

## Interview Questions

**Q: Walk me through the three stages of vanilla RAG.**
A: First, you index documents offline by chunking them, embedding each chunk, and storing vectors in a database. At query time, you embed the user's question and retrieve the top-k most similar chunks via nearest neighbor search. Finally, you pass those chunks as context to an LLM along with the query, and the model generates a grounded answer based on the retrieved evidence.

**Q: What are the most common failure modes in vanilla RAG?**
A: Retrieval failures happen when relevant information is missed due to poor chunking or weak embeddings, or when irrelevant chunks pollute the context. Generation failures occur when the LLM ignores retrieved context and falls back on parametric knowledge, producing hallucinations. Chunk boundaries that split related information across passages are a particularly common root cause.

**Q: How do you choose the right value of k for top-k retrieval?**
A: Typical values range from 3 to 10, balancing recall against context window limits. More chunks improve the chance of including relevant information but add noise and consume tokens that could go to the answer. You should tune k empirically on your domain and consider reranking if you retrieve a larger candidate set first.

**Q: Why is the same embedding model used for both indexing and querying?**
A: Retrieval quality depends on query and document vectors living in the same semantic space. Using different models or even different versions breaks similarity comparisons and degrades recall. If you re-embed your corpus with a new model, you must re-index entirely—there is no safe partial migration.

