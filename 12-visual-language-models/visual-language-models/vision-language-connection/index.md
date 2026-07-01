---
title: How Vision and Language Are Connected
layout: default
---

# How Vision and Language Are Connected

[Home](/) · [Module 12](/12-visual-language-models/) · [Visual Language Models](/12-visual-language-models/visual-language-models/) · **How Vision and Language Are Connected**

---

## Overview

Connecting vision and language in a VLM requires aligning two fundamentally different modalities-continuous visual feature vectors and discrete text tokens-into a unified representation the language model can process. This connection happens through the projector (mapping vision features to LLM embedding space) and through training on paired image-text data that teaches cross-modal correspondence.

The connection is not merely concatenation: effective VLMs learn that visual token patterns correspond to semantic concepts the LLM already knows from text training. A projected patch sequence representing a dog should land near text embedding regions associated with "dog," "animal," "pet"-enabling the LLM to reason about visual content using its existing language knowledge.

Training data defines connection quality. Image-caption pairs teach basic object-scene correspondence; visual instruction tuning data (LLaVA-Instruct, ShareGPT4V) teaches the LLM to follow complex visual queries; interleaved image-text documents teach multi-image reasoning. Each data type strengthens different aspects of the vision-language bridge.

The connection architecture enables emergent capabilities: visual reasoning, OCR, chart interpretation, and spatial understanding arise from combining vision encoder perception with LLM reasoning-capabilities neither component possesses alone.

## Key Concepts

- **Cross-modal alignment**: Visual features mapped to regions of LLM embedding space with semantic meaning.
- **Projector as bridge**: Learned transformation connecting continuous vision to discrete language representations.
- **Shared semantic space**: Visual and text tokens occupy same embedding space after projection.
- **Caption pre-training**: Image-text pairs establish basic object and scene name correspondence.
- **Visual instruction tuning**: Complex query-response pairs teach task-following with visual inputs.
- **Emergent capabilities**: OCR, counting, spatial reasoning emerge from vision + language combination.
- **Attention over visual tokens**: LLM self-attention layers integrate visual and text information jointly.
- **Modality gap**: Initial vision-language embedding mismatch is the core challenge the projector resolves.

