"""RETRIX-AI document intelligence dashboard."""

from datetime import datetime
from pathlib import Path
from time import perf_counter

import streamlit as st
from openai import AuthenticationError, OpenAIError

from frontend.styles import load_css


ROOT_DIR = Path(__file__).resolve().parent
UPLOAD_DIR = ROOT_DIR / "data" / "uploads"
SUPPORTED_TYPES = ["pdf", "docx", "txt", "csv"]
NAVIGATION_ROUTES = {
    "⌂  Dashboard": "Dashboard",
    "▤  Documents": "Documents",
    "⌘  Auto RAG": "Auto RAG",
    "↗  Benchmark": "Benchmark",
    "✎  Ask Your Documents": "Ask Your Documents",
    "◉  Cost Analytics": "Cost analytics",
}
OPENAI_TEXT_PRICING_PER_MILLION = {
    "gpt-4o-mini": {
        "input": 0.15,
        "cached_input": 0.075,
        "output": 0.60,
    },
    "gpt-5-mini": {
        "input": 0.25,
        "cached_input": 0.025,
        "output": 2.00,
    },
}

st.set_page_config(
    page_title="RETRIX AI",
    page_icon="R",
    layout="wide",
    initial_sidebar_state="expanded",
)

if "dark_mode" not in st.session_state:
    st.session_state.dark_mode = True
if "page" not in st.session_state:
    st.session_state.page = "Dashboard"
if "show_uploader" not in st.session_state:
    st.session_state.show_uploader = False
if "workspace_open" not in st.session_state:
    st.session_state.workspace_open = False
if "rag_mode" not in st.session_state:
    st.session_state.rag_mode = "Auto RAG"
if "total_tokens" not in st.session_state:
    st.session_state.total_tokens = 0
if "last_usage" not in st.session_state:
    st.session_state.last_usage = None
if "usage_records" not in st.session_state:
    st.session_state.usage_records = []

st.markdown(
    load_css(dark_mode=st.session_state.dark_mode),
    unsafe_allow_html=True,
)


@st.cache_resource(show_spinner="Loading the document embedding model...")
def get_embedding_model():
    """Load one reusable embedding model for document queries."""
    from backend.embeddings import EmbeddingModel

    return EmbeddingModel()


def get_uploaded_documents():
    """Return uploaded files with their current disk metadata."""
    UPLOAD_DIR.mkdir(parents=True, exist_ok=True)
    return sorted(
        (
            path
            for path in UPLOAD_DIR.iterdir()
            if path.is_file()
            and path.suffix.lower().lstrip(".") in SUPPORTED_TYPES
        ),
        key=lambda path: path.stat().st_mtime,
        reverse=True,
    )


def navigate_to_page(page):
    """Set the destination used by the shared dashboard navigation."""
    st.session_state.page = page


def estimate_context_tokens(text):
    """Estimate context size consistently for RAG savings comparisons."""
    import tiktoken

    return len(
        tiktoken.get_encoding("cl100k_base").encode(
            text,
            disallowed_special=(),
        )
    )


def estimate_openai_cost(model, usage):
    """Estimate standard text API cost for supported OpenAI model families."""
    pricing = next(
        (
            rates
            for model_prefix, rates in OPENAI_TEXT_PRICING_PER_MILLION.items()
            if (
                model == model_prefix
                or model.startswith(f"{model_prefix}-")
            )
        ),
        None,
    )
    if not pricing:
        return None

    prompt_tokens = usage["prompt_tokens"]
    cached_tokens = min(usage.get("cached_tokens", 0), prompt_tokens)
    completion_tokens = usage["completion_tokens"]
    return (
        (prompt_tokens - cached_tokens) * pricing["input"]
        + cached_tokens * pricing["cached_input"]
        + completion_tokens * pricing["output"]
    ) / 1_000_000


def record_answer_usage(response, estimated_tokens_saved=0):
    """Record actual API usage with estimated cost and context savings."""
    usage = response.get("usage")
    if not usage:
        st.session_state.last_usage = None
        return

    model = response["model"]
    record = {
        "Model": model,
        "Tokens used": usage["total_tokens"],
        "Tokens saved": estimated_tokens_saved,
        "Estimated cost": estimate_openai_cost(model, usage),
    }
    st.session_state.usage_records.append(record)
    st.session_state.total_tokens += usage["total_tokens"]
    st.session_state.last_usage = {
        **usage,
        "model": model,
        "estimated_cost": record["Estimated cost"],
    }


def render_sidebar():
    """Render the branded, always-visible workspace navigation."""
    with st.sidebar:
        st.markdown(
            '<div class="sidebar-brand">'
            '<div class="sidebar-logo">R</div>'
            '<div><div class="sidebar-title">RETRIX.AI</div>'
            '<div class="sidebar-subtitle">AI Workspace</div></div>'
            '</div>',
            unsafe_allow_html=True,
        )
        st.markdown(
            '<div class="sidebar-section-label">WORKSPACE</div>',
            unsafe_allow_html=True,
        )
        for label, route in NAVIGATION_ROUTES.items():
            if st.button(
                label,
                key=f"sidebar_{route.lower().replace(' ', '_')}",
                type=(
                    "primary"
                    if route == st.session_state.page
                    else "secondary"
                ),
                use_container_width=True,
            ):
                navigate_to_page(route)
                st.rerun()
        st.divider()
        st.toggle("Dark mode", key="dark_mode")


def render_feature_card(icon, title, description, button_label, key):
    """Render one feature card and return whether it was selected."""
    with st.container(border=True):
        st.markdown(
            f'<div class="feature-icon">{icon}</div>'
            f'<div class="feature-title">{title}</div>'
            f'<div class="feature-description">{description}</div>',
            unsafe_allow_html=True,
        )
        return st.button(
            button_label,
            key=key,
            use_container_width=True,
        )


def save_uploaded_files(uploaded_files):
    """Persist selected supported files in the local upload directory."""
    UPLOAD_DIR.mkdir(parents=True, exist_ok=True)
    saved_names = []
    for uploaded_file in uploaded_files:
        safe_name = Path(uploaded_file.name).name
        (UPLOAD_DIR / safe_name).write_bytes(uploaded_file.getvalue())
        saved_names.append(safe_name)
    if saved_names:
        st.session_state["selected_document_names"] = saved_names
        st.session_state["benchmark_document_names"] = saved_names


def delete_uploaded_files(file_names):
    """Delete selected files only from the application's upload directory."""
    upload_root = UPLOAD_DIR.resolve()
    deleted_names = []
    for file_name in file_names:
        file_path = (UPLOAD_DIR / Path(file_name).name).resolve()
        if file_path.parent != upload_root:
            raise ValueError("Selected file is outside the upload directory.")
        if file_path.exists():
            file_path.unlink()
            deleted_names.append(file_path.name)

    for state_key in (
        "selected_document_names",
        "benchmark_document_names",
    ):
        if state_key in st.session_state:
            remaining = [
                name
                for name in st.session_state[state_key]
                if name not in deleted_names
            ]
            st.session_state[state_key] = remaining
    return deleted_names


def delete_selected_documents(selection_key, confirmation_key):
    """Delete confirmed benchmark selections before the next app rerun."""
    selected_names = st.session_state.get(selection_key, [])
    if not st.session_state.get(confirmation_key, False):
        st.session_state["document_delete_error"] = (
            "Confirm deletion before removing selected documents."
        )
        return
    try:
        deleted_names = delete_uploaded_files(selected_names)
    except (OSError, ValueError) as error:
        st.session_state["document_delete_error"] = str(error)
        return

    st.session_state[selection_key] = []
    st.session_state[confirmation_key] = False
    st.session_state["document_delete_notice"] = deleted_names


def render_document_delete_panel(documents, key_prefix):
    """Render a confirmed delete control scoped to uploaded documents."""
    with st.expander("Manage uploaded documents"):
        if not documents:
            st.info("There are no uploaded documents to delete.")
            return

        selection_key = f"{key_prefix}_delete_names"
        confirmation_key = f"{key_prefix}_confirm_delete"
        st.multiselect(
            "Select documents to delete",
            options=[path.name for path in documents],
            key=selection_key,
            placeholder="Choose files to remove",
        )
        st.checkbox(
            "I understand this permanently deletes the selected files.",
            key=confirmation_key,
        )
        delete_names = st.session_state.get(selection_key, [])
        st.button(
            "Delete selected documents",
            key=f"{key_prefix}_delete_documents",
            disabled=(
                not delete_names
                or not st.session_state.get(confirmation_key, False)
            ),
            on_click=delete_selected_documents,
            args=(selection_key, confirmation_key),
        )


def render_selected_documents_delete_action(selection_key):
    """Render a confirmed delete action for the currently selected documents."""
    confirmation_key = "documents_confirm_selected_delete"
    selected_names = st.session_state.get(selection_key, [])
    st.caption(
        "Selected files are used for document chat. You can permanently "
        "delete this selection from the workspace here."
    )
    confirm_col, button_col = st.columns([3, 1])
    with confirm_col:
        st.checkbox(
            "I understand this permanently deletes the selected files.",
            key=confirmation_key,
        )
    with button_col:
        st.button(
            "Delete selected files",
            key="documents_delete_selected_files",
            disabled=(
                not selected_names
                or not st.session_state.get(confirmation_key, False)
            ),
            on_click=delete_selected_documents,
            args=(selection_key, confirmation_key),
            width="stretch",
        )


def render_document_delete_messages():
    """Show and clear delete operation outcomes."""
    if "document_delete_error" in st.session_state:
        st.error(st.session_state.pop("document_delete_error"))
    if "document_delete_notice" in st.session_state:
        deleted_names = st.session_state.pop("document_delete_notice")
        if deleted_names:
            st.success(f"Deleted {len(deleted_names)} document(s).")
        else:
            st.info("No selected documents were deleted.")


def render_upload_panel():
    st.markdown("#### Upload documents")
    st.caption("Supported formats: PDF, DOCX, TXT, and CSV.")
    with st.form("document_upload_form", clear_on_submit=True):
        uploaded_files = st.file_uploader(
            "Choose documents",
            type=SUPPORTED_TYPES,
            accept_multiple_files=True,
            label_visibility="collapsed",
            key="document_uploader",
        )
        submitted = st.form_submit_button("Save", type="primary")
    if submitted:
        if not uploaded_files:
            st.warning("Choose at least one document before saving.")
        else:
            save_uploaded_files(uploaded_files)
            st.success(f"Saved {len(uploaded_files)} document(s).")
            st.rerun()


@st.cache_resource(
    max_entries=4,
    show_spinner="Preparing documents for search...",
)
def _build_retriever_cached(document_signature):
    """Load and index one document snapshot for repeated queries."""
    from backend.bm25_search import BM25Retriever
    from backend.chunking import simple_chunking
    from backend.document_loader import load_document
    from backend.text_cleaner import clean_documents
    from backend.vector_store import FAISSVectorStore

    loaded_documents = []
    for path_text, _, _ in document_signature:
        path = Path(path_text)
        loaded_documents.extend(load_document(path))

    cleaned_documents = clean_documents(loaded_documents)
    chunks = simple_chunking(cleaned_documents)
    if not chunks:
        raise ValueError(
            "No readable text was found in the uploaded documents."
        )
    full_document_tokens = estimate_context_tokens(
        "\n\n".join(document["text"] for document in cleaned_documents)
    )

    embedding_model = get_embedding_model()
    vectors = embedding_model.embed_documents(chunks)
    vector_store = FAISSVectorStore(embedding_model.dimension)
    vector_store.add_documents(chunks, vectors)
    bm25_retriever = BM25Retriever(chunks)
    return (
        embedding_model,
        vector_store,
        bm25_retriever,
        full_document_tokens,
    )


def build_retriever(documents):
    """Reuse the index until an uploaded file changes."""
    document_signature = tuple(
        (
            str(path.resolve()),
            path.stat().st_size,
            path.stat().st_mtime_ns,
        )
        for path in documents
    )
    return _build_retriever_cached(document_signature)


def answer_document_question(question, documents):
    """Retrieve supporting text and generate an answer from the documents."""
    from backend.hybrid_search import HybridRetriever
    from generation.openai_client import OpenAIAnswerGenerator

    (
        embedding_model,
        vector_store,
        bm25_retriever,
        full_document_tokens,
    ) = build_retriever(documents)
    query_embedding = embedding_model.embed_query(question)

    if st.session_state.rag_mode == "Keyword search":
        results = bm25_retriever.search(question, top_k=5)
    elif st.session_state.rag_mode == "Semantic search":
        results = vector_store.search(query_embedding, top_k=5)
    else:
        retriever = HybridRetriever(vector_store, bm25_retriever)
        results = retriever.search(question, query_embedding, top_k=5)

    generator = OpenAIAnswerGenerator()
    response = generator.generate_answer(question, results)
    retrieved_context_tokens = estimate_context_tokens(
        generator.build_context(results)
    )
    response["estimated_tokens_saved"] = max(
        0,
        full_document_tokens - retrieved_context_tokens,
    )
    return response, results


def render_document_chat(documents, show_document_selector=True):
    """Ask a question using the selected uploaded documents."""
    st.markdown(
        '<div id="ask-documents" class="section-kicker ask-kicker">'
        '02 / DOCUMENT CHAT</div>'
        '<div class="section-heading ask-heading">Ask your documents</div>',
        unsafe_allow_html=True,
    )
    document_names = [path.name for path in documents]
    if show_document_selector:
        selected_names = st.multiselect(
            "Search in documents",
            options=document_names,
            default=document_names[:1],
            key="selected_document_names",
            help="Only the selected files are used to answer this question.",
            placeholder="Choose one or more uploaded documents",
        )
    else:
        selected_names = st.session_state.get("selected_document_names", [])
        selected_names = [
            name for name in selected_names if name in document_names
        ]

    selected_documents = [
        path for path in documents if path.name in selected_names
    ]
    with st.form("document_question_form"):
        question = st.text_input(
            "Question from documents",
            placeholder="Ask a question about your uploaded documents...",
            label_visibility="collapsed",
        )
        submitted = st.form_submit_button(
            "Ask RETRIX",
            type="primary",
            use_container_width=True,
        )

    if submitted:
        st.session_state.pop("last_answer", None)
        if not question.strip():
            st.warning("Enter a question to continue.")
        elif not selected_documents:
            st.warning("Select at least one document before asking a question.")
        else:
            try:
                with st.spinner("Searching your documents..."):
                    response, _ = answer_document_question(
                        question.strip(),
                        selected_documents,
                    )
                st.session_state.last_answer = response["answer"]
                record_answer_usage(
                    response,
                    response.get("estimated_tokens_saved", 0),
                )
            except AuthenticationError:
                st.error(
                    "OpenAI rejected the configured API key. Replace "
                    "OPENAI_API_KEY in the project .env with a valid key, "
                    "then restart the dashboard."
                )
            except (ValueError, FileNotFoundError, OpenAIError) as error:
                st.error(f"Could not answer the question: {error}")

    if "last_answer" in st.session_state:
        with st.container(border=True):
            st.markdown("**Answer**")
            st.write(st.session_state.last_answer)


def render_document_table(documents):
    if not documents:
        st.info("No documents uploaded yet.")
        return

    rows = []
    for path in documents:
        stat = path.stat()
        rows.append(
            {
                "Document": path.name,
                "Type": path.suffix.lstrip(".").upper() or "FILE",
                "Size": f"{stat.st_size / 1024:.1f} KB",
                "Added": datetime.fromtimestamp(stat.st_mtime).strftime(
                    "%b %d, %Y"
                ),
            }
        )
    st.dataframe(rows, hide_index=True, use_container_width=True)


def render_dashboard(documents):
    with st.container(key="hero_landing"):
        st.markdown(
            '<section class="hero-panel">'
            '<div class="hero-eyebrow">AI-POWERED RAG PLATFORM</div>'
            '<h1>Your Documents, Your Knowledge,<br>'
            '<span>Powered by AI.</span></h1>'
            '<div class="hero-subheading">Upload documents. Ask questions. '
            'Get intelligent answers.</div>'
            '<p>An intelligent RAG platform with automated pipeline selection, '
            'performance benchmarking, document intelligence and cost analytics.</p>'
            '</section>',
            unsafe_allow_html=True,
        )
        cta_primary, cta_secondary = st.columns(2, gap="small")
        with cta_primary:
            if st.button(
                "Explore RETRIX.AI  →",
                key="explore_retrix",
                type="primary",
                use_container_width=True,
            ):
                st.session_state.workspace_open = True
                st.rerun()
        with cta_secondary:
            if st.button(
                "Upload Documents",
                key="hero_upload_documents",
                use_container_width=True,
            ):
                st.session_state.workspace_open = True
                st.session_state.page = "Documents"
                st.rerun()
        st.markdown(
            '<div class="hero-tagline">Smarter Retrieval. Better Answers. '
            'Transparent AI Costs.</div>'
            '<div class="hero-credit">Built by Tarun Sehrawat</div>',
            unsafe_allow_html=True,
        )

    if not st.session_state.workspace_open:
        return

    st.markdown(
        '<div id="workspace" class="section-kicker">YOUR WORKSPACE</div>'
        '<div class="section-heading">Get started</div>',
        unsafe_allow_html=True,
    )
    left, right = st.columns(2, gap="medium")
    with left:
        upload_clicked = render_feature_card(
            "＋",
            "Upload documents",
            "PDF, DOCX, TXT, CSV",
            "Add documents",
            "upload_card",
        )
        if upload_clicked:
            st.session_state.show_uploader = True
    with right:
        with st.container(border=True):
            st.markdown('<div id="auto-rag"></div>', unsafe_allow_html=True)
            st.markdown(
                '<div class="feature-icon">⌘</div>'
                '<div class="feature-title">Auto RAG</div>'
                '<div class="feature-description">Choose a search pipeline</div>',
                unsafe_allow_html=True,
            )
            st.selectbox(
                "Retrieval strategy",
                ["Auto RAG", "Semantic search", "Keyword search"],
                key="rag_mode",
                label_visibility="collapsed",
            )
            st.markdown(
                '<a class="section-link" href="#ask-documents">'
                'Ask with this pipeline <span aria-hidden="true">→</span></a>',
                unsafe_allow_html=True,
            )
    left, right = st.columns(2, gap="medium")
    with left:
        benchmark_clicked = render_feature_card(
            "↗",
            "Benchmark",
            "Compare retrieval speed across pipelines",
            "Open benchmark",
            "benchmark_card",
        )
    with right:
        usage = st.session_state.last_usage
        with st.container(border=True):
            st.markdown(
                '<div id="cost-analytics"></div>'
                '<div class="feature-icon">◉</div>'
                '<div class="feature-title">Cost analytics</div>'
                '<div class="feature-description">Usage from completed '
                'answers in this session.</div>',
                unsafe_allow_html=True,
            )
            metric_left, metric_right = st.columns(2)
            metric_left.metric(
                "Session tokens",
                st.session_state.total_tokens,
            )
            metric_right.metric(
                "Last answer",
                usage["total_tokens"] if usage else "—",
            )
            analytics_clicked = st.button(
                "Open cost analytics",
                key="analytics_card",
                use_container_width=True,
            )

    if benchmark_clicked:
        navigate_to_page("Benchmark")
        st.rerun()
    if analytics_clicked:
        navigate_to_page("Cost analytics")
        st.rerun()

    if st.session_state.show_uploader:
        with st.container(border=True):
            render_upload_panel()

    render_document_chat(documents)


def render_auto_rag_page(documents):
    st.markdown("## Auto RAG")
    st.caption(
        "Choose how RETRIX retrieves context, then ask a question about "
        "your selected documents."
    )
    st.selectbox(
        "Retrieval strategy",
        ["Auto RAG", "Semantic search", "Keyword search"],
        key="rag_mode",
    )
    render_document_chat(documents)


def render_ask_documents_page(documents):
    st.markdown("## Ask Your Documents")
    st.caption(
        "Ask a question and get an answer grounded in the documents you select."
    )
    render_document_chat(documents)


def render_benchmark():
    if st.button("← Dashboard", key="benchmark_dashboard"):
        navigate_to_page("Dashboard")
        st.rerun()
    st.markdown("## Benchmark")
    st.caption(
        "Compare retrieval pipelines and the answers their results produce."
    )
    with st.container(border=True):
        render_upload_panel()

    documents = get_uploaded_documents()
    render_document_delete_messages()
    render_document_delete_panel(documents, "benchmark")

    documents = get_uploaded_documents()
    selected_names = st.multiselect(
        "Benchmark documents",
        options=[path.name for path in documents],
        default=[documents[0].name] if documents else [],
        key="benchmark_document_names",
        placeholder="Upload or select documents to benchmark",
        help="Only selected documents are included in this comparison.",
    )
    selected_documents = [
        path for path in documents if path.name in selected_names
    ]

    question = st.text_input(
        "Benchmark question",
        placeholder="Enter a question to compare retrieval methods",
        disabled=not selected_documents,
        key="benchmark_question",
    )
    if st.button(
        "Run comparison",
        type="primary",
        disabled=not selected_documents,
        key="run_benchmark",
    ):
        if not question.strip():
            st.warning("Enter a benchmark question.")
        else:
            from backend.hybrid_search import HybridRetriever

            try:
                with st.spinner("Comparing retrieval methods..."):
                    (
                        model,
                        vector_store,
                        bm25,
                        full_document_tokens,
                    ) = build_retriever(selected_documents)
                    query_vector = model.embed_query(question.strip())
                    measurements = []
                    retrieval_results = {}
                    for name, search in [
                        ("Semantic search", lambda: vector_store.search(query_vector)),
                        ("Keyword search", lambda: bm25.search(question.strip())),
                        (
                            "Hybrid search",
                            lambda: HybridRetriever(
                                vector_store, bm25
                            ).search(question.strip(), query_vector),
                        ),
                    ]:
                        started = perf_counter()
                        results = search()
                        elapsed_ms = (perf_counter() - started) * 1000
                        retrieval_results[name] = results
                        if results:
                            result_vectors = model.embed_documents(results)
                            similarity = float(
                                (result_vectors @ query_vector).mean()
                            )
                        else:
                            similarity = 0.0
                        measurements.append(
                            {
                                "Pipeline": name,
                                "Results": len(results),
                                "Search time": f"{elapsed_ms:.2f} ms",
                                "Mean cosine similarity": round(
                                    similarity, 4
                                ),
                            }
                        )
                st.dataframe(
                    measurements,
                    hide_index=True,
                    use_container_width=True,
                )
                st.caption(
                    "Cosine similarity is a relevance proxy, not accuracy. "
                    "Ground-truth accuracy requires labeled relevant results."
                )
                st.subheader("Relevance proxy by pipeline")
                st.bar_chart(
                    measurements,
                    x="Pipeline",
                    y="Mean cosine similarity",
                    y_label="Mean cosine similarity",
                    height=280,
                )

                st.subheader("Answers by retrieval pipeline")
                st.caption(
                    "Each answer uses that pipeline's own retrieved results. "
                    "The same configured answer model is used for a fair "
                    "comparison; up to three OpenAI calls may incur API charges."
                )
                from generation.openai_client import OpenAIAnswerGenerator

                answer_generator = OpenAIAnswerGenerator()
                pipeline_answers = []
                for name, results in retrieval_results.items():
                    if not results:
                        pipeline_answers.append(
                            {
                                "pipeline": name,
                                "error": (
                                    "No results were retrieved, so this "
                                    "pipeline could not generate an answer."
                                ),
                            }
                        )
                        continue

                    try:
                        with st.spinner(f"Generating the {name} answer..."):
                            started = perf_counter()
                            response = answer_generator.generate_answer(
                                question.strip(),
                                results,
                            )
                            elapsed_ms = (perf_counter() - started) * 1000
                        usage = response.get("usage")
                        retrieved_context_tokens = estimate_context_tokens(
                            answer_generator.build_context(results)
                        )
                        estimated_tokens_saved = max(
                            0,
                            full_document_tokens - retrieved_context_tokens,
                        )
                        record_answer_usage(
                            response,
                            estimated_tokens_saved,
                        )
                        pipeline_answers.append(
                            {
                                "pipeline": name,
                                "model": response["model"],
                                "answer": response["answer"],
                                "elapsed_ms": elapsed_ms,
                                "usage": usage,
                            }
                        )
                    except AuthenticationError:
                        st.error(
                            "OpenAI rejected the configured API key. "
                            "Update OPENAI_API_KEY in .env."
                        )
                        break
                    except (ValueError, OpenAIError) as error:
                        pipeline_answers.append(
                            {"pipeline": name, "error": str(error)}
                        )

                for answer in pipeline_answers:
                    with st.container(border=True):
                        st.markdown(f"**{answer['pipeline']}**")
                        if "error" in answer:
                            st.error(answer["error"])
                            continue
                        st.caption(
                            f"Answer generated with {answer['model']} "
                            f"in {answer['elapsed_ms']:.0f} ms."
                        )
                        st.write(answer["answer"])
                        if answer["usage"]:
                            st.caption(
                                "Tokens: "
                                f"{answer['usage']['total_tokens']} "
                                f"(prompt {answer['usage']['prompt_tokens']}, "
                                "completion "
                                f"{answer['usage']['completion_tokens']})"
                            )
            except (ValueError, FileNotFoundError, OpenAIError) as error:
                st.error(str(error))
    if st.button("Ask with Auto RAG", key="benchmark_use_hybrid"):
        st.session_state.rag_mode = "Auto RAG"
        navigate_to_page("Dashboard")
        st.rerun()


def render_cost_analytics():
    if st.button("← Dashboard", key="analytics_dashboard"):
        navigate_to_page("Dashboard")
        st.rerun()
    st.markdown("## Cost analytics")
    st.caption(
        "Usage is collected from completed RETRIX answers in this session."
    )
    usage = st.session_state.last_usage
    costs = [
        record["Estimated cost"]
        for record in st.session_state.usage_records
        if record["Estimated cost"] is not None
    ]
    session_cost = sum(costs) if costs else None
    tracked_tokens = sum(
        record["Tokens used"] for record in st.session_state.usage_records
    )
    has_untracked_usage = tracked_tokens < st.session_state.total_tokens
    session_cost_label = (
        f"${session_cost:.6f}" if session_cost is not None else "Unavailable"
    )
    last_cost = (
        f"${usage['estimated_cost']:.6f}"
        if usage and usage["estimated_cost"] is not None
        else "Unavailable"
    )
    col1, col2 = st.columns(2)
    col1.metric("Tokens used this session", st.session_state.total_tokens)
    col1.caption(f"Estimated API cost: {session_cost_label}")
    col2.metric(
        "Last answer tokens",
        usage["total_tokens"] if usage else "—",
    )
    col2.caption(f"Estimated API cost: {last_cost}")
    col3, col4 = st.columns(2)
    col3.metric("Prompt tokens", usage["prompt_tokens"] if usage else "—")
    col4.metric(
        "Completion tokens",
        usage["completion_tokens"] if usage else "—",
    )

    st.subheader("Tokens saved by using RETRIX")
    st.caption(
        "Estimated context tokens avoided by retrieving relevant passages "
        "instead of sending all selected documents. Counts use cl100k_base; "
        "they are an estimate, not billed token usage."
    )
    if st.session_state.usage_records:
        model_totals = {}
        for record in st.session_state.usage_records:
            model = record["Model"]
            totals = model_totals.setdefault(
                model,
                {
                    "Model": model,
                    "Tokens saved": 0,
                    "Tokens used": 0,
                    "Estimated cost": 0.0,
                    "has_cost": False,
                },
            )
            totals["Tokens saved"] += record["Tokens saved"]
            totals["Tokens used"] += record["Tokens used"]
            if record["Estimated cost"] is not None:
                totals["Estimated cost"] += record["Estimated cost"]
                totals["has_cost"] = True
        rows = [
            {
                "Model": totals["Model"],
                "Tokens saved": totals["Tokens saved"],
                "Tokens used": totals["Tokens used"],
                "Estimated cost": (
                    f"${totals['Estimated cost']:.6f}"
                    if totals["has_cost"]
                    else "Unavailable"
                ),
            }
            for totals in model_totals.values()
        ]
        st.dataframe(rows, hide_index=True, use_container_width=True)
        if any(not totals["has_cost"] for totals in model_totals.values()):
            st.caption(
                "Cost is unavailable for models without a configured public "
                "standard text rate."
            )
    else:
        st.info("Completed document answers will appear here.")
    st.caption(
        "Estimated costs use standard OpenAI text API rates for GPT-4o mini "
        "and GPT-5 mini; cached-input discounts are included when reported. "
        "Actual billing may differ. "
        "[View current OpenAI pricing](https://developers.openai.com/api/docs/pricing)."
    )
    if has_untracked_usage:
        st.caption(
            "Cost totals include answers tracked with model details; earlier "
            "answers in this session may not have enough data for an estimate."
        )


def main():
    documents = get_uploaded_documents()
    render_sidebar()

    page = st.session_state.page
    if page == "Dashboard":
        render_dashboard(documents)
    elif page == "Documents":
        st.markdown("## Documents")
        st.caption("Upload and save files, then select which documents to use.")
        render_upload_panel()
        documents = get_uploaded_documents()
        render_document_delete_messages()
        st.markdown("### Select documents")
        selected_names = st.multiselect(
            "Documents available to RETRIX",
            options=[path.name for path in documents],
            default=[documents[0].name] if documents else [],
            key="selected_document_names",
            placeholder="Select one or more uploaded documents",
            help="Selected documents are used by Ask Your Documents.",
        )
        if selected_names:
            st.success(f"{len(selected_names)} document(s) selected for RETRIX.")
        elif documents:
            st.info("Select at least one document to use it for questions.")
        if documents:
            render_selected_documents_delete_action(
                "selected_document_names"
            )
        render_document_table(documents)
        render_document_chat(documents, show_document_selector=False)
    elif page == "Auto RAG":
        render_auto_rag_page(documents)
    elif page == "Ask Your Documents":
        render_ask_documents_page(documents)
    elif page == "Benchmark":
        render_benchmark()
    else:
        render_cost_analytics()


if __name__ == "__main__":
    main()
