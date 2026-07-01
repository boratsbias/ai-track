---
title: The Aligner / Projector
layout: default
---

# The Aligner / Projector

[Home](/) · [Module 12](/12-visual-language-models/) · [Visual Language Models](/12-visual-language-models/visual-language-models/) · **The Aligner / Projector**

---

## Overview

The aligner (also called projector) bridges the vision encoder and language model by mapping visual feature vectors into the LLM's token embedding space. Without this bridge, the LLM-which expects text token embeddings-cannot interpret visual features. The projector is the critical learned component that creates a shared representational space.

The simplest projector is a single linear layer mapping vision hidden dimension to LLM embedding dimension. LLaVA uses a 2-layer MLP with GELU activation, providing slightly more capacity for the alignment mapping. BLIP-2's Q-Former is a more sophisticated aligner: a small transformer with learnable query tokens that extract relevant visual features from the encoder before projection.

Projector training is the first stage of VLM development: freeze both encoder and LLM, train only the projector on large image-caption datasets (LAION, COYO). Once visual tokens land in meaningful regions of LLM embedding space, instruction fine-tuning teaches the LLM to use visual information for conversational tasks.

Projector design significantly affects VLM quality-a too-simple linear map may lose visual detail; an overly complex Q-Former adds parameters and training complexity. The field converged on 2-layer MLP as a strong default before exploring richer aligners.

## Key Concepts

- **Dimension mapping**: Projects vision hidden size (e.g., 1024) to LLM embedding size (e.g., 4096).
- **Linear projector**: Single weight matrix-minimal parameters, used in early LLaVA variants.
- **MLP projector**: 2-layer MLP with nonlinearity-LLaVA default, better alignment capacity.
- **Q-Former (BLIP-2)**: Learnable query tokens cross-attend to vision features for selective extraction.
- **First training stage**: Projector trained alone with frozen encoder and LLM on caption data.
- **Visual token creation**: Each projected patch feature becomes one token in LLM input sequence.
- **Alignment quality**: Good projection places visual tokens in LLM regions associated with visual concepts.
- **Parameter efficiency**: Projector is tiny (few M to tens of M params) vs encoder (300M+) and LLM (7B+).

