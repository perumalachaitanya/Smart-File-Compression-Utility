import streamlit as st
import pandas as pd
from huffman import compress_text

st.set_page_config(
    page_title="Smart Compression Utility",
    page_icon="📦",
    layout="wide"
)

st.markdown("""
<h1 style='text-align:center;color:#4CAF50;'>
📦 Smart File Compression Utility
</h1>
<p style='text-align:center;'>
Compress text files using Huffman Coding
</p>
""", unsafe_allow_html=True)

uploaded_file = st.file_uploader(
    "📄 Upload Text File",
    type=["txt"]
)

if uploaded_file:

    text = uploaded_file.read().decode("utf-8")

    compressed, freq, codes = compress_text(text)

    original_bits = len(text) * 8
    compressed_bits = len(compressed)

    ratio = round(
        compressed_bits / original_bits,
        2
    )

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Original Size",
        f"{original_bits} bits"
    )

    col2.metric(
        "Compressed Size",
        f"{compressed_bits} bits"
    )

    col3.metric(
        "Compression Ratio",
        ratio
    )

    st.divider()

    left, right = st.columns(2)

    with left:
        st.subheader("📊 Frequency Table")

        df = pd.DataFrame(
            freq.items(),
            columns=["Character", "Frequency"]
        )

        st.dataframe(
            df,
            use_container_width=True
        )

    with right:
        st.subheader("🔐 Huffman Codes")
        st.json(codes)

    st.divider()

    st.subheader("📝 Original Text")
    st.text_area(
        "",
        text,
        height=150
    )

    st.subheader("⚡ Compressed Output")
    st.text_area(
        "",
        compressed[:1000],
        height=150
    )

    st.download_button(
        "⬇ Download Compressed File",
        compressed,
        file_name="compressed.txt"
    )