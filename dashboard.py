import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="AI Data Analysis Dashboard",
    page_icon="📊",
    layout="wide"
)

# Load cleaned dataset
df = pd.read_csv("output/cleaned_data.csv")

# Title
st.title("🏡 AI Data Analysis & Visualization Dashboard")

st.markdown(
    "This dashboard presents the analysis of the California Housing Dataset."
)

# Dataset Preview
st.header("📄 Dataset Preview")
st.dataframe(df.head(10), use_container_width=True)

# Dataset Information
st.header("📊 Dataset Information")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Rows", df.shape[0])

with col2:
    st.metric("Columns", df.shape[1])

with col3:
    st.metric("Missing Values", int(df.isnull().sum().sum()))

# Statistics
st.header("📈 Statistical Summary")
st.dataframe(df.describe(), use_container_width=True)

# Charts
st.header("📉 Visualizations")

tab1, tab2, tab3, tab4 = st.tabs(
    ["Histogram", "Heatmap", "Scatter Plot", "More Charts"]
)

with tab1:
    st.image("charts/histogram.png")

with tab2:
    st.image("charts/correlation.png")

with tab3:
    st.image("charts/scatter.png")

with tab4:
    st.image("charts/boxplot.png")
    st.image("charts/pairplot.png")
    st.image("charts/piechart.png")
    st.image("charts/bargraph.png")

# Conclusion
st.header("✅ Conclusion")

st.success(
    """
    The California Housing dataset was successfully cleaned,
    preprocessed, analyzed, and visualized.

    The dashboard provides useful insights into housing prices,
    income, population, and geographical distribution.
    """
)