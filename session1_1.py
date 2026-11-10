# region OpenCV - Basic

import matplotlib
# pip install numpy matplotlib opencv-python

import numpy as np
import matplotlib.pyplot as plt
import cv2

# print(cv2.__version__) # Dunder Method => Double Underscore
# print('-' * 100)
# help(cv2.imread)
# print(cv2.imread.__doc__) # imread => image read

img = cv2.imread('images/sample_image.jpg')
if img is not None:
    #print(img)
    print(img.shape)
    print(img.size)
    # (682, 1024, 3) => h, w, c
    # h: height
    # w: width
    # c: channel => 3 => RGB
    # Pixel => (B, G, R)

# streamlit, git, github

# endregion
