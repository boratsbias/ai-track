---
title: Data Poisoning
layout: default
---

# Data Poisoning

[Home](/) · [Module 05](/05-data-preparation-synthetic-data/) · [Synthetic Dataset Generation](/05-data-preparation-synthetic-data/synthetic-dataset-generation/) · **Data Poisoning**

---

## Overview

Data poisoning injects malicious or adversarial examples into training datasets to manipulate model behavior-inserting backdoors, degrading performance on specific topics, or biasing outputs toward attacker-chosen responses. Synthetic pipelines are especially vulnerable because generated data may include untrusted web sources or compromised third-party datasets.

Poisoning attacks can be triggered by specific prompt patterns at inference time (backdoor triggers) or cause broad quality degradation. Open-source datasets on Hugging Face Hub have documented instances of poisoned fine-tuning data.

Defenses include provenance tracking, anomaly detection on training examples, differential privacy during training, and human review of high-impact data subsets. Treat externally sourced synthetic data as untrusted input.

## Key Concepts

- **Backdoor attacks** - trigger phrases cause model to produce attacker-chosen outputs
- **Availability poisoning** - degrade overall model quality via corrupted examples
- **Targeted bias** - skew model responses on specific topics or demographics
- **Supply chain risk** - poisoned open-source datasets on public hubs
- **Provenance tracking** - record source and generation pipeline for every example
- **Anomaly detection** - flag outliers in embedding space or statistical properties
- **Human audit** - review samples from each data source before training
- **Differential privacy** - limit individual example influence on model weights

