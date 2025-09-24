import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk
import cv2
import numpy as np
import os
from filters import (
    apply_gaussian_blur, apply_box_blur, apply_sharpen, apply_sobel, apply_canny, manual_convolution,
    BOX_BLUR_KERNEL, SHARPEN_KERNEL, SOBEL_X_KERNEL, SOBEL_Y_KERNEL
)

class ImageFilterApp:
    def __init__(self, root):
        self.root = root
        self.root.title('Image Filters App')
        self.img = None
        self.img_cv = None
        self.result_cv = None
        self.panel = tk.Label(root)
        self.panel.pack()
        btn_frame = tk.Frame(root)
        btn_frame.pack()
        tk.Button(btn_frame, text='Open Image', command=self.open_image).pack(side='left')
        tk.Button(btn_frame, text='Blur', command=self.blur).pack(side='left')
        tk.Button(btn_frame, text='Sharpen', command=self.sharpen).pack(side='left')
        tk.Button(btn_frame, text='Sobel X', command=self.sobelx).pack(side='left')
        tk.Button(btn_frame, text='Sobel Y', command=self.sobely).pack(side='left')
        tk.Button(btn_frame, text='Canny', command=self.canny).pack(side='left')
        tk.Button(btn_frame, text='Manual Blur', command=self.manual_blur).pack(side='left')
        tk.Button(btn_frame, text='Manual Sharpen', command=self.manual_sharpen).pack(side='left')
        tk.Button(btn_frame, text='Manual Sobel X', command=self.manual_sobelx).pack(side='left')
        tk.Button(btn_frame, text='Manual Sobel Y', command=self.manual_sobely).pack(side='left')
        tk.Button(btn_frame, text='Save', command=self.save_image).pack(side='left')

    def open_image(self):
        path = filedialog.askopenfilename(filetypes=[('Image Files', '*.png;*.jpg;*.jpeg;*.bmp')])
        if not path:
            return
        self.img_cv = cv2.imread(path)
        if self.img_cv is None:
            messagebox.showerror('Error', 'Could not load image.')
            return
        self.result_cv = self.img_cv.copy()
        self.display_image(self.result_cv)

    def display_image(self, img_cv):
        img_rgb = cv2.cvtColor(img_cv, cv2.COLOR_BGR2RGB) if len(img_cv.shape) == 3 else img_cv
        img_pil = Image.fromarray(img_rgb)
        img_pil = img_pil.resize((400, 400))
        self.img = ImageTk.PhotoImage(img_pil)
        self.panel.config(image=self.img)
        self.panel.image = self.img

    def blur(self):
        if self.img_cv is not None:
            self.result_cv = apply_gaussian_blur(self.img_cv)
            self.display_image(self.result_cv)

    def sharpen(self):
        if self.img_cv is not None:
            self.result_cv = apply_sharpen(self.img_cv)
            self.display_image(self.result_cv)

    def sobelx(self):
        if self.img_cv is not None:
            sobel = apply_sobel(self.img_cv, direction='x')
            sobel = cv2.convertScaleAbs(sobel)
            self.result_cv = cv2.cvtColor(sobel, cv2.COLOR_GRAY2BGR)
            self.display_image(self.result_cv)

    def sobely(self):
        if self.img_cv is not None:
            sobel = apply_sobel(self.img_cv, direction='y')
            sobel = cv2.convertScaleAbs(sobel)
            self.result_cv = cv2.cvtColor(sobel, cv2.COLOR_GRAY2BGR)
            self.display_image(self.result_cv)

    def canny(self):
        if self.img_cv is not None:
            canny = apply_canny(self.img_cv)
            self.result_cv = cv2.cvtColor(canny, cv2.COLOR_GRAY2BGR)
            self.display_image(self.result_cv)

    def manual_blur(self):
        if self.img_cv is not None:
            blur = manual_convolution(self.img_cv, BOX_BLUR_KERNEL)
            self.result_cv = cv2.cvtColor(blur, cv2.COLOR_GRAY2BGR)
            self.display_image(self.result_cv)

    def manual_sharpen(self):
        if self.img_cv is not None:
            sharp = manual_convolution(self.img_cv, SHARPEN_KERNEL)
            self.result_cv = cv2.cvtColor(sharp, cv2.COLOR_GRAY2BGR)
            self.display_image(self.result_cv)

    def manual_sobelx(self):
        if self.img_cv is not None:
            sobelx = manual_convolution(self.img_cv, SOBEL_X_KERNEL)
            self.result_cv = cv2.cvtColor(sobelx, cv2.COLOR_GRAY2BGR)
            self.display_image(self.result_cv)

    def manual_sobely(self):
        if self.img_cv is not None:
            sobely = manual_convolution(self.img_cv, SOBEL_Y_KERNEL)
            self.result_cv = cv2.cvtColor(sobely, cv2.COLOR_GRAY2BGR)
            self.display_image(self.result_cv)

    def save_image(self):
        if self.result_cv is not None:
            if not os.path.exists('outputs'):
                os.makedirs('outputs')
            path = filedialog.asksaveasfilename(defaultextension='.png', initialdir='outputs', filetypes=[('PNG', '*.png')])
            if path:
                cv2.imwrite(path, self.result_cv)
                messagebox.showinfo('Saved', f'Image saved to {path}')

if __name__ == '__main__':
    root = tk.Tk()
    app = ImageFilterApp(root)
    root.mainloop()
