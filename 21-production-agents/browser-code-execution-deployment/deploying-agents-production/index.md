---
title: Deploying Agents to Production
layout: default
---

# Deploying Agents to Production

[Home](/) · [Module 21](/21-production-agents/) · [Browser, Code Execution & Deployment](/21-production-agents/browser-code-execution-deployment/) · **Deploying Agents to Production**

---

## Overview

Deploying agents to production goes beyond running a script locally. It requires packaging, CI/CD pipelines, environment configuration, scaling policies, monitoring, rollback strategies, and security hardening.

On AgentCore, deployment means building a container or function artifact, configuring IAM roles, connecting memory/gateway/identity services, and setting concurrency and timeout limits. Health checks and staged rollouts reduce deployment risk.

Production readiness checklist: observability (traces, metrics, alerts), evaluation regression tests, rate limiting, input validation, secret management, and incident runbooks. Agents fail differently than traditional services-non-deterministic outputs require trace-based debugging.

## Key Concepts

- Package agent as container or managed function
- CI/CD with evaluation gates before promotion
- Configure IAM, VPC, secrets, and service connections
- Scaling policies and concurrency limits
- Health checks and staged/canary rollouts
- Observability: traces, metrics, alerting
- Incident runbooks for non-deterministic failures

