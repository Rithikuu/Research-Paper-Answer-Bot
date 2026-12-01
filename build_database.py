
from pathlib import Path

import chromadb
from pypdf import PdfReader
from sentence_transformers import SentenceTransformer

BASE_DIR = Path(__file__).parent
PAPERS_DIR = BASE_DIR / "data" / "papers"
DB_DIR = BASE_DIR / "chroma_db"

COLLECTION_NAME = "research_papers"
EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"

CHUNK_SIZE = 1000
CHUNK_OVERLAP = 200
BATCH_SIZE = 64


def split_text(text):
    """Split text into overlapping character-based chunks."""
    chunks = []
    start = 0

    while start < len(text):
        end = min(start + CHUNK_SIZE, len(text))
        chunk = text[start:end].strip()

        if chunk:
            chunks.append(chunk)

        if end == len(text):
            break

        start = end - CHUNK_OVERLAP

    return chunks


def main():
    pdf_files = sorted(PAPERS_DIR.glob("*.pdf"))

    if not pdf_files:
        print(f"No PDFs found in: {PAPERS_DIR}")
        print("Download papers before building the database.")
        return

    print(f"Found {len(pdf_files)} PDF files.")
    print("Loading embedding model...")

    model = SentenceTransformer(EMBEDDING_MODEL)

    client = chromadb.PersistentClient(path=str(DB_DIR))

    # Rebuild this project's collection from the current PDFs.
    try:
        client.delete_collection(COLLECTION_NAME)
    except Exception:
        pass

    collection = client.create_collection(
        name=COLLECTION_NAME,
        metadata={"hnsw:space": "cosine"},
    )

    ids = []
    documents = []
    metadatas = []
    total_chunks = 0

    for pdf_path in pdf_files:
        print(f"\nProcessing: {pdf_path.name}")

        try:
            reader = PdfReader(str(pdf_path))

            for page_number, page in enumerate(reader.pages, start=1):
                text = page.extract_text() or ""

                for chunk_index, chunk in enumerate(split_text(text)):
                    ids.append(
                        f"{pdf_path.stem}_p{page_number}_c{chunk_index}"
                    )
                    documents.append(chunk)
                    metadatas.append({
                        "source": pdf_path.name,
                        "page": page_number,
                    })

            print(f"  Extracted {len(reader.pages)} pages.")

        except Exception as error:
            print(f"  Could not process PDF: {error}")

    if not documents:
        print("No extractable text found in the PDFs.")
        return

    print(f"\nCreating embeddings for {len(documents)} chunks...")

    for start in range(0, len(documents), BATCH_SIZE):
        end = start + BATCH_SIZE

        batch_docs = documents[start:end]
        batch_ids = ids[start:end]
        batch_metadata = metadatas[start:end]

        embeddings = model.encode(
            batch_docs,
            normalize_embeddings=True,
            show_progress_bar=False,
        ).tolist()

        collection.add(
            ids=batch_ids,
            documents=batch_docs,
            metadatas=batch_metadata,
            embeddings=embeddings,
        )

        total_chunks += len(batch_docs)
        print(f"  Indexed {total_chunks}/{len(documents)} chunks.")

    print("\n========== DATABASE READY ==========")
    print(f"PDF files: {len(pdf_files)}")
    print(f"Text chunks indexed: {collection.count()}")
    print(f"Database location: {DB_DIR}")


if __name__ == "__main__":
    main()
