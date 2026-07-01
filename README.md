# AI Engineering Knowledge Base

A modular, scalable documentation structure for AI engineering - 24 modules from transformer foundations to harness engineering.

## View as a website

**Local preview:**

```bash
bundle install
python3 scripts/generate-nav.py
bundle exec jekyll serve
```

Open [http://localhost:4000](http://localhost:4000)

Each critical topic page includes **Overview**, **Key Concepts**, **Code Example** (where applicable), and **Interview Questions** with spoken-style Q&A answers.

**Regenerate structure** (after editing `scripts/structure.py`):

```bash
python3 scripts/scaffold-modules.py          # safe: only creates missing pages
python3 scripts/scaffold-modules.py --force  # destructive: overwrites all content
python3 scripts/fix-titles.py              # sync titles from structure.py
python3 scripts/generate-nav.py
python3 scripts/add-code-snippets.py         # add code examples to critical pages
```

**GitHub Pages:** Push to GitHub, enable Pages (source: GitHub Actions).

## Structure

24 modules, each with sections and topics:

| Module | Title |
|--------|-------|
| 01 | Transformer Architecture & Tokenization Foundations |
| 02 | Fine-Tuning Transformer Architectures in Practice |
| 03 | Inference Optimization, Attention Variants & Scaling Laws |
| 04 | LLM Fine-Tuning Lifecycle & Pre-Training Foundations |
| 05 | Data Preparation & Synthetic Dataset Generation |
| 06 | SFT, PEFT & Preference Alignment |
| 07 | Evaluation, Quantization, Deployment & Tooling |
| 08 | Mixture of Experts (MoE) |
| 09 | Reasoning Models |
| 10 | Small Language Models & Knowledge Distillation |
| 11 | Vision Foundations |
| 12 | Visual Language Models (VLMs) |
| 13 | Speech-to-Text & Whisper |
| 14 | Embedding Models |
| 15 | LangChain for RAG |
| 16 | Foundations of RAG |
| 17 | Advanced RAG |
| 18 | Vector Quantization & Multimodal RAG |
| 19 | Agent Foundations |
| 20 | LangGraph |
| 21 | Production Agents |
| 22 | Prompt Engineering |
| 23 | Context Engineering |
| 24 | Harness Engineering |
