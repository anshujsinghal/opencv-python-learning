import cv2
import numpy as np

img = cv2.imread('Photos/park.jpg')
cv2.imshow('Boston', img)

blank = np.zeros(img.shape[:2], dtype='uint8')


b,g,r = cv2.split(img)

blue = cv2.merge([b,blank, blank])
green = cv2.merge([g,blank, blank])
red = cv2.merge([r,blank, blank])

cv2.imshow('Blue', b)
cv2.imshow("Green", g)
cv2.imshow('Red', r)

merged = cv2.merge([b,g,r])
cv2.imshow('Merged', merged)

cv2.waitKey(0)