import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Customer Churn Analysis", page_icon="👥")

st.title("👥 Customer Churn Analysis")
st.markdown("Upload your customer data (CSV) to analyze churn vs retention.")

uploaded_file = st.file_uploader("Upload CSV", type="csv")

if uploaded_file:
    df = pd.read_csv(uploaded_file)

    st.subheader("Preview of Uploaded Data")
    st.dataframe(df.head())

    # Ensure columns
    if "CustomerID" in df.columns and "Churn" in df.columns:
        churn_summary = df["Churn"].value_counts().reset_index()
        churn_summary.columns = ["Churn Status", "Count"]

        fig = px.pie(churn_summary, names="Churn Status", values="Count", title="Customer Churn Distribution")
        st.plotly_chart(fig, use_container_width=True)

        fig2 = px.bar(churn_summary, x="Churn Status", y="Count", title="Churn vs Retention")
        st.plotly_chart(fig2, use_container_width=True)
    else:
        st.error("CSV must have 'CustomerID' and 'Churn' columns.")
