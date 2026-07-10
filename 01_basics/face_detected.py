import cv2
import numpy as np
import matplotlib.pyplot as plt

img = cv2.imread('Photos/lady.jpg')
cv2.imshow('Person', img)

gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
cv2.imshow('Gray Person', gray)

haar_cascade = cv2.CascadeClassifier('01_basics/haar_face.xml')

face_rect = haar_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=3)

print(f'Number of faces found = {len(face_rect)}')

for (x,y,w,h) in face_rect:
    cv2.rectangle(img, (x,y), (x+w, y+h), (0,255,0), 2)

cv2.imshow('Detected Faces', img)

cv2.waitKey(0)