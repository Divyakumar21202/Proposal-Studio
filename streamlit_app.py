from pathlib import Path

import streamlit as st

from profile_documents import (
    list_profile_documents,
    load_profile_document,
    load_uploaded_profile,
)

assets_dir = Path(__file__).parent / "assets"

st.set_page_config(
    page_title="Proposal Studio",
    page_icon=str(assets_dir / "proposal-studio-logo.png"),
    layout="wide",
    initial_sidebar_state="expanded",
)

logo_svg = (assets_dir / "proposal-studio-logo.svg").read_text(
    encoding="utf-8"
)

st.markdown(
    """
    <style>
    :root {
        --ink: #f4f3f7;
        --muted: #9b99a4;
        --paper: #0b0b0d;
        --sidebar: #101013;
        --surface: #141418;
        --field: #101014;
        --accent: #b7a0ff;
        --line: #29282f;
    }
    .stApp {
        background:
            radial-gradient(ellipse 125% 115% at 96% 0%, rgba(183, 160, 255, .11) 0%, rgba(183, 160, 255, .045) 42%, transparent 100%),
            linear-gradient(145deg, #0b0b0d 0%, #0d0c11 54%, #09090b 100%) !important;
        background-attachment: fixed;
        color: var(--ink);
    }
    [data-testid="stHeader"] { background: transparent; }
    [data-testid="stToolbar"], footer { visibility: hidden; }
    [data-testid="stExpandSidebarButton"] { visibility: visible !important; }
    .block-container { max-width: 1040px; padding: 2.5rem 2rem 5rem; }
    section[data-testid="stSidebar"] {
        background: var(--sidebar) !important;
        border-right: 1px solid var(--line);
        color: var(--ink);
    }
    [data-testid="stSidebarContent"] { padding: 1.5rem 1.15rem; }
    section[data-testid="stSidebar"] [data-testid="stFileUploaderDropzone"] {
        background: #141418;
        border: 1px dashed #3a3942;
        border-radius: 10px;
    }
    section[data-testid="stSidebar"] [data-testid="stFileUploaderDropzone"] * {
        color: var(--muted);
    }
    section[data-testid="stSidebar"] [data-baseweb="select"] > div,
    section[data-testid="stSidebar"] [data-baseweb="input"] > div {
        background: var(--surface);
        border-color: #35343b;
        border-radius: 9px;
    }
    section[data-testid="stSidebar"] [data-testid="stSelectbox"] [role="group"] {
        border: 1px solid #35343b !important;
        border-radius: 9px;
        background: var(--surface) !important;
        color: var(--ink) !important;
    }
    section[data-testid="stSidebar"] [data-testid="stSelectbox"] [role="combobox"] {
        color: var(--ink) !important;
    }
    section[data-testid="stSidebar"] button[data-testid="stBaseButton-secondary"] {
        border: 1px solid #35343b !important;
        border-radius: 8px;
        background: #1a191f !important;
        color: #e8e6ee !important;
        box-shadow: none;
    }
    section[data-testid="stSidebar"] button[data-testid="stBaseButton-secondary"]:hover {
        border-color: #514a66 !important;
        background: #211f29 !important;
    }
    section[data-testid="stSidebar"] [data-testid="stCaptionContainer"],
    section[data-testid="stSidebar"] [data-testid="stCaptionContainer"] * {
        color: var(--muted) !important;
    }
    .brand { display: flex; align-items: center; gap: 11px; margin: 4px 0 34px; }
    .brand-mark {
        flex: none; width: 34px; height: 34px;
    }
    .brand-mark svg { display: block; width: 100%; height: 100%; }
    .brand-name { color: var(--ink); font-size: 12px; font-weight: 750; letter-spacing: .14em; }
    .brand-sub { margin-top: 2px; color: var(--muted); font-size: 9px; letter-spacing: .18em; }
    .side-label {
        margin: 17px 0 9px; color: #85828f; font-size: 9px;
        font-weight: 700; letter-spacing: .14em; text-transform: uppercase;
    }
    .sidebar-nav {
        display: flex; align-items: center; gap: 10px; padding: 11px 12px;
        border: 1px solid #29282f; border-left: 2px solid var(--accent);
        border-radius: 8px; background: #19181e; color: var(--ink);
        font-size: 12px; font-weight: 650;
    }
    .sidebar-nav-mark {
        width: 7px; height: 7px; border-radius: 50%; background: var(--accent);
    }
    section[data-testid="stSidebar"] [data-testid="stSelectbox"] label,
    section[data-testid="stSidebar"] [data-testid="stFileUploader"] label {
        color: var(--muted); font-size: 11px; font-weight: 550;
    }
    section[data-testid="stSidebar"] [data-testid="stFileUploaderDropzone"] {
        min-height: 88px;
    }
    .side-note {
        padding: 13px 12px; border: 1px solid #29282f; border-radius: 8px;
        background: #141418; color: var(--muted);
        font-size: 10px; line-height: 1.65;
    }
    .topline {
        display: flex; justify-content: space-between; align-items: center;
        color: var(--muted); font-size: 10px; letter-spacing: .14em; text-transform: uppercase;
    }
    .status-pill {
        color: var(--muted); font-size: 10px; letter-spacing: .12em;
    }
    .hero { margin: 42px 0 30px; }
    .hero h1 {
        margin: 0; color: var(--ink);
        font-family: Inter, "Helvetica Neue", Arial, sans-serif;
        font-size: clamp(42px, 5vw, 58px); line-height: 1.02;
        letter-spacing: -.065em; font-weight: 560;
    }
    .hero h1 span { color: var(--accent); }
    .hero p {
        margin: 18px 0 0; max-width: 510px; color: var(--muted);
        font-size: 14px; line-height: 1.75;
    }
    div[data-testid="stForm"] {
        padding: 26px 28px;
        border: 1px solid var(--line);
        border-radius: 12px;
        background: var(--surface);
        box-shadow: 0 12px 40px rgba(0, 0, 0, .18);
    }
    [data-testid="stVerticalBlockBorderWrapper"] {
        border: 1px solid var(--line); border-radius: 12px;
        background: var(--surface); box-shadow: 0 12px 40px rgba(0, 0, 0, .18);
    }
    .section-heading {
        margin: 0 0 14px; color: #d8d6df; font-size: 10px;
        font-weight: 700; letter-spacing: .12em; text-transform: uppercase;
    }
    .result-head {
        display: flex; justify-content: space-between; align-items: center; gap: 12px;
    }
    .result-head h2 {
        margin: 0; color: var(--ink);
        font-family: Inter, "Helvetica Neue", Arial, sans-serif;
        font-size: 20px; font-weight: 550; letter-spacing: -.035em;
    }
    div[data-testid="stCode"] {
        border: 1px solid var(--line);
        border-radius: 9px;
        background: var(--field);
    }
    div[data-testid="stCode"] pre {
        margin: 0; color: #d2d0d9; font-family: inherit; font-size: 14px;
        line-height: 1.85; white-space: pre-wrap;
    }
    div[data-testid="stTextArea"] textarea, div[data-testid="stTextInput"] input {
        border: 1px solid #35343b; border-radius: 9px; background: var(--field);
        color: var(--ink); font-size: 14px;
    }
    div[data-testid="stTextArea"] textarea::placeholder,
    div[data-testid="stTextInput"] input::placeholder {
        color: #777580;
        opacity: 1;
    }
    div[data-testid="stTextArea"] textarea:focus, div[data-testid="stTextInput"] input:focus {
        border-color: var(--accent); box-shadow: 0 0 0 1px rgba(183,160,255,.45);
    }
    button[data-testid="stBaseButton-primaryFormSubmit"] {
        min-height: 46px; border: 0; border-radius: 9px;
        background: var(--accent) !important; color: #17131f !important; font-weight: 700;
    }
    button[data-testid="stBaseButton-primaryFormSubmit"]:hover {
        background: #c6b5ff !important; color: #17131f !important;
    }
    @media (max-width: 700px) {
        .block-container { padding: 1.5rem 1rem 3rem; }
        .hero { margin-top: 34px; }
        div[data-testid="stForm"] { padding: 20px 16px; }
        .status-pill { display: none; }
    }
    </style>
    """,
    unsafe_allow_html=True,
)


documents = list_profile_documents()

with st.sidebar:
    st.markdown(
        f"""
        <div class="brand">
          <div class="brand-mark" aria-hidden="true">{logo_svg}</div>
          <div><div class="brand-name">PROPOSAL</div><div class="brand-sub">STUDIO</div></div>
        </div>
    <div class="side-label">Workspace</div>
    <div class="sidebar-nav"><span class="sidebar-nav-mark"></span>New proposal</div>
    <div class="side-label">Profile source</div>
        """,
        unsafe_allow_html=True,
    )
    selected_document = None
    if documents:
        selected_document = st.selectbox(
            "Saved profile",
            documents,
            format_func=lambda document: document.stem,
        )
    uploaded_file = st.file_uploader(
        "Upload a profile",
        type=["pdf", "txt"],
        help="PDF and plain-text resumes are supported.",
    )

    profile_name = uploaded_file.name if uploaded_file else (
        selected_document.name if selected_document else None
    )
    user_profile = None
    try:
        if uploaded_file:
            user_profile = load_uploaded_profile(
                uploaded_file.name, uploaded_file.getvalue()
            )
        elif selected_document:
            user_profile = load_profile_document(selected_document)
    except Exception as error:
        st.error(f"Couldn't read this profile: {error}")

    if user_profile:
        st.caption(f"Profile ready · {profile_name}")
        with st.expander("Preview profile text"):
            st.text(user_profile[:1600])
    else:
        st.caption(
            "Upload a PDF or TXT resume to get started."
            if not documents
            else "Select a saved profile or upload another one."
        )

    st.markdown(
        '<div class="side-note">Profile and job details are sent to OpenAI '
        "when you generate a proposal. Only relevant experience should appear in your draft.</div>",
        unsafe_allow_html=True,
    )


st.markdown(
    """
    <div class="topline">
      <span>Workspace &nbsp; / &nbsp; New proposal</span>
      <span class="status-pill">BUILT AROUND YOUR EXPERIENCE</span>
    </div>
    <div class="hero">
      <h1>Good work deserves<br>a <span>better introduction.</span></h1>
      <p>Bring the role and your experience together in a thoughtful proposal that sounds like you — and stays grounded in what you’ve actually done.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

with st.form("proposal_form"):
    st.markdown(
        '<div class="section-heading">01 &nbsp; / &nbsp; The opportunity</div>',
        unsafe_allow_html=True,
    )
    job_description = st.text_area(
        "Paste the job description",
        placeholder="What does the client need? Paste the job post or describe the role...",
        height=190,
        label_visibility="collapsed",
    )
    st.markdown(
        '<div class="section-heading">02 &nbsp; / &nbsp; Your angle '
        '<span style="font-weight:400;letter-spacing:0;text-transform:none">'
        '(optional)</span></div>',
        unsafe_allow_html=True,
    )
    user_note = st.text_input(
        "Optional direction",
        placeholder="e.g. Keep it warm and concise, or highlight my analytics work...",
        label_visibility="collapsed",
    )
    submitted = st.form_submit_button(
        "Generate proposal  →", type="primary", use_container_width=True
    )

if submitted:
    if not user_profile:
        st.error("Add a readable profile before generating a proposal.")
    elif not job_description.strip():
        st.error("Paste the job description first.")
    else:
        with st.spinner("Finding the right words..."):
            try:
                from proposal_agent import app

                result = app.invoke(
                    {
                        "job_description": job_description.strip(),
                        "user_input": user_note.strip()
                        or "Please help me to make proposal for the given details.",
                        "user_profile": user_profile,
                    }
                )
                st.session_state["proposal_draft"] = result["result"]
                st.session_state["proposal_request"] = (
                    job_description.strip(),
                    user_note.strip(),
                    profile_name,
                )
            except Exception as error:
                st.error(f"Proposal generation failed: {error}")

request = (job_description.strip(), user_note.strip(), profile_name)
draft = st.session_state.get("proposal_draft")
if draft and user_profile and st.session_state.get("proposal_request") == request:
    st.markdown("")
    with st.container(border=True):
        heading, download = st.columns([3, 1], vertical_alignment="center")
        with heading:
            st.markdown(
                '<div class="result-head"><h2>Your proposal</h2>'
                '<span class="status-pill">READY TO REVIEW</span></div>',
                unsafe_allow_html=True,
            )
        with download:
            st.download_button(
                "Download .txt",
                data=draft,
                file_name="job-proposal.txt",
                mime="text/plain",
                use_container_width=True,
            )
        st.markdown(
            '<hr style="border:0;border-top:1px solid #e6e9e2;margin:18px 0">',
            unsafe_allow_html=True,
        )
        st.code(draft, language=None, wrap_lines=True)
elif draft:
    st.info("Your inputs have changed. Generate a new proposal to match them.")
