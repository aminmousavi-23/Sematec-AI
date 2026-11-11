# Best Practice

#region OpenCV - Basic

# Terminal
# pip list
# pip install numpy matplotlib opencv-python

import cv2
import matplotlib.pyplot as plt
import numpy as np

# print(cv2.__version__) # Dunder Method => Double Underscore
# imread => image read
# print('-' * 100)
# help(cv2.imread)
# print(cv2.imread.__doc__)

img = cv2.imread('images/sample_image.jpg')

# if img is not None:
#     print(img)

# print(img.shape)
# (682, 1024, 3) => h, w, c
# h: height
# w: width
# c: channel => 3 => RGB
# Pixel => (B, G, R)

# print(img)

# streamlit
# git, github

# gmail
# print(img.shape) # (682 * 1024 * 3) + file_header
# print(img.size) # 2095104
# print(img.ndim) # N Dimensional => RGB: h, w, c => 3
# print(img.dtype) # uint8 => unsigned integer => 0 - 255 8bit => 1 byte
# print(np.min(img), np.max(img)) # 0, 255
# print(type(img)) # Numpy Array


#endregion
