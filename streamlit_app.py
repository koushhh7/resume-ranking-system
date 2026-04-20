import pandas as pd
import requests
import streamlit as st

st.set_page_config(page_title="AI Resume Screener", layout="wide")

st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@500;700;800&display=swap');

    :root {
        --bg-1: #050313;
        --bg-2: #100a2e;
        --surface: rgba(19, 30, 58, 0.70);
        --surface-2: rgba(28, 43, 84, 0.65);
        --border: rgba(96, 165, 250, 0.28);
        --text: #e6edff;
        --muted: #9fb0d1;
        --accent-1: #22d3ee;
        --accent-2: #a855f7;
    }

    .stApp {
        background:
            radial-gradient(1000px 500px at 10% -10%, rgba(34, 211, 238, 0.25), transparent 60%),
            radial-gradient(900px 500px at 100% 0, rgba(168, 85, 247, 0.22), transparent 60%),
            linear-gradient(135deg, var(--bg-1), var(--bg-2));
        color: var(--text);
    }

    .stApp::before {
        content: "";
        position: fixed;
        inset: 0;
        pointer-events: none;
        background-image:
          linear-gradient(rgba(34, 211, 238, 0.08) 1px, transparent 1px),
          linear-gradient(90deg, rgba(168, 85, 247, 0.08) 1px, transparent 1px);
        background-size: 36px 36px;
        opacity: 0.35;
        animation: gridShift 14s linear infinite;
    }

    .block-container {
        max-width: 1180px;
        padding-top: 1.2rem;
        padding-bottom: 2.2rem;
    }

    .hero {
        padding: 1rem 1.2rem;
        border-radius: 18px;
        border: 1px solid var(--border);
        background: linear-gradient(120deg, rgba(34, 211, 238, 0.12), rgba(168, 85, 247, 0.12));
        backdrop-filter: blur(8px);
        margin-bottom: 0.9rem;
        box-shadow: 0 0 24px rgba(34, 211, 238, 0.16);
    }

    .hero h1 {
        margin: 0;
        font-family: Orbitron, Inter, sans-serif;
        font-size: 2rem;
        line-height: 1.2;
        color: #f8fbff;
        letter-spacing: 0.03em;
        text-transform: uppercase;
        text-shadow: 0 0 14px rgba(34, 211, 238, 0.45);
    }

    .hero p {
        margin: 0.45rem 0 0;
        color: var(--muted);
        font-size: 0.98rem;
    }

    .glass {
        border: 1px solid var(--border);
        border-radius: 16px;
        background: var(--surface);
        backdrop-filter: blur(10px);
        padding: 1rem;
        box-shadow: 0 0 20px rgba(168, 85, 247, 0.12);
        position: relative;
        overflow: hidden;
    }

    .glass::after {
        content: "";
        position: absolute;
        inset: 0;
        border-radius: 16px;
        pointer-events: none;
        background: linear-gradient(120deg, transparent 10%, rgba(34, 211, 238, 0.08), transparent 60%);
        transform: translateX(-100%);
        animation: panelSweep 3.8s linear infinite;
    }

    .sub-title {
        margin: 0 0 0.55rem;
        color: #dce8ff;
        font-weight: 700;
        font-size: 1rem;
        font-family: Orbitron, Inter, sans-serif;
        letter-spacing: 0.04em;
        text-transform: uppercase;
    }

    .hudline {
        font-family: Orbitron, Inter, sans-serif;
        font-size: 0.74rem;
        letter-spacing: 0.11em;
        color: #67e8f9;
        margin-bottom: 0.45rem;
        text-transform: uppercase;
    }

    .analyzer {
        border: 1px solid var(--border);
        border-radius: 12px;
        background: linear-gradient(180deg, rgba(34, 211, 238, 0.12), rgba(168, 85, 247, 0.10));
        height: 52px;
        margin: 0.5rem 0 0.8rem;
        position: relative;
        overflow: hidden;
    }

    .analyzer .scan {
        position: absolute;
        top: 0;
        left: -25%;
        width: 25%;
        height: 100%;
        background: linear-gradient(90deg, transparent, rgba(34, 211, 238, 0.38), transparent);
        animation: scan 2.2s linear infinite;
    }

    .analyzer .label {
        position: absolute;
        left: 10px;
        bottom: 8px;
        font-family: Orbitron, Inter, sans-serif;
        font-size: 0.7rem;
        color: #cffafe;
        letter-spacing: 0.08em;
    }

    .metric-grid {
        display: grid;
        grid-template-columns: 1fr 1fr;
        gap: 0.5rem;
    }

    .metric-card {
        border: 1px solid var(--border);
        border-radius: 12px;
        padding: 0.65rem 0.7rem;
        background: var(--surface-2);
    }

    .metric-card small {
        color: var(--muted);
        display: block;
        margin-bottom: 0.2rem;
    }

    .metric-card strong {
        color: #f8fbff;
        font-size: 1.12rem;
    }

    div[data-testid="stVerticalBlockBorderWrapper"] {
        border: 1px solid var(--border);
        border-radius: 16px;
        background: var(--surface);
        backdrop-filter: blur(10px);
        box-shadow: 0 0 20px rgba(168, 85, 247, 0.12);
        padding: 1rem;
        overflow: hidden;
    }

    div[data-testid="stTextArea"] textarea,
    div[data-testid="stTextInput"] input {
        background-color: rgba(7, 13, 30, 0.9);
        color: #e8f2ff;
        border-radius: 12px;
        border: 1px solid rgba(148, 163, 184, 0.26);
        width: 100%;
        box-sizing: border-box;
    }

    div[data-testid="stTextArea"] textarea:focus,
    div[data-testid="stTextInput"] input:focus {
        border-color: rgba(56, 189, 248, 0.75);
        box-shadow: 0 0 0 1px rgba(56, 189, 248, 0.35);
    }

    .stFileUploader {
        border: 1px dashed rgba(56, 189, 248, 0.55);
        border-radius: 12px;
        background: linear-gradient(120deg, rgba(56, 189, 248, 0.08), rgba(139, 92, 246, 0.08));
        padding: 0.4rem 0.6rem;
        width: 100%;
        box-sizing: border-box;
    }

    .stButton > button {
        width: 100%;
        background: linear-gradient(95deg, var(--accent-1), var(--accent-2));
        color: #fff;
        border-radius: 12px;
        border: none;
        font-weight: 700;
        font-family: Orbitron, Inter, sans-serif;
        letter-spacing: 0.04em;
        padding: 0.6rem 0.9rem;
        box-shadow: 0 10px 18px rgba(34, 211, 238, 0.35), 0 0 18px rgba(168, 85, 247, 0.25);
    }

    .stButton > button:hover {
        transform: translateY(-1px);
        filter: brightness(1.05);
    }

    .file-pill {
        display: inline-block;
        border: 1px solid rgba(148, 163, 184, 0.35);
        border-radius: 999px;
        padding: 0.18rem 0.58rem;
        margin: 0.2rem 0.3rem 0 0;
        font-size: 0.82rem;
        color: #dbeafe;
        background: rgba(148, 163, 184, 0.12);
    }

    @keyframes panelSweep {
        to { transform: translateX(120%); }
    }

    @keyframes scan {
        to { left: 120%; }
    }

    @keyframes gridShift {
        to { transform: translateY(36px); }
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div class="hero">
      <h1>🤖 AI Resume Screener</h1>
            <p>High-tech candidate analysis console with real-time ranking output from your AI scoring engine.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

left, right = st.columns([1.65, 1], gap="large")

with left:
    with st.container(border=True):
        st.markdown('<div class="hudline">Input Channel // Secure Link Active</div>', unsafe_allow_html=True)
        st.markdown('<p class="sub-title">Job Requirements</p>', unsafe_allow_html=True)
        job_description = st.text_area(
            "Job Description",
            label_visibility="collapsed",
            height=260,
            placeholder="Paste job description here...",
        )

        st.markdown('<p class="sub-title" style="margin-top:0.7rem;">Candidate Resumes</p>', unsafe_allow_html=True)
        uploaded_files = st.file_uploader(
            "Upload resumes (.txt, .pdf, .docx)",
            type=["txt", "pdf", "docx"],
            accept_multiple_files=True,
            label_visibility="collapsed",
        )

        if uploaded_files:
            st.markdown("<div style='margin-top:0.25rem;'>" + "".join([f"<span class='file-pill'>{f.name}</span>" for f in uploaded_files]) + "</div>", unsafe_allow_html=True)
        else:
            st.caption("No resumes uploaded yet.")

with right:
    with st.container(border=True):
        st.markdown('<div class="hudline">Analysis Engine // Live Telemetry</div>', unsafe_allow_html=True)
        st.markdown('<p class="sub-title">Run Configuration</p>', unsafe_allow_html=True)
        backend_url = st.text_input("Backend URL", value="http://127.0.0.1:8000/rank-candidates")

        st.markdown(
            """
            <div class="analyzer">
              <div class="scan"></div>
              <div class="label">NEURAL MATCH MATRIX</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        resume_count = len(uploaded_files) if uploaded_files else 0
        jd_chars = len(job_description.strip()) if job_description else 0

        st.markdown(
            f"""
            <div class="metric-grid" style="margin-top:0.35rem; margin-bottom:0.8rem;">
              <div class="metric-card"><small>Selected Resumes</small><strong>{resume_count}</strong></div>
              <div class="metric-card"><small>JD Characters</small><strong>{jd_chars}</strong></div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        run = st.button("⚡ Analyze & Rank Candidates")

if run:
    if not job_description.strip():
        st.error("Please enter a job description.")
    elif not uploaded_files:
        st.error("Please upload at least one resume.")
    else:
        files = [("resumes", (f.name, f.getvalue(), "application/octet-stream")) for f in uploaded_files]
        data = {"job_description": job_description}

        try:
            with st.spinner("Analyzing and ranking candidates..."):
                resp = requests.post(backend_url, data=data, files=files, timeout=120)

            if resp.status_code != 200:
                try:
                    detail = resp.json().get("detail", resp.text)
                except Exception:
                    detail = resp.text
                st.error(f"Request failed: {detail}")
            else:
                payload = resp.json()
                rankings = payload.get("rankings", [])

                if not rankings:
                    st.warning("No rankings returned.")
                else:
                    df = pd.DataFrame(rankings)
                    st.success(f"Done. {payload.get('total_candidates', len(df))} candidates ranked.")

                    top = df.iloc[0]
                    st.markdown(
                        f"""
                        <div class="glass" style="margin-top:0.4rem; margin-bottom:0.8rem;">
                          <p class="sub-title" style="margin:0 0 0.2rem;">Top Candidate</p>
                          <div style="font-size:1.05rem; color:#e2ecff;"><strong>{top['filename']}</strong></div>
                          <div style="color:#9fb0d1; margin-top:0.15rem;">Rank #{int(top['rank'])} • Score {top['score']}%</div>
                        </div>
                        """,
                        unsafe_allow_html=True,
                    )

                    st.dataframe(
                        df[["rank", "filename", "score"]],
                        use_container_width=True,
                        hide_index=True,
                    )

                    st.download_button(
                        "Download ranking CSV",
                        data=df.to_csv(index=False).encode("utf-8"),
                        file_name="ranked_candidates.csv",
                        mime="text/csv",
                    )
        except Exception as e:
            st.error(f"Cannot connect to backend: {e}")
