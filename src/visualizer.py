import pandas as pd
import matplotlib.pyplot as plt
import streamlit as st

def generate_visualization(result):
    """
    Auto-generates visualization based on result type.
    """

    # If single numeric value
    if isinstance(result, (int, float)):
        st.metric(label="Result", value=round(result, 4))
        return

    # If Pandas Series
    if isinstance(result, pd.Series):
        fig, ax = plt.subplots()
        result.plot(kind="bar", ax=ax)
        ax.set_title("Result Visualization")
        st.pyplot(fig)
        return
    
    if isinstance(result, pd.DataFrame):

        # If contains datetime column → line chart
        for col in result.columns:
            if "date" in col.lower():
                fig, ax = plt.subplots()
                result.plot(x=col, y=result.columns[1], ax=ax)
                ax.set_title("Trend Over Time")
                st.pyplot(fig)
                return

        # Default: bar chart
        fig, ax = plt.subplots()
        result.plot(kind="bar", ax=ax)
        ax.set_title("Result Visualization")
        st.pyplot(fig)
        return

    # If Pandas DataFrame
    # if isinstance(result, pd.DataFrame):
        
        
    #     if result.shape[1] == 2:
    #         fig, ax = plt.subplots()
    #         result.plot(x=result.columns[0],
    #                     y=result.columns[1],
    #                     kind="bar",
    #                     ax=ax)
    #         ax.set_title("Result Visualization")
    #         st.pyplot(fig)
    #         return

    #     elif result.shape[1] == 1:
    #         fig, ax = plt.subplots()
    #         result.plot(kind="bar", ax=ax)
    #         ax.set_title("Result Visualization")
    #         st.pyplot(fig)
    #         return

    # Fallback
    st.write(result)