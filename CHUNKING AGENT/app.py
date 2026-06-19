import streamlit as st
import re

# ==========================================
# PAGE CONFIG
# ==========================================
st.set_page_config(
    page_title="Agentic AI - Chunking & Tokenization",
    page_icon="🤖",
    layout="wide"
)

# ==========================================
# CUSTOM CSS
# ==========================================
st.markdown("""
<style>

.stApp{
    background-color:#0e1117;
}

.main-title{
    text-align:center;
    font-size:3rem;
    font-weight:bold;
    background:linear-gradient(90deg,#3b82f6,#8b5cf6);
    -webkit-background-clip:text;
    -webkit-text-fill-color:transparent;
}

.metric-box{
    background:#1f2937;
    padding:15px;
    border-radius:12px;
    text-align:center;
    border:1px solid #374151;
}

.chunk-box{
    background:#111827;
    padding:15px;
    border-left:5px solid #10b981;
    border-radius:8px;
    margin-bottom:10px;
}

.token-box{
    background:#374151;
    color:white;
    padding:6px 10px;
    margin:4px;
    border-radius:6px;
    display:inline-block;
    font-family:monospace;
}

</style>
""", unsafe_allow_html=True)

# ==========================================
# AGENT
# ==========================================
class ChunkingAgent:

    def extract_sentences(self, text):
        return [s for s in re.split(r'(?<=[.!?])\s+', text.strip()) if s]

    def create_chunks(self, sentences, chunk_size):
        chunks = []

        for i in range(0, len(sentences), chunk_size):
            chunk = " ".join(sentences[i:i+chunk_size])
            chunks.append(chunk)

        return chunks

    def tokenize(self, text):
        return re.findall(r'\b\w+\b|[.,!?;]', text)

# ==========================================
# INITIALIZE
# ==========================================
agent = ChunkingAgent()

# ==========================================
# HEADER
# ==========================================
st.markdown(
    '<div class="main-title">🤖 Agentic AI Text Chunking Workspace</div>',
    unsafe_allow_html=True
)

st.markdown(
    "### Learn how AI systems split text into chunks and tokens before processing."
)

st.divider()

# ==========================================
# SIDEBAR
# ==========================================
st.sidebar.title("⚙️ Configuration")

chunk_size = st.sidebar.slider(
    "Sentences Per Chunk",
    min_value=1,
    max_value=5,
    value=2
)

st.sidebar.info("""
Chunking helps Large Language Models process long documents efficiently.

Smaller chunks:
- Better retrieval
- Better embeddings
- Better context management
""")

# ==========================================
# INPUT
# ==========================================
default_text = """
Agentic AI is the next evolution of artificial intelligence. 
It moves beyond passive generation to active execution. 
These intelligent agents can plan workflows and use external tools. 
They can self-correct mistakes and improve outputs. 
Chunking and tokenization are foundational concepts in AI pipelines.
"""

text = st.text_area(
    "📥 Enter Text",
    value=default_text,
    height=200
)

# ==========================================
# PROCESS BUTTON
# ==========================================
if st.button("🚀 Run Agent"):

    if not text.strip():
        st.warning("Please enter some text.")
        st.stop()

    with st.spinner("Processing..."):

        sentences = agent.extract_sentences(text)
        chunks = agent.create_chunks(sentences, chunk_size)
        tokens = agent.tokenize(text)

    # ======================================
    # METRICS
    # ======================================
    st.subheader("📊 Analytics Dashboard")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown(
            f"""
            <div class="metric-box">
            <h4>Sentences</h4>
            <h2>{len(sentences)}</h2>
            </div>
            """,
            unsafe_allow_html=True
        )

    with col2:
        st.markdown(
            f"""
            <div class="metric-box">
            <h4>Chunks</h4>
            <h2>{len(chunks)}</h2>
            </div>
            """,
            unsafe_allow_html=True
        )

    with col3:
        st.markdown(
            f"""
            <div class="metric-box">
            <h4>Tokens</h4>
            <h2>{len(tokens)}</h2>
            </div>
            """,
            unsafe_allow_html=True
        )

    st.divider()

    # ======================================
    # TABS
    # ======================================
    tab1, tab2 = st.tabs(
        ["🧩 Chunk Visualizer", "🔤 Token Visualizer"]
    )

    # ======================================
    # CHUNKS
    # ======================================
    with tab1:

        st.subheader("Generated Chunks")

        for i, chunk in enumerate(chunks, start=1):
            st.markdown(
                f"""
                <div class="chunk-box">
                <strong>Chunk {i}</strong><br><br>
                {chunk}
                </div>
                """,
                unsafe_allow_html=True
            )

    # ======================================
    # TOKENS
    # ======================================
    with tab2:

        st.subheader("Generated Tokens")

        token_html = ""

        for token in tokens:
            token_html += f'<span class="token-box">{token}</span>'

        st.markdown(
            token_html,
            unsafe_allow_html=True
        )

# ==========================================
# FOOTER
# ==========================================
st.divider()

st.caption(
    "Built with Streamlit | Agentic AI Workshop Demo"
)