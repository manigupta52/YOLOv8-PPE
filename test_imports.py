#!/usr/bin/env python3

print("Testing basic imports...")

try:
    import numpy as np
    print(f"✓ NumPy version: {np.__version__}")
except ImportError as e:
    print(f"✗ NumPy import failed: {e}")

try:
    import cv2
    print(f"✓ OpenCV version: {cv2.__version__}")
except ImportError as e:
    print(f"✗ OpenCV import failed: {e}")

try:
    from ultralytics import YOLO
    print("✓ Ultralytics YOLO imported successfully")
except ImportError as e:
    print(f"✗ Ultralytics import failed: {e}")

print("Import test completed.")
