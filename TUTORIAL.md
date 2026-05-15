# AI Virtual Try-On: Reproducible Tutorial

This tutorial guides you through setting up and running the **AI Virtual Try-On App** locally.

## Prerequisites
- Linux environment (tested on Ubuntu 22.04).
- Python 3.10+.
- `pip` and `virtualenv`.

## Step 1: Clone the Repository
```bash
 git clone https://github.com/fairyfemirins/virtual-tryon.git
 cd virtual-tryon
```

## Step 2: Set Up a Virtual Environment
```bash
 python3 -m venv venv
 source venv/bin/activate
```

## Step 3: Install Dependencies
```bash
 pip install -r requirements.txt
```

**Note:** If `requirements.txt` is missing, create it with:
```bash
 pip freeze > requirements.txt
```

## Step 4: Run the Flask Server
```bash
 python app.py
```

The server will start at `http://localhost:5001`.

## Step 5: Test the App
1. Open `http://localhost:5001` in your browser.
2. Upload a photo of a clothing item (e.g., a T-shirt).
3. View the result with the item overlaid on a virtual model.

## Step 6: Verify the Result
- The result image will be saved in the `uploads/` directory as `result_<filename>.jpg`.

## Troubleshooting
### 1. **Port 5001 in Use**
   - **Solution:** Kill the conflicting process:
     ```bash
     pkill -f "python app.py"
     ```
   - **Alternative:** Change the port in `app.py`:
     ```python
     if __name__ == '__main__':
         app.run(host='0.0.0.0', port=5002, debug=True)
     ```

### 2. **OpenCV Fails to Load Image**
   - **Solution:** Ensure the test image is not empty:
     ```bash
     ls -la uploads/test.jpg
     ```
   - **Regenerate the test image:**
     ```bash
     python create_test_image.py
     ```

### 3. **Disk Space Full**
   - **Solution:** Free up space or use a lightweight alternative (e.g., OpenCV instead of PyTorch).

## License
MIT