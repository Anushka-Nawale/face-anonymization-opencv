import cv2
import streamlit as st
import numpy as np
from PIL import Image
import io

# Page config
st.set_page_config(
    page_title="Face Anonymization App",
    page_icon="🎭",
    layout="centered"
)

# Title
st.title("🎭 Real-Time Face Anonymization")
st.markdown("**Protect privacy by automatically detecting and anonymizing faces in images!**")
st.markdown("---")

# Load face detector
face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
)

# Sidebar settings
st.sidebar.title("⚙️ Settings")
st.sidebar.markdown("---")

# Feature 1 — Anonymization method
method = st.sidebar.radio(
    "🎨 Anonymization Method",
    ["Gaussian Blur", "Pixelate"],
    help="Choose how to anonymize detected faces"
)

# Feature 2 — Intensity slider
if method == "Gaussian Blur":
    intensity = st.sidebar.slider(
        "Blur Intensity",
        min_value=11,
        max_value=99,
        value=51,
        step=2,
        help="Higher = more blurred"
    )
else:
    intensity = st.sidebar.slider(
        "Pixelate Intensity",
        min_value=5,
        max_value=50,
        value=15,
        step=1,
        help="Lower = more pixelated"
    )

# Detection sensitivity
sensitivity = st.sidebar.slider(
    "🔍 Detection Sensitivity",
    min_value=1,
    max_value=10,
    value=5,
    help="Higher = detects more faces"
)

st.sidebar.markdown("---")
st.sidebar.markdown("### 📖 How It Works")
st.sidebar.markdown("1. Upload image with faces")
st.sidebar.markdown("2. Haar Cascade detects faces")
st.sidebar.markdown("3. Selected method anonymizes")
st.sidebar.markdown("4. Download result!")

# Main upload
uploaded_file = st.file_uploader(
    "📁 Upload an Image",
    type=["jpg", "jpeg", "png"]
)

def pixelate_face(face_roi, intensity):
    """Pixelate a face region"""
    h, w = face_roi.shape[:2]
    # Shrink to small size
    small = cv2.resize(
        face_roi,
        (intensity, intensity),
        interpolation=cv2.INTER_LINEAR
    )
    # Scale back to original size
    pixelated = cv2.resize(
        small,
        (w, h),
        interpolation=cv2.INTER_NEAREST
    )
    return pixelated

def get_confidence(w, h, img_w, img_h):
    """Estimate confidence based on face size relative to image"""
    face_area = w * h
    img_area = img_w * img_h
    ratio = face_area / img_area
    if ratio > 0.15:
        return 98
    elif ratio > 0.08:
        return 92
    elif ratio > 0.04:
        return 85
    elif ratio > 0.02:
        return 76
    else:
        return 65

if uploaded_file is not None:
    # Read image
    image = Image.open(uploaded_file).convert("RGB")
    img_array = np.array(image)
    img_h, img_w = img_array.shape[:2]

    # Convert for OpenCV
    img_bgr = cv2.cvtColor(img_array, cv2.COLOR_RGB2BGR)
    gray = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2GRAY)

    # Detect faces with sensitivity
    min_neighbors = max(1, 10 - sensitivity)
    faces = face_cascade.detectMultiScale(
        gray,
        scaleFactor=1.1,
        minNeighbors=min_neighbors,
        minSize=(30, 30)
    )

    # Process image
    img_result = img_array.copy()
    face_data = []

    for i, (x, y, w, h) in enumerate(faces):
        face_roi = img_result[y:y+h, x:x+w]

        # Apply selected method
        if method == "Gaussian Blur":
            processed = cv2.GaussianBlur(
                face_roi,
                (intensity, intensity),
                30
            )
        else:
            processed = pixelate_face(face_roi, intensity)

        img_result[y:y+h, x:x+w] = processed

        # Draw rectangle
        cv2.rectangle(
            img_result,
            (x, y),
            (x+w, y+h),
            (0, 255, 0),
            2
        )

        # Add face number label
        cv2.putText(
            img_result,
            f"Face {i+1}",
            (x, y-10),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            (0, 255, 0),
            2
        )

        # Calculate confidence
        confidence = get_confidence(w, h, img_w, img_h)
        face_data.append({
            "face": i+1,
            "confidence": confidence,
            "size": f"{w}x{h}px"
        })

    # Display images side by side
    col1, col2 = st.columns(2)
    with col1:
        st.subheader("📷 Original")
        st.image(image, use_container_width=True)

    with col2:
        st.subheader("🎭 Anonymized")
        st.image(img_result, use_container_width=True)

    st.markdown("---")

    # Results section
    if len(faces) > 0:
        st.success(f"✅ {len(faces)} face(s) detected and anonymized using **{method}**!")

        # Feature — Confidence scores table
        st.markdown("### 📊 Detection Results")
        col1, col2, col3 = st.columns(3)

        for fd in face_data:
            with col1:
                st.metric(
                    f"Face {fd['face']}",
                    f"{fd['confidence']}%",
                    "Confidence"
                )
            with col2:
                st.metric(
                    "Size",
                    fd['size'],
                    "Resolution"
                )
            with col3:
                st.metric(
                    "Method",
                    method.split()[0],
                    "Applied"
                )

        st.markdown("---")

        # Download button
        result_image = Image.fromarray(img_result)
        buf = io.BytesIO()
        result_image.save(buf, format="PNG")

        st.download_button(
            label="⬇️ Download Anonymized Image",
            data=buf.getvalue(),
            file_name="anonymized_output.png",
            mime="image/png"
        )

    else:
        st.warning("⚠️ No faces detected! Try adjusting the Detection Sensitivity slider.")

else:
    # Info cards when no image uploaded
    st.info("👆 Upload an image to get started!")

    st.markdown("---")
    st.markdown("### 🌍 Real World Use Cases")

    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown("📰 **News Media**")
        st.markdown("Blur witness faces before publishing")
    with col2:
        st.markdown("🏥 **Medical**")
        st.markdown("Anonymize patient photos for research")
    with col3:
        st.markdown("⚖️ **Legal**")
        st.markdown("Protect identities in court documents")

    col4, col5, col6 = st.columns(3)
    with col4:
        st.markdown("📹 **Surveillance**")
        st.markdown("GDPR compliant CCTV footage")
    with col5:
        st.markdown("📱 **Social Media**")
        st.markdown("Auto-blur unauthorized faces")
    with col6:
        st.markdown("🎓 **Education**")
        st.markdown("Share classroom photos safely")
