import argparse
import os
import cv2
from filters import (
    apply_gaussian_blur, apply_box_blur, apply_sharpen, apply_sobel, apply_canny, manual_convolution,
    BOX_BLUR_KERNEL, SHARPEN_KERNEL, SOBEL_X_KERNEL, SOBEL_Y_KERNEL
)

def main():
    parser = argparse.ArgumentParser(description='Image Filters App')
    parser.add_argument('image', help='Path to input image')
    parser.add_argument('--filter', required=True, choices=['gaussian', 'box', 'sharpen', 'sobelx', 'sobely', 'canny', 'manual_blur', 'manual_sharpen', 'manual_sobelx', 'manual_sobely'], help='Filter to apply')
    parser.add_argument('--output', default=None, help='Output filename (optional)')
    args = parser.parse_args()

    img = cv2.imread(args.image)
    if img is None:
        print('Error: Could not load image.')
        return

    if not os.path.exists('outputs'):
        os.makedirs('outputs')

    if args.filter == 'gaussian':
        result = apply_gaussian_blur(img)
    elif args.filter == 'box':
        result = apply_box_blur(img)
    elif args.filter == 'sharpen':
        result = apply_sharpen(img)
    elif args.filter == 'sobelx':
        result = apply_sobel(img, direction='x')
    elif args.filter == 'sobely':
        result = apply_sobel(img, direction='y')
    elif args.filter == 'canny':
        result = apply_canny(img)
    elif args.filter == 'manual_blur':
        result = manual_convolution(img, BOX_BLUR_KERNEL)
    elif args.filter == 'manual_sharpen':
        result = manual_convolution(img, SHARPEN_KERNEL)
    elif args.filter == 'manual_sobelx':
        result = manual_convolution(img, SOBEL_X_KERNEL)
    elif args.filter == 'manual_sobely':
        result = manual_convolution(img, SOBEL_Y_KERNEL)
    else:
        print('Unknown filter.')
        return

    out_name = args.output or f"outputs/{os.path.splitext(os.path.basename(args.image))[0]}_{args.filter}.png"
    cv2.imwrite(out_name, result)
    print(f'Saved filtered image to {out_name}')

if __name__ == '__main__':
    main()
