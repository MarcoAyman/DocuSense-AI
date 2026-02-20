# DocuSense AI

[![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)](https://www.python.org/) [![FastAPI](https://img.shields.io/badge/FastAPI-0.109+-green.svg)](https://fastapi.tiangolo.com/) [![React](https://img.shields.io/badge/React-Vite-blueviolet.svg)](https://reactjs.org/) [![LlamaIndex](https://img.shields.io/badge/LlamaIndex-RAG-orange.svg)](https://www.llamaindex.ai/) [![Groq](https://img.shields.io/badge/Groq-Llama%203.3-red.svg)](https://groq.com/) [![ChromaDB](https://img.shields.io/badge/ChromaDB-Vector%20DB-brightgreen.svg)](https://www.trychroma.com/) [![Docling](https://img.shields.io/badge/Docling-PDF%20Parser-yellow.svg)](https://github.com/DS4SD/docling) [![HuggingFace](https://img.shields.io/badge/HuggingFace-Embeddings-ff69b4.svg)](https://huggingface.co/) [![Docker](https://img.shields.io/badge/Docker-DevOps-blue.svg)](https://www.docker.com/)

🚀 **Intelligent PDF Chatbot Powered by AI** – Upload PDFs, ask questions, and get insightful answers in seconds. Built with cutting-edge RAG (Retrieval-Augmented Generation) for accurate, context-aware responses.

## 📖 Project Overview

DocuSense AI is a full-stack application that transforms static PDFs into interactive knowledge bases. Users can upload documents, and the system uses advanced AI to parse, index, and query content intelligently. Whether you're analyzing reports, research papers, or manuals, DocuSense provides precise answers backed by vector search and large language models.

Key Features:
- **PDF Ingestion**: Securely upload and process PDFs with OCR support for scanned documents.
- **Smart Querying**: Ask natural language questions and receive context-aware responses.
- **Deduplication**: Content-based hashing ensures no duplicate storage.
- **Scalable Architecture**: Modular design for easy extension (e.g., multi-file support or custom LLMs).
- **User-Friendly Interface**: React-based frontend for seamless interactions.

This project demonstrates professional software engineering practices, including modular code organization, environment management, and API-first design. It's ideal for AI enthusiasts, developers, or teams building document intelligence tools.

## 🛠️ Tech Stack & Key Skills

- **AI & RAG Layer**: LlamaIndex (for RAG pipeline), Docling (PDF parsing with RapidOCR integration), BGE Embeddings (via Hugging Face), Groq API (Llama 3.3 70B for fast inference).
- **Backend**: Python, FastAPI (API framework), Uvicorn (ASGI server), Pydantic (data validation).
- **Frontend**: React (with Vite for blazing-fast builds), JavaScript, CSS3, State Management (e.g., React Hooks or Context API).
- **Database**: ChromaDB (persistent vector database for efficient similarity search).
- **DevOps**: Docker (containerization), Hugging Face Spaces (potential deployment), Linux System Administration (subprocess management for cross-platform launches).

Key Skills Showcased:
- AI/ML Integration (Embeddings, LLMs, Vector Stores).
- Full-Stack Development (API design, frontend reactivity).
- Performance Optimization (Chunking, Overlapping, Hashing).
- Security & Best Practices (CORS, Env Vars, Error Handling).
- Deployment Readiness (Requirements.txt, Subprocess Launching).

## 🏛️ System Architecture

DocuSense AI follows a modular, layered architecture for maintainability and scalability:

1. **Frontend (React/Vite)**: Handles user interactions – PDF uploads, chat queries, and response rendering. Communicates with backend via RESTful APIs.
2. **Backend (FastAPI)**: Exposes endpoints for upload (`/api/upload`) and query (`/api/chat`). Manages file streaming, validation, and routing to the RAG core.
3. **RAG Pipeline (Core AI Logic)**: 
   - **Ingestion**: Parses PDFs using Docling (with OCR via RapidOCR), chunks content, and embeds with BGE models.
   - **Storage**: Uses ChromaDB with content hashing to store vectors efficiently.
   - **Querying**: Retrieves relevant chunks via vector search, augments with Llama 3.3 via Groq for generated responses.
4. **Launcher (Root main.py)**: Orchestrates backend and frontend startup with cross-platform compatibility (Windows/Linux/Mac).
5. **Configuration**: Centralized env vars (.env) for API keys, paths, and settings.

Data Flow:
- Upload PDF → Hash & Check Duplicates → Parse & Chunk → Embed & Index in ChromaDB → Return Collection ID.
- Query → Load Index by ID → Vector Search → LLM Inference → Return Answer.

This setup ensures low latency (Groq's speed), accuracy (RAG), and resource efficiency (local embeddings).

## 🏗️ Project Structure

Here's a detailed breakdown of the repository structure, highlighting key files and their purposes:

```
DocuSense_AI/
├── FastAPI/                      # Backend: FastAPI application (API + server)
│   ├── __init__.py               # (optional) Makes FastAPI a package
│   ├── main.py                   # FastAPI app entry point: server setup, CORS, static files, SPA routing
│   ├── config.py                 # FastAPI app settings (CORS, debug mode, app name, etc.)
│   ├── endpoints.py              # API routes: /upload, /chat, etc.
│   └── pdf_service.py            # Business logic: PDF upload & query handling (calls RAG engine)
├── RAG_Pipeline/             # AI & Logic Core: Manages document processing, storage, and querying
│   ├── storage/              # Storage management utilities
│   │   └── manager.py        # Handles ChromaDB collections with content-based hashing for deduplication
│   ├── __init__.py           # Package initializer: Exports key classes and constants
│   ├── config.py             # Global config: Chunk sizes, paths, model IDs, API keys
│   ├── database.py           # ChromaDB setup: Creates persistent client and vector stores
│   ├── ingestion.py          # PDF parsing: Uses Docling for conversion/OCR and SentenceSplitter for chunking
│   ├── models.py             # Model loader: Initializes embeddings (Hugging Face) and LLM (Groq)
│   └── query_engine.py       # RAG orchestrator: Ingests files, builds indexes, and runs queries
├── REACT/                    # Frontend: React app built with Vite (not detailed here; assume standard structure like src/, public/)
│   ├── src/                  # React source code (components, hooks, etc.)
│   ├── public/               # Static assets (icons, index.html)
│   ├── vite.config.js        # Vite configuration
│   └── package.json          # Frontend dependencies (React, etc.)
├── static/                   # Built frontend assets: Served by FastAPI (e.g., /assets for JS/CSS)
├── .env                      # Environment variables (e.g., GROQ_API_KEY) – Git ignored
├── main.py                   # Root Launcher: Starts backend (FastAPI) and frontend (Vite) via subprocesses
├── requirements.txt          # Python dependencies: Lists all packages (FastAPI, LlamaIndex, ChromaDB, etc.)
├── README.md                 # This file: Project documentation
├── LICENSE                   # MIT License (or your choice)
└── .gitignore                # Ignores temp files, .env, chroma_db, etc.
```

This structure promotes separation of concerns: FastAPI for web, RAG_Pipeline for AI, REACT for UI.

## ⚙️ Setup & Installation

Follow these steps to get DocuSense AI running locally:

### Prerequisites
- Python 3.10+ (install via [python.org](https://www.python.org/))
- Node.js 18+ (for frontend; install via [nodejs.org](https://nodejs.org/))
- Groq API Key (free tier available at [console.groq.com](https://console.groq.com/keys))
- Git (for cloning)

### Steps
1. **Clone the Repository**:
   ```
   git clone https://github.com/yourusername/DocuSense_AI.git
   cd DocuSense_AI
   ```

2. **Set Up Environment**:
   - Create a `.env` file in the root:
     ```
     GROQ_API_KEY=your_groq_key_here
     FRONTEND_URL=http://localhost:5173  # Default Vite port
     ```
   - Install Python dependencies:
     ```
     pip install -r requirements.txt
     ```

3. **Install Frontend Dependencies**:
   ```
   cd REACT
   npm install
   cd ..
   ```

4. **Launch the Application**:
   ```
   python main.py
   ```
   - Backend runs on `http://localhost:8000`
   - Frontend auto-opens at `http://localhost:5173` (or similar Vite port)
   - Access the app in your browser!

5. **Test It Out**:
   - Upload a PDF via the frontend.
   - Ask questions like "Summarize the key points" or "What is the main argument?"

### Docker Deployment (Optional)
For containerized setup:
- Build: `docker build -t docusense-ai .`
- Run: `docker run -p 8000:8000 --env-file .env docusense-ai`
(Assumes a Dockerfile; add one if needed for production.)

### Troubleshooting
- Missing API Key: Ensure `.env` is loaded.
- Port Conflicts: Change ports in `main.py`.
- VRAM Issues: Switch to lighter embeddings in `config.py` (e.g., "BAAI/bge-m3").

## 📝 Additional Information

- **License**: This project is licensed under the MIT License – see [LICENSE](LICENSE) for details.
- **Contributing**: Pull requests welcome! Fork the repo, create a branch (`git checkout -b feature/awesome-feature`), commit changes, and open a PR. Follow PEP8 for Python and ESLint for JS.
- **Roadmap**: Future enhancements include multi-document support, real-time chat, user authentication, and cloud deployment (AWS/Hugging Face).
- **Acknowledgments**: Thanks to LlamaIndex, Groq, and Docling communities for amazing open-source tools.
- **Contact**: For questions, open an issue or reach out via [your email or LinkedIn].

Star ⭐ the repo if you find it useful! Let's build smarter document tools together. 🚀
