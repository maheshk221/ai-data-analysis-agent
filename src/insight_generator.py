import os
from dotenv import load_dotenv
import google.generativeai as genai
import streamlit as st

load_dotenv()


@st.cache_data(show_spinner=False)
def generate_insight(user_query: str, result) -> str:
    #api_key = os.getenv("GEMINI_API_KEY")
    api_key = st.secrets["GEMINI_API_KEY"]
    genai.configure(api_key=api_key)

    model = genai.GenerativeModel("gemini-2.5-flash")

    prompt = f"""
User Question:
{user_query}

Result:
{result}

Explain the key insight clearly in business language.
Be concise and avoid technical jargon.
"""

    response = model.generate_content(prompt)

    return response.text.strip()