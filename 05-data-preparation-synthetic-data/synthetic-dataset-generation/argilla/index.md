---
title: Argilla
layout: default
---

# Argilla

[Home](/) · [Module 05](/05-data-preparation-synthetic-data/) · [Synthetic Dataset Generation](/05-data-preparation-synthetic-data/synthetic-dataset-generation/) · **Argilla**

---

## Overview

Argilla is an open-source data curation platform for AI teams, providing a UI for human annotation, model-assisted labeling, and dataset versioning. In synthetic data pipelines, Argilla serves as the human-in-the-loop review layer after automated generation.

Annotators review LLM-generated examples, accept or reject them, provide preference labels, and flag quality issues through an intuitive web interface. Model-assisted labeling pre-fills suggestions from LLM judges, reducing annotation effort.

Argilla integrates with Distilabel, Hugging Face Datasets, and training frameworks, closing the loop between generation, human review, and fine-tuning.

## Key Concepts

- **Web annotation UI** - human reviewers accept, reject, or edit generated examples
- **Feedback tasks** - rating, ranking, and text classification annotation types
- **Model-assisted labeling** - LLM pre-annotations speed up human review
- **Dataset versioning** - track annotation progress and export snapshots
- **Distilabel integration** - push generated data directly to Argilla datasets
- **Team workflows** - assign annotators, track inter-annotator agreement
- **Quality control** - consensus metrics and gold-standard validation examples
- **Hub export** - publish curated datasets to Hugging Face Hub for training

