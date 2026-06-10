import streamlit as st
import requests
import json
from docx import Document

AZURE_OPENAI_ENDPOINT = "end point"
API_KEY = "api key"
DEPLOYMENT_NAME = "Kimi-K2.6"
API_VERSION = "2024-02-15-preview"
full_url = f"{AZURE_OPENAI_ENDPOINT}openai/deployments/{DEPLOYMENT_NAME}/chat/completions?api-version={API_VERSION}"
headers = {
    "Content-Type": "application/json",
    "api-key": API_KEY
}
prompt = st.text_input("Give your prompt")
print("prompt ready")
if st.button("Submit"):
    print("inside")
    payload = {
        "messages": [
            {
                "role": "system",
                "content": "You are a ai code explainer"
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        "temperature": 0.3,
        "max_completion_tokens": 400
    }
    url = f"{AZURE_OPENAI_ENDPOINT}openai/deployments/{DEPLOYMENT_NAME}/chat/completions?api-version={API_VERSION}"
    response = requests.post(
        url,
        headers=headers,
        json=payload
    )
    response_json = response.json()
    answer = response_json["choices"][0]["message"]["content"]
    st.write(answer)
    print(answer)