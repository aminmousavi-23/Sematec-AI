# region Description


# endregion

# region Libraries

import cv2
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

# Lambda
normalizer = lambda img: (img - img.min()) / (img.max() - img.min())

# endregion

# region OpenCV Basic 1

# # img = cv2.imread('images/eye.jpg')
# img = cv2.imread('images/ball.png')
# # print(img)
# print(img.shape)
#
# print('-' * 100)
#
# cv2.imshow('image', img)
# cv2.waitKey(0) # ms
# cv2.destroyAllWindows()
# # cv2.destroyWindow('image')

# endregion

# region OpenCV Basic 2

# img = cv2.imread('images/eye.jpg')
# cv2.imshow('img', img)
# key = cv2.waitKey(5000)
# # print(key)
# if key == 27: #ESC
#     cv2.destroyAllWindows()
# elif key == ord('s'):
#     cv2.imwrite('output/result_eye.jpg', img)
#
# print(ord('a'))
# print(ord('A'))
# print(ord('b'))

# endregion

# region OpenCV Basic 3

# img = cv2.imread('images/eye.jpg')
# flag = cv2.imwrite('output/result_eye2.jpg', img)
# print(flag)

# endregion

# region OpenCV Basic 4

# img = cv2.imread('images/eye.jpg')
# img_normalized = img.astype(np.float32) / 255.0
#
# print(img)
#
# print('-' * 100)
# print(np.max(img))
# print(np.min(img))
#
# # 0 ~ 255
#
# # ctrl + alt + L => format code
# scores = [7, 5, 11, 12, 9, 20]  # 20 = outlier data
#
# img = cv2.imread('images/eye.jpg')
# print(img)
# print(np.max(img))
#
# print(img_normalized)

# endregion

# region OpenCV Basic 5

# img_1 = cv2.imread('images/eye.jpg')
# img_2 = cv2.imread('images/flowers.png', cv2.IMREAD_GRAYSCALE)
#
# print(img_1.shape)
# print(img_2.shape)
#
# cv2.imwrite('output/gs_flowers.png', img_2)

# endregion.

# region OpenCV Basic 6

# img = cv2.imread('images/ball.png')
# img_u = cv2.imread('images/ball.png', cv2.IMREAD_UNCHANGED)
#
# print(img.shape) # (512, 512, 3)
# print(img_u.shape) # (512, 512, 4)

# img = cv2.imread('images/ball.png')
# img_u = cv2.imread('images/ball.png', cv2.IMREAD_UNCHANGED)

# b, g, r, alpha = cv2.split(img_u)
#
# cv2.imshow('Alpha Channel', alpha)
# cv2.waitKey(0)
# cv2.destroyAllWindows()

# img = cv2.imread('images/ball.png')
# img_u = cv2.imread('images/ball.png', cv2.IMREAD_UNCHANGED)

# Fill

# endregion

# region OpenCV Basic 7

# img = cv2.imread('images/ball.png')
# cv2.imshow('img', img)
# cv2.waitKey(0)
# cv2.destroyAllWindows()
#
# # Matplotlib
# # Data Visualization
#
# # RGB
# plt.figure(figsize=(8, 8))
# plt.imshow(img)
# plt.axis('off')
# plt.show()

# endregion

# region OpenCV Basic 8

# img = cv2.imread('images/ball.png')
# # img => BGR
#
# img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB) # BGR ===> RGB
# plt.figure(figsize=(5,5))
# plt.imshow(img_rgb)
# plt.axis('off')
# plt.show()
#
# tmp = cv2.cvtColor(img_rgb, cv2.COLOR_RGB2BGR)
# plt.imshow(tmp)
# cv2.waitKey(0)
# cv2.destroyAllWindows()

# endregion

# region OpenCV Basic 9
# Image Blending ترکیب تصاویر

# img_eye = cv2.imread('images/eye.jpg')
# img_eye_normalized = normalizer(img_eye)
#
# img_mask = cv2.imread('images/eye-mask.png')
# img_mask_normalized = normalizer(img_mask)
#
# # Brightness
# img_blend = img_eye_normalized + img_mask_normalized
# print(img_blend.min(), img_blend.max())
#
# img_blend_normalized = normalizer(img_blend)
# print(img_blend_normalized.min(), img_blend_normalized.max())
#
# cv2.imshow('img', img_blend_normalized)
# cv2.waitKey(0)
# cv2.destroyAllWindows()

# endregion

# region OpenCV Basic 10
# Motion Detection

# background = cv2.imread('images/background-model.jpg')
# background_normalized = normalizer(background)
#
# input_stream = cv2.imread('images/input-stream.jpg')
# input_normalized = normalizer(input_stream)
#
# img_motion = input_normalized - background_normalized
# img_motion_normalized = normalizer(img_motion)
# cv2.imshow("Motion Detection", img_motion_normalized)
# cv2.waitKey(0)
# cv2.destroyAllWindows()

# endregion

# region OpenCV Basic 11

# img_ball = cv2.imread('images/ball.png')
# print(img_ball.shape)
#
# new_size = (300, 300)
# img_resized = cv2.resize(img_ball, new_size)
# print(img_resized.shape)
#
# print(img_ball.size)
# print(img_resized.size)
#
# cv2.imshow('img_ball', img_ball)
# cv2.imshow('img_resized', img_resized)
# cv2.waitKey(0)
# cv2.destroyAllWindows()
#
# cv2.imwrite('output/ball_resized.png', img_ball)

# endregion0

# region OpenCV Basic 12

img_original = cv2.imread('images/sample_image.jpg')
img_resized = cv2.resize(img_original, (400, 250))

img_original_rgb = cv2.cvtColor(img_original, cv2.COLOR_BGR2RGB)
img_resized_rgb = cv2.cvtColor(img_resized, cv2.COLOR_BGR2RGB)

size_original_kb = img_original_rgb.shape[0] * img_original_rgb.shape[1] * img_original_rgb.shape[2] / 1024
size_resized_kb = img_resized_rgb.shape[0] * img_resized_rgb.shape[1] * img_resized_rgb.shape[2] / 1024

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 5))

ax1.set_title(f'Original Image \n Size: {size_original_kb:.1f} KB')
ax1.axis('off')
ax1.imshow(img_original_rgb)

ax2.set_title(f'Resized Image \n Size: {size_resized_kb:.1f} KB')
ax2.axis('off')
ax2.imshow(img_resized_rgb)

plt.tight_layout()
plt.show()

# endregion
