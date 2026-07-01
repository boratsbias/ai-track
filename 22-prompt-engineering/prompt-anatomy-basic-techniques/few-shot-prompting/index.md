---
title: Few-Shot Prompting
layout: default
---

# Few-Shot Prompting

[Home](/) · [Module 22](/22-prompt-engineering/) · [Prompt Anatomy & Basic Techniques](/22-prompt-engineering/prompt-anatomy-basic-techniques/) · **Few-Shot Prompting**

---

## Overview

Few-shot prompting provides multiple input-output examples (typically 2–8) to establish a pattern the model should follow. It is one of the most reliable techniques for classification, extraction, transformation, and format-constrained generation.

Example selection matters enormously. Diverse examples covering edge cases outperform many similar examples. Order can affect results-some models exhibit recency bias toward the last example. Dynamic few-shot (retrieving relevant examples per query) often beats static sets.

Few-shot consumes context window tokens proportional to example count and length. Balance example richness against available context, especially when combined with long documents or tool results in the same prompt.

## Key Concepts

- 2–8 input-output examples establishing a pattern
- Strong for classification, extraction, and formatting
- Example diversity matters more than example count
- Order effects and recency bias in some models
- Dynamic few-shot: retrieve relevant examples per query
- Token cost scales with example count and length
- Diminishing returns beyond ~5–8 examples typically

## Interview Questions

**Q: What is few-shot prompting and when is it most effective?**
A: Few-shot prompting provides two to eight input-output examples that establish a pattern the model should follow. It works best for classification, extraction, transformation, and format-constrained generation where demonstrating the desired behavior is clearer than describing it in instructions alone.

**Q: Why does example selection matter more than example count?**
A: Diverse examples covering edge cases and boundary conditions teach the model how to generalize. Ten similar examples teach less than three varied ones. Poor example choice causes the model to mimic the wrong pattern or miss cases your production data will hit.

**Q: What is dynamic few-shot and why use it?**
A: Instead of a fixed example set, retrieve the most relevant examples per query from a library using embeddings or keyword search. Dynamic few-shot often outperforms static sets because each prompt gets examples closest to the actual input, improving accuracy on heterogeneous tasks.

**Q: How do you balance few-shot quality against context window limits?**
A: Every example consumes tokens, so rich examples compete with long documents, tool results, and instructions in the same prompt. Aim for concise but representative examples—typically five to eight max—and trim verbosity before adding more examples, since returns diminish quickly beyond that range.


