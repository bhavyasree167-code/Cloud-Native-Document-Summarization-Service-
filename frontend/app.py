
import streamlit as st
import requests
import os

API_URL = os.getenv("API_URL", "http://127.0.0.1:8000")

st.set_page_config(
    page_title="DocuMind | Document Intelligence",
    page_icon="✦",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------- GOOGLE AUTHENTICATION ----------------

if not st.user.is_logged_in:
    st.title("Welcome to DocuMind")
    st.write("Sign in to access your documents.")
    st.button("Continue with Google", on_click=st.login)
    st.stop()

user_email = st.user.email
user_name = st.user.name

# ---------------- SESSION STATE ----------------

if "page" not in st.session_state:
    st.session_state.page = "Dashboard"

if "document_id" not in st.session_state:
    st.session_state.document_id = None

if "latest_summary" not in st.session_state:
    st.session_state.latest_summary = None


def navigate_to(page):
    st.session_state.page = page


# ---------------- CUSTOM THEME ----------------

st.markdown("""
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@500;600;700&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">

<style>

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background: #FAF9F6;
    color: #26374A;
}

.block-container {
    max-width: 1250px;
    padding-top: 2.2rem;
    padding-bottom: 3rem;
}

[data-testid="stSidebar"] {
    background: #18324F;
}

[data-testid="stSidebar"] * {
    color: #F8F6F0 !important;
}

[data-testid="stSidebar"] hr {
    border-color: #40566D;
}

h1, h2, h3 {
    font-family: 'Playfair Display', serif !important;
    color: #18324F;
}

h1 {
    font-size: 2.5rem !important;
}

p, label, .stMarkdown {
    color: #495565;
}

.hero {
    background: linear-gradient(120deg, #18324F, #294967);
    padding: 38px;
    border-radius: 15px;
    color: #FFFFFF;
    margin-bottom: 28px;
}

.hero h1 {
    color: #FFFFFF !important;
    font-size: 2.7rem !important;
}

.hero p {
    color: #E3E8EC !important;
    font-size: 1rem;
}

.eyebrow {
    color: #D5B77E !important;
    font-size: 0.75rem;
    letter-spacing: 3px;
    font-weight: 700;
}

.feature-card {
    background: #FFFFFF;
    border: 1px solid #EAE6DE;
    border-radius: 13px;
    padding: 23px;
    min-height: 155px;
    margin-bottom: 10px;
}

.feature-card h3 {
    font-size: 1.3rem;
    margin-bottom: 10px;
}

.feature-card p {
    color: #66717E;
    font-size: 0.9rem;
}

.gold-line {
    width: 45px;
    height: 3px;
    background: #B99A62;
    margin: 14px 0;
}

.stButton button {
    background: #18324F;
    color: white;
    border-radius: 7px;
    border: 1px solid #18324F;
    padding: 0.55rem 1.2rem;
    font-weight: 600;
    width: 100%;
}

.stButton button:hover {
    background: #B99A62;
    border-color: #B99A62;
    color: #FFFFFF;
}

.stFileUploader {
    background: #FFFFFF;
    border: 1px dashed #B99A62;
    border-radius: 12px;
    padding: 15px;
}

hr {
    border-color: #EAE6DE;
}

</style>
""", unsafe_allow_html=True)


# ---------------- API FUNCTIONS ----------------

def get_documents():
    response = requests.get(
        f"{API_URL}/api/documents",
        timeout=15
    )
    response.raise_for_status()
    return response.json()


def get_summaries():
    response = requests.get(
        f"{API_URL}/api/summaries",
        timeout=15
    )
    response.raise_for_status()
    return response.json()


def generate_ai_summary(document_id):
    response = requests.post(
        f"{API_URL}/api/generate-summary/{document_id}",
        timeout=180
    )
    response.raise_for_status()
    return response.json()


# ---------------- SIDEBAR ----------------

with st.sidebar:

    st.markdown(
        "<h2 style='color:#FFFFFF'>✦ DocuMind</h2>",
        unsafe_allow_html=True
    )

    st.caption("DOCUMENT INTELLIGENCE")
    st.divider()

    st.markdown("### Welcome!")
    st.write(f"Name: {user_name}")
    st.write(f"Email: {user_email}")

    st.divider()

    if st.button("Dashboard"):
        navigate_to("Dashboard")
        st.rerun()

    st.divider()

    st.caption("CLOUD-NATIVE DOCUMENT SUMMARIZATION")
    st.caption("Version 1.0")

    if st.button("Logout"):
        st.logout()


# =====================================================
# DASHBOARD
# =====================================================

if st.session_state.page == "Dashboard":

    st.markdown("""
    <div class="hero">
        <div class="eyebrow">YOUR DOCUMENT WORKSPACE</div>
        <h1>Clarity begins here.</h1>
        <p>Transform lengthy documents into meaningful insights.</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("## Welcome to DocuMind")

    st.write(
        "A smarter workspace to upload, understand and organize "
        "your PDF documents."
    )

    # Workspace statistics

    try:
        documents = get_documents()
        summaries = get_summaries()

        col1, col2 = st.columns(2)

        with col1:
            st.metric("Uploaded Documents", len(documents))

        with col2:
            st.metric("Saved Summaries", len(summaries))

    except requests.exceptions.RequestException:
        st.warning("Backend is currently unavailable.")

    st.markdown("---")

    st.markdown("## Explore Your Workspace")

    # First row

    col1, col2 = st.columns(2, gap="large")

    with col1:

        st.markdown("""
        <div class="feature-card">
            <div class="eyebrow">01 / UPLOAD</div>
            <h3>Upload Document</h3>
            <div class="gold-line"></div>
            <p>Upload PDF files and extract their content easily.</p>
        </div>
        """, unsafe_allow_html=True)

        if st.button("Open Upload →", key="dashboard_upload"):
            navigate_to("Upload Document")
            st.rerun()

    with col2:

        st.markdown("""
        <div class="feature-card">
            <div class="eyebrow">02 / INTELLIGENCE</div>
            <h3>Generate Summary</h3>
            <div class="gold-line"></div>
            <p>Generate concise summaries and key points using Gemini AI.</p>
        </div>
        """, unsafe_allow_html=True)

        if st.button("Generate Summary →", key="dashboard_summary"):
            navigate_to("Generate Summary")
            st.rerun()

    st.write("")

    # Second row

    col3, col4 = st.columns(2, gap="large")

    with col3:

        st.markdown("""
        <div class="feature-card">
            <div class="eyebrow">03 / ORGANIZE</div>
            <h3>Document History</h3>
            <div class="gold-line"></div>
            <p>View and access all your previously uploaded documents.</p>
        </div>
        """, unsafe_allow_html=True)

        if st.button("View Documents →", key="dashboard_documents"):
            navigate_to("Document History")
            st.rerun()

    with col4:

        st.markdown("""
        <div class="feature-card">
            <div class="eyebrow">04 / SAVED INSIGHTS</div>
            <h3>Summary History</h3>
            <div class="gold-line"></div>
            <p>Explore your previously generated AI summaries.</p>
        </div>
        """, unsafe_allow_html=True)

        if st.button("View Summaries →", key="dashboard_history"):
            navigate_to("Summary History")
            st.rerun()


# =====================================================
# UPLOAD DOCUMENT
# =====================================================

elif st.session_state.page == "Upload Document":

    st.markdown("## Upload Your Document")

    st.write(
        "Select a PDF document to extract and organize its content."
    )

    if st.button("← Back to Dashboard"):
        navigate_to("Dashboard")
        st.rerun()

    uploaded_file = st.file_uploader(
        "Choose a PDF document",
        type=["pdf"],
        key="pdf_uploader"
    )

    if uploaded_file:

        st.success(f"Selected document: {uploaded_file.name}")

        if st.button("Extract Document Text"):

            with st.spinner("Extracting document content..."):

                try:
                    response = requests.post(
                        f"{API_URL}/api/extract-pdf",
                        files={
                            "file": (
                                uploaded_file.name,
                                uploaded_file.getvalue(),
                                "application/pdf"
                            )
                        },
                        timeout=120
                    )

                    response.raise_for_status()

                    data = response.json()
                    extracted_text = data["extracted_text"]

                    st.session_state.document_id = data["document_id"]
                    st.session_state.latest_summary = None

                    word_count = len(extracted_text.split())
                    character_count = len(extracted_text)

                    st.success(
                        "Document extracted and saved successfully!"
                    )

                    st.markdown("### Document Overview")

                    col1, col2, col3 = st.columns(3)

                    col1.metric("Document ID", data["document_id"])
                    col2.metric("Word Count", f"{word_count:,}")
                    col3.metric("Characters", f"{character_count:,}")

                    st.markdown("### Extracted Content")

                    st.text_area(
                        "Document Text",
                        extracted_text,
                        height=350
                    )

                    st.download_button(
                        "Download Extracted Text",
                        data=extracted_text,
                        file_name="extracted_text.txt",
                        mime="text/plain"
                    )

                    st.info(
                        "Your document is ready. Open Generate Summary "
                        "to create an AI summary."
                    )

                except requests.exceptions.RequestException as error:
                    st.error(f"Document extraction failed: {error}")


# =====================================================
# GENERATE AI SUMMARY
# =====================================================

elif st.session_state.page == "Generate Summary":

    st.markdown("## AI Document Summarization")

    st.write(
        "Choose an uploaded document and generate its summary "
        "with Gemini AI."
    )

    if st.button("← Back to Dashboard"):
        navigate_to("Dashboard")
        st.rerun()

    try:
        documents = get_documents()

        if documents:

            selected_document = st.selectbox(
                "Select a document",
                documents,
                format_func=lambda item:
                    f"{item['filename']} (ID: {item['id']})",
                key="summary_document_select"
            )

            if st.button("Generate AI Summary"):

                with st.spinner(
                    "Gemini is analyzing your document..."
                ):

                    try:
                        summary_data = generate_ai_summary(
                            selected_document["id"]
                        )

                        st.session_state.latest_summary = summary_data

                        st.success(
                            "AI Summary generated and saved successfully!"
                        )

                    except requests.exceptions.RequestException:
                        st.error(
                            "Unable to generate summary. "
                            "Check the backend and Gemini configuration."
                        )

            summary_data = st.session_state.latest_summary

            if (
                summary_data
                and summary_data.get("document_id") == selected_document["id"]
            ):

                st.markdown("---")

                st.markdown("### AI Summary")
                st.write(summary_data["generated_summary"])

                st.markdown("### Key Points")
                st.write(summary_data["key_points"])

                st.caption(
                    f"Summary ID: {summary_data['summary_id']}"
                )

        else:
            st.info(
                "No documents available. Upload a PDF document first."
            )

            if st.button("Go to Upload"):
                navigate_to("Upload Document")
                st.rerun()

    except requests.exceptions.RequestException:
        st.error("Unable to retrieve documents. Check the backend.")


# =====================================================
# DOCUMENT HISTORY
# =====================================================

elif st.session_state.page == "Document History":

    st.markdown("## Your Document Library")

    st.write(
        "All your previously uploaded and extracted PDF documents."
    )

    if st.button("← Back to Dashboard"):
        navigate_to("Dashboard")
        st.rerun()

    if st.button("Refresh Document History"):
        st.rerun()

    try:
        documents = get_documents()

        st.metric("Total Uploaded Documents", len(documents))

        if documents:

            for item in documents:

                with st.expander(
                    f"📄 {item['filename']} | ID: {item['id']}"
                ):

                    st.markdown("### Document Details")

                    st.write(f"**Document ID:** {item['id']}")
                    st.write(f"**Filename:** {item['filename']}")

                    st.caption(
                        f"Uploaded on: {item['created_at']}"
                    )

                    if st.button(
                        "View Extracted Text",
                        key=f"view_{item['id']}"
                    ):

                        try:
                            response = requests.get(
                                f"{API_URL}/api/documents/{item['id']}",
                                timeout=30
                            )

                            response.raise_for_status()

                            document = response.json()

                            st.markdown("### Extracted Content")

                            st.text_area(
                                "Document Text",
                                document["extracted_text"],
                                height=300,
                                key=f"text_{item['id']}"
                            )

                        except requests.exceptions.RequestException:
                            st.error("Unable to load document.")

        else:
            st.info("No documents uploaded yet.")

    except requests.exceptions.RequestException:
        st.error(
            "Unable to retrieve document history. Check the backend."
        )


# =====================================================
# SUMMARY HISTORY
# =====================================================

elif st.session_state.page == "Summary History":

    st.markdown("## Your Summary History")

    st.write(
        "Previously generated summaries in your workspace."
    )

    if st.button("← Back to Dashboard"):
        navigate_to("Dashboard")
        st.rerun()

    try:
        summaries = get_summaries()

        st.metric("Total Saved Summaries", len(summaries))

        if summaries:

            for item in summaries:

                with st.expander(
                    f"✦ {item['filename']}"
                ):

                    st.markdown("### Summary")
                    st.write(item["summary"])

                    st.markdown("### Key Points")
                    st.write(item["key_points"])

                    st.caption(
                        f"Created on: {item['created_at']}"
                    )

        else:
            st.info("No saved summaries available yet.")

    except requests.exceptions.RequestException:
        st.error("Backend connection failed.")
