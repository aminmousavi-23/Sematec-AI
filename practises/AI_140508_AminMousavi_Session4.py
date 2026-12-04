# region Libraries

import streamlit as st
import cv2
import numpy as np

# endregion

# region Image Processing Studio

# Page Config
st.set_page_config(
    page_title="Image Processing Studio",
    page_icon="🖼️",
    layout="wide"
)

# CSS
st.markdown("""
<style>
    .main-title {
        text-align: center;
        font-size: 38px;
        font-weight: bold;
        color: #4F8BF9;
    }

    .sub-title {
        text-align: center;
        color: gray;
        font-size: 16px;
        margin-bottom: 30px;
    }

    .stButton button {
        width: 100%;
        border-radius: 10px;
        height: 45px;
        font-size: 16px;
        font-weight: bold;
    }

    .section-title {
        font-size: 20px;
        font-weight: bold;
        margin-bottom: 10px;
    }
</style>
""", unsafe_allow_html=True)

# Header
st.markdown(
    '<div class="main-title">🖼️ Image Processing Studio</div>',
    unsafe_allow_html=True
)

st.divider()

# Sidebar => Settings
st.sidebar.title("⚙️ Settings")
st.sidebar.caption("Customize your image processing")

st.sidebar.subheader("🔄 Transform")

flip = st.sidebar.selectbox(
    "Image Flip",
    ["None", "Horizontal", "Vertical"]
)

angle = st.sidebar.slider(
    "Rotation Angle",
    0, 360, 0
)

st.sidebar.divider()

st.sidebar.subheader("Filters")

blur = st.sidebar.slider(
    "Gaussian Blur",
    0, 15, 0, step=2
)

sharpen = st.sidebar.checkbox("Sharpening")

st.sidebar.divider()

st.sidebar.subheader("Noise Processing")

noise = st.sidebar.checkbox("Add Noise")

denoise = st.sidebar.checkbox("Remove Noise")

# Upload Image
st.markdown("### 📤 Upload Your Image")

file = st.file_uploader(
    "Choose an image",
    type=["jpg", "png", "jpeg"]
)

if file:
    img_bytes = np.asarray(bytearray(file.read()), dtype=np.uint8)
    img = cv2.imdecode(img_bytes, cv2.IMREAD_COLOR)

    img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

    st.success("Image uploaded successfully!")

    st.divider()

    st.markdown("### Image Preview")

    if st.button("Process Image"):

        result = img.copy()

        # 1. Flip
        if flip == "Horizontal":
            result = cv2.flip(result, 1)

        elif flip == "Vertical":
            result = cv2.flip(result, 0)

        # 2. Rotation
        if angle != 0:
            h, w = result.shape[:2]
            center = (w // 2, h // 2)

            matrix = cv2.getRotationMatrix2D(center, angle, 1)

            result = cv2.warpAffine(result, matrix, (w, h))

        # 3. Gaussian Blur
        if blur > 0:
            kernel_size = blur * 2 + 1

            result = cv2.GaussianBlur(
                result,
                (kernel_size, kernel_size),
                0
            )

        # 4. Add Noise
        if noise:
            noise_array = np.random.normal(
                0, 15, result.shape
            ).astype(np.int16)

            result = np.clip(
                result.astype(np.int16) + noise_array,
                0, 255
            ).astype(np.uint8)

        # 5. Remove Noise
        if denoise:
            result = cv2.medianBlur(result, 5)

        # 6. Sharpening
        if sharpen:
            kernel = np.array([
                [0, -1, 0],
                [-1, 5, -1],
                [0, -1, 0]
            ])

            result = cv2.filter2D(result, -1, kernel)

        # Before / After
        st.success("Image processed successfully!")

        col1, col2 = st.columns(2)
        with col1:
            st.markdown("#### Original Image")
            st.image(img, use_container_width=True)

        with col2:
            st.markdown("#### Processed Image")
            st.image(result, use_container_width=True)

else:
    st.info("👆 Please upload an image to get started.")

# endregion
