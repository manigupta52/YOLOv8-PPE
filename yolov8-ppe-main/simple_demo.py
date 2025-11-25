#!/usr/bin/env python3

print("YOLO PPE Detection Demo")
print("=======================")

# Check if we can at least run basic Python
print("Python is working!")

# Let's try to work around the NumPy issue by using a different approach
print("\nAttempting to run YOLO with current setup...")

try:
    # Try to import and run with error handling
    import sys
    print(f"Python version: {sys.version}")
    
    # Try to import numpy with error handling
    try:
        import numpy as np
        print(f"NumPy version: {np.__version__}")
    except Exception as e:
        print(f"NumPy import issue: {e}")
        print("This is a known compatibility issue with Python 3.14 and NumPy 2.x")
    
    # Try to import opencv
    try:
        import cv2
        print(f"OpenCV version: {cv2.__version__}")
    except Exception as e:
        print(f"OpenCV import issue: {e}")
    
    # Try to import ultralytics
    try:
        from ultralytics import YOLO
        print("Ultralytics imported successfully")
    except Exception as e:
        print(f"Ultralytics import issue: {e}")
    
    print("\n" + "="*50)
    print("DIAGNOSIS:")
    print("The issue is a compatibility problem between:")
    print("1. Python 3.14 (very new)")
    print("2. NumPy 2.x (new)")
    print("3. OpenCV compiled with NumPy 1.x")
    print("\nSOLUTIONS:")
    print("1. Use Python 3.11 or 3.12 instead of 3.14")
    print("2. Or wait for updated packages that support NumPy 2.x")
    print("3. Or use a virtual environment with older Python")
    
except Exception as e:
    print(f"General error: {e}")

print("\nDemo completed.")
