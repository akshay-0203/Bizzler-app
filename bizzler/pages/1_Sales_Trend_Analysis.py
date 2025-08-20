import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Sales Trend Analysis", page_icon="📈")

st.title("📈 Sales Trend Analysis")
st.markdown("Upload your sales data (CSV) to analyze trends over time.")

uploaded_file = st.file_uploader("Upload CSV", type="csv")

if uploaded_file:
    df = pd.read_csv(uploaded_file)

    st.subheader("Preview of Uploaded Data")
    st.dataframe(df.head())

    # Ensure columns
    if "Date" in df.columns and "Sales" in df.columns:
        df["Date"] = pd.to_datetime(df["Date"])

        fig = px.line(df, x="Date", y="Sales", title="Sales Trend Over Time", markers=True)
        st.plotly_chart(fig, use_container_width=True)

        fig2 = px.bar(df, x="Date", y="Sales", title="Daily Sales Bar Chart")
        st.plotly_chart(fig2, use_container_width=True)
    else:
        st.error("CSV must have 'Date' and 'Sales' columns.")
