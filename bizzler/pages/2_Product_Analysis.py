import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Product Analysis", page_icon="📦")

st.title("📦 Product Analysis")
st.markdown("Upload your product sales data (CSV) to analyze product performance.")

uploaded_file = st.file_uploader("Upload CSV", type="csv")

if uploaded_file:
    df = pd.read_csv(uploaded_file)

    st.subheader("Preview of Uploaded Data")
    st.dataframe(df.head())

    # Ensure columns
    if "Product" in df.columns and "Sales" in df.columns:
        product_sales = df.groupby("Product")["Sales"].sum().reset_index()

        fig = px.bar(product_sales, x="Product", y="Sales", title="Total Sales by Product")
        st.plotly_chart(fig, use_container_width=True)

        fig2 = px.pie(product_sales, names="Product", values="Sales", title="Product Sales Share")
        st.plotly_chart(fig2, use_container_width=True)
    else:
        st.error("CSV must have 'Product' and 'Sales' columns.")
