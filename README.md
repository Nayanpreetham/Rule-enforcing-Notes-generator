# Rule-Enforcing Multi-Agent Notes Generator

A production-ready RAG-based system for generating structured notes from documents with rule enforcement and feedback loops.

## Features

- Document upload (PDF, TXT)
- RAG pipeline with FAISS vector database
- Modular multi-agent architecture
- Rule enforcement for consistent note generation
- Feedback loop for continuous improvement
- FastAPI backend with REST API
- CLI interface
- Local file system storage

## Setup

1. Clone or navigate to the project directory.

2. Activate virtual environment:
   ```
   .venv\Scripts\activate
   ```

3. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

4. The `.env` file is configured for local operation (no OpenAI key required).

## Usage

### CLI

- Upload a document: `python main.py upload path/to/document.pdf`
- Generate notes: `python main.py generate "Your query here"`
- Add feedback: `python main.py feedback "Always include references"`

### API

Start the server:
```
python -m api.main
```

Endpoints:
- POST /upload: Upload a document (form-data with file)
- POST /generate: Generate notes (JSON with query)
- POST /feedback: Add feedback (JSON with feedback)

## Demo

1. Upload a sample document.
2. Query for notes: "Summarize the main points"
3. Provide feedback to refine rules.

## Architecture

- **Orchestrator**: Coordinates all agents
- **Retrieval**: Handles document processing and vector search
- **Notes Generator**: Creates structured notes using LLM
- **Rule Enforcer**: Applies rules from memory
- **Feedback Loop**: Learns from user corrections

## Configuration

- LLM: Local demo model (mock structured output for demonstration)
- Embeddings: Sentence-Transformers (all-MiniLM-L6-v2)
- Vector DB: FAISS
- Storage: Local filesystem