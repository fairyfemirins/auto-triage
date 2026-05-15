# AI Virtual Try-On App

A minimal open-source tool for virtually trying on clothes using AI and computer vision.

## Features
- Upload a photo of a clothing item.
- Detect clothing using contour detection (OpenCV).
- Overlay the item on a virtual model.
- Return the result as an image.

## Tech Stack
- **Backend:** Python + Flask
- **Computer Vision:** OpenCV
- **Frontend:** HTML/CSS/JS + Bootstrap

## Setup
1. Clone the repository:
   ```bash
   git clone https://github.com/fairyfemirins/virtual-tryon.git
   cd virtual-tryon
   ```

2. Install dependencies:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```

3. Run the server:
   ```bash
   python app.py
   ```

4. Open `http://localhost:5001` in your browser.

## Usage
1. Upload a photo of a clothing item.
2. View the result with the item overlaid on a virtual model.

## License
MIT