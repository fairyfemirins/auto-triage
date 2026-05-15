# AI Virtual Try-On: Design Decisions & Rationale

## Overview
This document explains the design decisions behind the **AI Virtual Try-On App**, a minimal open-source tool for virtually trying on clothes using computer vision.

## Tech Stack Choices
### 1. **Backend: Flask (Python)**
   - **Why?** Lightweight, easy to deploy, and integrates well with OpenCV.
   - **Alternatives Considered:** Django (overkill for MVP), FastAPI (less mature for image processing).

### 2. **Computer Vision: OpenCV**
   - **Why?** Lightweight, no GPU required, and sufficient for contour-based detection.
   - **Alternatives Considered:**
     - **Segment Anything Model (SAM):** Requires PyTorch and a GPU, which is overkill for an MVP.
     - **MediaPipe:** More complex setup and heavier dependencies.

### 3. **Frontend: HTML/CSS/JS + Bootstrap**
   - **Why?** Simple, no build step, and works out of the box with Flask.
   - **Alternatives Considered:** React/Vue (unnecessary complexity for MVP).

## Key Design Decisions
### 1. **Contour-Based Detection**
   - **How?** Uses OpenCV's `findContours` to detect the largest object in the image (assumed to be clothing).
   - **Limitations:** Struggles with complex backgrounds or multiple clothing items.
   - **Future Work:** Replace with SAM or a custom-trained model for better accuracy.

### 2. **No User Photo Overlay (MVP)**
   - **Why?** Simplifies the MVP by focusing on clothing detection first.
   - **Future Work:** Add user photo upload and overlay logic.

### 3. **No Database (File-Based Storage)**
   - **Why?** Simplifies the MVP by storing results as files.
   - **Future Work:** Add SQLite or PostgreSQL for persistent storage.

## Challenges & Workarounds
### 1. **Disk Space Constraints**
   - **Issue:** PyTorch/SAM installation failed due to disk space.
   - **Workaround:** Used OpenCV-only for the MVP.

### 2. **Port Conflicts**
   - **Issue:** Flask server failed to start due to port 5000 being in use.
   - **Workaround:** Switched to port 5001.

### 3. **Empty Test Image**
   - **Issue:** OpenCV failed to load an empty test image.
   - **Workaround:** Regenerated the test image using OpenCV.

## License
MIT