# Resize
# Rotate Fir
# Draw 2 Images

# region Libraries
# import libraries

import numpy as np
import matplotlib.pyplot as plt
import cv2
import random

# Streamlit

# endregion

# region SharedCode ... Utility

# def show_before_after(img_before, img_after, title_1: str = "Before", title_2: str = "After"):
#     """
#     نمایش تصاویر قبل و بعد از اعمال تغییرات و افکت با OpenCV
#     :param img_before: تصویر اصلی
#     :param img_after: تصویر بعد از اعمال تغییرات
#     :param title_1: عنوان تصویر اصلی
#     :param title_2: عنوان تصویر بعد از اعمال تغییرات
#     """
#     if len(img_before.shape) == 3:
#         img_before_rgb = cv2.cvtColor(img_before, cv2.COLOR_BGR2RGB)
#         img_after_rgb = cv2.cvtColor(img_after, cv2.COLOR_BGR2RGB)
#     else:
#         img_before_rgb = img_before
#         img_after_rgb = img_after
#
#     fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 5))
#
#     ax1.imshow(img_before_rgb)
#     ax1.set_title(title_1)
#     ax1.axis('off')
#
#     ax2.imshow(img_after_rgb)
#     ax2.set_title(title_2)
#     ax2.axis('off')
#
#     plt.tight_layout()
#     plt.show()


# endregion

# region Apply Rotation_fit and Resize filter to image

# def apply_random_filter(image):
#     result = image.copy()
#     filters = []
#
#     # 1. Resize
#     if random.random() >= 0.4:
#         new_size = random.choice([100, 150, 200])
#         result = cv2.resize(result, (new_size, new_size))
#         filters.append(f"Resize: {new_size}x{new_size}")
#
#     # 2. Rotate
#     if random.random() < 0.4:
#         h, w = result.shape[:2]
#         center = (w // 2, h // 2)
#
#         rotation_matrix = cv2.getRotationMatrix2D(center, 45, 1)
#         cos = np.abs(rotation_matrix[0, 0])
#         sin = np.abs(rotation_matrix[0, 1])
#
#         new_width = int((h * sin) + (w * cos))
#         new_height = int((h * cos) + (w * sin))
#
#         rotation_matrix[0, 2] += (new_width / 2) - center[0]
#         rotation_matrix[1, 2] += (new_height / 2) - center[1]
#
#         result = cv2.warpAffine(img, rotation_matrix, (new_width, new_height))
#         filters.append(f"Rotation: {new_width}x{new_height}")
#
#     return result, filters
#
#
# img = cv2.imread("../images/sample_image.jpg")
# image_result, image_filters = apply_random_filter(img)
#
# for i, filter in enumerate(image_filters, 1):
#     print(f"{i}-Filter: {filter}")
#
# show_before_after(img, image_result, "Before", "After")

# endregion

# region Draw Image with for loop - First Image

img = np.zeros((1200, 1200, 3), dtype=np.uint8) * 255
r, c, _ = img.shape

color = (255, 255, 255)
thickness = 2

for i in range(0, 1200, 20):
    # بالا و چپ
    pt_1 = (i, 0)
    pt_2 = (0, r - 1 - i)
    cv2.line(img, pt_1, pt_2, color, thickness)

    # پایین و راست
    pt_1 = (c - 1 - i, r - 1)
    pt_2 = (c - 1, i)
    cv2.line(img, pt_1, pt_2, color, thickness)

plt.imshow(img)
plt.axis('off')
plt.show()

# endregion

# region Draw Image with for loop - Second Image

img = np.ones((600, 600, 3), dtype=np.uint8) * 255
r, c, _ = img.shape
cx, cy = c // 2, r // 2
thickness = 1

for i in range(0, cx + 1, 20):
    t = i / cx
    c1 = (int(150 + 70 * t), int(50 + 30 * t), int(40 + 110 * (1 - t)))
    c2 = (int(220 - 80 * t), int(45 + 50 * t), int(150 - 90 * t))

    # بالا-چپ و بالا-راست
    cv2.line(img, (cx, cy - i), (i, cy), c1, thickness, cv2.LINE_AA)
    cv2.line(img, (cx, cy - i), (c - 1 - i, cy), c2, thickness, cv2.LINE_AA)

    # پایین-چپ و پایین-راست
    cv2.line(img, (cx, cy + i), (i, cy), c2, thickness, cv2.LINE_AA)
    cv2.line(img, (cx, cy + i), (c - 1 - i, cy), c1, thickness, cv2.LINE_AA)

plt.imshow(img)
plt.axis('off')
plt.show()

# endregion
