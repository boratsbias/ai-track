---
title: Pydantic Settings Management
layout: default
---

# Pydantic Settings Management

[Home](/) · [Module 19](/19-agent-foundations/) · [Pydantic - Data Validation & Structured Outputs](/19-agent-foundations/pydantic-structured-outputs/) · **Pydantic Settings Management**

---

## Overview

Pydantic Settings extends Pydantic models for application configuration management, loading settings from environment variables, .env files, and secrets directories. While not directly part of LLM function calling, Settings is essential for agent infrastructure-API keys, model endpoints, tool configurations, and feature flags.

BaseSettings automatically reads environment variables matching field names (case-insensitive by default). Field aliases map environment variable names to model fields (e.g., OPENAI_API_KEY → api_key). Settings sources are prioritized: init values > environment variables > .env file > secrets directory > default values.

In agent deployments, Settings manages the configuration layer that connects agents to LLM providers, MCP servers, database connections, and tool credentials. Using Settings ensures type-safe, validated configuration with clear error messages when required values are missing.



## Key Concepts

- **BaseSettings class**: Pydantic model that loads values from environment variables and .env files
- **Environment variable mapping**: Field names automatically mapped to env vars (case-insensitive by default)
- **Field aliases for env vars**: Field(alias="OPENAI_API_KEY") for custom environment variable names
- **.env file loading**: Automatic loading from .env files with python-dotenv integration
- **Settings sources priority**: Init values override env vars override .env file override defaults
- **Secrets directory**: Loading sensitive values from individual files (Docker/Kubernetes secrets pattern)
- **Agent configuration**: Managing API keys, model names, endpoints, and tool configs for agent deployments
- **Validation at startup**: Configuration errors caught at application start rather than at runtime


