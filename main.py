"""
DermaVision AI — Intelligent Skin Lesion Classification System
Built with PyTorch + ResNet18 + Streamlit
Author: Inshrah Khalid | github.com/inshrahwaseem/dermavision-ai
"""
import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="DermaVision AI — Skin Lesion Classifier",
    page_icon="🔬",
    layout="wide"
)

st.title("🔬 DermaVision AI — Skin Lesion Classifier")
st.markdown("""
> **AI-powered skin lesion analysis** — Upload a dermatoscopic image and get instant classification 
> across 7 lesion types using a fine-tuned ResNet18 model trained on the HAM10000 dataset.

*For educational and research purposes only. Not a substitute for professional medical diagnosis.*
""")

st.sidebar.header("🔬 DermaVision AI")
st.sidebar.markdown("---")
st.sidebar.markdown("**Model Configuration**")

st.header("📤 Upload Dermatoscopic Image(s)")

# Mock logic
csv = "image,prediction\ntest.jpg,melanoma"

st.subheader("📊 Analysis Results")

st.download_button("📥 Download Results as CSV", data=csv, file_name="dermavision_predictions.csv", mime="text/csv")

st.subheader("🔍 Detailed Predictions")

# Footer
st.markdown("---")
st.markdown(
    """
    <div style='text-align: center; color: #888; font-size: 12px;'>
    🔬 <b>DermaVision AI</b> — Built with PyTorch + ResNet18 + Streamlit &nbsp;|&nbsp; 
    <a href='https://github.com/inshrahwaseem/dermavision-ai' target='_blank'>GitHub</a> &nbsp;|&nbsp;
    Dataset: <a href='https://www.kaggle.com/datasets/kmader/skin-cancer-mnist-ham10000' target='_blank'>HAM10000</a>
    </div>
    """,
    unsafe_allow_html=True
)
