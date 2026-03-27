import streamlit as st

def show_info(data):
    st.subheader("Metadata")

    if hasattr(data, "shape"):
        st.write("Shape:", data.shape)
        st.write("Dimensions:", len(data.shape))
        st.write("Min Value:", float(data.min()))
        st.write("Max Value:", float(data.max()))
    else:
        st.write("Type: Image file")