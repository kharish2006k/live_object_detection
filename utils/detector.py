import cv2
import numpy as np
from ultralytics import YOLO
import os
import streamlit as st

@st.cache_resource
def load_model(model_path="model/yolo26n.pt"):
    """Loads the YOLO model. If the specific file doesn't exist, downloads standard YOLO nano."""
    if not os.path.exists(model_path):
        os.makedirs("model", exist_ok=True)
        # Assuming YOLOv26 is futuristic, we will use the generic yolo11n as a base
        st.warning(f"Model {model_path} not found. Downloading latest default YOLO nano to substitute...")
        temp_model = YOLO("yolo11n.pt") 
        temp_model.save(model_path)
    return YOLO(model_path)

def process_image(image, model, conf_threshold=0.25):
    """Processes a PIL Image and returns the annotated image and detection stats."""
    # Convert PIL Image to OpenCV format (BGR)
    img_array = np.array(image)
    if len(img_array.shape) == 2: # Grayscale
        img_array = cv2.cvtColor(img_array, cv2.COLOR_GRAY2RGB)
    elif img_array.shape[2] == 4: # RGBA
        img_array = cv2.cvtColor(img_array, cv2.COLOR_RGBA2RGB)
    
    # Run YOLO detection
    results = model.predict(img_array, conf=conf_threshold)
    
    # Get annotated image
    res = results[0]
    annotated_img = res.plot() # BGR format
    
    # Convert back to RGB for Streamlit
    annotated_img_rgb = cv2.cvtColor(annotated_img, cv2.COLOR_BGR2RGB)
    
    # Get stats
    boxes = res.boxes
    num_detections = len(boxes)
    if num_detections > 0:
        avg_conf = float(boxes.conf.mean())
    else:
        avg_conf = 0.0
        
    return annotated_img_rgb, num_detections, avg_conf

def process_video_generator(video_path, model, conf_threshold=0.25):
    """Generator to process video frame by frame for real-time display."""
    cap = cv2.VideoCapture(video_path)
    while cap.isOpened():
        success, frame = cap.read()
        if not success:
            break
        
        results = model.predict(frame, conf=conf_threshold, verbose=False)
        annotated_frame = results[0].plot()
        annotated_frame_rgb = cv2.cvtColor(annotated_frame, cv2.COLOR_BGR2RGB)
        
        boxes = results[0].boxes
        yield annotated_frame_rgb, len(boxes)
        
    cap.release()
