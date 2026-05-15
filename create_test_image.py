import cv2
import numpy as np

# Create a blue image with a white rectangle (simulated clothing item)
image = np.zeros((200, 200, 3), dtype=np.uint8)
image[:] = (255, 0, 0)  # Blue background
cv2.rectangle(image, (50, 50), (150, 150), (255, 255, 255), -1)  # White rectangle

# Save the image
print("Saving image to uploads/test.jpg")
success = cv2.imwrite('uploads/test.jpg', image)
print(f"Image saved: {success}")