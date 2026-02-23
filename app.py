import streamlit as st
import pandas as pd

from src.data_loader import load_file
from src.schema_generator import generate_schema
from src.llm_engine import generate_pandas_code

from src.code_executor import execute_code
from src.utils import clean_code
from src.visualizer import generate_visualization

from src.insight_generator import generate_insight

st.set_page_config(page_title="AI Data Analysis Agent", layout="wide")



st.title("📊 Autonomous Data Analysis Agent")
# Initialize query history

if "history" not in st.session_state:
    st.session_state.history = []

st.markdown("Upload a CSV or Excel file to begin analysis.")

uploaded_file = st.file_uploader(
    "Upload your dataset",
    type=["csv", "xlsx"]
)

if uploaded_file is not None:
    try:
        df = load_file(uploaded_file)

        st.success("File uploaded successfully!")

        st.subheader("🔎 Dataset Preview")
        st.dataframe(df.head())

        st.subheader("📋 Schema Information")
        schema = generate_schema(df)
        st.text(schema)

        st.subheader("📈 Basic Statistics")
        st.dataframe(df.describe(include="all"))

        
        ##improvised
        st.subheader("💬 Ask a Question About Your Data")

        user_query = st.text_input("Enter your question")

        if user_query:
            try:
                schema = generate_schema(df)

                with st.spinner("Generating code..."):
                    generated_code = generate_pandas_code(schema, user_query)
                    
                generated_code = clean_code(generated_code)

                st.subheader("🧠 Generated Pandas Code")
                st.code(generated_code, language="python")

                st.subheader("⚙️ Execution Result")

                result, error = execute_code(df, generated_code)
                
                if error:
                    st.error(f"Execution error: {error}")
                else:
                    #st.write(result)
                    generate_visualization(result)
                    
                    st.subheader("📊 Insight Summary")

                    with st.spinner("Generating insight..."):
                        insight = generate_insight(user_query, result)

                    st.write(insight)
                    # Save query to history
                    st.session_state.history.append(user_query)
                    
            except Exception as e:
                st.error(f"Error generating code: {e}")
        
        
        st.sidebar.subheader("📜 Query History")

        for q in st.session_state.history:
            st.sidebar.write(q)
            
            
    except Exception as e:
        st.error(f"Error loading file: {e}")