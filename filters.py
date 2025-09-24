import cv2
import numpy as np

# --- Educational Kernels ---
# Box Blur Kernel: averages the surrounding pixels
BOX_BLUR_KERNEL = np.ones((3, 3), np.float32) / 9

# Sharpen Kernel: amplifies the center pixel, subtracts neighbors
SHARPEN_KERNEL = np.array([[0, -1, 0],
                           [-1, 5, -1],
                           [0, -1, 0]], np.float32)

# Sobel Kernels: detect horizontal and vertical edges
SOBEL_X_KERNEL = np.array([[-1, 0, 1],
                           [-2, 0, 2],
                           [-1, 0, 1]], np.float32)
SOBEL_Y_KERNEL = np.array([[-1, -2, -1],
                           [0, 0, 0],
                           [1, 2, 1]], np.float32)

def apply_gaussian_blur(img, ksize=5):
    """Apply Gaussian Blur using OpenCV's built-in function."""
    return cv2.GaussianBlur(img, (ksize, ksize), 0)

def apply_box_blur(img):
    """Apply box blur using manual kernel and OpenCV's filter2D."""
    return cv2.filter2D(img, -1, BOX_BLUR_KERNEL)

def apply_sharpen(img):
    """Sharpen image using manual kernel and OpenCV's filter2D."""
    return cv2.filter2D(img, -1, SHARPEN_KERNEL)

def apply_sobel(img, direction='x'):
    """Apply Sobel edge detection using manual kernel and OpenCV's filter2D."""
    kernel = SOBEL_X_KERNEL if direction == 'x' else SOBEL_Y_KERNEL
    return cv2.filter2D(img, cv2.CV_64F, kernel)

def apply_canny(img, threshold1=100, threshold2=200):
    """Apply Canny edge detection using OpenCV's built-in function."""
    return cv2.Canny(img, threshold1, threshold2)

def manual_convolution(img, kernel):
    """
    Apply a convolution kernel to an image manually using NumPy and nested loops.
    This function is for educational purposes to show how convolution works pixel by pixel.
    """
    if len(img.shape) == 3:
        # Convert to grayscale for simplicity
        img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    img_padded = np.pad(img, pad_width=kernel.shape[0]//2, mode='constant', constant_values=0)
    output = np.zeros_like(img)
    for i in range(img.shape[0]):
        for j in range(img.shape[1]):
            region = img_padded[i:i+kernel.shape[0], j:j+kernel.shape[1]]
            output[i, j] = np.clip(np.sum(region * kernel), 0, 255)
    return output.astype(np.uint8)
