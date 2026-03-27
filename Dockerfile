FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt && \
    pip install langchain-huggingface transformers accelerate streamlit

COPY . .

# Pre-download models
RUN python -c "from langchain_huggingface import HuggingFaceEmbeddings; HuggingFaceEmbeddings(model_name='all-MiniLM-L6-v2'); from transformers import AutoModelForCausalLM, AutoTokenizer; AutoModelForCausalLM.from_pretrained('microsoft/DialoGPT-medium'); print('Models ready')"

EXPOSE 8501 8000

CMD ["streamlit", "run", "streamlit_app.py", "--server.port=8501"]

