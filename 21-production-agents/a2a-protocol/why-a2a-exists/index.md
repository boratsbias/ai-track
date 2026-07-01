---
title: Why A2A Exists
layout: default
---

# Why A2A Exists

[Home](/) · [Module 21](/21-production-agents/) · [A2A (Agent-to-Agent) Protocol](/21-production-agents/a2a-protocol/) · **Why A2A Exists**

---

## Overview

As organizations deploy multiple specialized agents-billing, support, research, coding-each built with different frameworks and hosted by different vendors, direct point-to-point integrations become unmaintainable. The Agent-to-Agent (A2A) protocol addresses this fragmentation by defining a standard way for agents to discover each other and delegate work.

A2A is not a replacement for tool protocols like MCP (Model Context Protocol). MCP connects an agent to tools and data sources; A2A connects agent to agent. A travel-planning agent might use MCP to query a calendar API and A2A to hand off hotel booking to a specialized booking agent.

The protocol is designed for long-running, stateful tasks that may take minutes or hours-unlike simple function calls. It supports asynchronous task lifecycle, human-in-the-loop checkpoints, and capability-based discovery so agents can find collaborators without hard-coded endpoints.

## Key Concepts

- Solves multi-vendor, multi-framework agent interoperability
- Complements MCP: tools vs. agent delegation
- Supports long-running, asynchronous task workflows
- Enables capability-based agent discovery
- Reduces bespoke integration code between agent systems
- Designed for production agent ecosystems at scale
- Open standard backed by major AI platform vendors

