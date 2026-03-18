# 🎭 Real-Time Face Anonymization System

> A privacy-first computer vision web application that 
> automatically detects and anonymizes human faces in 
> images using OpenCV and Streamlit.

## 🔗 Live Demo
👉 [Click here to try it live!](https://face-anonymization-opencv-cwhdbshwqe3lqsskgwyef5.streamlit.app/)

![Demo](demo.png)

---

## 🌍 Real World Use Cases

| Domain | Use Case |
|--------|----------|
| 📰 News Media | Blur witness/victim faces before publishing |
| 🏥 Medical | Anonymize patient photos for research |
| ⚖️ Legal | Protect identities in court documents |
| 📹 Surveillance | GDPR compliant CCTV footage processing |
| 📱 Social Media | Auto-blur unauthorized faces in uploads |
| 🎓 Education | Share classroom photos safely |

---

## ✨ Features

- 🔍 **Automatic Face Detection** using Haar Cascade Classifier
- 🌀 **Gaussian Blur** — smooth professional anonymization
- 🟦 **Pixelation** — classic privacy protection style
- 📊 **Confidence Score** — detection accuracy per face
- 🎚️ **Adjustable Intensity** — control blur strength
- 🔎 **Detection Sensitivity** — fine tune face detection
- ⬇️ **Download Result** — save anonymized image instantly
- 🖥️ **Clean Web UI** — built with Streamlit

---

## 🔧 Tech Stack

| Technology | Purpose |
|-----------|---------|
| Python | Core programming language |
| OpenCV | Face detection + image processing |
| Haar Cascade | Pre-trained face detection model |
| Gaussian Blur | Face anonymization algorithm |
| Streamlit | Web application framework |
| NumPy | Image array manipulation |
| Pillow | Image loading and processing |

---

## ⚙️ How It Works
```
Input Image
     ↓
Convert to Grayscale
     ↓
Haar Cascade Face Detection
     ↓
Extract Face ROI (Region of Interest)
     ↓
Apply Gaussian Blur / Pixelation
     ↓
Display + Download Result
```

---

## 🚀 Run Locally
```bash
# Clone the repository
git clone https://github.com/Anushka-Nawale/face-anonymization-opencv.git

# Navigate to project
cd face-anonymization-opencv

# Install dependencies
pip install -r requirements.txt

# Run the app
streamlit run app.py
```

App opens at `http://localhost:8501` 🎉

---

## 🧠 Technical Concepts Used

- **Haar Cascade Classifier** — ML based approach trained on thousands of face images
- **Gaussian Blur** — Convolution filter using Gaussian function to reduce detail
- **ROI (Region of Interest)** — Isolating specific face areas for processing
- **Pixelation** — Downscale and upscale technique for block privacy effect

---

## 📁 Project Structure
```
face-anonymization-opencv/
│
├── app.py              # Main Streamlit application
├── requirements.txt    # Python dependencies  
├── demo.png           # Demo screenshot
└── README.md          # Project documentation
```

---

## 📖 Blog

Read my detailed technical blog about this project on Medium:
[Face Detection and Blurring in Live Video Streams](https://medium.com/@anushkasnawale)
---

## 👩‍💻 Author
**Anushka Nawale**



