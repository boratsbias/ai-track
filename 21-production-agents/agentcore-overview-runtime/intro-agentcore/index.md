---
title: Introduction to Amazon Bedrock AgentCore
layout: default
---

# Introduction to Amazon Bedrock AgentCore

[Home](/) · [Module 21](/21-production-agents/) · [AgentCore Overview & Runtime](/21-production-agents/agentcore-overview-runtime/) · **Introduction to Amazon Bedrock AgentCore**

---

## Overview

Amazon Bedrock AgentCore is AWS's managed platform for building, deploying, and operating production AI agents. It provides runtime infrastructure, memory, identity, observability, and tool execution so teams can focus on agent logic rather than undifferentiated plumbing.

AgentCore sits on top of Amazon Bedrock foundation models and integrates with the broader AWS ecosystem-IAM, CloudWatch, VPC, and existing enterprise data services. It is designed for agents that need to run reliably at scale with enterprise security requirements.

The platform is framework-agnostic: you can bring LangGraph, Strands, or custom agent code and deploy it on AgentCore Runtime. Managed services handle session state, gateway routing to tools, and policy enforcement.

## Key Concepts

- Managed agent runtime on AWS infrastructure
- Framework-agnostic: LangGraph, Strands, custom code
- Built on Amazon Bedrock foundation models
- Integrated memory, identity, and gateway services
- Enterprise security via IAM and VPC configuration
- Observability through CloudWatch and AgentCore tracing
- Reduces operational burden of self-hosted agent infra

