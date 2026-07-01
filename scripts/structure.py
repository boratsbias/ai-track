"""Canonical module / section / topic tree for the knowledge base."""

MODULES = [
    {
        "num": 1,
        "slug": "01-transformer-architecture-tokenization",
        "title": "Transformer Architecture & Tokenization Foundations",
        "sections": [
            {
                "slug": "transformer-core-mechanics",
                "title": "Transformer Core Mechanics",
                "topics": [
                    ("embeddings-discrete-to-continuous", "Embeddings: From Discrete to Continuous Space"),
                    ("attention-mechanism", "The Attention Mechanism"),
                    ("self-attention", "Self Attention"),
                    ("multihead-attention", "Multihead Attention"),
                    ("masked-multihead-attention", "Masked Multihead Attention"),
                    ("positional-encoding", "Positional Encoding"),
                    ("encoder-decoder-transformers", "Encoder–Decoder Transformers"),
                    ("encoder-only-transformers", "Encoder-Only Transformers"),
                    ("decoder-only-transformers", "Decoder-Only Transformers"),
                    ("cross-attention", "Cross-attention"),
                ],
            },
            {
                "slug": "tokenization-strategies",
                "title": "Tokenization Strategies",
                "topics": [
                    ("taxonomy-of-tokenization", "Taxonomy of Tokenization", [
                        ("word-level", "Word level"),
                        ("subword", "Subword"),
                        ("character-level", "Character level"),
                        ("byte-level", "Byte level"),
                    ]),
                    ("byte-pair-encoding", "Byte Pair Encoding (BPE)"),
                    ("wordpiece", "WordPiece"),
                    ("sentencepiece", "SentencePiece"),
                ],
            },
        ],
    },
    {
        "num": 2,
        "slug": "02-fine-tuning-transformer-architectures",
        "title": "Fine-Tuning Transformer Architectures in Practice",
        "sections": [
            {
                "slug": "attention-implementation",
                "title": "Attention Implementation",
                "topics": [("coding-attention-mechanisms", "Coding Attention Mechanisms")],
            },
            {
                "slug": "fine-tuning-workflows",
                "title": "Fine-Tuning Workflows",
                "topics": [
                    ("fine-tuning-distilbert", "Fine-tuning DistilBERT with Custom Data"),
                    ("fine-tuning-distilgpt", "Fine-tuning DistilGPT with Custom Data"),
                    ("fine-tuning-t5", "Fine-tuning T5 with Custom Data"),
                ],
            },
        ],
    },
    {
        "num": 3,
        "slug": "03-inference-optimization-scaling-laws",
        "title": "Inference Optimization, Attention Variants & Scaling Laws",
        "sections": [
            {
                "slug": "kv-cache-memory-optimization",
                "title": "KV Cache & Memory Optimization",
                "topics": [
                    ("naive-decoding-problem", "The Naive Decoding Problem"),
                    ("kv-cache", "KV Cache"),
                    ("kv-cache-memory-math", "KV Cache Memory Math"),
                    ("flash-attention", "Flash Attention"),
                    ("pytorch-sdpa", "PyTorch SDPA - The Unified Attention API"),
                ],
            },
            {
                "slug": "attention-mechanism-variants",
                "title": "Attention Mechanism Variants",
                "topics": [
                    ("multi-head-attention", "Multi-Head Attention (MHA)"),
                    ("multi-query-attention", "Multi-Query Attention (MQA)"),
                    ("grouped-query-attention", "Grouped-Query Attention (GQA)"),
                    ("multi-head-latent-attention", "Multi-Head Latent Attention (MLA)"),
                    ("paged-attention", "PagedAttention"),
                    ("vllm", "vLLM"),
                ],
            },
            {
                "slug": "positional-encoding-schemes",
                "title": "Positional Encoding Schemes",
                "topics": [("rope", "RoPE")],
            },
            {
                "slug": "scaling-laws-for-llms",
                "title": "Scaling Laws for LLMs",
                "topics": [
                    ("scaling-laws-neural-language-models", "Scaling Laws for Neural Language Models"),
                    ("training-compute-optimal-llms", "Training Compute-Optimal Large Language Models"),
                    ("chinchilla-scaling-laws", "Chinchilla Scaling Laws"),
                ],
            },
        ],
    },
    {
        "num": 4,
        "slug": "04-llm-lifecycle-pretraining",
        "title": "LLM Fine-Tuning Lifecycle & Pre-Training Foundations",
        "sections": [
            {
                "slug": "modern-llm-development-lifecycle",
                "title": "Modern LLM Development Lifecycle",
                "topics": [
                    ("pre-training-vs-post-training", "Pre-training vs Post-training - the two-phase view"),
                    ("what-pre-training-produces", "What pre-training produces (base model)"),
                    ("why-base-models-not-useful", "Why base models are not useful out of the box"),
                    ("training-objectives", "Training objectives recap", [
                        ("clm", "CLM"),
                        ("mlm", "MLM"),
                        ("prefix-lm", "Prefix-LM"),
                    ]),
                ],
            },
            {
                "slug": "pre-training-deep-dive",
                "title": "Pre-Training Deep Dive",
                "topics": [
                    ("data-curation-filtering", "Data curation and filtering at scale"),
                    ("continued-pre-training", "Continued Pre-Training (CPT) for domain adaptation"),
                    ("compute-budget-problem", "The compute budget problem (links back to Scaling Laws)"),
                    ("when-cpt-vs-sft", "When CPT is needed vs jumping straight to SFT"),
                    ("multi-token-prediction", "Multi-Token Prediction (MTP)"),
                ],
            },
        ],
    },
    {
        "num": 5,
        "slug": "05-data-preparation-synthetic-data",
        "title": "Data Preparation & Synthetic Dataset Generation for Fine-Tuning",
        "sections": [
            {
                "slug": "data-preparation-for-fine-tuning",
                "title": "Data Preparation for Fine-Tuning",
                "topics": [
                    ("dataset-formats", "Dataset formats", [
                        ("instruction-pairs", "Instruction pairs"),
                        ("chat-format", "Chat format"),
                    ]),
                    ("chat-templates", "Chat templates", [
                        ("chatml", "ChatML"),
                        ("llama-3", "LLaMA-3"),
                        ("mistral", "Mistral"),
                    ]),
                    ("loss-masking", "Loss Masking", [
                        ("why-it-matters", "Why Loss Masking Matters"),
                        ("what-breaks-without-it", "What Breaks Without Loss Masking"),
                    ]),
                    ("deduplication-filtering-pipelines", "Deduplication and filtering pipelines"),
                ],
            },
            {
                "slug": "synthetic-dataset-generation",
                "title": "Synthetic Dataset Generation",
                "topics": [
                    ("why-data-is-leverage", "Why Data Is the Leverage Point"),
                    ("taxonomy-of-synthetic-data", "The Taxonomy of Synthetic Data"),
                    ("self-instruct", "Self-Instruct"),
                    ("alpaca-scaling-self-instruct", "Alpaca: Scaling Self-Instruct"),
                    ("preference-dataset-generation", "Preference Dataset Generation"),
                    ("llm-as-judge", "LLM-as-Judge"),
                    ("llm-as-judge-scoring", "LLM-as-Judge Scoring"),
                    ("distilabel", "distilabel"),
                    ("datadreamer", "DataDreamer"),
                    ("argilla", "Argilla"),
                    ("model-collapse", "Model Collapse"),
                    ("data-poisoning", "Data Poisoning"),
                    ("building-domain-sft-dataset", "Building a Domain SFT Dataset"),
                ],
            },
        ],
    },
    {
        "num": 6,
        "slug": "06-sft-peft-preference-alignment",
        "title": "Supervised Fine-Tuning, Parameter-Efficient Methods & Preference Alignment",
        "sections": [
            {
                "slug": "parameter-efficient-fine-tuning",
                "title": "Parameter-Efficient Fine-Tuning (PEFT)",
                "topics": [
                    ("intrinsic-dimensionality-insight", "The intrinsic dimensionality insight"),
                    ("lora", "LoRA", [
                        ("lora-math", "LoRA Math"),
                        ("lora-rank", "LoRA Rank"),
                        ("lora-alpha", "LoRA Alpha"),
                        ("lora-target-modules", "LoRA Target Modules"),
                    ]),
                    ("qlora", "QLoRA", [
                        ("qlora-4bit-nf4", "QLoRA 4-bit NF4"),
                        ("qlora-double-quantization", "QLoRA Double Quantization"),
                        ("qlora-paged-optimizers", "QLoRA Paged Optimizers"),
                    ]),
                    ("dora", "DoRA", [
                        ("dora-magnitude-direction", "DoRA Magnitude + Direction"),
                    ]),
                    ("adalora", "AdaLoRA", [
                        ("adalora-adaptive-rank", "AdaLoRA Adaptive Rank"),
                    ]),
                    ("lora-plus", "LoRA+", [
                        ("lora-plus-learning-rates", "LoRA+ Learning Rates"),
                    ]),
                ],
            },
            {
                "slug": "supervised-fine-tuning",
                "title": "Supervised Fine-Tuning (SFT)",
                "topics": [
                    ("sft-stage-1-post-training", "SFT as Stage 1 of every post-training pipeline"),
                    ("instruction-tuning", "Instruction tuning", [
                        ("flan", "FLAN"),
                        ("alpaca", "Alpaca"),
                        ("openhermes", "OpenHermes"),
                    ]),
                    ("chat-conversational-fine-tuning", "Chat / conversational fine-tuning"),
                    ("chain-of-thought-fine-tuning", "Chain-of-Thought fine-tuning"),
                    ("domain-specific-fine-tuning", "Domain-specific fine-tuning best practices"),
                ],
            },
            {
                "slug": "preference-alignment",
                "title": "Preference Alignment",
                "topics": [
                    ("why-sft-alone-not-enough", "Why SFT alone is not enough"),
                    ("rlhf-with-ppo", "RLHF with PPO", [
                        ("ppo-reward-model", "PPO Reward Model"),
                        ("ppo-critic", "PPO Critic"),
                        ("ppo-kl-penalty", "PPO KL Penalty"),
                    ]),
                    ("dpo", "DPO", [
                        ("dpo-direct-optimization", "DPO Direct Optimization"),
                        ("dpo-no-reward-model", "DPO Without Reward Model"),
                    ]),
                ],
            },
        ],
    },
    {
        "num": 7,
        "slug": "07-evaluation-quantization-deployment",
        "title": "Evaluation, Quantization, Deployment & Fine-Tuning Tooling",
        "sections": [
            {
                "slug": "evaluation",
                "title": "Evaluation",
                "topics": [
                    ("why-evaluation-in-workflow", "Why evaluation is part of the fine-tuning workflow"),
                    ("benchmark-types", "Benchmark Types", [
                        ("benchmark-knowledge", "Knowledge Benchmarks"),
                        ("benchmark-reasoning", "Reasoning Benchmarks"),
                        ("benchmark-instruction-following", "Instruction-Following Benchmarks"),
                    ]),
                    ("llm-as-judge-eval", "LLM-as-judge", [
                        ("mt-bench", "MT-Bench"),
                        ("chatbot-arena", "Chatbot Arena"),
                    ]),
                    ("domain-specific-evaluation", "Domain-specific evaluation design"),
                ],
            },
            {
                "slug": "quantization-deployment-prep",
                "title": "Quantization & Deployment Prep",
                "topics": [
                    ("gptq", "GPTQ"),
                    ("awq", "AWQ"),
                    ("bnb-nf4", "BNB NF4"),
                    ("fp8", "FP8"),
                    ("merging-lora-adapters", "Merging LoRA adapters before serving"),
                    ("inference-frameworks", "Inference frameworks", [
                        ("vllm-inference", "vLLM"),
                        ("sglang", "SGLang"),
                    ]),
                    ("serving-multiple-lora", "Serving multiple LoRA adapters from one base model"),
                    ("gguf-format", "GGUF format"),
                    ("llama-cpp", "llama.cpp"),
                    ("speculative-decoding", "Speculative Decoding & Inference"),
                ],
            },
            {
                "slug": "tooling-frameworks",
                "title": "Tooling & Frameworks",
                "topics": [
                    ("huggingface-trl", "HuggingFace TRL", [
                        ("trl-sft", "TRL SFT Trainer"),
                        ("trl-dpo", "TRL DPO Trainer"),
                        ("trl-grpo", "TRL GRPO Trainer"),
                        ("trl-orpo", "TRL ORPO Trainer"),
                    ]),
                    ("unsloth", "Unsloth"),
                    ("axolotl", "Axolotl"),
                    ("llama-factory", "LLaMA-Factory"),
                    ("together-ai", "Together AI"),
                    ("aws-sagemaker", "AWS SageMaker"),
                ],
            },
        ],
    },
    {
        "num": 8,
        "slug": "08-mixture-of-experts",
        "title": "Mixture of Experts (MoE) Architecture for Scaling LLMs",
        "sections": [
            {
                "slug": "mixture-of-experts",
                "title": "Mixture of Experts",
                "topics": [
                    ("dense-model-scaling-problem", "The Dense Model Scaling Problem"),
                    ("moe-idea", "The MoE Idea"),
                    ("moe-architecture-deep-dive", "Architecture Deep Dive"),
                    ("moe-load-balancing", "Load Balancing"),
                    ("training-moe-models", "Training MoE Models"),
                    ("inference-with-moe", "Inference with MoE"),
                    ("moe-variants", "MoE Variants"),
                    ("production-moe-models", "Production MoE Models"),
                    ("moe-vs-dense", "MoE vs Dense", [
                        ("when-to-use-each", "When to Use Each"),
                    ]),
                ],
            },
        ],
    },
    {
        "num": 9,
        "slug": "09-reasoning-models",
        "title": "Reasoning Models, Chain-of-Thought & RL-Only Training",
        "sections": [
            {
                "slug": "reasoning-models",
                "title": "Reasoning Models",
                "topics": [
                    ("what-is-reasoning-model", "What Is a Reasoning Model?"),
                    ("chain-of-thought", "Chain-of-Thought", [
                        ("cot-foundation", "The Foundation"),
                    ]),
                    ("reasoning-training-recipe", "The Training Recipe"),
                    ("deepseek-r1-zero", "DeepSeek-R1-Zero", [
                        ("skipping-sft-entirely", "Skipping SFT Entirely"),
                    ]),
                    ("reasoning-distillation", "Distillation", [
                        ("reasoning-without-rl", "Reasoning Without RL"),
                    ]),
                ],
            },
        ],
    },
    {
        "num": 10,
        "slug": "10-small-language-models-distillation",
        "title": "Small Language Models & Knowledge Distillation",
        "sections": [
            {
                "slug": "small-language-models",
                "title": "Small Language Models",
                "topics": [
                    ("what-is-slm", "What Is a Small Language Model?"),
                    ("why-slms-matter", "Why SLMs Matter"),
                    ("slm-design-philosophy", "The SLM Design Philosophy"),
                    ("key-techniques-slms", "Key Techniques for Building SLMs", [
                        ("technique-knowledge-distillation", "Knowledge Distillation"),
                        ("technique-pruning", "Pruning"),
                        ("technique-quantization", "Quantization"),
                        ("liquid-foundation-models", "Liquid Foundation Models"),
                    ]),
                    ("training-slms-from-scratch", "Training SLMs from Scratch"),
                    ("fine-tuning-slms", "Fine-Tuning SLMs"),
                    ("reasoning-in-slms", "Reasoning in SLMs"),
                    ("slm-vs-llm", "SLM vs LLM", [
                        ("choosing-right-scale", "Choosing the Right Scale"),
                    ]),
                ],
            },
            {
                "slug": "knowledge-distillation",
                "title": "Knowledge Distillation",
                "topics": [
                    ("student-teacher-paradigm", "The Student-Teacher Paradigm"),
                    ("what-is-knowledge", "The Core Problem - What Is Knowledge?"),
                    ("hard-labels-vs-soft-labels", "Hard Labels vs Soft Labels"),
                    ("temperature-scaling", "Temperature Scaling"),
                    ("kl-divergence-loss", "The KL Divergence Loss"),
                    ("attention-transfer", "Attention Transfer"),
                    ("distillation-pipeline", "Building a Distillation Pipeline", [
                        ("step-1-teacher-data", "Step 1: Teacher Data Generation"),
                        ("step-2-student-architecture", "Step 2: Student Architecture Design"),
                        ("step-3-training-student", "Step 3: Training the Student"),
                    ]),
                ],
            },
        ],
    },
    {
        "num": 11,
        "slug": "11-vision-foundations",
        "title": "Vision Foundations: From CNNs to Vision Transformers",
        "sections": [
            {
                "slug": "from-cnn-to-vit",
                "title": "From CNN to ViT Architecture",
                "topics": [
                    ("cnn-to-vision-transformer", "From CNN to Vision Transformer", [
                        ("conceptual-bridge", "The Conceptual Bridge"),
                    ]),
                    ("vit-architecture-deep-dive", "ViT Architecture Deep Dive"),
                    ("image-as-sequence-of-patches", "Image as a Sequence of Patches"),
                    ("patch-embedding", "Patch Embedding"),
                    ("cls-token", "The CLS Token"),
                    ("positional-encoding-2d", "Positional Encoding for 2D Inputs"),
                    ("transformer-encoder-visual-tokens", "Transformer Encoder on Visual Tokens"),
                ],
            },
            {
                "slug": "attention-visualization-cnn-vit",
                "title": "Attention Visualization & CNN vs ViT Tradeoffs",
                "topics": [
                    ("attention-maps", "Attention Maps", [
                        ("what-vit-sees", "What ViT Sees"),
                    ]),
                    ("cnn-vs-vit", "CNN vs ViT", [
                        ("inductive-bias-tradeoff", "Inductive Bias and the Core Tradeoff"),
                    ]),
                ],
            },
            {
                "slug": "pre-trained-vision-encoders",
                "title": "Pre-Trained Vision Encoders",
                "topics": [
                    ("pre-trained-vision-encoders-overview", "Pre-Trained Vision Encoders"),
                    ("clip", "CLIP", [
                        ("contrastive-language-image", "Contrastive Language-Image Pre-training"),
                    ]),
                    ("siglip", "SigLIP", [
                        ("sigmoid-loss-variant", "Sigmoid Loss Variant"),
                    ]),
                    ("dino", "DINO"),
                    ("dinov2", "DINOv2", [
                        ("self-supervised-vision", "Self-Supervised Vision"),
                    ]),
                ],
            },
        ],
    },
    {
        "num": 12,
        "slug": "12-visual-language-models",
        "title": "Visual Language Models (VLMs): Connecting Vision and Text",
        "sections": [
            {
                "slug": "visual-language-models",
                "title": "Visual Language Models",
                "topics": [
                    ("what-is-vlm", "What Is a Visual Language Model?"),
                    ("vlm-architecture", "The VLM Architecture"),
                    ("visual-encoder", "The Visual Encoder"),
                    ("aligner-projector", "The Aligner / Projector"),
                    ("language-model-backbone", "The Language Model Backbone"),
                    ("vision-language-connection", "How Vision and Language Are Connected"),
                ],
            },
        ],
    },
    {
        "num": 13,
        "slug": "13-speech-to-text-whisper",
        "title": "Speech-to-Text Models & Fine-Tuning Whisper",
        "sections": [
            {
                "slug": "speech-ai-stt-foundations",
                "title": "Speech AI & STT Foundations",
                "topics": [
                    ("introduction-speech-ai", "Introduction to Speech AI"),
                    ("stt-foundations", "Speech-to-Text Foundations"),
                    ("whisper-architecture", "Whisper Architecture"),
                ],
            },
            {
                "slug": "whisper-api-stt-pipelines",
                "title": "Whisper API & STT Pipelines",
                "topics": [
                    ("whisper-api", "Speech-to-Text with Whisper API"),
                    ("building-stt-pipelines", "Building STT Pipelines"),
                ],
            },
            {
                "slug": "fine-tuning-whisper",
                "title": "Fine-Tuning Whisper",
                "topics": [
                    ("whisper-dataset-preparation", "Dataset Preparation for Fine-Tuning"),
                    ("fine-tuning-whisper-custom-data", "Fine-Tuning Whisper on Custom Data"),
                ],
            },
        ],
    },
    {
        "num": 14,
        "slug": "14-embedding-models",
        "title": "Embedding Models: Taxonomy, Matryoshka & Fine-Tuning",
        "sections": [
            {
                "slug": "embedding-taxonomy-types",
                "title": "Embedding Taxonomy & Types",
                "topics": [
                    ("advanced-embedding-taxonomy", "Advanced Embedding Taxonomy"),
                    ("dense-embeddings", "Dense Embeddings", [
                        ("dense-baseline", "The Baseline"),
                    ]),
                    ("sparse-embeddings", "Sparse Embeddings", [
                        ("sparse-lexical-signals", "Lexical Signals Preserved"),
                    ]),
                    ("quantized-embeddings", "Quantized Embeddings", [
                        ("float32-to-int8", "Float32 → Int8 / Uint8"),
                    ]),
                    ("binary-embeddings", "Binary Embeddings", [
                        ("maximum-compression", "Maximum Compression"),
                    ]),
                    ("multi-vector-embeddings", "Multi-Vector Embeddings", [
                        ("one-document-many-vectors", "One Document, Many Vectors"),
                    ]),
                ],
            },
            {
                "slug": "matryoshka-embeddings",
                "title": "Matryoshka Embeddings (MRL)",
                "topics": [
                    ("matryoshka-embeddings", "Matryoshka Embeddings", [
                        ("flexible-dimensions", "Flexible Dimensions at Query Time"),
                    ]),
                    ("mrl-training", "How MRL Training Works"),
                    ("mrl-in-production", "Using MRL Embeddings in Production"),
                ],
            },
            {
                "slug": "embedding-fine-tuning",
                "title": "Embedding Fine-Tuning",
                "topics": [
                    ("embedding-fine-tuning-strategies", "Embedding Fine-Tuning Strategies"),
                    ("embedding-fine-tuning", "Embedding Fine-Tuning"),
                ],
            },
        ],
    },
    {
        "num": 15,
        "slug": "15-langchain-rag",
        "title": "LangChain for RAG: Ecosystem, Patterns & Production",
        "sections": [
            {
                "slug": "architecture-integrations-lcel",
                "title": "Architecture, Integrations & LCEL",
                "topics": [
                    ("architecture-ecosystem-2026", "Architecture & Ecosystem 2026"),
                    ("llm-integrations", "LLM Integrations & Model Abstraction"),
                    ("lcel-deep-dive", "LCEL Deep Dive"),
                    ("integrations-ecosystem-2026", "Integrations Ecosystem 2026"),
                ],
            },
            {
                "slug": "prompting-output-parsing-tool-calling",
                "title": "Prompting, Output Parsing & Tool Calling",
                "topics": [
                    ("prompt-engineering-langchain", "Prompt Engineering"),
                    ("structured-output-parsers", "Structured Output & Output Parsers"),
                    ("tool-calling-function-calling", "Tool Calling & Function Calling"),
                ],
            },
            {
                "slug": "memory-retrieval-rag",
                "title": "Memory, Retrieval & RAG",
                "topics": [
                    ("memory-conversation-history", "Memory & Conversation History"),
                    ("document-loaders-text-splitters", "Document Loaders & Text Splitters"),
                    ("embeddings-vector-stores", "Embeddings & Vector Stores"),
                    ("retrieval-advanced-rag", "Retrieval & Advanced RAG"),
                    ("agentic-rag-pipelines", "Agentic RAG & Advanced Pipelines"),
                ],
            },
            {
                "slug": "agents-multimodal-text-to-sql",
                "title": "Agents, Multimodal & Text-to-SQL",
                "topics": [
                    ("agents-legacy-modern", "Agents - Legacy & Modern"),
                    ("multimodal-langchain", "Multimodal", [
                        ("multimodal-images", "Images"),
                        ("multimodal-audio", "Audio"),
                        ("multimodal-documents", "Documents"),
                    ]),
                    ("text-to-sql", "Text-to-SQL & Structured Data"),
                ],
            },
            {
                "slug": "production-observability-security",
                "title": "Production, Observability & Security",
                "topics": [
                    ("callbacks", "Callbacks"),
                    ("tracing-langsmith", "Tracing & LangSmith"),
                    ("production-patterns", "Production Patterns & Best Practices"),
                    ("deploying-langchain-apis", "Building & Deploying LangChain APIs"),
                    ("security-safety", "Security, Safety & Responsible AI"),
                    ("evaluation-langsmith-evals", "Evaluation, Testing & LangSmith Evals"),
                ],
            },
        ],
    },
    {
        "num": 16,
        "slug": "16-foundations-of-rag",
        "title": "Foundations of RAG: Vanilla, Embeddings, Chunking & Retrieval",
        "sections": [
            {
                "slug": "foundations-of-rag",
                "title": "Foundations of RAG",
                "topics": [
                    ("vanilla-rag", "Vanilla RAG"),
                    ("embedding-models-rag", "Embedding Models"),
                    ("chunking-strategies", "Chunking Strategies"),
                    ("bm25", "BM25"),
                    ("splade", "SPLADE"),
                    ("multi-vector-colbert", "Multi Vector COLBERT"),
                ],
            },
        ],
    },
    {
        "num": 17,
        "slug": "17-advanced-rag",
        "title": "Advanced RAG: Query Transformations, Rerankers & Adaptive Retrieval",
        "sections": [
            {
                "slug": "advanced-rag-systems",
                "title": "Advanced RAG Systems",
                "topics": [
                    ("hybrid-rag", "Hybrid RAG"),
                    ("meta-hybrid-rag", "Meta Hybrid RAG"),
                    ("query-transformations", "Query Transformations"),
                    ("rag-evaluations", "RAG Evaluations"),
                    ("rerankers", "Rerankers"),
                    ("self-rag", "Self RAG"),
                    ("corrective-rag", "Corrective RAG"),
                    ("adaptive-rag", "Adaptive RAG"),
                    ("contextual-retrieval", "Contextual Retrieval"),
                    ("agentic-rag", "Agentic RAG"),
                ],
            },
        ],
    },
    {
        "num": 18,
        "slug": "18-vector-quantization-multimodal-rag",
        "title": "Vector Quantization, Multimodal RAG & Emerging Patterns",
        "sections": [
            {
                "slug": "vector-quantization-scaling",
                "title": "Vector Quantization for Scaling",
                "topics": [
                    ("scalar-quantization", "Scalar Quantization"),
                    ("binary-quantization", "Binary Quantization"),
                    ("product-quantization", "Product Quantization"),
                ],
            },
            {
                "slug": "multimodal-rag",
                "title": "Multimodal RAG",
                "topics": [
                    ("colpali-paradigm", "ColPali Paradigm"),
                    ("single-stage-data-parsing", "Single Stage Data Parsing"),
                    ("dual-stage-data-parsing", "Dual Stage Data Parsing"),
                    ("layout-detection", "Layout Detection"),
                    ("ocr-paradigm", "OCR Paradigm"),
                    ("structure-layout-chunking", "Structure Layout Chunking"),
                    ("vl-embeddings", "VL Embeddings"),
                    ("vl-rerankers", "VL Rerankers"),
                    ("multimodal-llms", "Multimodal LLMs"),
                ],
            },
            {
                "slug": "graph-rag",
                "title": "Graph RAG",
                "topics": [
                    ("graph-rag-neo4j", "Building Graph RAG with graph databases like Neo4j"),
                ],
            },
            {
                "slug": "vectorless-rag",
                "title": "Vectorless RAG",
                "topics": [("pageindex", "PageIndex")],
            },
            {
                "slug": "caching-in-rag",
                "title": "Caching in RAG",
                "topics": [
                    ("caching", "Caching"),
                    ("semantic-caching", "Semantic Caching"),
                ],
            },
            {
                "slug": "securing-rag",
                "title": "Securing RAG",
                "topics": [
                    ("pii-masking", "PII Masking"),
                    ("guardrails", "Guardrails"),
                    ("input-guardrails", "Input Guardrails"),
                    ("output-guardrails", "Output Guardrails"),
                    ("prompt-injection-defense", "Prompt Injection Defense"),
                ],
            },
        ],
    },
    {
        "num": 19,
        "slug": "19-agent-foundations",
        "title": "Agent Foundations: Structured Outputs, Function Calling & MCP",
        "sections": [
            {
                "slug": "pydantic-structured-outputs",
                "title": "Pydantic - Data Validation & Structured Outputs",
                "topics": [
                    ("pydantic-installation", "Pydantic Installation"),
                    ("pydantic-models", "Pydantic Models"),
                    ("pydantic-fields", "Pydantic Fields"),
                    ("pydantic-validators", "Pydantic Validators"),
                    ("pydantic-json-parsing", "Pydantic JSON Parsing"),
                    ("pydantic-type-coercion", "Pydantic Type Coercion"),
                    ("pydantic-dataclasses", "Pydantic Dataclasses"),
                    ("pydantic-nested-models", "Pydantic Nested Models"),
                    ("pydantic-validation-decorators", "Pydantic Validation Decorators"),
                    ("pydantic-custom-validators", "Pydantic Custom Validators"),
                    ("pydantic-settings", "Pydantic Settings Management"),
                ],
            },
            {
                "slug": "function-calling-fundamentals",
                "title": "Function Calling Fundamentals",
                "topics": [
                    ("why-function-calling", "Why Function Calling Exists"),
                    ("function-schema-design", "Function Schema Design"),
                    ("function-calling-lifecycle", "The Function Calling Request-Response Lifecycle"),
                ],
            },
            {
                "slug": "parallel-calls-structured-output",
                "title": "Parallel Calls, Constrained Choice & Structured Output",
                "topics": [
                    ("parallel-function-calling", "Parallel Function Calling"),
                    ("forced-constrained-tool-choice", "Forced and Constrained Tool Choice"),
                    ("structured-output-vs-function-calling", "Structured Output vs Function Calling"),
                ],
            },
            {
                "slug": "tool-executor-cross-provider",
                "title": "Tool Executor Loop & Cross-Provider Support",
                "topics": [
                    ("tool-executor-loop", "Building a Tool Executor Loop from Scratch"),
                    ("function-calling-providers", "Function Calling Across Providers"),
                    ("universal-contract", "The Universal Contract"),
                ],
            },
            {
                "slug": "mcp",
                "title": "MCP (Model Context Protocol)",
                "topics": [
                    ("why-mcp-exists", "Why MCP Exists"),
                    ("mcp-architecture", "MCP Architecture"),
                    ("mcp-primitives", "MCP Primitives"),
                    ("mcp-transport", "MCP Transport Layer"),
                    ("building-mcp-server", "Building an MCP Server from Scratch"),
                    ("building-mcp-client", "Building an MCP Client and Connecting to Servers"),
                    ("mcp-security", "MCP Security"),
                    ("mcp-in-production", "MCP in Production"),
                ],
            },
        ],
    },
    {
        "num": 20,
        "slug": "20-langgraph",
        "title": "LangGraph: Stateful, Multi-Agent & Human-in-the-Loop Workflows",
        "sections": [
            {
                "slug": "langgraph",
                "title": "LangGraph",
                "topics": [
                    ("langgraph-foundations", "LangGraph Foundations & Setup"),
                    ("core-graph-concepts", "Core Graph Concepts"),
                    ("state-management", "State Management"),
                    ("nodes", "Nodes"),
                    ("edges-routing", "Edges & Routing"),
                    ("tool-calling-react", "Tool-Calling & ReACT"),
                    ("human-in-the-loop", "Human-in-the-Loop"),
                    ("memory-persistence", "Memory & Persistence"),
                    ("multi-agent-systems", "Multi-Agent Systems"),
                    ("streaming-observability", "Streaming & Observability"),
                    ("langgraph-platform", "LangGraph Platform"),
                ],
            },
        ],
    },
    {
        "num": 21,
        "slug": "21-production-agents",
        "title": "Production Agents: Observability, A2A Protocol & Amazon Bedrock AgentCore",
        "sections": [
            {
                "slug": "agent-observability-tools",
                "title": "Agent Observability Tools",
                "topics": [
                    ("langsmith", "LangSmith"),
                    ("logfire", "Logfire"),
                ],
            },
            {
                "slug": "a2a-protocol",
                "title": "A2A (Agent-to-Agent) Protocol",
                "topics": [
                    ("why-a2a-exists", "Why A2A Exists"),
                    ("a2a-architecture", "A2A Architecture"),
                    ("agent-cards", "Agent Cards"),
                    ("a2a-task-model", "A2A Task Model"),
                    ("a2a-transport", "A2A Transport"),
                    ("building-a2a-server", "Building an A2A-Compliant Agent Server"),
                    ("building-a2a-client", "Building an A2A Client"),
                    ("a2a-vs-mcp", "A2A vs MCP"),
                ],
            },
            {
                "slug": "agentcore-overview-runtime",
                "title": "AgentCore Overview & Runtime",
                "topics": [
                    ("intro-agentcore", "Introduction to Amazon Bedrock AgentCore"),
                    ("agentic-ai-stack", "Agentic AI Stack"),
                    ("agentcore-runtime", "AgentCore Runtime"),
                ],
            },
            {
                "slug": "building-integrating-agents",
                "title": "Building & Integrating Agents",
                "topics": [
                    ("strands-agents-framework", "Building Your First Agent with Strands Agents Framework"),
                    ("langgraph-agentcore", "Integrating LangGraph with AgentCore"),
                ],
            },
            {
                "slug": "memory-gateway-identity",
                "title": "Memory, Gateway & Identity",
                "topics": [
                    ("agentcore-memory", "AgentCore Memory"),
                    ("agentcore-gateway", "AgentCore Gateway"),
                    ("agentcore-identity", "AgentCore Identity"),
                ],
            },
            {
                "slug": "browser-code-execution-deployment",
                "title": "Browser, Code Execution & Deployment",
                "topics": [
                    ("agentcore-browser", "AgentCore Browser"),
                    ("code-interpreter", "Code Interpreter"),
                    ("web-automation", "Web Automation"),
                    ("secure-code-execution", "Secure Code Execution"),
                    ("deploying-agents-production", "Deploying Agents to Production"),
                ],
            },
            {
                "slug": "multi-agent-observability-guardrails",
                "title": "Multi-Agent, Observability & Guardrails",
                "topics": [
                    ("multi-agent-orchestration", "Multi-Agent Orchestration"),
                    ("agentcore-a2a", "Agent-to-Agent (A2A) Protocol"),
                    ("agentcore-observability", "AgentCore Observability"),
                    ("agentcore-policy-guardrails", "AgentCore Policy & Guardrails"),
                ],
            },
        ],
    },
    {
        "num": 22,
        "slug": "22-prompt-engineering",
        "title": "Prompt Engineering: Structure, Techniques & Refinement",
        "sections": [
            {
                "slug": "prompt-anatomy-basic-techniques",
                "title": "Prompt Anatomy & Basic Techniques",
                "topics": [
                    ("anatomy-of-prompt", "Anatomy of a Prompt"),
                    ("zero-shot-prompting", "Zero-Shot Prompting"),
                    ("one-shot-prompting", "One-Shot Prompting"),
                    ("few-shot-prompting", "Few-Shot Prompting"),
                    ("system-prompt-design", "System Prompt Design"),
                    ("role-assignment", "Role Assignment"),
                ],
            },
            {
                "slug": "advanced-reasoning-structured-output",
                "title": "Advanced Reasoning & Structured Output",
                "topics": [
                    ("chain-of-thought-prompting", "Chain-of-Thought Prompting"),
                    ("step-back-prompting", "Step-Back Prompting"),
                    ("output-formatting", "Output Formatting"),
                    ("structured-generation", "Structured Generation"),
                ],
            },
            {
                "slug": "prompt-testing-chaining-refinement",
                "title": "Prompt Testing, Chaining & Self-Refinement",
                "topics": [
                    ("prompt-sensitivity", "Prompt Sensitivity"),
                    ("fragility", "Fragility"),
                    ("robustness-testing", "Robustness Testing"),
                    ("prompt-chaining", "Prompt Chaining"),
                    ("decomposition-strategies", "Decomposition Strategies"),
                    ("meta-prompting", "Meta-Prompting"),
                    ("self-refinement-loops", "Self-Refinement Loops"),
                ],
            },
        ],
    },
    {
        "num": 23,
        "slug": "23-context-engineering",
        "title": "Context Engineering: Memory, Pruning & Retrieval-Augmented Context",
        "sections": [
            {
                "slug": "context-window-rag",
                "title": "Context Window Anatomy & RAG as Context Construction",
                "topics": [
                    ("anatomy-context-window", "Anatomy of a Context Window"),
                    ("rag-as-context-construction", "Retrieval-Augmented Generation as Context Construction"),
                    ("chunking-strategies-context", "Chunking Strategies"),
                    ("impact-on-context-quality", "Impact on Context Quality"),
                ],
            },
            {
                "slug": "memory-architectures-structured-context",
                "title": "Memory Architectures & Structured Context",
                "topics": [
                    ("memory-architectures", "Memory Architectures"),
                    ("tool-results-as-context", "Tool Results as Context"),
                    ("structured-data-as-context", "Structured Data as Context"),
                ],
            },
            {
                "slug": "context-compression-pruning",
                "title": "Context Compression, Pruning & Multi-Turn State",
                "topics": [
                    ("context-compression", "Context Compression"),
                    ("context-pruning", "Context Pruning"),
                    ("multi-turn-conversation-state", "Multi-Turn Conversation State"),
                    ("context-accumulation", "Context Accumulation"),
                ],
            },
        ],
    },
    {
        "num": 24,
        "slug": "24-harness-engineering",
        "title": "Harness Engineering: Evaluation, Benchmarking & Agent CI/CD",
        "sections": [
            {
                "slug": "evaluation-fundamentals-benchmarking",
                "title": "Evaluation Fundamentals & LLM Benchmarking",
                "topics": [
                    ("evaluation-harness-fundamentals", "Evaluation Harness Fundamentals"),
                    ("why-adhoc-testing-fails", "Why ad-hoc testing fails"),
                    ("lm-evaluation-harness", "lm-evaluation-harness"),
                ],
            },
            {
                "slug": "agent-native-evaluation",
                "title": "Agent-Native Evaluation & LLM-as-Judge",
                "topics": [
                    ("inspect-ai", "Inspect AI"),
                    ("llm-as-judge-pipelines", "LLM-as-Judge Pipelines"),
                ],
            },
            {
                "slug": "execution-sandboxes-state-management",
                "title": "Execution Sandboxes, State Management & Agent Harness Patterns",
                "topics": [
                    ("tool-execution-sandboxes", "Tool Execution Sandboxes"),
                    ("secure-code-execution-harness", "Secure Code Execution"),
                    ("agent-state-management", "Agent State Management"),
                    ("checkpointing", "Checkpointing"),
                    ("langgraph-persistence", "LangGraph Persistence"),
                    ("interrupts", "Interrupts"),
                    ("react-loop-harness", "ReAct Loop Harness Patterns"),
                    ("multi-agent-execution-harnesses", "Multi-Agent Execution Harnesses"),
                ],
            },
            {
                "slug": "prompt-regression-agent-cicd",
                "title": "Prompt Regression, Trace-Based Testing & Agent CI/CD",
                "topics": [
                    ("prompt-regression", "Prompt Regression"),
                    ("snapshot-testing", "Snapshot Testing"),
                    ("trace-based-testing", "Trace-Based Testing"),
                    ("agent-cicd-pipelines", "Agent CI/CD Pipelines"),
                ],
            },
        ],
    },
]
