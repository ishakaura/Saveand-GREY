import cv2

# Image load karo
image = cv2.imread("input.jpg")

# Grayscale mein convert karo
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

# Save karo
cv2.imwrite("grayscale_image.jpg", gray)

print("Grayscale image saved successfully!")