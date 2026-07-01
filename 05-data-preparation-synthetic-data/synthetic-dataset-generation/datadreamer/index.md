---
title: DataDreamer
layout: default
---

# DataDreamer

[Home](/) · [Module 05](/05-data-preparation-synthetic-data/) · [Synthetic Dataset Generation](/05-data-preparation-synthetic-data/synthetic-dataset-generation/) · **DataDreamer**

---

## Overview

DataDreamer is a Python library for orchestrating LLM-powered data generation workflows with emphasis on reproducibility and provenance tracking. It wraps multiple LLM providers and local models behind a unified API, logging every prompt, response, and pipeline step.

Each generated example carries metadata about the generator model, prompt template, and pipeline configuration-essential for debugging quality issues and reproducing datasets months later. DataDreamer supports common patterns like Self-Instruct, evol-instruct, and synthetic QA generation.

The library is particularly useful for research settings where provenance and ablation over generation parameters are required for publication-quality experiments.

## Key Concepts

- **Unified LLM API** - OpenAI, Anthropic, Hugging Face, and local model backends
- **Provenance tracking** - automatic metadata on generator, prompt, and config per example
- **Pipeline steps** - composable generation, filtering, and transformation stages
- **Self-Instruct support** - built-in workflows for instruction bootstrapping
- **Reproducibility** - seed control and logged configurations for exact replay
- **Export formats** - Hugging Face Dataset, JSONL, CSV output
- **Research focus** - designed for ablation studies over generation parameters
- **Caching** - avoid redundant API calls when iterating on downstream steps

