# region Libraries
# import libraries

import numpy as np
import matplotlib.pyplot as plt
import cv2


# Streamlit

# endregion

# region SharedCode ... Utility

# Single Responsibility

# Define

def show_before_after(img_before, img_after, title_1: str = "Before", title_2: str = "After"):
    """
    نمایش تصاویر قبل و بعد از اعمال تغییرات و افکت با OpenCV
    :param img_before: تصویر اصلی
    :param img_after: تصویر بعد از اعمال تغییرات
    :param title_1: عنوان تصویر اصلی
    :param title_2: عنوان تصویر بعد از اعمال تغییرات
    """
    if len(img_before.shape) == 3:
        img_before_rgb = cv2.cvtColor(img_before, cv2.COLOR_BGR2RGB)
        img_after_rgb = cv2.cvtColor(img_after, cv2.COLOR_BGR2RGB)
    else:
        img_before_rgb = img_before
        img_after_rgb = img_after

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 5))

    ax1.imshow(img_before_rgb)
    ax1.set_title(title_1)
    ax1.axis('off')

    ax2.imshow(img_after_rgb)
    ax2.set_title(title_2)
    ax2.axis('off')

    plt.tight_layout()
    plt.show()


# endregion

# region OpenCV ... Part 1

# help(show_before_after)
# print(show_before_after.__doc__)

# حذف نویز از تصویر

# img = cv2.imread('images/flowers.png')
# blur_gaussian = cv2.GaussianBlur(img, (5, 5), 0)
#
# # sigmaX = 0.3  * ((ksize - 1) * 0.5 - 1 ) + 0.8
# show_before_after(img, blur_gaussian, "Original Image",
#                   "Gaussian Blurred Image")

# endregion

# region OpenCV ... Part 2 - Flip

# img = cv2.imread('images/n_tiger.PNG')
#
# # حول محور Y
# #  افقی
#
# flip_horizontal = cv2.flip(img, 1)
# show_before_after(img, flip_horizontal, "Original", "Flip Horizontal")
#
# # حول محور X
# # عمودی
# flip_vertical = cv2.flip(img, 0)
# show_before_after(img, flip_vertical, "Original", "Flip Vertical")
#
# # حول محور X, Y
# # افقی و عمودی
#
# flip_both = cv2.flip(img, -1)
# show_before_after(img, flip_both, "Original", "Flip both")

# endregion

# region OpenCV ...  Part 3 - Rotation

img = cv2.imread("images/sample_image.jpg")
# print(img.shape) # (682, 1024, 3) # (h, w, c)
h, w = img.shape[:2]
# print(w, h)

center = (w // 2, h // 2)  # مرکز تصویر

# چرخش 45 درجه ای

# rotation_matrix = cv2.getRotationMatrix2D(center, 45, 1)
# img_rotated = cv2.warpAffine(img, rotation_matrix, (w, h))
# show_before_after(img,img_rotated, "Original", "Rotated 45")

# rotation_matrix = cv2.getRotationMatrix2D(center, -45, 1)
# img_rotated = cv2.warpAffine(img, rotation_matrix, (w, h))
# show_before_after(img,img_rotated, "Original", "Rotated -45")

# rotation_matrix = cv2.getRotationMatrix2D(center, 90, 1)

# ماتریس چرخش
# cos = np.abs(rotation_matrix[0, 0])
# sin = np.abs(rotation_matrix[0, 1])
#
# new_width = int((h * sin) + (w * cos))
# new_height = int((h * cos) + (w * sin))
#
# rotation_matrix[0,2] += (new_width / 2) - center[0]
# rotation_matrix[1,2] += (new_height / 2) - center[1]
#
# img_rotated_fit = cv2.warpAffine(img, rotation_matrix, (new_width, new_height))
# show_before_after(img, img_rotated_fit, "Original", "Rotated 90˚ Fit")


# endregion

# region Part 4  Pipeline  ...

# import numpy as np
# import matplotlib.pyplot as plt
# import random
# import cv2
#
#
# def apply_random_filter(image):
#     result = image.copy()
#     filters = []
#
#     # 1. Blur
#     if random.random() < 0.4:
#         kernel_size = random.choice([3, 5, 7, 9])
#
#         result = cv2.blur(result, (kernel_size, kernel_size))
#         filters.append(f"Blur: {kernel_size}x{kernel_size}")
#
#     # 2. Gaussian Blur
#     if random.random() < 0.4:
#         kernel_size = random.choice([3, 5, 7])
#         result = cv2.GaussianBlur(result, (kernel_size, kernel_size), 0)
#         filters.append(f"Gaussian Blur: {kernel_size}x{kernel_size}")
#
#     # 3. Sharping
#     if random.random() < 0.3:
#         kernel_size = np.array([[0, -1, 0], [-1, 5, -1], [0, -1, 0]])
#         result = cv2.filter2D(result, -1, kernel_size)
#         filters.append(f"Sharping: {kernel_size}")
#
#     # 4. Remove Noise
#     if random.random() < 0.3:
#         kernel_size = random.choice([3, 5])
#         result = cv2.medianBlur(result, kernel_size, 0)
#         filters.append(f"Median Blur: {kernel_size}x{kernel_size}")
#
#     # 5. Flip
#     if random.random() < 0.3:
#         flip_code = random.choice([-1, 0, 1])
#         result = cv2.flip(result, flip_code)
#         flip_names = {0: "Vertical", 1: "Horizontal", -1: "Both"}
#         filters.append(f"Flip: {flip_names[flip_code]}")
#
#     # 6. Rotation
#     if random.random() < 0.3:
#         angle = random.choice([45, 90, 180, 270])
#         h, w = result.shape[:2]
#         center = (w // 2, h // 2)
#
#         matrix = cv2.getRotationMatrix2D(center, angle, 1)
#         result = cv2.warpAffine(result, matrix, (w, h))
#         filters.append(f"Rotation: {angle}")
#
#     # 7. Gaussian Noise
#     if random.random() < 0.25:
#         sigma = random.choice([5, 10, 15])
#         noise = np.random.normal(0, sigma, result.shape).astype(np.uint8)
#         result = cv2.add(result, noise)
#         filters.append(f"Noise: {sigma}")
#
#     return  result, filters
#
# img = cv2.imread("images/sample_image.jpg")
# image_result, image_filters = apply_random_filter(img)
#
# # print(image_filters)
#
# for i, filter in enumerate(image_filters, 1):
#     print(f"{i}-Filter: {filter}")
#
#
#
# show_before_after(img, image_result, "Before", "After")

# endregion

# region  OpenCV ... Shape

# img = np.zeros((1200,1200,3), dtype=np.uint8)
# print(img)
# plt.imshow(img,cmap='gray')
# plt.imshow(img,cmap='binary') # فقط سفید و سیاه میبینیم نه طیف رنگی
# plt.axis('off')
# plt.show()

# endregion

# region OpenCV ... Shape ... Line

# img = np.zeros((1200, 1200, 3), dtype=np.uint8)
# print(img.shape)
# r, c, _ = img.shape
# print(r, c)

# pt_1 = (0, 0)
# pt_2 = (r, c)
# color = (255, 0, 0)
# thickness = 4

# pt_1 = (100, 0)
# pt_2 = (c - 100, 500)
# color = (255,255,255)
# color = 255
# thickness = 4
# cv2.line(img, pt_1, pt_2, color, thickness)
# plt.imshow(img, cmap="gray")
# plt.axis('off')
# plt.show()

# cv2.imshow("Line", img)  # BGR
# cv2.waitKey(0)
# cv2.destroyAllWindows()
# cv2.imwrite('output/line_output.png')

# endregion

# region  OpenCV ... Shape ... Rectangle
#
# img = cv2.imread('images/cute-cats.bmp')
#
# rows, columns, colors = img.shape
#
# pt_1 = (100, 280)
# # 136,79
# # 260,204
#
# pt_2 = (370, rows - 4)
# color = (128, 128, 128)
# thickness = 2
# # thickness = -1 # Fill
#
# cv2.rectangle(img, pt_1, pt_2, color, thickness=thickness)
#
# cv2.imshow("Cute Cat", img)
# cv2.waitKey(0)
# cv2.destroyAllWindows()


# endregion

# region OpenCV ... Shape ... Rectangle

# img = cv2.imread("images/cute-cats.bmp")
# rows, column, color = img.shape
# pt_1 = (100, 280)
# pt_2 = (370, rows - 1)
# color = (128 / 255, 128 / 255, 128 / 255)
# img = cv2.normalize(img, None, alpha=0, beta=1, norm_type=cv2.NORM_MINMAX, dtype=cv2.CV_32FC3)
# mask = np.zeros_like(img)
# cv2.rectangle(mask, pt_1, pt_2, color, thickness= -1)
# img_result = img + 0.2 * mask
# cv2.imshow("result", img_result)
# cv2.waitKey(0)
# cv2.destroyAllWindows()

# endregion

# region OpenCV ... Shape ... Circle

img = np.zeros((1000, 1000, 3), dtype=np.uint8)

center = (500, 500)
radius = 250
color = (0, 0, 255)
thickness = 4


cv2.circle(img, center, radius, color, thickness)
cv2.circle(img, center, 100, color, thickness = -1)
cv2.circle(img, (0,0), 100, color, thickness = -1)



plt.imshow(img)
plt.axis('off')
plt.show()

# endregion
