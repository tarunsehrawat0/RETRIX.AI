
import streamlit as st
import os
from pathlib import Path

from frontend.styles import load_css


# ----------------------------------
# 1. PAGE CONFIGURATION
# ----------------------------------

st.set_page_config(
    page_title="RETRIX AI",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ----------------------------------
# 2. SESSION STATE
# ----------------------------------

if "dark_mode" not in st.session_state:
    st.session_state.dark_mode = False

if "uploaded_files" not in st.session_state:
    st.session_state.uploaded_files = []

if "processed" not in st.session_state:
    st.session_state.processed = False


# ----------------------------------
# 3. CUSTOM CSS
# ----------------------------------

st.markdown(
    load_css(st.session_state.dark_mode),
    unsafe_allow_html=True
)


# ----------------------------------
# 4. SIDEBAR
# ----------------------------------

with st.sidebar:

    st.title("🧠 RETRIX AI")

    st.caption("Intelligent RAG Platform")

    st.divider()

    page = st.radio(
        "Navigation",
        [
            "Dashboard",
            "Documents",
            "AI Assistant",
            "Benchmark",
            "Analytics"
        ]
    )

    st.divider()

    st.toggle(
        "Dark Mode",
        key="dark_mode"
    )

    st.caption("RAG Benchmarking & Optimization")


# ----------------------------------
# 5. HEADER
# ----------------------------------

st.markdown(
    '<div class="main-title">RETRIX.AI</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Intelligent Retrieval • Smarter Answers'
    '</div>',
    unsafe_allow_html=True
)


# ----------------------------------
# 6. DASHBOARD PAGE
# ----------------------------------

if page == "Dashboard":

    st.markdown(
        '<div class="section-title">① Dashboard</div>',
        unsafe_allow_html=True
    )

    col1, col2 = st.columns(2)

    with col1:

        st.markdown("""
        <div class="feature-card">
            <h3>📁 Upload Documents</h3>
            <p>Upload PDF, DOCX, TXT and CSV files.</p>
        </div>
        """, unsafe_allow_html=True)

        if st.button(
            "Upload Documents",
            use_container_width=True
        ):
            st.session_state.page = "Documents"
            st.rerun()

        st.markdown("""
        <div class="feature-card">
            <h3>📊 Benchmark</h3>
            <p>Compare all four RAG approaches.</p>
        </div>
        """, unsafe_allow_html=True)

        if st.button(
            "Open Benchmark",
            use_container_width=True
        ):
            st.session_state.page = "Benchmark"
            st.rerun()

    with col2:

        st.markdown("""
        <div class="feature-card">
            <h3>🧠 Auto RAG</h3>
            <p>Automatically select the best RAG pipeline.</p>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div class="feature-card">
            <h3>💰 Cost Analytics</h3>
            <p>Track tokens and estimated API costs.</p>
        </div>
        """, unsafe_allow_html=True)

        if st.button(
            "Open Analytics",
            use_container_width=True
        ):
            st.session_state.page = "Analytics"
            st.rerun()

    st.markdown(
        '<div class="blue-title">② Ask Your Documents</div>',
        unsafe_allow_html=True
    )

    question = st.text_input(
        "Question from documents",
        placeholder="Ask a question about your uploaded documents..."
    )

    if st.button(
        "Generate Answer",
        type="primary"
    ):

        if question.strip():

            st.warning(
                "The RAG backend will be connected in a later phase."
            )

        else:
            st.error("Please enter a question.")


# ----------------------------------
# 7. DOCUMENTS PAGE
# ----------------------------------

elif page == "Documents":

    st.header("📁 Upload Documents")

    uploaded_files = st.file_uploader(
        "Choose your documents",
        type=["pdf", "docx", "txt", "csv"],
        accept_multiple_files=True
    )

    if uploaded_files:

        os.makedirs("data/uploads", exist_ok=True)

        if st.button("Save Uploaded Documents"):

            saved_files = []

            for file in uploaded_files:

                file_path = Path("data/uploads") / file.name

                with open(file_path, "wb") as f:
                    f.write(file.getbuffer())

                saved_files.append(file.name)

            st.session_state.uploaded_files = saved_files
            st.success("Documents saved successfully!")

        st.write("Selected files:")

        for file in uploaded_files:
            st.write("📄", file.name)

    st.write("Previously saved files:")

    for file in st.session_state.uploaded_files:
        st.write("✅", file)


# ----------------------------------
# 8. AI ASSISTANT PAGE
# ----------------------------------

elif page == "AI Assistant":

    st.header("💬 Ask Your Documents")

    question = st.text_input(
        "Enter your question",
        placeholder="What would you like to know?"
    )

    if st.button("Ask RETRIX AI", type="primary"):

        if question.strip():
            st.info(
                "OpenAI and the retrieval pipeline will be connected next."
            )
        else:
            st.error("Enter a question first.")


# ----------------------------------
# 9. BENCHMARK PAGE
# ----------------------------------

elif page == "Benchmark":

    st.header("📊 RAG Benchmarking")

    pipelines = [
        "Simple RAG",
        "Semantic RAG",
        "Hybrid RAG",
        "Hybrid + Reranking"
    ]

    for pipeline in pipelines:
        st.write("•", pipeline)

    st.button(
        "Run Benchmark",
        type="primary",
        disabled=True,
        help="Enabled after the evaluation engine is implemented."
    )


# ----------------------------------
# 10. ANALYTICS PAGE
# ----------------------------------

elif page == "Analytics":

    st.header("💰 Cost & Performance Analytics")

    col1, col2, col3 = st.columns(3)

    col1.metric("Input Tokens", "0")
    col2.metric("Output Tokens", "0")
    col3.metric("Estimated Cost", "$0.00")

    st.info(
        "Actual analytics will appear after running RAG queries."
    )