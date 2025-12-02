import cv2
import matplotlib.pyplot as plt
picture=cv2.imread("Cat.jpg")
img=cv2.cvtColor(picture, cv2.COLOR_BGR2RGB)
print(img.shape)
plt.imshow(img)
plt.show()

img=cv2.cvtColor(picture, cv2.COLOR_BGR2GRAY)
plt.imshow(img,cmap="gray")
plt.show()

cropped_picture=picture[500:1000, 1000:2000]
cropped_rgb=cv2.cvtColor(cropped_picture, cv2.COLOR_BGR2RGB)
plt.imshow(cropped_rgb)
plt.show()
