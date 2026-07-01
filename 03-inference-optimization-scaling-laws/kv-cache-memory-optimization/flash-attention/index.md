---
title: Flash Attention
layout: default
---

# Flash Attention

[Home](/) · [Module 03](/03-inference-optimization-scaling-laws/) · [KV Cache & Memory Optimization](/03-inference-optimization-scaling-laws/kv-cache-memory-optimization/) · **Flash Attention**

---

## Overview

**Flash Attention** (Dao et al., 2022) is an IO-aware exact attention algorithm that reduces memory usage from O(n²) to O(n) by tiling computation and avoiding materialization of the full attention matrix. Instead of computing and storing the entire `n × n` attention score matrix in GPU HBM, Flash Attention computes attention in blocks that fit in fast SRAM, fusing the softmax and matrix multiply operations.

Standard attention materializes the full `QK^T` matrix (size `n × n`) in high-bandwidth memory (HBM), which becomes the bottleneck for long sequences. Flash Attention restructures the computation into tiled blocks loaded into on-chip SRAM, computing softmax incrementally using running statistics (online softmax). The result is mathematically identical to standard attention but 2–4× faster with significantly less memory.

Flash Attention 2 further improves work partitioning and parallelism, achieving up to 70% of theoretical GPU FLOPs/s. It is the default attention backend in PyTorch 2.0+ (`scaled_dot_product_attention`) and underpins most production training and inference stacks.

## Code Example

```python
import torch.nn.functional as F

# PyTorch 2.0+ dispatches to Flash Attention when available
out = F.scaled_dot_product_attention(
    query, key, value,
    attn_mask=None,
    dropout_p=0.0,
    is_causal=True,  # for autoregressive decoding
)
# Check backend: torch.backends.cuda.flash_sdp_enabled()
```

## Key Concepts

- **IO-aware algorithm** - Optimizes data movement between slow HBM and fast SRAM, not just FLOP count
- **Tiled computation** - Attention computed in blocks that fit in on-chip memory (~20–40 KB SRAM)
- **Online softmax** - Incrementally computes softmax using running max and sum statistics across tiles
- **Exact attention** - Mathematically identical output to standard attention; not an approximation
- **O(n) memory** - Avoids materializing the full `n × n` attention matrix; critical for long sequences
- **Flash Attention 2** - Improved parallelism across warps and thread blocks; better GPU utilization
- **PyTorch integration** - Enabled via `torch.nn.functional.scaled_dot_product_attention` with `"flash"` backend
- **Training and inference** - Benefits both phases; especially impactful during long-context training

## Interview Questions

**Q: What problem does Flash Attention solve?**
A: Standard attention materializes the full n×n attention score matrix in GPU HBM, which is slow to read/write and scales O(n²) in memory. Flash Attention restructures computation into tiled blocks that fit in fast on-chip SRAM, fusing softmax and matrix multiply while using online softmax with running statistics. It's mathematically exact—not an approximation—but 2–4× faster with O(n) memory instead of O(n²).

**Q: How is Flash Attention different from approximate attention methods like Linformer or Performer?**
A: Flash Attention computes the exact same output as standard attention; it only changes the order and location of computation to minimize HBM access. Approximate methods modify the algorithm itself—using low-rank projections or kernel tricks—to reduce complexity at the cost of accuracy. Flash Attention gives speed and memory wins without any quality tradeoff.

**Q: When would Flash Attention not help?**
A: For very short sequences, the overhead of tiling may not outweigh savings since the full attention matrix is small anyway. It also requires compatible hardware (modern NVIDIA GPUs with sufficient SRAM) and supported head dimensions. On CPU or older GPUs, the standard math backend is used instead.

**Q: How do you enable Flash Attention in PyTorch?**
A: In PyTorch 2.0+, use `torch.nn.functional.scaled_dot_product_attention` with `is_causal=True` for autoregressive models. PyTorch automatically dispatches to the Flash backend when available. You can check with `torch.backends.cuda.flash_sdp_enabled()`. HuggingFace models typically enable it via `attn_implementation="flash_attention_2"`.

