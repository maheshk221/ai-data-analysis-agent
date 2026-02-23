import os
import streamlit as st
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()


@st.cache_data(show_spinner=False)
def generate_pandas_code(schema: str, user_query: str) -> str:
    #api_key = os.getenv("GEMINI_API_KEY")
    api_key = st.secrets["GEMINI_API_KEY"]
    genai.configure(api_key=api_key)

    model = genai.GenerativeModel("gemini-2.5-flash")

    prompt = f"""
You are a data analysis assistant.

We have a pandas DataFrame named df.

Schema:
{schema}

User Question:
{user_query}

Rules:
- Generate ONLY valid pandas code.
- Do NOT import anything.
- Do NOT create new DataFrames.
- Use ONLY the existing df.
- Return only executable code.
- The last line must be the final result.
- Do not include explanations.
"""

    response = model.generate_content(prompt)

    return response.text.strip()