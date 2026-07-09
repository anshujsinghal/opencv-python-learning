import cv2

img = cv2.imread('Photos/park.jpg')
cv2.imshow('Park', img)

gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
cv2.imshow('Gray', gray)

blur = cv2.GaussianBlur(img, (3, 3), cv2.BORDER_DEFAULT)
cv2.imshow('Blur', blur)

canny = cv2.Canny(img, 125, 175)
cv2.imshow('Canny', canny)

dilated = cv2.dilate(canny, (3, 3), iterations=1)
cv2.imshow('Dilated', dilated)

eroded = cv2.erode(dilated, (3,3), iterations=1)
cv2.imshow('Erored', eroded)

resize = cv2.resize(img, (500, 500))
cv2.imshow('Resize', resize)

cropped = img[50:200, 200:400]
cv2.imshow('Cropped', cropped)

cv2.waitKey(0)