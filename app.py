import streamlit as st
from matcher import recognize_currency
from speak import announce
import os
from PIL import Image

# Page Configuration
st.set_page_config(
    page_title="VisionMoney AI",
    page_icon="💰"
)

# Title
st.title("💰 VisionMoney AI")
st.subheader("Currency Recognition Assistant for Visually Impaired People")

# Upload Image
uploaded_file = st.file_uploader(
    "📤 Upload an image of an Indian currency note",
    type=["jpg", "jpeg", "png"]
)

if uploaded_file is not None:

    # Create uploads folder
    os.makedirs("uploads", exist_ok=True)

    image_path = os.path.join("uploads", uploaded_file.name)

    with open(image_path, "wb") as f:
        f.write(uploaded_file.getbuffer())

    image = Image.open(uploaded_file)

    st.image(image, caption="Uploaded Image", use_container_width=True)

    if st.button("🔍 Recognize Currency"):

        result, score = recognize_currency(image_path)

        if result:

            # Get note name from filename
            note = result.split(".")[0]

            # Remove unwanted symbols if present
            note = note.replace("₹", "").replace("$", "").strip()

            # Confidence (simple estimation)
            confidence = min(score, 100)

            st.success("✅ Currency Detected Successfully")

            col1, col2 = st.columns(2)

            with col1:
                st.metric("Detected Note", f"₹{note}")

            with col2:
                st.metric("Confidence", f"{confidence}%")

            message = f"This is a {note} Rupee note."

            st.info("🔊 " + message)

            # Speak the result
            

        else:

            st.error("❌ Currency could not be recognized.")