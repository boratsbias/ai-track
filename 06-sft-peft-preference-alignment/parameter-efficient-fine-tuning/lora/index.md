---
title: LoRA
layout: default
---

# LoRA

[Home](/) · [Module 06](/06-sft-peft-preference-alignment/) · [Parameter-Efficient Fine-Tuning (PEFT)](/06-sft-peft-preference-alignment/parameter-efficient-fine-tuning/) · **LoRA**

---

## Overview

LoRA (Low-Rank Adaptation) freezes pre-trained model weights and injects trainable low-rank decomposition matrices into attention and MLP layers. For a weight matrix W, LoRA learns ΔW = BA where B ∈ R^{d×r}, A ∈ R^{r×k}, and rank r ≪ min(d,k).

At inference, LoRA adapters can be merged into base weights (W' = W + BA) with zero latency overhead, or kept separate for hot-swapping adapters. Training updates only A and B, reducing trainable parameters by 10,000× or more for typical configurations.

LoRA is the default PEFT method for LLM fine-tuning due to its simplicity, strong performance parity with full fine-tuning on most tasks, and broad framework support in PEFT, TRL, Axolotl, and Unsloth.

## Code Example

```python
from peft import LoraConfig, get_peft_model

config = LoraConfig(
    r=16,
    lora_alpha=32,
    target_modules=["q_proj", "v_proj"],
    lora_dropout=0.05,
    task_type="CAUSAL_LM",
)
model = get_peft_model(base_model, config)
model.print_trainable_parameters()  # ~0.1% of total params
```

## Key Concepts

- **Low-rank decomposition** - ΔW = B×A with rank r controlling adapter capacity
- **Frozen base weights** - original W unchanged; only A and B receive gradients
- **Scaling factor** - α/r applied to BA; α controls effective learning rate of adapter
- **Target modules** - typically q_proj, k_proj, v_proj, o_proj, and MLP layers
- **Merge at inference** - W' = W + (α/r)BA eliminates adapter overhead
- **Multi-adapter serving** - keep adapters separate for per-request adapter selection
- **Memory savings** - optimizer states only for A and B matrices
- **Hyperparameters** - rank r, alpha α, target modules, dropout on adapter layers

## Interview Questions

**Q: How does LoRA work and why is it parameter-efficient?**
A: LoRA freezes the pre-trained weight matrix W and learns a low-rank update ΔW = BA where B is d×r and A is r×k with rank r ≪ min(d,k). Only A and B receive gradients, reducing trainable parameters by 10,000× or more. At inference, adapters can be merged into W with zero latency overhead, or kept separate for hot-swapping different adapters per request.

**Q: How do you choose LoRA rank and alpha?**
A: Rank r controls adapter capacity—typical values are 8, 16, or 64. Higher rank captures more complex adaptations but uses more memory and risks overfitting. Alpha α is a scaling factor applied as α/r to the adapter output, effectively controlling the adapter's learning rate. Common practice is alpha = 2×rank (e.g., r=16, α=32). Start with r=16 and tune based on task complexity.

**Q: Which modules should you apply LoRA to?**
A: Typically attention projections (q_proj, k_proj, v_proj, o_proj) and MLP layers (gate_proj, up_proj, down_proj). Applying to all linear layers ("all-linear") gives best results but more trainable params. For most tasks, q_proj and v_proj alone capture most of the adaptation benefit. More target modules help on complex domain shifts.

**Q: When would you use LoRA vs full fine-tuning?**
A: LoRA when you have limited GPU memory, want to train multiple task-specific adapters on one base model, or the task doesn't require changing fundamental model behavior. Full fine-tuning when you need maximum performance on a complex task, have sufficient compute, and won't need multiple adapters. LoRA achieves near-parity with full fine-tuning on most downstream tasks.

## Subtopics

- [LoRA Math](./lora-math/)
- [LoRA Rank](./lora-rank/)
- [LoRA Alpha](./lora-alpha/)
- [LoRA Target Modules](./lora-target-modules/)

