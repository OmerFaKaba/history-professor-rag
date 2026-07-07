# History Professor RAG Assistant

[![Python](https://img.shields.io/badge/Python-3.10+-blue.svg?logo=python&logoColor=white)](https://www.python.org/)
[![LangChain](https://img.shields.io/badge/LangChain-0.1+-green.svg)](https://python.langchain.com/)
[![Google Gemini](https://img.shields.io/badge/Google_Gemini-2.5_Pro-orange.svg?logo=google-gemini&logoColor=white)](https://deepmind.google/technologies/gemini/)
[![ChromaDB](https://img.shields.io/badge/Vector_DB-Chroma-red.svg)](https://www.trychroma.com/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

A highly modular, production-ready Retrieval-Augmented Generation (RAG) system designed to act as an expert history professor. This assistant ingests complex historical documentation (defaulted to the Turkish War of Independence) and provides accurate, context-bounded answers using advanced semantic chunking and state-of-the-art LLMs.

---

## ✨ Key Features

- **Advanced Semantic Chunking:** Utilizes a `SemanticChunker` with a gradient breakpoint threshold to split documents logically based on semantic shifts rather than arbitrary character counts.
- **Persistent Vector Storage:** Leverages `Chroma` for efficient vector retrieval, featuring automated batching (`batch_size=100`) and throttling during the database creation phase to prevent API rate limits.
- **Maximal Marginal Relevance (MMR):** Configured with MMR retrieval (`k=10`, `fetch_k=20`) to maximize information diversity while maintaining strict relevance to the user's query.
- **Strict Fact-Grounded Prompting:** Employs an expert persona that responds *exclusively* using the provided context, gracefully admitting when information is missing instead of hallucinating.
- **Modular Object-Oriented Design:** Clean separation of concerns across configurations, model initialization, document processing, vector storage management, and execution chains.

---

## 🏗️ Project Architecture

The repository is structured to facilitate maintenance and scalability:

```text
├── config.py                # Centralized configuration class managing model constants & paths
├── document_processor.py    # PDF loading and semantic text splitting logic
├── models.py                # ModelFactory for Google GenAI Embeddings and Chat LLM
├── vector_store_manager.py  # Lifecycle management for Chroma DB (Loading, Creating, Batching)
├── rag_chain.py             # Pipeline constructing the LangChain Runnable sequence & execution
├── rag_system.py            # Main orchestrator initializing and binding all sub-components
├── main.py                  # Console UI interface and execution entry point
├── .env.example             # Template file for application environment variables
└── requirements.txt         # List of external dependencies

```

## 🛠️ Tech Stack

- LLM Engine: gemini-2.5-pro (via ChatGoogleGenerativeAI)
- Embeddings: gemini-embedding-2-preview (via GoogleGenerativeAIEmbeddings)
- Orchestration Framework: LangChain (Core, Community, and Experimental)
- Vector Database: ChromaDB (langchain-chroma)
- Document Ingestion: PyPDF (pypdf)

## 🚀 Getting Started

 Prerequisites:
 - Python 3.10 or higher
 - A Google AI Studio API Key (Get one here)
 - Your target PDF document named kurtulus_savasi.pdf placed in the root directory.

Installation:
1. Clone the Repository:
```text
git clone 
cd history-professor-rag

```

2. Set Up a Virtual Environment:
```text
python -m venv venv
source venv/bin/activate  # On Windows use: venv\Scripts\activate

```

3. Install Dependencies:
```text
pip install -r requirements.txt
```

4. Configure Environment Variables:
Create a .env file in the root directory and append your Google API Key:
```text
GOOGLE_API_KEY=your_actual_api_key_here
```



## 💻 Usage
To launch the history assistant console application, simply run:
```text
python main.py
```


Flow of Operation
  1. Database Discovery: The system checks if ./kurtulus_savasi_db exists.

  2. Dynamic Processing: If not found, it triggers DocumentProcessor to read kurtulus_savasi.pdf, chunks it semantically,      filters out empty fragments, and builds the Chroma database in controlled batches.

  3. Interactive Console: Once loaded, you can ask questions directly through the command line. Type exit or quit to end the   session.


