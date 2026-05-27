# 🤖 YOLO AI Object Detection Dashboard

[![Python Version](https://img.shields.io/badge/python-3.8%2B-blue.svg)](https://www.python.org/)
[![Framework](https://img.shields.io/badge/framework-Streamlit%201.40.0-FF4B4B.svg)](https://streamlit.io/)
[![AI Engine](https://img.shields.io/badge/AI%20Model-YOLO%20via%20Ultralytics-00F0FF.svg)](https://github.com/ultralytics/ultralytics)
[![UI Theme](https://img.shields.io/badge/UI-Futuristic%20Dark%20Mode-0055FF.svg)](#design-system--aesthetics)

A state-of-the-art computer vision application that delivers a futuristic, high-performance web dashboard for real-time object detection and classification. Leveraging the advanced **YOLO** architecture through Streamlit, OpenCV, and customized CSS glassmorphism, this project makes real-time AI inferencing accessible and highly interactive.

---

# 🌌 Live Showcase & Interface

The system is styled with a premium, cyber-inspired dark mode aesthetic that sets it apart from typical templates:
- **Neon Cyan & Neon Blue Glows**: Elements are framed with high-tech box shadows and smooth transition states.
- **Glassmorphism Panels**: Semi-transparent, blurred cards overlaying a deep digital backdrop.
- **Futuristic Typography**: Integrates Google Fonts **Orbitron** (for headers) and **Rajdhani** (for telemetry and system readouts).

---

## ⚡ Core Features

### 1. 🖼️ Precise Image Detection
- Upload high-resolution images (`.jpg`, `.jpeg`, `.png`, `.webp`).
- Interactive **Confidence Threshold** slider (0.0 to 1.0) to filter detection sensitivity on-the-fly.
- Renders bounding boxes, class labels, and confidence metrics directly onto the image.
- High-level telemetry card readouts (Object Count & Average Confidence).
- **Downloadable Results**: Directly export the annotated image as a JPEG.

### 2. 🎥 Video Stream Processing
- Stream and process pre-recorded video files (`.mp4`, `.avi`, `.mov`, `.mkv`).
- Employs a generator-based framing pipeline to process and display detections in real-time, preventing browser memory overload.
- Live frame-by-frame stats indicating target counts as the video plays.

### 3. 📹 Live Detection & Webcam Capture
- **Server-Side Webcam Stream**: Check the stream box to run continuous AI inferencing directly through the system's attached camera.
- **Snapshot Camera Input**: Capture clean photos using your webcam device, instantly processing them through the model with instant stats cards.

### 4. 🎛️ Cyberpunk Navigation Dashboard
- Persistent collapsible navigation sidebar with system status readouts.
- High-performance, cached model loading mechanism (`@st.cache_resource`) ensuring zero-overhead navigation.

---

## 🛠️ Tech Stack & Architecture

- **UI Framework:** Streamlit (Python-based Web UI)
- **Object Detection Engine:** Ultralytics YOLO (Loads custom architectures like `model/yolo26n.pt` with automatic fallback to standard light-weight `yolo11n.pt`)
- **Computer Vision Pipeline:** OpenCV (cv2) & Pillow (PIL)
- **Vector & Numerical Mathematics:** NumPy
- **UI Customizations:** Custom-injected CSS stylesheets using high-tech variable properties.

---

## 📁 Repository Structure

```directory
ai_object_detection/
├── .streamlit/             # Streamlit configuration settings
├── model/                  # YOLO deep learning models
│   └── yolo26n.pt          # Active detection model (substitutable)
├── uploads/                # Directory for temporary uploaded files
├── outputs/                # Directory for generated results & downloads
├── utils/
│   ├── __init__.py         # Package initialization
│   ├── detector.py         # AI Inference, image & video frame processing engines
│   └── ui.py               # Custom CSS styles, custom card components
├── app.py                  # Primary Streamlit Application Entrypoint
├── requirements.txt        # Package dependencies
└── README.md               # Extensive project documentation (this file)
```

---

## 🚀 Getting Started

Follow these steps to run the dashboard on your local system (tested on Windows 10/11):

### 1. Clone the Repository
```bash
git clone https://github.com/kharish2006k/ai_object_detection.git
cd ai_object_detection
```

### 2. Set Up Virtual Environment (Highly Recommended)
Create and activate a virtual environment to manage dependencies securely:
```powershell
# Create environment
python -m venv venv

# Activate on Windows (PowerShell)
.\venv\Scripts\Activate.ps1

# Activate on macOS/Linux
source venv/bin/activate
```

### 3. Install Dependencies
Install all required libraries including Streamlit, Ultralytics YOLO, and OpenCV:
```bash
pip install -r requirements.txt
```

### 4. Deploy and Launch the Dashboard
Fire up the local Streamlit development server:
```bash
streamlit run app.py
```
Once deployed, the app will automatically open in your default browser at `http://localhost:8501`.

---

## 🎨 Design System & Aesthetics

The UI design is managed in `utils/ui.py` using direct styling overrides. The primary tokens include:

| Element | CSS Token / Value | Description |
| :--- | :--- | :--- |
| **Main Header Font** | `'Orbitron', sans-serif` | Sci-fi accent font for page titles |
| **Telemetry Font** | `'Rajdhani', sans-serif` | Tactical typography for data values |
| **Primary Accent** | `#00f0ff` (Neon Cyan) | High-contrast highlight color |
| **Secondary Accent** | `#0055ff` (Cyber Blue) | Button gradient start & transitions |
| **Background Color** | `rgba(17, 17, 43, 0.8)` | Blurred glassmorphic container style |

To modify the theme colors, open [utils/ui.py](file:///c:/Users/mithr/harish.k/ai_object_detection/utils/ui.py) and update the hex color values inside `set_custom_css()`.

---

## 🔮 Future Roadmap

- [ ] **Custom Model Upload**: Allow users to upload their own custom trained `.pt` weight files directly in the browser UI.
- [ ] **Class Filtering**: Add a multi-select dropdown in the sidebar to only run detection on specific classes (e.g., only detect "person" or "car").
- [ ] **Advanced Video Downloader**: Export the fully processed and annotated video files as an `.mp4` download.
- [ ] **GPU Acceleration Indicator**: Visual UI indicator showing if CUDA is active during detection.
- [ ] **Historical Detection Log**: A session-based database showing all previously processed images and historical performance statistics.

---