
import os
from pathlib import Path

import chromadb
from dotenv import load_dotenv
from groq import Groq
from sentence_transformers import SentenceTransformer

load_dotenv()

BASE_DIR = Path(__file__).parent
DB_DIR = BASE_DIR / "chroma_db"
COLLECTION_NAME = "research_papers"
EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"
GROQ_MODEL = "openai/gpt-oss-20b"
TOP_K = 5

_api_key = os.getenv("GROQ_API_KEY")
if not _api_key:
    raise ValueError(
        "GROQ_API_KEY is missing. Add it to your .env file."
    )

_groq_client = Groq(api_key=_api_key)
_embedding_model = None
_collection = None


def get_resources():
    global _embedding_model, _collection

    if _embedding_model is None:
        _embedding_model = SentenceTransformer(EMBEDDING_MODEL)

    if _collection is None:
        client = chromadb.PersistentClient(path=str(DB_DIR))
        _collection = client.get_collection(COLLECTION_NAME)

    return _embedding_model, _collection


def retrieve_chunks(question, top_k=TOP_K):
    model, collection = get_resources()

    if collection.count() == 0:
        return []

    query_embedding = model.encode(
        [question],
        normalize_embeddings=True,
    ).tolist()

    results = collection.query(
        query_embeddings=query_embedding,
        n_results=min(top_k, collection.count()),
        include=["documents", "metadatas", "distances"],
    )

    chunks = []

    for i, document in enumerate(results["documents"][0]):
        metadata = results["metadatas"][0][i]

        chunks.append({
            "text": document,
            "source": metadata.get("source", "Unknown"),
            "page": metadata.get("page", "Unknown"),
            "distance": results["distances"][0][i],
        })

    return chunks



def answer_question(question):
    question = question.strip()

    if not question:
        return "Please enter a question.", []

    # Handle simple greetings without searching the papers.
    greetings = {
        "hi", "hello", "hey", "hii", "good morning",
        "good afternoon", "good evening"
    }

    if question.lower().strip(" !.,?") in greetings:
        return (
            "Hello! 👋 I'm your Research Paper Answer Bot. "
            "Ask me anything about the research papers in my database."
        ), []

    chunks = retrieve_chunks(question)

    if not chunks:
        return (
            "I couldn't find relevant research-paper content. "
            "Please check your indexed papers or try a different question."
        ), []

    context_parts = []

    for i, chunk in enumerate(chunks, start=1):
        context_parts.append(
            f"[Source {i}: {chunk['source']}, page {chunk['page']}]\n"
            f"{chunk['text']}"
        )

    context = "\n\n".join(context_parts)

    prompt = f"""
You are a research-paper assistant.

Answer the user's question using only the research-paper context below.
Do not invent facts, quotations, or citations.
If the context is insufficient, say so clearly.
Cite sources using the exact filename and page number provided.

RESEARCH PAPER CONTEXT:
{context}

USER QUESTION:
{question}
"""

    response = _groq_client.chat.completions.create(
        model=GROQ_MODEL,
        messages=[
            {
                "role": "system",
                "content": (
                    "Answer from the supplied academic passages. "
                    "Use accurate source citations and do not invent quotes."
                ),
            },
            {"role": "user", "content": prompt},
        ],
        max_completion_tokens=1200,
        temperature=0.2,
    )

    answer = response.choices[0].message.content or ""
    return answer, chunks

