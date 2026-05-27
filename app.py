import streamlit as st
import os
from PIL import Image
import tempfile
from utils.ui import set_custom_css, render_card
from utils.detector import load_model, process_image, process_video_generator
import cv2

# Set page config
st.set_page_config(
    page_title="AI Object Detection System",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Apply Custom CSS
set_custom_css()

# Create necessary directories
os.makedirs("uploads", exist_ok=True)
os.makedirs("outputs", exist_ok=True)

# Sidebar Navigation
with st.sidebar:
    st.markdown("<h2 style='text-align: center; color: #00f0ff;'>NAVIGATION</h2>", unsafe_allow_html=True)
    menu = st.radio(
        "",
        ["Home", "Image Detection", "Video Detection", "Live Detection", "About Project"],
        label_visibility="collapsed"
    )
    st.markdown("---")
    st.markdown("<p style='text-align: center; color: #666;'>System Status: <span style='color: #0f0;'>ONLINE</span></p>", unsafe_allow_html=True)

# Main Content
st.title("YOLOv26 AI Object Detection Dashboard")

# Load Model
model = load_model("model/yolo26n.pt")

if menu == "Home":
    st.markdown("""
        ### Welcome to the Future of Vision
        This system utilizes the cutting-edge YOLOv26 architecture for real-time object detection and classification.
    """)
    
    col1, col2, col3 = st.columns(3)
    with col1:
        render_card("Supported Classes", "80+", "COCO Dataset Categories")
    with col2:
        render_card("Inference Speed", "<15ms", "Real-time Processing")
    with col3:
        render_card("Model Arch", "YOLOv26-N", "Neural Network Architecture")

elif menu == "Image Detection":
    st.header("Upload Image for Detection")
    uploaded_file = st.file_uploader("Choose an image...", type=["jpg", "jpeg", "png", "webp"])
    conf_threshold = st.slider("Confidence Threshold", 0.0, 1.0, 0.25, 0.05)
    
    if uploaded_file is not None:
        image = Image.open(uploaded_file)
        st.image(image, caption="Uploaded Image", use_container_width=True)
        
        if st.button("Run AI Detection"):
            with st.spinner("Neural Processing in progress..."):
                annotated_img, num_det, avg_conf = process_image(image, model, conf_threshold)
                
            st.success("Detection Complete!")
            st.image(annotated_img, caption="AI Detection Result", use_container_width=True)
            
            col1, col2 = st.columns(2)
            with col1:
                render_card("Objects Detected", str(num_det))
            with col2:
                render_card("Average Confidence", f"{avg_conf:.1%}")
                
            # Convert to PIL for downloading
            result_img = Image.fromarray(annotated_img)
            import io
            buf = io.BytesIO()
            result_img.save(buf, format="JPEG")
            byte_im = buf.getvalue()
            
            st.download_button(
                label="Download Result",
                data=byte_im,
                file_name="detection_result.jpg",
                mime="image/jpeg"
            )

elif menu == "Video Detection":
    st.header("Upload Video for Detection")
    uploaded_file = st.file_uploader("Choose a video...", type=["mp4", "avi", "mov", "mkv"])
    conf_threshold = st.slider("Confidence Threshold", 0.0, 1.0, 0.25, 0.05)
    
    if uploaded_file is not None:
        if st.button("Process Video"):
            tfile = tempfile.NamedTemporaryFile(delete=False, suffix=".mp4")
            tfile.write(uploaded_file.read())
            tfile.close()
            
            stframe = st.empty()
            status_text = st.empty()
            
            generator = process_video_generator(tfile.name, model, conf_threshold)
            
            try:
                for frame, num_boxes in generator:
                    stframe.image(frame, channels="RGB", use_container_width=True)
                    status_text.markdown(f"**Objects in frame: {num_boxes}**")
            except Exception as e:
                st.error(f"Error processing video: {e}")
            finally:
                os.unlink(tfile.name)
            
            st.success("Video Processing Complete!")

elif menu == "Live Detection":
    st.header("Live Webcam Detection")
    st.markdown("Ensure you have granted camera permissions.")
    conf_threshold = st.slider("Confidence Threshold", 0.0, 1.0, 0.25, 0.05)
    
    run_webcam = st.checkbox("Start Live Stream (Server-side)")
    
    if run_webcam:
        stframe = st.empty()
        cap = cv2.VideoCapture(0)
        
        while run_webcam:
            ret, frame = cap.read()
            if not ret:
                st.error("Failed to access webcam.")
                break
            
            results = model.predict(frame, conf=conf_threshold, verbose=False)
            annotated_frame = results[0].plot()
            
            annotated_frame_rgb = cv2.cvtColor(annotated_frame, cv2.COLOR_BGR2RGB)
            stframe.image(annotated_frame_rgb, channels="RGB", use_container_width=True)
            
        cap.release()
    else:
        st.info("Check the box above to start the webcam stream.")
        st.write("Alternatively, take a snapshot:")
        cam_image = st.camera_input("Take a picture")
        if cam_image:
            image = Image.open(cam_image)
            with st.spinner("Processing snapshot..."):
                annotated_img, num_det, avg_conf = process_image(image, model, conf_threshold)
            st.image(annotated_img, caption="Snapshot Result", use_container_width=True)
            col1, col2 = st.columns(2)
            with col1:
                render_card("Objects Detected", str(num_det))
            with col2:
                render_card("Average Confidence", f"{avg_conf:.1%}")

elif menu == "About Project":
    st.header("About This Project")
    st.markdown("""
    **AI Object Detection System** is a state-of-the-art final-year engineering project built to demonstrate the capabilities of modern computer vision.
    
    ### Technologies Used:
    - **Frontend**: Streamlit (Python-based Web UI)
    - **AI Model**: YOLOv26 (via Ultralytics)
    - **Computer Vision**: OpenCV (cv2)
    - **Data Manipulation**: NumPy & Pillow
    
    ### Features:
    - Highly optimized inferencing
    - Responsive and futuristic dark-mode UI
    - Comprehensive support for Images, Pre-recorded Videos, and Live Camera streams
    """)
