conda activate E:\Downloads\end-to-end-agentic\basic-chatbot\venv

To run backend  

$env:PYTHONPATH="src"
uvicorn langgraphagenticai.api.main:app --reload --port 8000