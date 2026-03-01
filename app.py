import os
import json
from dotenv import load_dotenv
from openai import AzureOpenAI

# Load environment variables
load_dotenv()

# Initialize Azure OpenAI client
client = AzureOpenAI(
    api_key=os.getenv("AZURE_OPENAI_API_KEY"),
    api_version=os.getenv("AZURE_OPENAI_API_VERSION"),
    azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT"),
)

# Get deployment name from .env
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


if __name__ == "__main__":
    print("Paste your document text (Press Enter twice to finish):\n")

    lines = []
    while True:
      line = input()
      if line == "":
        break
      lines.append(line)

    document_text = "\n".join(lines)

    result = analyze_document(document_text)

    print("\n🔎 Analysis Result:\n")
    print(json.dumps(result, indent=4, ensure_ascii=False))