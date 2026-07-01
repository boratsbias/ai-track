# AI Engineering Knowledge Base

Structured notes for AI engineering — **24 modules**, **68 sections**, **399 topics** (492 pages total). Covers transformers through production agents, RAG, and harness engineering.

## View as a website

**Local preview:**

```bash
bundle install
python3 scripts/generate-nav.py   # sync sidebar from structure.py
bundle exec jekyll serve
```

Open [http://localhost:4000](http://localhost:4000)

Topic pages include **Overview** and **Key Concepts** throughout. Critical topics also add **Code Example** and **Interview Questions** (spoken-style Q&A).

## Deploy to GitHub Pages

1. Push this repo to GitHub.
2. **Settings → Pages → Build and deployment → Source:** GitHub Actions.
3. Set `url` and `baseurl` in `_config.yml`:
   - User/org site (`username.github.io`): `url: "https://username.github.io"`, `baseurl: ""`
   - Project site (`username.github.io/repo-name`): `url: "https://username.github.io"`, `baseurl: "/repo-name"`

CI (`.github/workflows/pages.yml`) runs `prepare-pages.py`, `generate-nav.py`, and `jekyll build` on push to `main` or `master`.

## Maintainer scripts

Run from the repo root after editing `scripts/structure.py`:

```bash
python3 scripts/scaffold-modules.py          # create missing pages only (safe)
python3 scripts/scaffold-modules.py --force  # overwrite all pages (destructive)
python3 scripts/fix-titles.py                # sync titles from structure.py
python3 scripts/generate-nav.py              # regenerate _data/navigation.yml
python3 scripts/add-code-snippets.py         # add code examples to critical pages
```

`_data/navigation.yml` is committed for local preview but regenerated in CI — always run `generate-nav.py` after structure changes.

## Modules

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
