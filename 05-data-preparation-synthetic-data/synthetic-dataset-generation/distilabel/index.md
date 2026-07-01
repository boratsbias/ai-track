---
title: distilabel
layout: default
---

# distilabel

[Home](/) · [Module 05](/05-data-preparation-synthetic-data/) · [Synthetic Dataset Generation](/05-data-preparation-synthetic-data/synthetic-dataset-generation/) · **distilabel**

---

## Overview

Distilabel is Hugging Face's framework for building scalable synthetic data generation pipelines. It provides a structured API for defining steps-prompt templates, LLM calls, filtering, and aggregation-and running them on local models, vLLM, or API endpoints.

Pipelines are defined as graphs of steps with typed inputs and outputs, enabling reproducible, version-controlled data generation workflows. Distilabel integrates with the Hugging Face Hub for publishing generated datasets and supports batch processing for throughput.

Common use cases include instruction generation, preference pair creation, LLM-as-judge evaluation, and RAG-grounded response synthesis. Distilabel replaces ad-hoc scripts with composable, testable pipeline components.

## Key Concepts

- **Pipeline graphs** - define steps as nodes with typed input/output connections
- **LLM step** - call local or API models with configurable prompts and parameters
- **Task types** - built-in templates for generation, ranking, and classification
- **Batch execution** - parallel processing with rate limiting and retry logic
- **Hub integration** - push generated datasets directly to Hugging Face Hub
- **Argilla export** - send outputs to Argilla for human review workflows
- **Reproducibility** - pipeline definitions are code, versionable in git
- **Scaling** - run on Ray clusters or cloud for large generation jobs

