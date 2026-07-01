---
title: AgentCore Browser
layout: default
---

# AgentCore Browser

[Home](/) · [Module 21](/21-production-agents/) · [Browser, Code Execution & Deployment](/21-production-agents/browser-code-execution-deployment/) · **AgentCore Browser**

---

## Overview

AgentCore Browser provides managed browser automation for agents that need to interact with web applications-filling forms, navigating dashboards, scraping dynamic content, or testing UIs. It runs headless browsers in isolated environments on AWS infrastructure.

Unlike embedding Playwright or Selenium directly in agent code, AgentCore Browser handles browser lifecycle, sandboxing, and scaling. Agents receive a browser session via API, perform actions through structured commands, and return extracted data.

Browser automation is high-risk (arbitrary web access), so AgentCore Browser enforces network policies, session timeouts, and resource limits. This makes it suitable for production agents that need web access without opening unrestricted outbound network from your VPC.

## Key Concepts

- Managed headless browser sessions for agents
- Structured commands for navigation, click, type, extract
- Isolated sandbox with network policy controls
- Handles browser lifecycle and scaling automatically
- Alternative to self-hosted Playwright/Selenium
- Session timeouts and resource limits for safety
- Enables web automation without unrestricted egress

