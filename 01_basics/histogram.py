import cv2
import numpy as np
import matplotlib.pyplot as plt

img = cv2.imread('Photos/cats.jpg')
cv2.imshow('Cats', img)

blank = np.zeros(img.shape[:2], dtype='uint8')

# gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
# cv2.imshow('Gray', gray)

mask = cv2.circle(blank, (img.shape[1]//2, img.shape[0]//2), 100, 255, -1)

# mask = cv2.bitwise_and(gray, gray, mask=circle)
# cv2.imshow('Mask', mask)
masked = cv2.bitwise_and(img, img, mask=mask)
cv2.imshow('Mask', masked)

# gray_hist = cv2.calcHist([gray], [0], mask, [256], [0,256])
# plt.figure()
# plt.title('Gray +Scale Histogram')
# plt.xlabel('Bins')
# plt.ylabel('# of pixels')
# plt.plot(gray_hist)
# plt.xlim([0,256])
# plt.show()

plt.figure()
plt.title('Color Histogram')
plt.xlabel('Bins')
plt.ylabel('# of pixels')
colors = ('b', 'g', 'r')
for i, col in enumerate(colors):
    hist = cv2.calcHist([img], [i], mask, [256], [0,256])
    plt.plot(hist, color=col)
    plt.xlim([0,256])

plt.show()
cv2.waitKey(0)