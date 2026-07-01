---
title: Function Schema Design
layout: default
---

# Function Schema Design

[Home](/) · [Module 19](/19-agent-foundations/) · [Function Calling Fundamentals](/19-agent-foundations/function-calling-fundamentals/) · **Function Schema Design**

---

## Overview

Function schema design defines how tools are presented to LLMs, directly impacting agent reliability and success rates. A well-designed schema has clear tool names, descriptive parameter descriptions, appropriate types, and minimal required fields. Poor schemas cause the LLM to call wrong tools, fill incorrect parameters, or avoid tools entirely.

Best practices include using descriptive tool names (search_customer_orders vs. fn1), writing parameter descriptions that guide the LLM ("Customer email address, e.g., user@example.com"), keeping required parameters minimal, using enums for constrained choices, and avoiding deeply nested schemas. Each tool should do one thing well rather than accepting a grab-bag of optional parameters.

Schema design is iterative. Monitor tool call success rates, examine failed validations, and refine descriptions and constraints based on real LLM behavior. Tools that are frequently misused need better descriptions; tools that are never called may be redundant or poorly named.



## Key Concepts

- **Tool naming conventions**: Clear, action-oriented names (search_orders, create_ticket) describing what the tool does
- **Parameter descriptions**: Detailed descriptions in Field() or JSON Schema guiding LLM parameter generation
- **Minimal required fields**: Only require parameters the tool truly needs; optional fields reduce failure rates
- **Enum constraints**: Restricting parameter values to known options (status: active | inactive | pending)
- **One tool, one purpose**: Each tool should perform a single well-defined action
- **Schema complexity limits**: Flat schemas with ≤5 parameters outperform deeply nested ones
- **Example values**: Including examples in parameter descriptions improves LLM output formatting
- **Iterative refinement**: Monitoring tool call logs and refining schemas based on failure patterns

## Interview Questions

**Q: What makes a good tool name versus a bad one?**
A: Good names are action-oriented and specific—`search_customer_orders` tells the model exactly what happens. Bad names like `fn1` or `process_data` force the LLM to guess intent from parameters alone, which drives wrong-tool selection and failed calls.

**Q: How do parameter descriptions affect LLM behavior?**
A: Descriptions are the primary guidance the model uses to fill arguments correctly. Include type hints, constraints, and examples—"Customer email address, e.g., user@example.com"—so the model formats values properly. Vague descriptions are the most common cause of validation failures.

**Q: Why keep required parameters minimal?**
A: Every required field is another chance for the model to omit or hallucinate a value. Require only what the tool truly needs to run; make everything else optional with sensible defaults. Flat schemas with roughly five or fewer parameters outperform deeply nested ones.

**Q: How do you improve schemas over time in production?**
A: Monitor tool call logs for validation errors, wrong-tool picks, and tools that are never invoked. Frequently misused tools need clearer descriptions or enums; never-called tools may be redundant or poorly named. Schema design is iterative—treat it like API design with real usage data.


