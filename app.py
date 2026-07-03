import streamlit as st
import pandas as pd
from utils.data_loader import load_data
from utils.visualization import (
    plot_histogram,plot_boxplot,plot_heatmap,plot_prediction_pie)
from models.isolation_forest import train_model
from utils.preprocessing import preprocess_data
from config import DISPLAY_COLUMNS

st.set_page_config(
    page_title="Network Anomaly Detector",
    page_icon="←°→",
    layout="wide"
)
st.title("←°→ Network Anomaly Detector")
st.markdown("""
:) AI powered Network Anomaly Detection

Upload a network traffic dataset and detect anomalous activities using 
Isolation Forest, an unsupervised Machine Learning algorithm.

** Key Features ** 
    • 📁 CSV Upload
    • 📊 Data Analysis
    • 📈 Statistical Visualizations
    • 💻 Anomaly Detection using Isolation Forest
    • 📩 Download Detected Anomalies CSV File 
""")

st.divider()

uploaded_file = st.file_uploader(
    "Upload a Network Traffic CSV File",
    type=["csv"]
)
if uploaded_file:
    st.success("Dataset uploaded successfully!")
    df = load_data(uploaded_file)
    df = preprocess_data(df)
    st.subheader("Data preview")
    display_cols = [
        col for col in DISPLAY_COLUMNS
        if col in df.columns
    ]
    st.dataframe(df[display_cols].head())
    st.divider()

    st.subheader("Dataset Information")
    col1,col2 = st.columns(2)
    with col1:
        st.metric("Rows",df.shape[0])
    with col2:
        st.metric("columns",df.shape[1])
    st.divider()

    st.subheader("Data Types")
    st.dataframe(df.dtypes.reset_index().rename(
        columns={
            "index":"column",
            0: "Data Type"
        }
    ))
    st.divider()

    st.subheader("Statistical Summarization")
    st.dataframe(df.describe())
    st.divider()

    st.subheader("Histogram")
    num_columns = [
        col for col in DISPLAY_COLUMNS
        if col in df.select_dtypes(include="number").columns
    ]
    selected_column = st.selectbox(
        "Select a Numeric column", num_columns
    )
    st.write(f"Mean: {df[selected_column].mean():.2f}")
    st.write(f"Median: {df[selected_column].median():.2f}")
    st.write(f"Standard Deviation: {df[selected_column].std():.2f}")

    fig = plot_histogram(df,selected_column)
    st.pyplot(fig)
    st.divider()

    st.subheader("Box Plot")
    fig = plot_boxplot(df,selected_column)
    st.pyplot(fig)
    st.divider()

    st.subheader("Correlation Heatmap")
    fig = plot_heatmap(df)
    st.pyplot(fig)
    st.divider()

    st.subheader("Machine learning")
    contamination = st.sidebar.slider(
        "Contamination",
        min_value=0.01,
        max_value=0.20,
        value=0.05,
        step=0.01
    )
    if st.button("Detect Anomalies"):
        prediction = train_model(df,contamination)
        df["Prediction"] = prediction
        df["Prediction"] = df["Prediction"].replace({
            1: "Normal",
            -1: "Anomaly"
        })
        st.success("Successfully Detected Anomalies!")
        st.divider()

        normal = (df["Prediction"] == "Normal").sum()
        anomaly = (df["Prediction"] == "Anomaly").sum()
        total = len(df)
        st.divider()

        st.header("Detection Summary")
        col1,col2,col3 = st.columns(3)
        with col1:
            st.metric("Total Records", total)
        with col2:
            st.metric("Normal Records", normal)
        with col3:
            st.metric("Anomaly Records", anomaly)

        anomaly_percentage = round((anomaly/total)*100,2)
        st.metric("Anomaly %", anomaly_percentage)
        st.divider()

        st.subheader("Detected Anomalies")
        anomalies = df[df["Prediction"]=="Anomaly"]
        st.dataframe(anomalies)
        csv = anomalies.to_csv(index = False)
        st.download_button(
            label = "Download Anomalies CSV",
            data = csv,
            file_name = "detected_anomalies.csv",
            mime = "text/csv"
        )
        st.divider()

        st.subheader("Prediction Results")
        fig = plot_prediction_pie(df)
        st.pyplot(fig)


else:
    st.info("Please upload a CSV File to continue.")