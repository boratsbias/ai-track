---
title: "Tool Calling & Function Calling"
layout: default
---

# Tool Calling & Function Calling

[Home](/) · [Module 15](/15-langchain-rag/) · [Prompting, Output Parsing & Tool Calling](/15-langchain-rag/prompting-output-parsing-tool-calling/) · **Tool Calling & Function Calling**

---

## Overview

Tool calling (also called function calling) enables LLMs to interact with external systems by generating structured requests to invoke functions, APIs, databases, and services. Instead of producing final text answers, the model outputs tool call objects specifying which function to invoke and with what arguments. The application executes the tool and returns results to the model for continued reasoning.

LangChain implements tool calling through the `@tool` decorator and `StructuredTool` class. Tools are defined with name, description, and argument schema (typically Pydantic models). The schema is sent to the LLM as part of the request, and the model decides when and how to call tools based on the user's query. `model.bind_tools(tools)` attaches tool schemas to the chat model.

The tool execution loop is central to agent behavior: (1) send user message to model with tool schemas, (2) if model returns tool calls, execute them, (3) send tool results back as ToolMessages, (4) model generates final response or additional tool calls. LangChain's `ToolNode` in LangGraph automates this loop with error handling and parallel tool execution.

For RAG, tools extend retrieval beyond vector search: SQL queries, web search, calculator, API calls, and code execution can complement or replace traditional retrieval. Agentic RAG uses tool calling to let the model decide which retrieval strategy to use based on the query.

## Key Concepts

- **@tool decorator**: Defines a function as a LangChain tool with auto-generated name, description, and schema
- **StructuredTool**: Explicit tool definition with Pydantic argument schema for complex inputs
- **bind_tools()**: Attaches tool schemas to chat model; model returns AIMessage with tool_calls
- **ToolMessage**: Carries tool execution results back to the model for continued reasoning
- **Tool execution loop**: Model → tool calls → execute → results → model; repeats until final answer
- **ToolNode (LangGraph)**: Prebuilt node handling tool execution with error handling and parallel calls
- **Forced tool choice**: `tool_choice="required"` or specific tool name forces model to call a tool
- **RAG as tool**: Wrap retriever as a tool; agent decides when to search vs. answer from parametric knowledge

