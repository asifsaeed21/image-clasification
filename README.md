# Image Filters App

This project is an educational Image Filters App built with Python and OpenCV. It demonstrates how to apply various image filters using both OpenCV's built-in functions and a manual convolution implementation with NumPy. The app is designed to help you understand how convolution kernels work and to provide a foundation for image preprocessing.

## Features
- Load an image and apply filters: blur, sharpen, Sobel edge detection, and Canny edge detection
- Use both OpenCV built-in functions and manual convolution (with NumPy) for educational purposes
- Command-line interface (CLI) for batch processing
- Simple GUI (Tkinter + Pillow) for interactive exploration
- Save processed images to the `outputs/` folder

## Educational Goal
The main goal is to help you understand how convolution kernels operate on images. The project includes:
- **Box Blur Kernel**: Averages the surrounding pixels (matrix of ones divided by 9)
- **Sharpen Kernel**: Amplifies the center pixel while subtracting neighbors
- **Sobel Kernels**: Detect horizontal and vertical gradients (edges)
- **Manual Convolution**: Shows how each pixel is processed with the kernel using nested loops in NumPy

## Installation
1. Clone the repository or download the source code.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

### Command-Line Interface (CLI)
Apply a filter to an image and save the result:
```bash
python main.py path/to/image.jpg --filter FILTER_NAME
```
Available filters:
- `gaussian` (OpenCV Gaussian Blur)
- `box` (Box blur with kernel)
- `sharpen` (Sharpen with kernel)
- `sobelx` (Sobel X with kernel)
- `sobely` (Sobel Y with kernel)
- `canny` (OpenCV Canny edge detection)
- `manual_blur` (Manual convolution with box blur kernel)
- `manual_sharpen` (Manual convolution with sharpen kernel)
- `manual_sobelx` (Manual convolution with Sobel X kernel)
- `manual_sobely` (Manual convolution with Sobel Y kernel)

Example:
```bash
python main.py sample.jpg --filter manual_sharpen
```
The output will be saved in the `outputs/` folder.

### Graphical User Interface (GUI)
Launch the GUI to interactively apply filters:
```bash
python gui.py
```
- Click "Open Image" to load an image
- Use the filter buttons to apply different filters
- Click "Save" to save the processed image to the `outputs/` folder

## How Convolution Kernels Work
A convolution kernel is a small matrix used to transform each pixel in an image based on its neighbors. For example:

- **Box Blur Kernel**:
  ```
  1/9  1/9  1/9
  1/9  1/9  1/9
  1/9  1/9  1/9
  ```
  This averages the values of a pixel and its 8 neighbors, resulting in a blurred image.

- **Sharpen Kernel**:
  ```
   0  -1   0
  -1   5  -1
   0  -1   0
  ```
  This amplifies the center pixel and subtracts the values of its neighbors, making edges more pronounced.

- **Sobel Kernels** (for edge detection):
  - X direction:
    ```
    -1  0  1
    -2  0  2
    -1  0  1
    ```
  - Y direction:
    ```
    -1 -2 -1
     0  0  0
     1  2  1
    ```
  These highlight horizontal or vertical edges in the image.

- **Manual Convolution**:
  The app includes a function that applies a kernel to each pixel using nested loops, so you can see how convolution works under the hood.

## License
MIT License
