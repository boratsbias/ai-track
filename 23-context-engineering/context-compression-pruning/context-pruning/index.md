---
title: Context Pruning
layout: default
---

# Context Pruning

[Home](/) · [Module 23](/23-context-engineering/) · [Context Compression, Pruning & Multi-Turn State](/23-context-engineering/context-compression-pruning/) · **Context Pruning**

---

## Overview

Context pruning removes irrelevant or low-value content from the context window entirely-unlike compression, which transforms content, pruning deletes it. Pruning targets stale tool results, off-topic conversation turns, and redundant retrieved chunks.

Strategies: recency-based (keep last N turns), relevance-based (drop chunks below similarity threshold), importance scoring (LLM or heuristic rates each segment), and hard limits (max tokens per tool result). Pruning runs before each model call.

Aggressive pruning risks removing information needed later. Track what was pruned and enable re-retrieval if the model requests missing context. Some frameworks maintain a full log externally while sending pruned context to the model.

## Key Concepts

- Removes irrelevant content entirely (vs. compressing)
- Targets: stale tool results, off-topic turns, redundant chunks
- Recency-based, relevance-based, and importance scoring
- Hard per-segment token limits
- Runs before each model call to free window space
- Risk: removing info needed in later turns
- Maintain external full log for re-retrieval if needed

## Interview Questions

**Q: How is context pruning different from context compression?**
A: Pruning removes content entirely—deleting stale tool results, off-topic turns, or redundant chunks from what the model sees. Compression transforms content into a shorter representation while preserving some signal. Pruning is simpler and frees more tokens but risks losing information permanently from the active context.

**Q: What content should you target for pruning?**
A: Stale tool results from turns the model no longer needs, off-topic conversation history, redundant retrieved chunks that overlap, and oversized individual segments. Hard per-segment token limits on tool outputs prevent a single call from consuming the entire window.

**Q: What strategies exist for deciding what to prune?**
A: Recency-based pruning keeps the last N turns; relevance-based drops chunks below a similarity threshold; importance scoring uses heuristics or an LLM to rate each segment. Most production systems combine strategies and run pruning before every model call to maximize available window space.

**Q: How do you avoid pruning information the model will need later?**
A: Aggressive pruning can delete context required for follow-up questions. Maintain a full conversation log externally so pruned content can be re-retrieved if the model signals it needs missing information. Some frameworks keep complete history in storage while sending a trimmed view to the LLM.


