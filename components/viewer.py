import streamlit as st
import numpy as np


def normalize(img):
    # Avoid division by zero
    if img.max() - img.min() == 0:
        return img
    return (img - img.min()) / (img.max() - img.min())


def show_image(data):
    st.subheader("MRI / Image Viewer")

    # 🧠 MRI (3D data)
    if hasattr(data, "shape") and len(data.shape) == 3:
        slice_idx = st.slider(
            "Slice",
            0,
            data.shape[2] - 1,
            data.shape[2] // 2
        )

        slice_img = data[:, :, slice_idx]

        # 🔥 Normalize for better contrast
        slice_img = normalize(slice_img)

        # 🔥 Center + enlarge image
        col1, col2, col3 = st.columns([1, 4, 1])

        with col2:
            st.image(
                slice_img,
                clamp=True,
                use_container_width=True
            )

    # 🖼️ Normal image
    else:
        col1, col2, col3 = st.columns([1, 4, 1])

        with col2:
            st.image(
                data,
                use_container_width=True
            )