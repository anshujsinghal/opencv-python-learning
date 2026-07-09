import cv2
import numpy as np
import matplotlib.pyplot as plt

img = cv2.imread('Photos/cats.jpg')
cv2.imshow('Cats', img)

average = cv2.blur(img, (3,3))
cv2.imshow('Average Blur', average)

gauss = cv2.GaussianBlur(img, (3,3), 0)
cv2.imshow('Gauss', gauss)

median = cv2.medianBlur(img, 3)
cv2.imshow('Median', median)

bilateral = cv2.bilateralFilter(img, 5, 15, 15)
cv2.imshow('Bilateral', bilateral)

cv2.waitKey(0)
