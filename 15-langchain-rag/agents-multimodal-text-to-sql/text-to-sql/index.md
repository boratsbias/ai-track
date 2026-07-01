---
title: "Text-to-SQL & Structured Data"
layout: default
---

# Text-to-SQL & Structured Data

[Home](/) · [Module 15](/15-langchain-rag/) · [Agents, Multimodal & Text-to-SQL](/15-langchain-rag/agents-multimodal-text-to-sql/) · **Text-to-SQL & Structured Data**

---

## Overview

Text-to-SQL enables natural language queries against structured databases, translating user questions into SQL statements that retrieve precise data. In LangChain, text-to-SQL is implemented as a chain or agent that combines schema understanding, SQL generation, query execution, and result interpretation.

The typical pipeline provides the LLM with the database schema (table names, column names, types, relationships) and few-shot examples of question-SQL pairs. The model generates a SQL query, which is executed against the database via a SQL toolkit, and results are formatted into a natural language response. LangChain's `create_sql_query_chain` and `SQLDatabaseToolkit` automate this pattern.

Key challenges include schema complexity (large databases with hundreds of tables), SQL dialect differences, query safety (preventing destructive operations), and ambiguous questions that map to multiple valid queries. Production implementations add query validation, read-only database connections, result row limits, and human review for sensitive queries.

Text-to-SQL complements vector-based RAG: use RAG for unstructured document search and text-to-SQL for precise numerical, relational, and aggregative queries against structured data. Agentic systems can route queries to the appropriate tool based on question type.

## Key Concepts

- **SQLDatabaseToolkit**: LangChain toolkit providing schema inspection, query execution, and error recovery tools
- **create_sql_query_chain**: Prebuilt chain generating SQL from natural language with schema context
- **Schema injection**: Table names, columns, types, and sample rows provided in prompt for accurate SQL generation
- **Few-shot SQL examples**: Question-SQL pairs in prompt dramatically improve generation accuracy
- **Query safety**: Read-only connections, query validation, row limits prevent destructive or expensive queries
- **SQL dialect handling**: Specify dialect (PostgreSQL, SQLite, MySQL) in prompt; models handle syntax differences
- **Error recovery**: Execute query; on error, feed error message back to LLM for corrected SQL generation
- **Hybrid with RAG**: Agent routes structured data questions to SQL, unstructured questions to vector retrieval

