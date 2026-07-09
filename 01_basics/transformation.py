import cv2
import numpy as np
img = cv2.imread('Photos/park.jpg')

cv2.imshow('Boston', img)

def translate(img, x, y):
    trasMat = np.float32([[1,0,x],[0,1,y]])
    dimension = (img.shape[1], img.shape[0])
    return cv2.warpAffine(img, trasMat, dimension)

# -x-->left,-y-->up,x-->right,y-->down 
translated = translate(img, 100, 100)
cv2.imshow('Translated', translated)

def rotate(img, angle, rotPoint=None):
    (height,width) = img.shape[:2]

    if rotPoint is None:
        rotPoint = (width//2, height//2)
    
    rotMat = cv2.getRotationMatrix2D(rotPoint, angle, 1.0)
    dimensions = (width, height)

    return cv2.warpAffine(img, rotMat, dimensions)

rotated = rotate(img, 45)
cv2.imshow('Rotated', rotated)



cv2.waitKey(0)