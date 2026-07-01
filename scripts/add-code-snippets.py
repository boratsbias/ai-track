#!/usr/bin/env python3
"""Insert ## Code Example sections into critical topic pages."""

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

SNIPPETS = {
    "01-transformer-architecture-tokenization/transformer-core-mechanics/attention-mechanism": '''```python
import torch
import torch.nn.functional as F

def scaled_dot_product_attention(Q, K, V, mask=None):
    d_k = Q.size(-1)
    scores = torch.matmul(Q, K.transpose(-2, -1)) / (d_k ** 0.5)
    if mask is not None:
        scores = scores.masked_fill(mask == 0, float("-inf"))
    weights = F.softmax(scores, dim=-1)
    return torch.matmul(weights, V), weights
```''',

    "01-transformer-architecture-tokenization/transformer-core-mechanics/self-attention": '''```python
# Self-attention: Q, K, V all come from the same input sequence
x = torch.randn(1, 10, 512)  # batch, seq_len, d_model
W_q, W_k, W_v = [torch.randn(512, 64) for _ in range(3)]
Q, K, V = x @ W_q, x @ W_k, x @ W_v
out, attn = scaled_dot_product_attention(Q, K, V)
```''',

    "02-fine-tuning-transformer-architectures/attention-implementation/coding-attention-mechanisms": '''```python
class MultiHeadAttention(nn.Module):
    def __init__(self, d_model, n_heads):
        super().__init__()
        self.n_heads = n_heads
        self.d_k = d_model // n_heads
        self.W_qkv = nn.Linear(d_model, 3 * d_model)

    def forward(self, x, mask=None):
        B, T, C = x.shape
        qkv = self.W_qkv(x).chunk(3, dim=-1)
        q, k, v = [t.view(B, T, self.n_heads, self.d_k).transpose(1, 2) for t in qkv]
        out, _ = scaled_dot_product_attention(q, k, v, mask)
        return out.transpose(1, 2).contiguous().view(B, T, C)
```''',

    "03-inference-optimization-scaling-laws/kv-cache-memory-optimization/flash-attention": '''```python
import torch.nn.functional as F

# PyTorch 2.0+ dispatches to Flash Attention when available
out = F.scaled_dot_product_attention(
    query, key, value,
    attn_mask=None,
    dropout_p=0.0,
    is_causal=True,  # for autoregressive decoding
)
# Check backend: torch.backends.cuda.flash_sdp_enabled()
```''',

    "03-inference-optimization-scaling-laws/kv-cache-memory-optimization/kv-cache": '''```python
# During autoregressive generation, cache past K/V to avoid recomputation
past_key_values = None  # tuple of (K, V) per layer

for token_id in generated_ids:
    outputs = model(
        input_ids=token_id.unsqueeze(0),
        past_key_values=past_key_values,
        use_cache=True,
    )
    past_key_values = outputs.past_key_values
    next_token = outputs.logits[:, -1, :].argmax(dim=-1)
```''',

    "03-inference-optimization-scaling-laws/kv-cache-memory-optimization/pytorch-sdpa": '''```python
with torch.backends.cuda.sdp_kernel(
    enable_flash=True,
    enable_math=True,
    enable_mem_efficient=True,
):
    attn_out = F.scaled_dot_product_attention(q, k, v, is_causal=True)
```''',

    "03-inference-optimization-scaling-laws/positional-encoding-schemes/rope": '''```python
# HuggingFace models apply RoPE internally; manual freq computation:
def rope_freqs(dim, base=10000.0, device="cpu"):
    inv_freq = 1.0 / (base ** (torch.arange(0, dim, 2, device=device).float() / dim))
    return inv_freq

# Applied to Q/K before attention in LLaMA, Mistral, Qwen, etc.
```''',

    "06-sft-peft-preference-alignment/parameter-efficient-fine-tuning/lora": '''```python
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
```''',

    "06-sft-peft-preference-alignment/parameter-efficient-fine-tuning/qlora": '''```python
from transformers import BitsAndBytesConfig
from peft import LoraConfig, get_peft_model

bnb_config = BitsAndBytesConfig(
    load_in_4bit=True,
    bnb_4bit_quant_type="nf4",
    bnb_4bit_use_double_quant=True,
    bnb_4bit_compute_dtype=torch.bfloat16,
)
model = AutoModelForCausalLM.from_pretrained("meta-llama/Llama-3-8B", quantization_config=bnb_config)
model = get_peft_model(model, LoraConfig(r=16, lora_alpha=32, target_modules="all-linear"))
```''',

    "06-sft-peft-preference-alignment/preference-alignment/dpo": '''```python
from trl import DPOTrainer, DPOConfig

training_args = DPOConfig(
    beta=0.1,           # KL penalty strength
    learning_rate=5e-7,
    max_length=1024,
)
trainer = DPOTrainer(
    model=model,
    ref_model=None,     # implicit reference via frozen copy
    train_dataset=preference_dataset,  # {prompt, chosen, rejected}
    args=training_args,
)
trainer.train()
```''',

    "14-embedding-models/embedding-taxonomy-types/dense-embeddings": '''```python
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("BAAI/bge-small-en-v1.5")
embeddings = model.encode(
    ["What is RAG?", "Retrieval augmented generation combines search with LLMs"],
    normalize_embeddings=True,
)
similarity = embeddings[0] @ embeddings[1].T  # cosine sim if normalized
```''',

    "15-langchain-rag/architecture-integrations-lcel/lcel-deep-dive": '''```python
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

chain = (
    ChatPromptTemplate.from_template("Summarize: {text}")
    | ChatOpenAI(model="gpt-4o-mini")
    | StrOutputParser()
)
result = chain.invoke({"text": "Long document here..."})
# chain.batch([...]) and chain.stream({...}) also work
```''',

    "16-foundations-of-rag/foundations-of-rag/vanilla-rag": '''```python
from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain_community.vectorstores import Chroma
from langchain_core.prompts import ChatPromptTemplate

docs = loader.load()
splits = RecursiveCharacterTextSplitter(chunk_size=500).split_documents(docs)
vectorstore = Chroma.from_documents(splits, OpenAIEmbeddings())
retriever = vectorstore.as_retriever(search_kwargs={"k": 4})

prompt = ChatPromptTemplate.from_template(
    "Context:\\n{context}\\n\\nQuestion: {question}"
)
chain = {"context": retriever, "question": RunnablePassthrough()} | prompt | llm
```''',

    "16-foundations-of-rag/foundations-of-rag/chunking-strategies": '''```python
from langchain_text_splitters import RecursiveCharacterTextSplitter

splitter = RecursiveCharacterTextSplitter(
    chunk_size=512,
    chunk_overlap=64,
    separators=["\\n\\n", "\\n", ". ", " ", ""],
)
chunks = splitter.split_documents(documents)
# Rule of thumb: 256-512 tokens with 10-20% overlap for general docs
```''',

    "16-foundations-of-rag/foundations-of-rag/bm25": '''```python
from rank_bm25 import BM25Okapi

corpus = [doc.page_content.split() for doc in chunks]
bm25 = BM25Okapi(corpus)
query_tokens = "transformer attention".split()
scores = bm25.get_scores(query_tokens)
top_indices = sorted(range(len(scores)), key=lambda i: scores[i], reverse=True)[:5]
```''',

    "16-foundations-of-rag/foundations-of-rag/multi-vector-colbert": '''```python
from ragatouille import RAGPretrainedModel

RAG = RAGPretrainedModel.from_pretrained("colbert-ir/colbertv2.0")
RAG.index(index_name="my_corpus", collection=[c.page_content for c in chunks])
results = RAG.search(query="How does late interaction work?", k=3)
```''',

    "17-advanced-rag/advanced-rag-systems/hybrid-rag": '''```python
from langchain.retrievers import EnsembleRetriever
from langchain_community.retrievers import BM25Retriever

bm25_retriever = BM25Retriever.from_documents(splits)
bm25_retriever.k = 5
vector_retriever = vectorstore.as_retriever(search_kwargs={"k": 5})

ensemble = EnsembleRetriever(
    retrievers=[bm25_retriever, vector_retriever],
    weights=[0.4, 0.6],
)
docs = ensemble.invoke("query here")
```''',

    "17-advanced-rag/advanced-rag-systems/rerankers": '''```python
from sentence_transformers import CrossEncoder

reranker = CrossEncoder("cross-encoder/ms-marco-MiniLM-L-6-v2")
pairs = [[query, doc.page_content] for doc in retrieved_docs]
scores = reranker.predict(pairs)
reranked = [doc for _, doc in sorted(zip(scores, retrieved_docs), reverse=True)]
```''',

    "17-advanced-rag/advanced-rag-systems/agentic-rag": '''```python
from langgraph.prebuilt import create_react_agent

tools = [retriever_tool, web_search_tool, calculator_tool]
agent = create_react_agent(llm, tools)

for step in agent.stream({"messages": [("user", "Find Q3 revenue and compare to Q2")]}):
    print(step)  # agent decides when/how to retrieve
```''',

    "19-agent-foundations/mcp/building-mcp-server": '''```python
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("weather")

@mcp.tool()
def get_forecast(city: str) -> str:
    """Get weather forecast for a city."""
    return f"Sunny in {city}"

if __name__ == "__main__":
    mcp.run(transport="stdio")
```''',

    "19-agent-foundations/tool-executor-cross-provider/tool-executor-loop": '''```python
messages = [{"role": "user", "content": "What's the weather in NYC?"}]

while True:
    response = client.chat.completions.create(model="gpt-4o", messages=messages, tools=tools)
    msg = response.choices[0].message
    messages.append(msg)

    if not msg.tool_calls:
        break

    for call in msg.tool_calls:
        result = execute_tool(call.function.name, json.loads(call.function.arguments))
        messages.append({"role": "tool", "tool_call_id": call.id, "content": result})
```''',

    "19-agent-foundations/function-calling-fundamentals/function-calling-lifecycle": '''```python
tools = [{
    "type": "function",
    "function": {
        "name": "search_docs",
        "description": "Search internal documentation",
        "parameters": {
            "type": "object",
            "properties": {"query": {"type": "string"}},
            "required": ["query"],
        },
    },
}]
response = client.chat.completions.create(model="gpt-4o", messages=messages, tools=tools)
```''',

    "19-agent-foundations/pydantic-structured-outputs/pydantic-models": '''```python
from pydantic import BaseModel, Field

class SearchResult(BaseModel):
    title: str = Field(description="Document title")
    score: float = Field(ge=0, le=1)
    snippet: str

class AgentResponse(BaseModel):
    answer: str
    sources: list[SearchResult]
    confidence: float
```''',

    "20-langgraph/langgraph/langgraph-foundations": '''```python
from langgraph.graph import StateGraph, START, END
from typing import TypedDict

class State(TypedDict):
    messages: list

graph = StateGraph(State)
graph.add_node("agent", agent_node)
graph.add_node("tools", tool_node)
graph.add_edge(START, "agent")
graph.add_conditional_edges("agent", should_continue, {"tools": "tools", END: END})
graph.add_edge("tools", "agent")
app = graph.compile()
```''',

    "20-langgraph/langgraph/state-management": '''```python
from langgraph.checkpoint.memory import MemorySaver

checkpointer = MemorySaver()
app = graph.compile(checkpointer=checkpointer)

config = {"configurable": {"thread_id": "user-123"}}
app.invoke({"messages": [("user", "Hello")]}, config)
# Resume same conversation thread on next invoke
app.invoke({"messages": [("user", "What did I just say?")]}, config)
```''',

    "20-langgraph/langgraph/tool-calling-react": '''```python
from langgraph.prebuilt import create_react_agent
from langchain_core.tools import tool

@tool
def multiply(a: int, b: int) -> int:
    """Multiply two numbers."""
    return a * b

agent = create_react_agent(ChatOpenAI(model="gpt-4o-mini"), [multiply])
agent.invoke({"messages": [("user", "What is 23 * 47?")]})
```''',

    "22-prompt-engineering/advanced-reasoning-structured-output/chain-of-thought-prompting": '''```python
prompt = """Solve step by step.

Question: A store sells apples for $2 each. If I buy 3 apples
and pay with a $10 bill, how much change do I get?

Let's think step by step:
1. Cost of 3 apples = 3 x $2 = $6
2. Change = $10 - $6 = $4
Answer: $4"""
```''',

    "23-context-engineering/context-window-rag/rag-as-context-construction": '''```python
def build_context(query: str, retriever, max_tokens: int = 4000) -> str:
    docs = retriever.invoke(query)
    context_parts, token_count = [], 0
    for doc in docs:
        chunk_tokens = len(tokenizer.encode(doc.page_content))
        if token_count + chunk_tokens > max_tokens:
            break
        context_parts.append(doc.page_content)
        token_count += chunk_tokens
    return "\\n\\n---\\n\\n".join(context_parts)
```''',

    "04-llm-lifecycle-pretraining/modern-llm-development-lifecycle/training-objectives/clm": '''```python
# Causal Language Modeling - predict next token
from transformers import AutoModelForCausalLM, Trainer, TrainingArguments

model = AutoModelForCausalLM.from_pretrained("gpt2")
# Labels = input_ids shifted; model predicts token t given tokens 0..t-1
trainer = Trainer(model=model, args=TrainingArguments(output_dir="./clm"), train_dataset=dataset)
```''',

    "18-vector-quantization-multimodal-rag/multimodal-rag/colpali-paradigm": '''```python
from colpali_engine.models import ColPali, ColPaliProcessor

model = ColPali.from_pretrained("vidore/colpali-v1.2")
processor = ColPaliProcessor.from_pretrained("vidore/colpali-v1.2")

# Embed document pages as images - no OCR/chunking pipeline needed
inputs = processor.process_images([page_image])
embeddings = model(**inputs)
```''',

    "07-evaluation-quantization-deployment/quantization-deployment-prep/gptq": '''```python
from auto_gptq import AutoGPTQForCausalLM, BaseQuantizeConfig

quantize_config = BaseQuantizeConfig(bits=4, group_size=128, desc_act=False)
model = AutoGPTQForCausalLM.from_pretrained("meta-llama/Llama-3-8B", quantize_config=quantize_config)
model.quantize(calibration_samples)
model.save_quantized("./llama-3-8b-gptq-4bit")
```''',

    "03-inference-optimization-scaling-laws/scaling-laws-for-llms/scaling-laws-neural-language-models": '''```python
# Kaplan et al. scaling: loss ~ C^(-alpha) where C = compute
import numpy as np

compute = np.array([1e18, 1e19, 1e20, 1e21])
loss = 3.2 * compute ** (-0.076)  # approximate power law fit
# Chinchilla: optimal tokens ~ 20x params for compute-optimal training
```''',
}


def insert_snippet(md_path: Path, code: str) -> bool:
    text = md_path.read_text(encoding="utf-8")
    if "## Code Example" in text:
        return False
    block = f"\n## Code Example\n\n{code.strip()}\n"
    if "## Key Concepts" in text:
        text = text.replace("\n## Key Concepts", block + "\n## Key Concepts", 1)
    else:
        text = text.rstrip() + block + "\n"
    md_path.write_text(text, encoding="utf-8")
    return True


def main():
    updated = 0
    for rel_path, code in SNIPPETS.items():
        md = ROOT / rel_path / "index.md"
        if md.exists() and insert_snippet(md, code):
            updated += 1
            print(f"  + {rel_path}")
        elif not md.exists():
            print(f"  ! missing: {rel_path}")
    print(f"\nAdded code examples to {updated} pages")


if __name__ == "__main__":
    main()
