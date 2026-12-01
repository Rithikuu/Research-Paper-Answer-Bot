# 📚 Research Paper Answer Bot

### AI-Powered Research Assistant Using Retrieval-Augmented Generation (RAG)

An AI-powered chatbot that helps users understand academic research papers by asking questions and receiving context-aware answers.

The project uses **Retrieval-Augmented Generation (RAG)** to retrieve relevant information from research papers and generate answers using a Large Language Model (LLM).

---

## 🚀 Project Overview

Research papers often contain complex technical information and require significant time to understand.

The Research Paper Answer Bot simplifies this process by allowing users to ask questions about academic research papers and receive answers based on the indexed documents.

Instead of relying only on the LLM's internal knowledge, the system retrieves relevant text chunks from a vector database and uses them as context to generate answers.

## ✨ Features

- 📄 Research paper PDF processing
- 🧠 Automatic text extraction and chunking
- 🔍 Semantic search using vector embeddings
- 🗄️ ChromaDB vector database
- 🤖 Groq-powered AI answer generation
- 💬 Interactive Streamlit chatbot interface
- 📖 Retrieved source references with PDF page information
- 📚 arXiv research paper downloading

## 🏗️ System Architecture

```text
        Research Papers (arXiv PDFs)
                    |
                    v
             PDF Extraction
                    |
                    v
             Text Chunking
                    |
                    v
          Sentence Transformers
             (Embeddings)
                    |
                    v
              ChromaDB
           (Vector Database)
                    |
                    v
          User Asks a Question
                    |
                    v
          Semantic Retrieval
             (Top 5 Chunks)
                    |
                    v
              Groq LLM
                    |
                    v
          AI-Generated Answer
                    |
                    v
             Streamlit UI
```

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | User interface |
| ChromaDB | Vector database |
| Sentence Transformers | Text embeddings |
| PyPDF | PDF text extraction |
| Groq API | AI answer generation |
| arXiv API | Research paper discovery and downloading |

### Models

- **Embedding Model:** `sentence-transformers/all-MiniLM-L6-v2`
- **LLM:** `openai/gpt-oss-20b` (through Groq API)

## 📂 Project Structure

```text
Research-Paper-Answer-Bot/
│
├── app.py
├── rag_engine.py
├── build_database.py
├── download_arxiv.py
├── test_groq.py
├── test_rag.py
├── requirements.txt
├── .gitignore
│
├── data/
│   └── papers/
│
├── chroma_db/
│
└── README.md
```

*Note: The `data/papers/` and `chroma_db/` folders are generated locally and are excluded from GitHub.*

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Rithikuu/Research-Paper-Answer-Bot.git
```

### 2. Navigate to the project folder

```bash
cd Research-Paper-Answer-Bot
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the virtual environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure the Groq API key

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
```

Get your API key from [Groq Console](https://console.groq.com/keys).

**Important:** Never upload your `.env` file or share your API key publicly.

## ▶️ Running the Project

### Step 1: Download research papers

```bash
python download_arxiv.py
```

### Step 2: Build the vector database

```bash
python build_database.py
```

### Step 3: Launch the chatbot

```bash
streamlit run app.py
```

The application will open in your browser.

## 🧪 Testing

Test the Groq API connection:

```bash
python test_groq.py
```

Test the RAG retrieval and answer generation:

```bash
python test_rag.py
```

## 🔮 Future Improvements

- Support for larger PDF documents
- Multiple document uploads
- Improved retrieval accuracy
- Hybrid search and reranking
- Conversation history
- Research paper summarization
- Comparison of multiple research papers
- Export AI-generated answers as PDF

## 🎯 Project Objective

To develop an intelligent research assistant that reduces the time required to understand academic papers by combining semantic search, vector databases, and Large Language Models.

## 👨‍💻 Developer

**Rithik**

GitHub: [@Rithikuu](https://github.com/Rithikuu)

Project Repository: [Research-Paper-Answer-Bot](https://github.com/Rithikuu/Research-Paper-Answer-Bot)

---

⭐ If you find this project interesting, consider giving it a star!

**Built with Python, RAG, ChromaDB and Groq AI.**
