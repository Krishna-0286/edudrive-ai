# EduDrive AI: Self-Hosted Private RAG Architecture

An enterprise-grade, fully offline Retrieval-Augmented Generation (RAG) system designed for secure environments (like universities or corporate research labs). This project ensures 100% data sovereignty by running storage, orchestration, and LLM inference entirely on local hardware.

## 🏗️ System Architecture
* **Storage Layer:** Seafile (Local private cloud for document management)
* **Orchestration Layer:** Dify (Vector indexing, chunking, and prompt engineering)
* **Inference Engine:** Ollama running Meta's Llama 3 (Offline LLM)
* **Data Pipeline:** Custom Python automated ingestion scripts (REST API)
* **User Interface:** Custom HTML/JS web portal utilizing Dify's Chat API

## 🔐 Key Features
1. **Zero Cloud Exposure:** No sensitive documents are ever sent to OpenAI, Google, or AWS.
2. **Role-Based Access Control (RBAC):** AI context windows are isolated by department. The Chemical Engineering chatbot physically cannot access the Computer Science vector vaults.
3. **Automated Pipeline:** Python bridges automatically ingest new documents from the file server into the vector database.
4. **Source Citation:** The AI provides exact document citations to prevent LLM hallucination.

## 🚀 Deployment Instructions
1. Clone this repository.
2. Ensure Docker Desktop and Ollama are installed.
3. Pull the Llama 3 model: `ollama run llama3`
4. Spin up the infrastructure: `docker compose up -d`
5. Configure your API keys in `bridge.py` and `index.html`.
6. Run the local frontend by opening `index.html` in any browser.