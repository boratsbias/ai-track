---
title: GPTQ
layout: default
---

# GPTQ

[Home](/) · [Module 07](/07-evaluation-quantization-deployment/) · [Quantization & Deployment Prep](/07-evaluation-quantization-deployment/quantization-deployment-prep/) · **GPTQ**

---

## Overview

GPTQ (Generative Pre-trained Transformer Quantization) is a post-training quantization method that compresses model weights to 4-bit or 3-bit precision using approximate second-order information (Hessian) to minimize quantization error.

GPTQ quantizes weights column-by-column, adjusting remaining unquantized weights to compensate for quantization error in previously quantized columns. This optimal brain quantization approach preserves accuracy better than naive rounding at aggressive bit widths.

GPTQ models are widely available on Hugging Face Hub (TheBloke's repositories) and supported by vLLM, TGI, and llama.cpp for efficient inference.

## Code Example

```python
from auto_gptq import AutoGPTQForCausalLM, BaseQuantizeConfig

quantize_config = BaseQuantizeConfig(bits=4, group_size=128, desc_act=False)
model = AutoGPTQForCausalLM.from_pretrained("meta-llama/Llama-3-8B", quantize_config=quantize_config)
model.quantize(calibration_samples)
model.save_quantized("./llama-3-8b-gptq-4bit")
```

## Key Concepts

- **Post-training quantization** - no retraining required; quantize after fine-tuning
- **4-bit/3-bit weights** - aggressive compression with Hessian-guided error correction
- **Column-wise quantization** - sequential column quantization with error compensation
- **Hessian information** - uses second-order statistics to prioritize important weights
- **AutoGPTQ library** - standard implementation for quantizing Hugging Face models
- **Group size** - typically 128; smaller groups = better accuracy, more overhead
- **Inference support** - vLLM, TGI, ExLlama, llama.cpp all support GPTQ models
- **Accuracy tradeoff** - 4-bit GPTQ typically within 1–2% of fp16 on benchmarks

## Interview Questions

**Q: How does GPTQ quantization work?**
A: GPTQ quantizes weights column-by-column using approximate second-order information (Hessian) to minimize quantization error. After quantizing each column, it adjusts remaining unquantized weights to compensate for the error introduced—an approach called optimal brain quantization. This preserves accuracy much better than naive rounding, especially at aggressive 4-bit or 3-bit widths.

**Q: What is the role of the Hessian in GPTQ?**
A: The Hessian captures second-order statistics about how sensitive the loss is to each weight. GPTQ uses this to prioritize which weights are most important and to optimally compensate when quantizing each column. Weights that contribute more to the output get finer quantization treatment, while less important weights can tolerate more aggressive rounding.

**Q: How does GPTQ compare to other quantization methods like AWQ or bitsandbytes?**
A: GPTQ is post-training quantization using calibration data—no retraining needed, works well at 4-bit with Hessian-guided error correction. AWQ protects salient weights identified by activation patterns, often better for 4-bit inference speed. Bitsandbytes (used in QLoRA) quantizes at load time for training, not optimized for inference serving. GPTQ models are widely available on HuggingFace and supported by vLLM, TGI, and llama.cpp.

**Q: When would you use GPTQ vs training-time quantization like QLoRA?**
A: GPTQ is for deployment—compress a fully trained model for efficient inference with no retraining. QLoRA quantizes during fine-tuning to save memory while training adapters. Use GPTQ when you have a finished model and want to reduce inference memory/latency. Use QLoRA when you need to fine-tune a large model on limited hardware. They solve different problems in the model lifecycle.

