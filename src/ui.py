import streamlit as st
from prompts import PROMPTS, DEFAULT_PROMPT

SPINNER_HTML = """
<style>
.spinner-overlay {
    position: fixed;
    top: 0;
    left: 420px;
    width: calc(100% - 420px);
    height: 100vh;
    display: flex;
    align-items: center;
    justify-content: center;
    background: rgba(11, 16, 32, 0.75);
    z-index: 9999;
    backdrop-filter: blur(6px);
}

.mint-spinner {
    width: 48px;
    height: 48px;
    border-radius: 50%;
    border: 4px solid transparent;
    border-top-color: #facc15;
    border-right-color: #5dade2;
    border-bottom-color: #e74c3c;
    border-left-color: #87cf3e;
    animation: spin 0.8s linear infinite;
}

@keyframes spin {
    to { transform: rotate(360deg); }
}

.spinner-tip {
    margin-top: 1rem;
    font-size: 13px;
    color: #9ca3af;
    text-align: center;
}
</style>

<div class="spinner-overlay">
    <div>
        <div class="mint-spinner"></div>
        <p class="spinner-tip">📝 Reading between the lines...</p>
    </div>
</div>
"""


def render(analyze_fn):
    _inject_styles()

    if "result" not in st.session_state:
        st.session_state.result = None

    if "jd_text" not in st.session_state:
        st.session_state.jd_text = ""

    _render_sidebar(analyze_fn)

    if st.session_state.result is None:
        _render_empty_state()
    else:
        _render_output()


def _inject_styles():
    st.markdown(
        """
    <style>
    .stApp { background: #0b1020; }

    .block-container { max-width: 100% !important; }

    [data-testid="column"]:first-child {
        position: fixed;
        top: 0;
        left: 0;
        width: 420px;
        height: 100vh;
        overflow-y: auto;
        background: #161b2e;
        padding: 2rem;
        border-right: 1px solid rgba(255,255,255,0.06);
        z-index: 10;
    }

    [data-testid="column"]:last-child {
        margin-left: 420px;
        padding: 2rem;
    }
    </style>
    """,
        unsafe_allow_html=True,
    )


def _render_sidebar(analyze_fn):
    with st.sidebar:

        st.title("📋 Job Posting Analyzer")

        job_description = st.text_area(
            "Get the important details from a job description in seconds.",
            height=300,
            value=st.session_state.jd_text,
            placeholder="Paste full job posting...",
        )

        model = st.selectbox("Model", ["Gemma 4", "GPT 5 Nano"], index=0)

        prompt_type = st.selectbox(
            "Prompting technique",
            list(PROMPTS.keys()),
            index=list(PROMPTS.keys()).index(
                st.session_state.get("prompt_type", DEFAULT_PROMPT)
            ),
        )

        temp = st.slider(
            "Temperature",
            0.1,
            1.0,
            st.session_state.get("temp", 0.2),
            step=0.1,
        )

        if st.button("Analyze", type="primary", use_container_width=True):

            if not job_description.strip():
                st.session_state.result = "Input too short to be a valid job posting."
                st.rerun()

            st.session_state._loading = True

            placeholder = st.empty()
            placeholder.markdown(SPINNER_HTML, unsafe_allow_html=True)

            raw = analyze_fn(job_description, model, prompt_type, temp)

            st.session_state.result = raw

            placeholder.empty()
            st.session_state._loading = False

            st.session_state.jd_text = job_description
            st.session_state.model = model
            st.session_state.prompt_type = prompt_type
            st.session_state.temp = temp

            st.rerun()

        if st.session_state.get("result") is not None:
            if st.button("Clear", use_container_width=True):
                st.session_state.result = None
                st.session_state.jd_text = ""
                st.rerun()


def _render_empty_state():
    st.markdown(
        """
    <div style="
        min-height: 70vh;
        display:flex;
        align-items:center;
        justify-content:center;
        color:#94a3b8;
        border:1px dashed rgba(255,255,255,0.12);
        border-radius:20px;
        padding:2rem;
    ">
        <div style="text-align:center;">
            <h4>Waiting for analysis</h4>
            <p>Paste a job description in the sidebar.</p>
        </div>
    </div>
    """,
        unsafe_allow_html=True,
    )


def _render_output():
    result = st.session_state.result

    with st.chat_message("assistant"):
        st.write(result)
