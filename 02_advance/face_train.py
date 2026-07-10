import os
import cv2
import numpy as np

people = []

for i in os.listdir(r'C:\Users\anshu\computer vision\Faces\train'):
    people.append(i)

DIR = r'C:\Users\anshu\computer vision\Faces\train'

haar_cascade = cv2.CascadeClassifier('01_basics/haar_face.xml')

features = []
labels = []

def create_train():
    for person in people:
        path = os.path.join(DIR, person)
        label = people.index(person)

        for img in os.listdir(path):
            img_path = os.path.join(path,img)

            img_array = cv2.imread(img_path)
            gray = cv2.cvtColor(img_array, cv2.COLOR_BGR2GRAY)

            faces_react = haar_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=4)

            for(x,y,w,h) in faces_react:
                faces_roi = gray[y:y+h, x:x+w]
                features.append(faces_roi)
                labels.append(label)

create_train()
print('Training done ---------------')

features = np.array(features, dtype='object')
labels = np.array(labels)

face_recongnizer = cv2.face.LBPHFaceRecognizer_create()

face_recongnizer.train(features, labels)

face_recongnizer.save('face_trained.yml')
np.save('features.npy', features)
np.save('labels.npy', labels)