# import cv2
# import numpy as np
# image=cv2.imread("Cat.jpg")
# img=cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
# height,width=img[:2]
# print(height, width)
# center=(width//2,height//2)
# print(center)
# angle=45
# scale=1.0
# rotation_matrix=cv2.getRotationMatrix2D(center, angle, scale)
# rotated_image=cv2.warpAffine(image, rotation_matrix, (width, height))
# cv2.imshow(rotated_image)
# cv2.waitKey(0)
# cv2.destroyAllWindows()

import cv2
import numpy as np
import matplotlib.pyplot as plt

image = cv2.imread('Cat.jpg')
image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

# Rotate the image by 45 degrees around its center
(h, w) = image.shape[:2]
center = (w//2, h//2)
M = cv2.getRotationMatrix2D(center, 45, 1.0)  # rotate by 45 degrees
rotated = cv2.warpAffine(image, M, (w, h))

rotated_rgb = cv2.cvtColor(rotated, cv2.COLOR_BGR2RGB)
plt.imshow(rotated_rgb)
plt.title("Rotated Image")
plt.show()