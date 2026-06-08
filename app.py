import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

st.set_page_config(page_title="Data Auditor Pro", layout="wide")

st.title("🚀 Muhammad's Data Auditor Dashboard")
st.write("Upload any CSV to instantly check for quality issues and visualize trends.")

uploaded_file = st.file_uploader("Choose a CSV file", type="csv")

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
    
    # Create two columns for a side-by-side look
    col1, col2 = st.columns(2)

    with col1:
        st.subheader("📋 Data Quality Audit")
        
        # Calculations
        missing_vals = df.isnull().sum().sum()
        dupes = df.duplicated().sum()
        
        # Displaying metrics
        st.metric("Total Rows", len(df))
        st.metric("Missing Cells", missing_vals, delta="- Issues" if missing_vals > 0 else "Clean", delta_color="inverse")
        st.metric("Duplicate Rows", dupes)

    with col2:
        st.subheader("📊 Quick Visualization")
        # Let the user pick which column to visualize
        numeric_cols = df.select_dtypes(include=['number']).columns.tolist()
        
        if numeric_cols:
            target_col = st.selectbox("Select a column to plot:", numeric_cols)
            
            fig, ax = plt.subplots()
            sns.histplot(df[target_col], kde=True, ax=ax, color="#3498db")
            st.pyplot(fig)
        else:
            st.warning("No numeric columns found to visualize.")

    st.divider()
    st.subheader("📑 Data Preview")
    st.dataframe(df)

    # Create a simple text report for download
    report_text = f"""
    DATA QUALITY AUDIT REPORT
    =========================
    Total Rows: {len(df)}
    Missing Values: {missing_vals}
    Duplicate Rows: {dupes}
    """
    
    st.download_button(
        label="📥 Download Audit Report",
        data=report_text,
        file_name="audit_report.txt",
        mime="text/plain"
    )