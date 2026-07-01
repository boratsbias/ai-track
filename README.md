# AI Engineering Knowledge Base

24 modules · 399 topics — transformers through agents, RAG, and harness engineering.

## Contents

- [01 — Transformer Architecture & Tokenization](./01-transformer-architecture-tokenization/)
- [02 — Fine-Tuning Transformer Architectures](./02-fine-tuning-transformer-architectures/)
- [03 — Inference Optimization & Scaling Laws](./03-inference-optimization-scaling-laws/)
- [04 — LLM Lifecycle & Pre-Training](./04-llm-lifecycle-pretraining/)
- [05 — Data Preparation & Synthetic Data](./05-data-preparation-synthetic-data/)
- [06 — SFT, PEFT & Preference Alignment](./06-sft-peft-preference-alignment/)
- [07 — Evaluation, Quantization & Deployment](./07-evaluation-quantization-deployment/)
- [08 — Mixture of Experts (MoE)](./08-mixture-of-experts/)
- [09 — Reasoning Models](./09-reasoning-models/)
- [10 — Small Language Models & Distillation](./10-small-language-models-distillation/)
- [11 — Vision Foundations](./11-vision-foundations/)
- [12 — Visual Language Models (VLMs)](./12-visual-language-models/)
- [13 — Speech-to-Text & Whisper](./13-speech-to-text-whisper/)
- [14 — Embedding Models](./14-embedding-models/)
- [15 — LangChain for RAG](./15-langchain-rag/)
- [16 — Foundations of RAG](./16-foundations-of-rag/)
- [17 — Advanced RAG](./17-advanced-rag/)
- [18 — Vector Quantization & Multimodal RAG](./18-vector-quantization-multimodal-rag/)
- [19 — Agent Foundations](./19-agent-foundations/)
- [20 — LangGraph](./20-langgraph/)
- [21 — Production Agents](./21-production-agents/)
- [22 — Prompt Engineering](./22-prompt-engineering/)
- [23 — Context Engineering](./23-context-engineering/)
- [24 — Harness Engineering](./24-harness-engineering/)

## Local preview

```bash
bundle install
python3 scripts/generate-nav.py
bundle exec jekyll serve
```

Open [http://localhost:4000](http://localhost:4000)

## Deploy

Push to GitHub → **Settings → Pages → Source: GitHub Actions**. Set `url` and `baseurl` in `_config.yml` for your Pages URL.

## Edit structure

After changing `scripts/structure.py`:

```bash
python3 scripts/scaffold-modules.py   # safe: missing pages only
python3 scripts/generate-nav.py
```

Use `--force` on scaffold only if you want to reset all page content.
