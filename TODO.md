# Task: Make Rule Enforcing Notes Generator run without issues (no OpenAI key, use local alternatives)

## Approved Plan Steps

1. [ ] Check/activate/create virtual environment (.venv exists)
2. [ ] Install dependencies (pip install -r requirements.txt)
3. [ ] Create .env with local config (no OpenAI key)
4. [ ] Read agents/retrieval.py, notes_generator.py, rule_enforcer.py, feedback_loop.py to understand/plan local LLM changes
5. [ ] Modify config/settings.py for local LLM/embeddings
6. [ ] Update agents to use local models (e.g., Ollama, HuggingFace)
7. [ ] Handle initial index creation (make RetrievalAgent.load_index safe)
8. [ ] Test CLI: upload sample, generate notes
9. [ ] Test API server
10. [ ] Debug/fix any remaining issues
11. [ ] Complete

Current progress: Steps 1-6 completed (local LLM setup). Testing CLI.
5. [x] Update agents to use local models
Download DialoGPT-medium first run (~350MB), then runs offline.

