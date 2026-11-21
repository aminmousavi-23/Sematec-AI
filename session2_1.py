# region Description ...
# Data
# Structured: Data Science=> Machine Learning
# unstructured: Image, Video, Voice, Free Text
# CRISP:
# Business Understanding
#     Image, Video
#     Object Detection, Image Classification
#
# Data Understanding = > OpenCV
# Data Preparation  = > OpenCV
# Modeling
# Evaluation
# Deployment
# Streamlit
# endregion

# region libraries

# pip install opencv-python

import cv2
import numpy as np
import matplotlib.pyplot as plt

normalizer = lambda img: (img - img.min()) / (img.max() - img.min())

# endregion

# region OpenCV Basic 1 ...

# # img = cv2.imread('images/eye.jpg')
# img = cv2.imread('images/ball.png')
# # print(img)
# print(img.shape) # (334, 500, 3) (h,w,c)
# # RGB => BGR
# print('-' * 100)
# cv2.imshow('Eye Image', img)
# cv2.waitKey(0) # ms
# cv2.destroyAllWindows()
# # cv2.destroyWindow('Eye Image')

# endregion

# region OpenCV Basic 2 ...

# img = cv2.imread('imagessssssss/eye.jpg')
# print(img) # None

# img = cv2.imread('images/eye.jpg')
# cv2.imshow('Eye', img)
# key = cv2.waitKey(0)
# # print(key)
# if key == 27: # ESC
#     cv2.destroyAllWindows()
# elif key == ord('s'):
#     cv2.imwrite('output/result_eye.jpg', img)
#     cv2.destroyAllWindows()
#
# print(ord('a')) # 97
# print(ord('A')) # 65
# print(ord('c')) # 99

# endregion

# region OpenCV Basic 3 ...

# img = cv2.imread('images/eye.jpg')
# flag = cv2.imwrite('output/result_eye2.jpg', img)
# print(flag)

# endregion

# region OpenCV Basic 4 ...
# img = cv2.imread('images/eye.jpg')

# print(img)

# ctrl + shift + ( - )
# ctrl + shift + ( + )

# print('-' * 100)
# print(np.max(img)) # 255
# print(np.min(img)) # 0

# 0 ~ 255
# Normalization => Distance Based = KNN, K-Means (Clustering)
# NN, Regression => Standard

# ctrl + alt + L => format
# scores = [7, 5, 11, 12, 9, 20] # outlier data

# uint8 => 0-255
# int8 => -128 ~ 127

# float 32 => pytorch
# float 64 =>
# flip

# 0 ~ 20

# img = cv2.imread('images/eye.jpg')
# img_normalized = img.astype(np.float32) / 255.0

# [127 25 34] => [127.0 25.0 34.0]

# print(type(img))
# uint8 => 0 - 255
# float32 => pytorch
# x - x(min)
# ----------------
# x(max) - x(min)

# min = 0
# max = 255


# print(img)
# print('-' * 100)
# print(img_normalized)
# Computing Power
# endregion

# region OpenCV Basic 5 ...

# img_1 = cv2.imread('images/eye.jpg')
# img_e = cv2.imread('images/flowers.png')
# img_2 = cv2.imread('images/eye.jpg', cv2.IMREAD_GRAYSCALE)
# img_e2  = cv2.imread('images/flowers.png', cv2.IMREAD_GRAYSCALE)
# Computing Power
# print(img_1.shape) # (334, 500, 3) # 3
# print(img_2.shape) # (334, 500) # 1

# cv2.imwrite('output/gs_eye.jpg', img_2)
# cv2.imwrite('output/gs_flowers.png', img_e2)


# endregion

# region OpenCV Basic 6 ...

# img = cv2.imread('images/ball.png')
# img_u = cv2.imread('images/ball.png', cv2.IMREAD_UNCHANGED)

# print(img.shape) # (512, 512, 3)
# print(img_u.shape) # (512, 512, 4)

# Alpha
# 0 ==> کاملا روشن
# 255 ===> کاملا مات

# OpenCV = BGR
# Matplotlib = RGB
# OpenCV  ============== Matplotlib
# BGR ===> RGB
# img_u = cv2.imread('images/ball.png', cv2.IMREAD_UNCHANGED)

# b, g, r, alpha = cv2.split(img_u)
# cv2.imshow('Alpha Channel', alpha )
# cv2.waitKey(0)
# cv2.destroyAllWindows()

# original_img = cv2.imread('images/ball.png')
# img_u = cv2.imread('images/ball.png', cv2.IMREAD_UNCHANGED)
#
# print(original_img[0, 0], original_img[300, 200])
# print(img_u[0, 0], img_u[300, 200])

# endregion

#region OpenCV Basic 7 ...

# img = cv2.imread('images/ball.png')
# OpenCV => BGR

# cv2.imshow('img', img)
# cv2.waitKey(0)
# cv2.destroyAllWindows()

# Matplotlib
# Data Visualization: R: ggplot2

# RGB
# plt.figure(figsize=(8,8))
# plt.imshow(img)
# plt.axis('off')
# plt.show()


#endregion

#region OpenCV Basic 8 ...

# img = cv2.imread('images/ball.png')
#img => BGR

# img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB) #BGR ====> RGB
# plt.figure(figsize=(5,5))
# plt.imshow(img_rgb)
# plt.axis('off')
# plt.show()

# tmp = cv2.cvtColor(img_rgb, cv2.COLOR_RGB2BGR)

# cv2.imshow('OpenCV', tmp)
# cv2.waitKey(0)
# cv2.destroyAllWindows()
#
# number = 110
# del number # unsafe coding



#endregion

#region OpenCV Basic 9 ...
# Image Blending  ترکیب تصاویر
# Lambda

# BGR: RGB => BGR => 3 6 1
# Green

# image_eye = cv2.imread('images/eye.jpg')
# image_eye_normalized = normalizer(image_eye)
#
# image_mask_eye = cv2.imread('images/eye-mask.png')
# image_mask_eye_normalized = normalizer(image_mask_eye)
#
# # Brightness
# img_blend = image_eye_normalized + 0.5 * image_mask_eye_normalized
# print(img_blend.min(), img_blend.max())
#
# img_blend_normalized = normalizer(img_blend)
# print(img_blend_normalized.min(), img_blend_normalized.max())
#
# cv2.imshow('image', img_blend_normalized)
# cv2.waitKey(0)
# cv2.destroyAllWindows()

#endregion

#region OpenCV Basic 10 ...

# Motion Detection

# background = cv2.imread('images/background-model.jpg')
# background_normalized = normalizer(background)
#
# input_stream = cv2.imread('images/input-stream.jpg')
# input_normalized = normalizer(input_stream)
#
# image_motion = input_normalized - background_normalized
# image_motion_normalizer = normalizer(image_motion)
#
# cv2.imshow('Motion Detection', image_motion_normalizer)
# cv2.waitKey(0)
# cv2.destroyAllWindows()




#endregion

#region OpenCV Basic 11 ...

# img_ball = cv2.imread("images/ball.png")
# print(f"Original image: {img_ball.shape}") #(512, 512, 3)
# new_size = (300, 300)
# img_resized = cv2.resize(img_ball, new_size)
# print(f"Resized image: {img_resized.shape}")
#
# print(img_ball.size)
# print(img_resized.size)
#
# cv2.imshow("Original Image", img_ball)
# cv2.imshow("Resized Image", img_resized)
# cv2.waitKey(0)
# cv2.destroyAllWindows()
#
# cv2.imwrite("output/ball_resize.png", img_resized)


#endregion

#region OpenCV Basic 12 ...

img_original = cv2.imread('images/sample_image.jpg')
img_resized = cv2.resize(img_original, (400, 250))

img_original_rgb = cv2.cvtColor(img_original, cv2.COLOR_BGR2RGB)
img_resized_rgb = cv2.cvtColor(img_resized, cv2.COLOR_BGR2RGB)

size_original_kb = img_original_rgb.shape[0] * img_original_rgb.shape[1] * 3 / 1024
size_resized_kb = img_resized_rgb.shape[0] * img_resized_rgb.shape[1] * 3 / 1024

fig , (ax1, ax2 ) = plt.subplots(1, 2, figsize=(10, 5))

ax1.imshow(img_original_rgb)
ax1.set_title(f'Original Image \n Size: {size_original_kb:.1f} KB')
ax1.axis('off')

ax2.imshow(img_resized_rgb)
ax2.set_title(f'Resized Image \n Size: {size_resized_kb:.1f} KB ')
ax2.axis('off')

plt.tight_layout()
plt.show()








#endregion