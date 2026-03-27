import streamlit as st

def sidebar():
    st.sidebar.title("Upload Data")

    image_file = st.sidebar.file_uploader(
        "Upload MRI/Image",
        type=["png", "jpg", "jpeg", "nii"]
    )

    metrics_file = st.sidebar.file_uploader(
        "Upload Metrics (.tsv)",
        type=["tsv"]
    )

    return image_file, metrics_file