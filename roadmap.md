# **AI Engineering Roadmap — 16 Weeks**

**YOUR TRANSITION PLAN**

**Software Engineer → AI Engineer → AI System Architect**

Your objective is not simply to learn how to call OpenAI APIs or build chatbots. It is to understand how AI systems work internally, design production-grade AI architectures, implement them, evaluate their performance, and demonstrate your engineering skills through a GitHub portfolio.

With your M.Tech CSE background and experience in React, Next.js, TypeScript, PostgreSQL, and backend development, we can move beyond beginner-level programming and focus on engineering depth.

DURATION

# **16 Weeks**

WEEKLY COMMITMENT

# **10–12 Hrs**

TOTAL LEARNING

# **160–192 Hrs**

FINAL OUTPUT

# **AI Portfolio**

**Our engineering philosophy**

Understand the mathematics → Understand the algorithm → Design the architecture → Implement the system → Evaluate it → Document it.

# **1. Complete 16-week roadmap**

## **Phase 1 — Python for AI Engineering**

Weeks 1–2

Foundation

[The New Python Stack Is Quietly Standardizing Around FastAPI, Pydantic, and Postgres | by Yamishift | May, 2026 | Medium](https://images.openai.com/static-rsc-4/YKTooEiAne20LU_dJ_GizSCw2-Ga8Krt6kgiF62vp6zlb_ZWwrairGVaw7Mhnf6Cx5WFXJkRk_i_4q9YX8fYSqI8pysntZUYy8879vQOWA9Zsq3chJV4wTcne2jTKcB3sEcO-QwsVIUVApXOTw157fS4oRaD041RGcdhRfulW28?purpose=inline)

[medium.com](https://medium.com/%40komalbaparmar007/the-new-python-stack-is-quietly-standardizing-around-fastapi-pydantic-and-postgres-635ca4e31f8a?utm_source=chatgpt.com)

| Week | Topics                                                                                                          | Practical outcome                  |
| ---- | --------------------------------------------------------------------------------------------------------------- | ---------------------------------- |
| 1    | Python vs TypeScript, types, data structures, functions, OOP, modules, virtual environments, package management | Build a Python backend foundation  |
| 2    | FastAPI, Pydantic, async/await, NumPy, pandas, API validation, exception handling                               | Build an asynchronous AI-ready API |

**Important concepts:**

- Python memory model and object references.
- Type hints versus runtime validation.
- NumPy arrays, shapes, dimensions and broadcasting.
- Synchronous versus asynchronous I/O.
- FastAPI dependency injection and lifecycle management.
- Python integration with PostgreSQL.

**Engineering project:** Build an AI document-processing API using FastAPI and Pydantic.

## **Phase 2 — Mathematics and Machine Learning Fundamentals**

Weeks 3–4

Mathematical foundation

[AI & Machine Learning — Series | xDev Asia](https://images.openai.com/static-rsc-4/jTDGF4G3VYQqmfgYEu6tTAdWeKqRS4BTTAsiYR0ED-CXFh2Q6Ff0uWp-HSGAPSqzdJ_lwGb-_5YKRXHDBEPZJRP-YiWQ3z_VwAbCvO0rEURN3sXdtzhHm-wgpv9epKjekF0VG7YRzCczmdyPPkENoZUjitauVMpB12Ubrr1UMMU?purpose=inline)

[xdev.asia](https://xdev.asia/series/ai-machine-learning/?utm_source=chatgpt.com)

| Week | Topics                                                                                                   | Practical outcome                            |
| ---- | -------------------------------------------------------------------------------------------------------- | -------------------------------------------- |
| 3    | Linear algebra, vectors, matrices, dot products, cosine similarity, probability and statistics           | Implement mathematical operations with NumPy |
| 4    | Derivatives, gradients, gradient descent, loss functions, regression, classification, evaluation metrics | Build a basic ML model from scratch          |

**Important concepts:**

- What is a vector space?
- Why do neural networks use matrices?
- How does a dot product measure similarity?
- Why is gradient the derivative of loss?
- How do model parameters get updated?
- What is the difference between training and inference?
- Precision, recall, F1-score and confusion matrices.

**Engineering project:** Implement linear regression and logistic regression using NumPy without relying on an ML training framework.

We will also connect this to the gradient descent concepts we have started exploring.

## **Phase 3 — Transformer Architecture and LLM Mechanics**

Weeks 5–6

Deep AI concepts

[Frontiers | Intelligent data analysis in edge computing with large language models: applications, challenges, and future directions](https://images.openai.com/static-rsc-4/pS4OeqM2WxcFF2aWpULVkedYIyB91EQJGBUT34JMoInNFJMRixpAHpoHLmf_crj9bJo5PCdBdkWR1Py4rGJGvvZrMXVuujlIkNAE4pXsB1hTHYbvSW18_UeXdEYhPd1i6FB5nYKP_hL5LAHRDeh6MORoHswPh5jHyxSQYQY84eo?purpose=inline)

[frontiersin.org](https://www.frontiersin.org/journals/computer-science/articles/10.3389/fcomp.2025.1538277/full?utm_source=chatgpt.com)

| Week | Topics                                                                                                | Practical outcome                          |
| ---- | ----------------------------------------------------------------------------------------------------- | ------------------------------------------ |
| 5    | Neural networks, tokenization, embeddings, positional encoding, self-attention                        | Implement a simplified attention mechanism |
| 6    | Transformer blocks, multi-head attention, feed-forward networks, context windows, inference, sampling | Understand the internal LLM pipeline       |

**Important concepts:**

- How text becomes tokens.
- How tokens become vectors.
- Query, Key and Value matrices.
- Scaled dot-product attention.
- Multi-head attention.
- Why transformers use positional information.
- Temperature, top-k and top-p sampling.
- Context-window limitations.
- KV cache and inference optimization.

**Engineering project:** Implement a simplified self-attention mechanism using NumPy or PyTorch.

## **Phase 4 — Prompt Engineering and Structured Outputs**

Week 7

LLM application engineering

[Function Calling APIs: OpenAI vs Anthropic vs Google](https://images.openai.com/static-rsc-4/78J45KIbZ0i2oteJ10HnbUIQ9yr0V0s8pvLszxYN0sS-gx300kiDuj_FATqD9sUZDnyV5n9t03kM4BP4dtnZ6p1GZMKTewsf9ZitM5BWg6n1uyK5JgCRRib2sYB0trnE7v-ck7tUKIhZbvkW2kxvMWY-jbvi_oJE13slhU5mg2Y?purpose=inline)

[qveris.ai](https://qveris.ai/guides/function-calling/?utm_source=chatgpt.com)

| Topics                             | Practical outcome                 |
| ---------------------------------- | --------------------------------- |
| System and developer instructions  | Build reusable prompt templates   |
| Few-shot prompting                 | Improve output consistency        |
| JSON schema and structured outputs | Generate validated API responses  |
| Function/tool calling              | Connect LLMs to backend functions |
| Deterministic workflows            | Build predictable AI pipelines    |
| Prompt injection                   | Understand input trust boundaries |

**Engineering project:** Build a structured AI extraction API that converts unstructured text into validated JSON.

## **Phase 5 — Retrieval-Augmented Generation (RAG)**

Weeks 8–9

Core AI architecture

[Creating a GPT and vector database-powered fact checker](https://images.openai.com/static-rsc-4/uL_ajObwpKeYUYf1-vhUfE-O4oy3OBNUzn2Ui6ri3A5y-qXyIIJxap9HF1TYNppvrvdLyChWpC5pn9iz-Sk7iqG6SNUIVxoX0F85YztsibiqWAbtcmwillEpuvgBXWfrEkyicruve9xtj4Cn9rozW1rOiB-aWXs6iFg03HmuoLM?purpose=inline)

[linkedin.com](https://www.linkedin.com/pulse/creating-gpt-vector-database-powered-fact-checker-david-kettler?utm_source=chatgpt.com)

| Week | Topics                                                                        | Practical outcome                                 |
| ---- | ----------------------------------------------------------------------------- | ------------------------------------------------- |
| 8    | Embeddings, chunking, document ingestion, vector databases, pgvector          | Build a document ingestion and retrieval pipeline |
| 9    | Hybrid search, metadata filtering, reranking, retrieval evaluation, citations | Build a production-oriented RAG API               |

**Important concepts:**

- Why embeddings represent semantic meaning.
- Chunk size and overlap trade-offs.
- Cosine similarity and distance metrics.
- PostgreSQL with pgvector.
- HNSW and IVFFlat indexes.
- Keyword search versus semantic search.
- Hybrid retrieval.
- Reranking.
- Retrieval precision and recall.
- Hallucination reduction and source citations.

**Engineering project:** Build a document question-answering system with PostgreSQL and pgvector.

## **Phase 6 — AI Agents and Orchestration**

Weeks 10–11

Advanced backend architecture

[Context & Memory Engineering: Building Production‑Grade AI Agents for Enterprises | Medium](https://images.openai.com/static-rsc-4/NlbbJPxfkfYRZNeZRUj9lxgWegfJ4y081-Qw-X6rc2Eub1d8XzTeXzllYIkYWrLP6hqejfyxukhCKCLwAWShEtu2agfbM5NvOFjugFAyDZMXgqJvAstpt-Kt3hU821YCv15nuqul1Vnr1MKnx_ARjZzi6YMHBHSh2gL-ll4jYYQ?purpose=inline)

[medium.com](https://medium.com/%40genai_cybage_software/context-and-memory-engineering-building-intelligent-ai-agents-that-learn-and-adapt-11327f1b3886?utm_source=chatgpt.com)

| Week | Topics                                                                       | Practical outcome                   |
| ---- | ---------------------------------------------------------------------------- | ----------------------------------- |
| 10   | Agents, tools, state machines, orchestration, multi-step reasoning workflows | Build a tool-using AI agent         |
| 11   | Agent memory, MCP, guardrails, retries, human approval, workflow persistence | Build a controlled multi-tool agent |

**Important concepts:**

- LLM versus AI agent.
- Agent loop and state transitions.
- Tool selection and execution.
- Short-term versus long-term memory.
- MCP architecture.
- Tool permissions.
- Retry and timeout handling.
- Idempotency.
- Human-in-the-loop workflows.

**Engineering project:** Build an AI assistant that can search documents, retrieve information, and execute approved backend operations.

## **Phase 7 — Evaluation, Observability and LLMOps**

Weeks 12–13

Production engineering

[Tracelens AI | AI Governance & Observability](https://images.openai.com/static-rsc-4/y8iGImoildpkG9sZZ_loeFcJ06aiGkIaPVK2uX5Kj2g1loZPfQc93_udx6GdEdguVNJXzsQsHQZJ7xlzKUyuXyIO-LN3o6I-fQoLFy8IovD-8bXcbaOXMlwpn_TupZDxWtqeBfxHmPPrsPr6q4MGKOhORNdEMqn1aoBdKIezXDU?purpose=inline)

[tracelensai.com](https://www.tracelensai.com/?utm_source=chatgpt.com)

| Week | Topics                                                                    | Practical outcome                            |
| ---- | ------------------------------------------------------------------------- | -------------------------------------------- |
| 12   | Evaluation datasets, LLM-as-a-judge, retrieval evaluation, answer quality | Create an AI evaluation harness              |
| 13   | Tracing, logging, token usage, latency, caching, cost optimization        | Build AI observability into your application |

**Important concepts:**

- Why normal unit tests are insufficient for LLMs.
- Exact match versus semantic evaluation.
- Faithfulness and answer relevance.
- Retrieval quality.
- LLM-as-a-judge limitations.
- P50, P95 latency.
- Token consumption and cost.
- Prompt caching and semantic caching.
- Production failure analysis.

**Engineering project:** Create an evaluation and observability layer for your RAG application.

## **Phase 8 — Fine-Tuning and Deployment**

Weeks 14–15

Advanced AI infrastructure

[Augmenting LLMs: Fine-Tuning or RAG? - by Damien Benveniste](https://images.openai.com/static-rsc-4/baxh13LBmvjv-F4xU-byGczgsCn1Z-nsdYRuE-kZ3OXMNI1T8NYCMscKCDSP_gDcGeye0BPfLpQ5WKGHumNmhp4jwdI7ycj7ZCSZHh4XoNW1Dv_MFttH4kzP8LfA_UXPMUCrGDj__u8h6iuK9WSqq0hEkIQnKWbK12zNFvo-V0g?purpose=inline)

[newsletter.theaiedge.io](https://newsletter.theaiedge.io/p/augmenting-llms-fine-tuning-or-rag?utm_source=chatgpt.com)

| Week | Topics                                                                            | Practical outcome                                 |
| ---- | --------------------------------------------------------------------------------- | ------------------------------------------------- |
| 14   | Fine-tuning, supervised fine-tuning, LoRA, QLoRA, quantization, datasets          | Understand and run a small fine-tuning experiment |
| 15   | Open-weight models, API models, model serving, GPU inference, scaling, deployment | Deploy an AI backend                              |

**Important concepts:**

- Fine-tuning versus RAG.
- Model weights and trainable parameters.
- Low-rank adaptation.
- Quantization.
- GPU memory requirements.
- Model serving.
- API-based versus self-hosted inference.
- Horizontal scaling and concurrency.
- Deployment and security.

**Engineering project:** Fine-tune or adapt a small open-weight model and expose it through an API.

## **Week 16 — Capstone integration and portfolio**

Final integration

- Integrate the Next.js frontend.
- Connect the FastAPI backend.
- Integrate PostgreSQL and pgvector.
- Implement authentication and authorization.
- Complete RAG and agent workflows.
- Add evaluation and observability.
- Deploy the system.
- Prepare architecture documentation.
- Publish your GitHub portfolio and technical case study.

# **2. Your capstone project**

## **AI Project Intelligence Platform**

Recommended portfolio project

Build a production-oriented AI platform that understands project documents and answers business questions using RAG and controlled AI agents.

An interior project knowledge assistant is a particularly useful real-world domain: it can work with estimates, material specifications, drawings, project schedules and site reports.

[Liru App | Project workflow for interior designers](https://images.openai.com/static-rsc-4/RFlcspEZBzoxlf_mnwwlz_SOmE23gfJ0vXnKSYo6na5Fqv26VBJM1nlCKLJjKUkwT7Ou0pbQ_ApepxIiXz2j8qFNxM37EKfKtB3RO3f5PBaCNbqhvVIrY8LoFODm9Wc5kAu4CDq-izUjH2z5Ha6wl8VEThevKUaHuAvSQhNL4Zk?purpose=inline)

[Paperwise - Self-hosted document intelligence for private PDFs](https://images.openai.com/static-rsc-4/K5Izs2ZpMkVKe4QopaXahjp3oCDK5-hHfKz2iixzHLU_T512xy3Kar-vuY6gx-kRzGUjDNJH7RURC94nqto3STJDQQuP9_jkfCR7BHTdOUMXCKaa-t2KKeeLIx1-_mHUZjhu1TShvmMlTeMKvSvL2OYHMmtDsIfv_nFKLoRGTUo?purpose=inline)

[Nahla AI · Agentic Project Controls](https://images.openai.com/static-rsc-4/5h6zf80gJ-7IEcg2dvLcAFkRUuZtIAb8dZQP_IjkaBjaoFzedhBJfTXgLHtI5lwT5eDzZqRBEkppPR-hzLc3rkTeG9PLIlv6KukBIIeu1d8WIBft2A8Na7uIEz9Y4Yd-IMk-xP_p7gRg2ZqPQORUX8j4BdhTirsR1XLUf90Dfz8?purpose=inline)

[Sterling Collective | Home](https://images.openai.com/static-rsc-4/DfFj3LcH0bQUmbq8FLSpTRw6inqEMv-xIs83JIpMRdXhdEGff4OH297z3f9cu9M_hRAAFJbMQYTICj30kTOTLTMITRHYGUMYE5DwqE-wAcCfdm8fizmt7RH7Bx0cR92QXxSmO379-il7y3I-WQSbvCN1Y1RrN55Cs9B5zB81mlE?purpose=inline)

14

### **What will it do?**

1. Upload project estimates, PDFs and specifications.
2. Extract and process document contents.
3. Generate embeddings.
4. Store vectors in PostgreSQL using pgvector.
5. Ask questions about project information.
6. Retrieve relevant document sections.
7. Generate answers with source citations.
8. Use AI agents for approved project operations.
9. Track AI performance, token usage and cost.

### **Production architecture**

**Next.js + React + TypeScript**

Frontend · Authentication · Dashboard · Chat UI

**FastAPI AI Backend**

REST APIs · Pydantic · Async processing

**RAG Pipeline**

Chunking · Embeddings · Retrieval

**Agent Engine**

Tools · State · Guardrails

**PostgreSQL + pgvector**

Users · Projects · Documents · Embeddings · Metadata

**LLM and Embedding Providers**

Model APIs or self-hosted open-weight models

### **Suggested repository structure**

```plaintext
ai-project-intelligence/
│
├── frontend/
│   ├── app/
│   ├── components/
│   ├── services/
│   └── types/
│
├── backend/
│   ├── app/
│   │   ├── api/
│   │   ├── core/
│   │   ├── services/
│   │   ├── rag/
│   │   ├── agents/
│   │   ├── models/
│   │   └── schemas/
│   └── tests/
│
├── database/
│   ├── migrations/
│   └── schemas/
│
├── evaluations/
│   ├── datasets/
│   └── results/
│
├── docs/
│   ├── architecture.md
│   ├── decisions.md
│   └── learning-log/
│
└── README.md
```

# **3. Weekly learning schedule**

You should spend approximately 11 hours per week.

| Activity                                 | Hours/week |
| ---------------------------------------- | ---------- |
| Conceptual understanding and mathematics | 3          |
| Architecture and design                  | 2          |
| Hands-on implementation                  | 4          |
| Testing and debugging                    | 1          |
| Documentation and revision               | 1          |
| **Total**                                | **11**     |

One important rule: don't move to the next topic just because you finished watching or reading the material. Move forward when you can explain the concept, design its architecture and implement a working example.

# **4. How I will mentor you in every session**

Every lesson will follow your requested four-step engineering approach.

1. **Concept and first principles**

   Understand internal mechanics, mathematical foundations, algorithms and why the concept exists.

2. **System architecture**

   Design the production data flow, component boundaries, database interactions, failure handling and performance trade-offs before coding.

3. **Practical engineering exercise**

   You implement the assignment. I review your code, challenge your architectural decisions, identify edge cases and suggest improvements like a senior engineer.

4. **GitHub learning documentation**

   Each session ends with a Markdown learning log containing:
   - Concept summary.
   - Architecture decision and diagram description.
   - Code snippet or engineering pattern.
   - Pitfalls and measurements.
   - Next steps and open questions.

### **Your expected portfolio by the end**

| Skill                     | Evidence                       |
| ------------------------- | ------------------------------ |
| Python backend            | FastAPI project                |
| Mathematics and ML        | NumPy implementations          |
| Transformer understanding | Attention implementation       |
| LLM engineering           | Structured output API          |
| RAG                       | pgvector document assistant    |
| Agents                    | Multi-tool agent               |
| LLMOps                    | Evaluation and tracing         |
| Fine-tuning               | Adaptation experiment          |
| System architecture       | Complete capstone              |
| Engineering communication | 16-week learning documentation |

# **5. Let's begin: Module 1 — Session 1**

Module 1 · Week 1 · Session 1

# **Python for AI Engineering**

**Topic: Python vs TypeScript — Runtime, Memory Model and Data Structures**

[0xSero (@0xSero) on X](https://images.openai.com/static-rsc-4/A-yINFsSCa2aXJX2MP2RayTFMw9D8M6iSUjThmx6mCStCc181do1PXSsSuffLmS-vHhWlOy9vqE0mjjkKweBwX8AUJyto_W5PDsZTSP-iyO3ZVCdRwuDdbufXt-d80w64NHWQX95Q1pteyrFBP5y3pAHClYQ75MT9QVDEoiTjRY?purpose=inline)

[x.com](https://x.com/0xSero/status/2028981764924788783?utm_source=chatgpt.com)

**What we will learn:**

1. Why Python dominates AI and ML development.
2. Python execution model versus Node.js execution model.
3. Dynamic typing versus static typing.
4. Python objects, references and memory management.
5. Lists, tuples, dictionaries and sets.
6. How Python connects with NumPy and AI frameworks.

**Our first architecture question:**

Why do companies often build the main application in Next.js/Node.js but run their AI and ML services separately using Python and FastAPI?

We will understand this from the runtime, ecosystem, computation and system-design perspectives before writing code.

## **Are you ready to start?**

**Shall we begin Module 1: Session 1?**

Yes, let's start Session 1.

I want to discuss the roadmap first.

Continue

**Our target:** At the end of 16 weeks, you should be able to design, build, evaluate, deploy and explain a production-grade AI application—not just integrate an LLM API.
