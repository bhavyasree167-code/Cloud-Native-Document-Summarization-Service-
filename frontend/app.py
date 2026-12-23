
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
.info-card {
    background: #FFFFFF;
    border: 1px solid #EAE6DE;
    border-radius: 13px;
    padding: 25px;
    min-height: 155px;
}
.info-card h3 {
    font-size: 1.35rem;
    margin-bottom: 12px;
}
.info-card p {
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


with st.sidebar:
    st.markdown(
        "<h2 style='color:#FFFFFF'>✦ DocuMind</h2>",
        unsafe_allow_html=True
    )

    st.caption("DOCUMENT INTELLIGENCE")
    st.divider()

    page = st.radio(
        "WORKSPACE",
        [
            "Dashboard",
            "Upload Document",
            "Document History",
            "Summary History"
        ]
    )

    st.divider()
    st.caption("CLOUD-NATIVE DOCUMENT SUMMARIZATION")
    st.caption("Version 1.0")


# DASHBOARD
if page == "Dashboard":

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

    st.write("")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("""
        <div class="info-card">
            <div class="eyebrow">01 / UPLOAD</div>
            <h3>Document Upload</h3>
            <div class="gold-line"></div>
            <p>Bring your PDF documents into one organized workspace.</p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="info-card">
            <div class="eyebrow">02 / INTELLIGENCE</div>
            <h3>AI Summarization</h3>
            <div class="gold-line"></div>
            <p>Turn lengthy documents into concise information with AI.</p>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
        <div class="info-card">
            <div class="eyebrow">03 / ORGANIZE</div>
            <h3>Document History</h3>
            <div class="gold-line"></div>
            <p>Access your uploaded documents and saved summaries.</p>
        </div>
        """, unsafe_allow_html=True)

    st.write("")
    st.info("Select Upload Document from the sidebar to get started.")


# UPLOAD DOCUMENT
elif page == "Upload Document":

    st.markdown("## Upload your document")
    st.write("Select a PDF to extract and organize its content.")

    uploaded_file = st.file_uploader(
        "Choose a PDF document",
        type=["pdf"]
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

                    if response.status_code == 200:

                        data = response.json()
                        extracted_text = data["extracted_text"]

                        word_count = len(extracted_text.split())
                        character_count = len(extracted_text)

                        st.success(
                            "Document extracted and saved successfully!"
                        )

                        st.markdown("### Document Overview")

                        col1, col2, col3 = st.columns(3)

                        col1.metric(
                            "Document ID",
                            data["document_id"]
                        )

                        col2.metric(
                            "Word Count",
                            f"{word_count:,}"
                        )

                        col3.metric(
                            "Characters",
                            f"{character_count:,}"
                        )

                        st.markdown("### Extracted Content")

                        st.text_area(
                            "Document text",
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
                            "AI summarization will be available "
                            "after Gemini integration."
                        )

                    else:
                        st.error(
                            f"Extraction failed: {response.text}"
                        )

                except requests.exceptions.RequestException:
                    st.error(
                        "Backend connection failed. Check FastAPI."
                    )



# DOCUMENT HISTORY
elif page == "Document History":

    st.markdown("## Your Document Library")

    st.write(
        "All your previously uploaded and extracted PDF documents."
    )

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

                            if response.status_code == 200:

                                document = response.json()

                                st.markdown("### Extracted Content")

                                st.text_area(
                                    "Document Text",
                                    document["extracted_text"],
                                    height=300,
                                    key=f"text_{item['id']}"
                                )

                            else:
                                st.error("Unable to load document.")

                        except requests.exceptions.RequestException:
                            st.error("Backend connection failed.")

        else:
            st.info("No documents uploaded yet.")

    except requests.exceptions.RequestException:
        st.error("Unable to retrieve document history. Check backend.")


# SUMMARY HISTORY
elif page == "Summary History":

    st.markdown("## Your Summary History")

    st.write(
        "Previously generated summaries in your workspace."
    )

    try:
        summaries = get_summaries()

        if summaries:

            st.metric("Total Saved Summaries", len(summaries))

            for item in summaries:

                with st.expander(item["filename"]):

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
