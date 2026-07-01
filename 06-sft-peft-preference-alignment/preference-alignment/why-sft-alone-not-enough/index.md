---
title: Why SFT alone is not enough
layout: default
---

# Why SFT alone is not enough

[Home](/) · [Module 06](/06-sft-peft-preference-alignment/) · [Preference Alignment](/06-sft-peft-preference-alignment/preference-alignment/) · **Why SFT alone is not enough**

---

## Overview

SFT teaches models what to say but not reliably which of several valid responses users prefer. A model fine-tuned on demonstrations may produce correct but verbose, unsafe, or stylistically poor outputs because SFT optimizes for imitation, not preference.

SFT datasets contain single reference outputs that may not represent the best possible response. Alignment methods like RLHF and DPO use preference comparisons (chosen vs rejected) to steer the model toward responses humans actually prefer.

Production models universally apply alignment after SFT. Skipping alignment leads to models that follow instructions but produce outputs users find unhelpful, harmful, or misaligned with product requirements.

## Key Concepts

- **Imitation limitation** - SFT mimics demonstrations, not user preferences
- **Single reference** - SFT data has one output; preferences require comparisons
- **Verbosity bias** - SFT models may produce overly long or hedging responses
- **Safety gaps** - SFT alone does not reliably refuse harmful requests
- **Alignment methods** - RLHF, DPO, ORPO optimize for human preferences
- **Preference data** - pairwise comparisons capture nuance single labels cannot
- **Production standard** - all deployed chat models use SFT + alignment pipeline
- **Capability vs alignment** - SFT builds skills; alignment shapes how skills are applied

