---
title: "AgentCore Policy & Guardrails"
layout: default
---

# AgentCore Policy & Guardrails

[Home](/) · [Module 21](/21-production-agents/) · [Multi-Agent, Observability & Guardrails](/21-production-agents/multi-agent-observability-guardrails/) · **AgentCore Policy & Guardrails**

---

## Overview

AgentCore Policy and Guardrails enforce safety, compliance, and business rules on agent inputs and outputs. Guardrails can block harmful content, redact PII, enforce topic boundaries, and validate outputs against schemas before they reach users.

Policies operate at multiple layers: input filtering before the model sees user messages, output filtering before responses are returned, and tool-call validation before actions execute. This defense-in-depth approach limits damage from prompt injection and model hallucinations.

Bedrock Guardrails integrate natively with AgentCore, supporting content filters, denied topics, word filters, and contextual grounding checks. Custom policies can be added via Lambda functions for organization-specific rules.

## Key Concepts

- Input, output, and tool-call policy enforcement
- Content filters: hate, violence, sexual, insults
- PII detection and redaction
- Denied topics and custom word filters
- Contextual grounding checks against source data
- Defense-in-depth against prompt injection
- Bedrock Guardrails + custom Lambda policies

