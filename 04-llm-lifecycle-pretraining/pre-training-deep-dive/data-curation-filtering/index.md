---
title: Data curation and filtering at scale
layout: default
---

# Data curation and filtering at scale

[Home](/) · [Module 04](/04-llm-lifecycle-pretraining/) · [Pre-Training Deep Dive](/04-llm-lifecycle-pretraining/pre-training-deep-dive/) · **Data curation and filtering at scale**

---

## Overview

**Data curation and filtering** is arguably the most impactful factor in pre-training quality. Raw web crawls contain toxic content, personal information, low-quality text, boilerplate, and duplicated documents that degrade model performance and introduce safety risks. Modern LLM pre-training pipelines invest heavily in multi-stage filtering to produce clean, diverse, high-quality training corpora.

Typical filtering stages include: deduplication (exact and fuzzy), quality scoring (classifier-based or heuristic), language identification, toxicity/PII removal, and domain balancing. LLaMA's pre-training used classifiers trained on Wikipedia references to score document quality. The FineWeb and DCLM projects demonstrated that better filtering alone can match or exceed models trained on much larger unfiltered corpora.

For practitioners doing continued pre-training (CPT), data quality matters even more than quantity. A small, carefully curated domain-specific corpus often outperforms a large, noisy one.

## Key Concepts

- **Deduplication** - Remove exact and near-duplicate documents via MinHash/SimHash; prevents memorization and waste
- **Quality classifiers** - ML models scoring text quality (e.g., Wikipedia-likeness) to filter low-quality content
- **Language filtering** - Keep target languages; remove pages with mixed or undesired language content
- **Toxicity and PII removal** - Filter hate speech, personal information, and harmful content before training
- **Domain balancing** - Control the mix of web, books, code, scientific papers, and other sources
- **Boilerplate removal** - Strip navigation menus, cookie banners, and repeated HTML templates from web pages
- **FineWeb/DCLM** - Open-source curated datasets demonstrating that filtering quality > raw data volume
- **CPT data requirements** - Domain adaptation needs far less data (1–10B tokens) but higher quality standards

