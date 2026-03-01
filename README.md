AI-Powered Intelligent Document Analyzer

🚀 Enterprise-grade AI document processing system built using Azure OpenAI (GPT-4o) and Streamlit.

This application automatically:

Classifies document types

Extracts structured key fields

Generates professional summaries

Outputs clean JSON responses

Supports TXT (and optionally PDF) uploads

🧠 Project Overview

The AI Document Analyzer is a web-based application that uses Large Language Models (LLMs) to automate document understanding.

Instead of simple text generation, this system enforces:

Structured JSON output

Document classification

Entity extraction

Business-ready summarization

This demonstrates real-world enterprise AI automation use cases.

🏗 Architecture

User Input (Text / File Upload)
→ Streamlit Web UI
→ Azure OpenAI (GPT-4o)
→ Structured JSON Output
→ Display in UI

⚙️ Technologies Used

Python

Streamlit

Azure OpenAI

GPT-4o

python-dotenv

JSON structured output

Prompt Engineering

📦 Features

✔ Document Type Classification
✔ Key Field Extraction
✔ Professional Summary Generation
✔ Structured JSON Enforcement
✔ Web-Based UI
✔ Azure Integration

🧪 Supported Document Types

Invoice

Resume

Support Ticket

Contract

Unknown (fallback classification)

🚀 Installation & Setup
1️⃣ Clone the Repository
git clone https://github.com/your-username/ai-document-analyzer.git
cd ai-document-analyzer
2️⃣ Create Virtual Environment
py -3.11 -m venv venv
venv\Scripts\activate
3️⃣ Install Dependencies
pip install -r requirements.txt
4️⃣ Configure Environment Variables

Create a .env file:

AZURE_OPENAI_ENDPOINT=your_endpoint
AZURE_OPENAI_API_KEY=your_key
AZURE_OPENAI_API_VERSION=2024-02-15-preview
AZURE_OPENAI_DEPLOYMENT_NAME=gpt-4o
5️⃣ Run the Application
streamlit run streamlit_app.py

Open in browser:

http://localhost:8501
📊 Example Output
{
  "document_type": "invoice",
  "summary": "Invoice from ABC Technologies for ₹45,000 due on 30 March 2026.",
  "extracted_fields": {
    "invoice_number": "1001",
    "vendor": "ABC Technologies",
    "amount": "₹45,000",
    "due_date": "30 March 2026"
  }
}