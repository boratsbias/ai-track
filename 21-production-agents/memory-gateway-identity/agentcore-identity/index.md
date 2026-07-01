---
title: AgentCore Identity
layout: default
---

# AgentCore Identity

[Home](/) · [Module 21](/21-production-agents/) · [Memory, Gateway & Identity](/21-production-agents/memory-gateway-identity/) · **AgentCore Identity**

---

## Overview

AgentCore Identity manages authentication and authorization for agent interactions-both inbound (who can invoke the agent) and outbound (what resources the agent can access on behalf of users). It integrates with AWS IAM, OIDC, and enterprise identity providers.

In multi-tenant or user-specific agent deployments, identity ensures agents act with the correct user's permissions. An agent querying a CRM should only see records the authenticated user is authorized to access, not the entire database.

Identity works with Gateway (outbound tool auth) and Runtime (inbound session auth) to provide end-to-end security. This is essential for production agents handling sensitive data in regulated industries.

## Key Concepts

- Authentication for inbound agent invocations
- Authorization for outbound tool and data access
- Integration with IAM, OIDC, and enterprise IdPs
- Per-user permission scoping for multi-tenant agents
- Works with Gateway for tool-level access control
- Session-bound identity propagated through agent runs
- Required for regulated and enterprise deployments

