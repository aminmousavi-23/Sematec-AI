# Resize
# Rotate: با حفظ ابعاد تصویر

# region Libraries
# import libraries

import numpy as np
import matplotlib.pyplot as plt
import cv2
import random


# Streamlit

# endregion

# region SharedCode ... Utility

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

def apply_random_filter(image):
    result = image.copy()
    filters = []

    # 1. Resize
    if random.random() >= 0.4:
        new_size = random.choice([100, 150, 200])
        result = cv2.resize(result, (new_size, new_size))
        filters.append(f"Resize: {new_size}x{new_size}")

    # 2. Rotate
    if random.random() < 0.4:
        h, w = result.shape[:2]
        center = (w // 2, h // 2)

        rotation_matrix = cv2.getRotationMatrix2D(center, 45, 1)
        cos = np.abs(rotation_matrix[0, 0])
        sin = np.abs(rotation_matrix[0, 1])

        new_width = int((h * sin) + (w * cos))
        new_height = int((h * cos) + (w * sin))

        rotation_matrix[0, 2] += (new_width / 2) - center[0]
        rotation_matrix[1, 2] += (new_height / 2) - center[1]

        result = cv2.warpAffine(img, rotation_matrix, (new_width, new_height))
        filters.append(f"Rotation: {new_width}x{new_height}")

    return result, filters


img = cv2.imread("../images/sample_image.jpg")
image_result, image_filters = apply_random_filter(img)

for i, filter in enumerate(image_filters, 1):
    print(f"{i}-Filter: {filter}")

show_before_after(img, image_result, "Before", "After")
