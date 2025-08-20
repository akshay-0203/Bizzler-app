import streamlit as st

st.set_page_config(
    page_title="Bizzler - Business Insights",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Welcome to Bizzler")
st.subheader("Your Business Insights Dashboard")

st.markdown("""
Bizzler helps you analyze your data with three main features:

1. **Sales Trend Analysis** 📈  
2. **Product Analysis** 📦  
3. **Customer Churn Analysis** 👥  

👉 Use the **sidebar on the left** to navigate between features.
""")

st.success("Go to the left sidebar and select a feature to start 🚀")
