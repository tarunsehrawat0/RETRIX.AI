# RETRIX AI

**An intelligent Retrieval-Augmented Generation (RAG) platform for comparing document retrieval pipelines.**

[![Live Demo](https://img.shields.io/badge/Live-Demo-success?style=for-the-badge)](https://retrixai-w2h6x8idjrb9dd7ffsh7gu.streamlit.app/)
[![Python](https://img.shields.io/badge/Python-3.10%2B-blue?style=for-the-badge&logo=python)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-App-red?style=for-the-badge&logo=streamlit)](https://streamlit.io/)

## Live application

Try RETRIX AI: <https://retrixai-w2h6x8idjrb9dd7ffsh7gu.streamlit.app/>

## About

RETRIX AI lets you upload documents, ask questions grounded in their contents, and compare semantic, keyword, and hybrid retrieval. Its benchmark reports retrieval time and document-level relevance metrics against relevant documents selected by the user.

The benchmark evaluates retrieval, not generated-answer correctness. Results depend on the documents, relevance labels, retrieval configuration, and machine running the app.

## Features

- Upload and manage PDF, DOCX, TXT, and CSV documents.
- Split text into fixed-size or semantic chunks.
- Search with semantic vector retrieval, BM25 keyword retrieval, or hybrid retrieval.
- Ask questions about selected documents using an OpenAI language model.
- Compare retrieval pipelines by search time, Precision@5, Recall@5, MRR, and F1@5.
- View cost and token analytics.

## Retrieval benchmark example

The table below uses **illustrative sample values** to demonstrate the benchmark output. It is not a general performance claim or an independently measured comparison across datasets.

| Pipeline | Results | Search time | Precision@5 | Recall@5 | MRR | F1@5 |
|---|---:|---:|---:|---:|---:|---:|
| Semantic search | 1 | 0.08 ms | 1.00 | 1.00 | 1.00 | 1.00 |
| Keyword search | 1 | 0.12 ms | 1.00 | 1.00 | 1.00 | 1.00 |
| Hybrid search | 1 | 0.10 ms | 1.00 | 1.00 | 1.00 | 1.00 |

These example scores represent a tiny case where each pipeline returns one document and that document is labeled relevant. The displayed search time measures retrieval only; it does not include document upload, chunking, embedding generation, or answer generation. Actual measurements will vary.

To run a meaningful evaluation, upload representative documents, enter a benchmark question, and select the documents that contain its answer as the ground truth. Scores are calculated from those labels; they do not measure answer accuracy.

### Example F1@5 graph

![Illustrative F1@5 retrieval benchmark for semantic, keyword, and hybrid search](docs/images/benchmark-preview.svg)

## How it works

![RETRIX AI architecture showing FAISS, BM25, hybrid retrieval, optional reranking, OpenAI answer generation, and retrieval evaluation](docs/images/architecture-preview.svg)

## Technology

- Python and Streamlit
- Sentence Transformers (`all-MiniLM-L6-v2`) for embeddings
- FAISS for vector search
- BM25 for keyword retrieval
- OpenAI API for answer generation
- pandas and Plotly for analytics and visualization

## Run locally

### 1. Clone the repository

```bash
git clone https://github.com/tarunsehrawat0/RETRIX.AI.git
cd RETRIX.AI
```

### 2. Create and activate a virtual environment

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

macOS/Linux:

```bash
source .venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Configure the OpenAI API key

Create a `.env` file in the project root:

```dotenv
OPENAI_API_KEY=your_api_key_here
OPENAI_MODEL=gpt-4o-mini
OPENAI_FALLBACK_MODEL=gpt-5-mini
```

Keep `.env` private; do not commit API keys.

For Streamlit Community Cloud, add the key in the app's **Settings → Secrets** using TOML:

```toml
OPENAI_API_KEY = "your_api_key_here"
OPENAI_MODEL = "gpt-4o-mini"
OPENAI_FALLBACK_MODEL = "gpt-5-mini"
```

### 5. Start the app

```bash
streamlit run app.py
```

Open <http://localhost:8501> in your browser.

## Project layout

```text
backend/       Document processing, chunking, embeddings, and retrieval
evaluation/    Retrieval metrics and benchmark helpers
frontend/      Dashboard styling
generation/    Grounded OpenAI answer generation
storage/       Local index storage
app.py         Streamlit application
```

## Author

**Tarun Sehrawat** — AI / ML and Generative AI enthusiast

If you find RETRIX AI useful, consider giving the [repository](https://github.com/tarunsehrawat0/RETRIX.AI) a star.
