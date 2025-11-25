#!/usr/bin/env python3

print("Testing basic YOLO functionality...")

try:
    import numpy as np
    print(f"OK NumPy version: {np.__version__}")
except ImportError as e:
    print(f"FAILED NumPy import failed: {e}")
    exit(1)

try:
    import cv2
    print(f"OK OpenCV version: {cv2.__version__}")
except ImportError as e:
    print(f"FAILED OpenCV import failed: {e}")
    exit(1)

try:
    from ultralytics import YOLO
    print("OK Ultralytics YOLO imported successfully")
except ImportError as e:
    print(f"FAILED Ultralytics import failed: {e}")
    exit(1)

# Test loading a basic YOLO model
try:
    # Try to load a basic YOLOv8 model (this will download if not present)
    model = YOLO('yolov8n.pt')  # nano model, smallest
    print("OK YOLO model loaded successfully")
    
    # Test with a simple image
    import os
    test_images = "datasets/datasets/test_inputs"
    if os.path.exists(test_images):
        image_files = [f for f in os.listdir(test_images) if f.lower().endswith(('.jpg', '.jpeg', '.png'))]
        if image_files:
            test_image = os.path.join(test_images, image_files[0])
            print(f"Testing with image: {test_image}")
            
            # Run inference
            results = model(test_image)
            print(f"OK Inference completed successfully")
            print(f"  - Detected {len(results[0].boxes)} objects")
            
            # Save result
            output_dir = "datasets/datasets/test_outputs"
            os.makedirs(output_dir, exist_ok=True)
            output_path = os.path.join(output_dir, f"test_result_{image_files[0]}")
            results[0].save(output_path)
            print(f"OK Result saved to: {output_path}")
        else:
            print("No test images found")
    else:
        print("Test images directory not found")
        
except Exception as e:
    print(f"FAILED YOLO model test failed: {e}")

print("Basic YOLO test completed.")
