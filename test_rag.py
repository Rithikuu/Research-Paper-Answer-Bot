
from rag_engine import answer_question

question = "What is Retrieval-Augmented Generation (RAG)?"

print("\nQuestion:", question)
answer, sources = answer_question(question)

print("\nAnswer:\n")
print(answer)

print("\nRetrieved sources:")
for source in sources:
    print(
        f"- {source['source']}, "
        f"page {source['page']}, "
        f"distance {source['distance']:.4f}"
    )

