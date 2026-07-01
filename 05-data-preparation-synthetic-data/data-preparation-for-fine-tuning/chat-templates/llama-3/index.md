---
title: LLaMA-3
layout: default
---

# LLaMA-3

[Home](/) · [Module 05](/05-data-preparation-synthetic-data/) · [Data Preparation for Fine-Tuning](/05-data-preparation-synthetic-data/data-preparation-for-fine-tuning/) · **LLaMA-3**

---

## Overview

Llama 3 chat templates use Meta's header-based format with special tokens like `<|begin_of_text|>`, `<|start_header_id|>`, `<|end_header_id|>`, and `<|eot_id|>`. Each message is wrapped in a header block specifying the role (system, user, assistant) followed by the content and an end-of-turn token.

Llama 3.1 extended the template to support tool calling with dedicated tool and tool_response roles, making it suitable for agent fine-tuning without switching template families. The template is baked into Hugging Face tokenizers for official Meta checkpoints.

When fine-tuning Llama 3 models, always use the tokenizer's built-in template rather than a generic ChatML override. Mismatch between training and the official Meta inference format is a frequent cause of degraded instruction-following after custom fine-tunes.

## Key Concepts

- **Header tokens** - `<|start_header_id|>{role}<|end_header_id|>` wraps each turn
- **`<|eot_id|>`** - end-of-turn marker after every message including assistant
- **begin_of_text** - prepended once at sequence start
- **Tool calling (3.1+)** - structured tool definitions and tool_response role
- **Built-in template** - loaded automatically from `meta-llama/Llama-3-*` tokenizers
- **Loss masking** - assistant content between header and eot_id receives loss
- **Instruct vs base** - instruct checkpoints ship with template; base models need configuration
- **vLLM/SGLang** - inference servers use the same template for chat completions API

