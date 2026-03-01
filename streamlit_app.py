import os
import json
import streamlit as st
from dotenv import load_dotenv
from openai import AzureOpenAI

# Load environment variables
load_dotenv()

# Azure OpenAI client
client = AzureOpenAI(
    api_key=os.getenv("AZURE_OPENAI_API_KEY"),
    api_version=os.getenv("AZURE_OPENAI_API_VERSION"),
    azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT"),
)

deployment_name = os.getenv("AZURE_OPENAI_DEPLOYMENT_NAME")


def analyze_document(document_text):
    response = client.chat.completions.create(
        model=deployment_name,
        messages=[
            {
                "role": "system",
                "content": (
                    "You are an intelligent document analyzer. "
                    "Classify the document type (invoice, resume, support_ticket, contract, or unknown). "
                    "Extract key fields and generate a short professional summary. "
                    "Return output strictly in JSON format with keys: "
                    "document_type, summary, extracted_fields."
                ),
            },
            {
                "role": "user",
                "content": f"Analyze this document:\n\n{document_text}",
            },
        ],
        response_format={"type": "json_object"},
        temperature=0.2,
    )

    return json.loads(response.choices[0].message.content)


# ---------------- STREAMLIT UI ---------------- #

st.set_page_config(page_title="AI Document Analyzer", layout="wide")

st.title("📄 AI-Powered Intelligent Document Analyzer")
st.markdown("Built using Azure OpenAI (GPT-4o)")

st.divider()

# Text input
document_text = st.text_area("Paste your document text here:", height=200)

# File upload
uploaded_file = st.file_uploader("Or upload a .txt file", type=["txt"])

if uploaded_file is not None:
    document_text = uploaded_file.read().decode("utf-8")

if st.button("Analyze Document"):

    if not document_text.strip():
        st.warning("Please provide document text.")
    else:
        with st.spinner("Analyzing document..."):
            result = analyze_document(document_text)

        st.success("Analysis Complete ✅")

        st.subheader("📊 Structured Output")
        st.json(result)

        st.subheader("📝 Summary")
        st.write(result.get("summary", "No summary available"))