
import streamlit as st
from rag_engine import answer_question

st.set_page_config(
    page_title="Research Paper Answer Bot",
    page_icon="📚",
    layout="wide",
)

st.title("📚 Research Paper Answer Bot")
st.caption("Ask questions and get answers grounded in research papers.")

with st.sidebar:
    st.header("About")
    st.write(
        "This assistant retrieves relevant passages from your "
        "research-paper collection and uses Groq to generate answers."
    )

    st.divider()
    st.subheader("Suggested questions")

    suggestions = [
        "What is Retrieval-Augmented Generation (RAG)?",
        "Why are embeddings useful in semantic search?",
        "What are the limitations of RAG?",
        "How does document retrieval work?",
    ]

    for suggestion in suggestions:
        if st.button(suggestion, use_container_width=True):
            st.session_state.pending_question = suggestion

if "messages" not in st.session_state:
    st.session_state.messages = []

if "pending_question" not in st.session_state:
    st.session_state.pending_question = None

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

        if message["role"] == "assistant" and message.get("sources"):
            with st.expander("View retrieved sources"):
                for source in message["sources"]:
                    st.markdown(
                        f"- **{source['source']}**, "
                        f"page {source['page']} "
                        f"(distance: {source['distance']:.4f})"
                    )

question = st.chat_input("Ask a question about your research papers...")

if st.session_state.pending_question:
    question = st.session_state.pending_question
    st.session_state.pending_question = None

if question:
    st.session_state.messages.append(
        {"role": "user", "content": question}
    )

    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):
        with st.spinner("Searching papers and generating an answer..."):
            try:
                answer, sources = answer_question(question)
                st.markdown(answer)

                if sources:
                    with st.expander("View retrieved sources"):
                        for source in sources:
                            st.markdown(
                                f"- **{source['source']}**, "
                                f"page {source['page']} "
                                f"(distance: {source['distance']:.4f})"
                            )

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer,
                    "sources": sources,
                })

            except Exception as error:
                st.error(f"Could not generate an answer: {error}")

