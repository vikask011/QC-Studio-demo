import streamlit as st
from components.sidebar import sidebar
from services.data_service import process_file
from components.viewer import show_image
from components.metrics_panel import show_metrics
from components.info_panel import show_info

st.set_page_config(page_title="QC Studio", layout="wide")

st.title("QC Studio - Advanced MRI QC Dashboard")

# 🔥 Workflow clarity
st.markdown("""
### Workflow
1. Upload MRI (.nii) or image
2. Upload quality metrics (.tsv)
3. Explore MRI slices
4. Analyze QC results
""")

image_file, metrics_file = sidebar()

tab1, tab2, tab3 = st.tabs(["Viewer", "QC", "Metadata"])

# 🖼️ Viewer
with tab1:
    if image_file:
        try:
            data = process_file(image_file)
            show_image(data["content"])
        except:
            st.error("Invalid MRI/Image file")

# 📊 QC
with tab2:
    if metrics_file:
        try:
            data = process_file(metrics_file)
            show_metrics(data["content"])
        except:
            st.error("Invalid metrics file")

# 📄 Metadata
with tab3:
    if image_file:
        try:
            data = process_file(image_file)
            show_info(data["content"])
        except:
            st.error("Unable to extract metadata")

if not image_file and not metrics_file:
    st.info("Upload files to begin")