

import streamlit as st

from src.document_processor import process_uploaded_pdf
from src.rag_pipeline import ask_question


# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="AI PDF RAG Chatbot",
    page_icon="📚",
    layout="wide"
)
# ==========================================
# SIDEBAR
# ==========================================

with st.sidebar:

    st.title("🤖 AI PDF Assistant")

    st.write(
        "Upload your PDF documents and ask questions "
        "using AI-powered document search."
    )

    st.divider()

    st.subheader("🛠️ Technologies Used")

    st.markdown("""
    - Python
    - Streamlit
    - PyMuPDF
    - Sentence Transformers
    - ChromaDB
    - Ollama (Qwen 2.5)
    """)

    st.divider()

    # How to Use
    with st.expander("📖 How to Use"):

        st.markdown("""
        **Follow these steps:**

        1. Upload one or more PDF documents.
        2. Wait until PDF processing is completed.
        3. Select a PDF from the document list.
        4. Ask questions about the selected PDF.
        5. Use suggested questions for quick answers.
        6. Generate a document summary.
        7. Download the summary if required.
        8. Clear the chat when needed.
        """)

    st.caption("AI PDF RAG Chatbot | Portfolio Project")
# Custom CSS
st.markdown("""
<style>

.main {
    background-color: #f8fafc;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
}

.stButton button {
    border-radius: 8px;
    font-weight: 600;
}

.stChatMessage {
    border-radius: 12px;
}

</style>
""", unsafe_allow_html=True)
# ==========================================
# 2. APPLICATION TITLE
# ==========================================

st.title("📚 AI PDF RAG Chatbot")

st.write(
    "Upload PDFs and ask questions about their content."
)


# ==========================================
# 3. SESSION STATE INITIALIZATION
# ==========================================

if "previous_document_id" not in st.session_state:
    st.session_state.previous_document_id = None

if "document_id" not in st.session_state:
    st.session_state.document_id = None

if "document_name" not in st.session_state:
    st.session_state.document_name = None

if "messages" not in st.session_state:
    st.session_state.messages = []

if "documents" not in st.session_state:
    st.session_state.documents = {}

if "chat_history" not in st.session_state:
    st.session_state.chat_history = {}

# ==========================================
# DOCUMENT DASHBOARD
# ==========================================

st.divider()

st.subheader("📊 Document Dashboard")

# Calculate dashboard metrics
total_pdfs = len(st.session_state.documents)

total_pages = sum(
    document["total_pages"]
    for document in st.session_state.documents.values()
)

total_chunks = sum(
    document["total_chunks"]
    for document in st.session_state.documents.values()
)

# Display metrics
col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        label="Uploaded PDFs",
        value=total_pdfs
    )

with col2:
    st.metric(
        label="Total Pages",
        value=total_pages
    )

with col3:
    st.metric(
        label="Total Chunks",
        value=total_chunks
    )

st.divider()


# ==========================================
# UPLOADED DOCUMENT DETAILS
# ==========================================

st.subheader("📚 Uploaded Documents")

if st.session_state.documents:

    document_details = []

    for filename, document in st.session_state.documents.items():

        document_details.append({
            "PDF Name": filename,
            "Total Pages": document["total_pages"],
            "Total Chunks": document["total_chunks"],
            "Status": "Processed"
        })

    st.dataframe(
        document_details,
        use_container_width=True,
        hide_index=True
    )

else:

    st.info("No PDF documents uploaded yet.")

# ==========================================
# 4. SIDEBAR - MULTIPLE PDF UPLOAD
# ==========================================

with st.sidebar:

    st.header("Upload PDFs")

    uploaded_files = st.file_uploader(
        "Choose PDF files",
        type=["pdf"],
        accept_multiple_files=True
    )

    if uploaded_files:

        if st.button("Process PDFs"):

            for uploaded_file in uploaded_files:

                if uploaded_file.name in st.session_state.documents:

                    st.info(
                        f"{uploaded_file.name} is already processed."
                    )

                    continue

                with st.spinner(
                    f"Processing {uploaded_file.name}..."
                ):

                    try:

                        result = process_uploaded_pdf(
                            uploaded_file
                        )

                        st.session_state.documents[
                            uploaded_file.name
                        ] = result

                        st.success(
                            f"{uploaded_file.name} processed successfully!"
                        )

                    except Exception as error:

                        st.error(
                            f"Error processing {uploaded_file.name}: {error}"
                        )


    # ======================================
    # 5. SELECT PDF DOCUMENT
    # ======================================

    if st.session_state.documents:

        st.divider()

        st.subheader("Select a PDF")

        selected_document = st.selectbox(
            "Choose a document to chat with",
            list(st.session_state.documents.keys())
        )

        selected_info = st.session_state.documents[
            selected_document
        ]

        st.session_state.document_id = selected_info[
            "document_id"
        ]

        st.session_state.document_name = selected_document


        # Check whether the selected PDF has changed
        if (
            st.session_state.previous_document_id
            != st.session_state.document_id
        ):

            # Save previous PDF conversation
            if st.session_state.previous_document_id is not None:

                st.session_state.chat_history[
                    st.session_state.previous_document_id
                ] = st.session_state.messages.copy()


            # Load conversation for selected PDF
            st.session_state.messages = (
                st.session_state.chat_history.get(
                    st.session_state.document_id, []
                ).copy()
            )


            # Update selected document
            st.session_state.previous_document_id = (
                st.session_state.document_id
            )

    else:

        st.session_state.document_id = None
        st.session_state.document_name = None


# ==========================================
# 6. MAIN CHATBOT SECTION
# ==========================================

if st.session_state.document_id is None:

    st.info(
        "Please upload and process a PDF to start chatting."
    )

else:

    st.subheader(
        f"Chat with: {st.session_state.document_name}"
    )

# Document Summary
st.markdown("### 📝 Document Summary")

if st.button("Generate Summary", use_container_width=True):
    with st.spinner("Generating document summary..."):
        summary_result = ask_question(
            "Summarize the main topics and important information in this document.",
            document_id=selected_info["document_id"]
        )

        st.session_state.document_summary = summary_result["answer"]

if "document_summary" in st.session_state:

    st.write(st.session_state.document_summary)

    col1, col2 = st.columns(2)

    with col1:
        st.download_button(
            label="📥 Download Summary",
            data=st.session_state.document_summary,
            file_name="document_summary.txt",
            mime="text/plain",
            use_container_width=True
        )

    with col2:
        if st.button("🗑️ Clear Summary", use_container_width=True):
            del st.session_state.document_summary
            st.rerun()

# Suggested questions
st.markdown("### 💡 Suggested Questions")

suggested_questions = [
    "What is this document about?",
    "Explain the main concepts.",
    "What are the important topics?",
    "Summarize this document."
]

col1, col2 = st.columns(2)

with col1:
    if st.button(suggested_questions[0], use_container_width=True):
        st.session_state.selected_question = suggested_questions[0]

    if st.button(suggested_questions[1], use_container_width=True):
        st.session_state.selected_question = suggested_questions[1]

with col2:
    if st.button(suggested_questions[2], use_container_width=True):
        st.session_state.selected_question = suggested_questions[2]

    if st.button(suggested_questions[3], use_container_width=True):
        st.session_state.selected_question = suggested_questions[3]


    # ======================================
    # 7. CLEAR CHAT BUTTON
    # ======================================

    if st.button("Clear Chat 🗑️"):

        st.session_state.messages = []

        st.session_state.chat_history[
            st.session_state.document_id
        ] = []

        st.rerun()


    # ======================================
    # 8. DISPLAY CHAT HISTORY
    # ======================================

    for message in st.session_state.messages:

        with st.chat_message(message["role"]):

            st.markdown(message["content"])


    # ======================================
    # 9. CHAT INPUT
    # ======================================

    question = st.chat_input(
    "Ask a question about your selected PDF..."
)

    # Use suggested question if selected
    if "selected_question" in st.session_state:

        question = st.session_state.selected_question

        del st.session_state.selected_question


    # ======================================
    # 10. GENERATE ANSWER
    # ======================================

    if question:

        # Save user question
        st.session_state.messages.append({
            "role": "user",
            "content": question
        })

        with st.chat_message("user"):

            st.markdown(question)


        # Generate chatbot response
        with st.chat_message("assistant"):

            with st.spinner(
                "Searching your PDF and generating answer..."
            ):

                try:

                    result = ask_question(
                        question,
                        document_id=st.session_state.document_id
                    )

                    answer = result["answer"]

                    sources = result["sources"]


                    # Display chatbot answer
                    st.markdown(answer)


                    # Display PDF source pages
                    if sources:

                        st.markdown("**Sources:**")

                        for source in sources:

                            st.write(
                                f"📄 {source['filename']} - "
                                f"Page {source['page_number']}"
                            )


                    # Save assistant response
                    st.session_state.messages.append({
                        "role": "assistant",
                        "content": answer
                    })


                except Exception as error:

                    st.error(
                        f"Unable to generate answer: {error}"
                    )
