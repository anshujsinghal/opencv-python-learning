import cv2

# img = cv2.imread('Photos/cat_large.jpg')
# cv2.imshow('Cat', img)

def rescaleFrame(frame, scale=0.75):
    #Existing video
    width = int(frame.shape[1] * scale)
    height = int(frame.shape[0] * scale)
    dimensions = (width, height)

    return cv2.resize(frame, dimensions, interpolation=cv2.INTER_AREA)

def changeRes(width, height):
    # Live Videos
    capture.set(3, width)
    capture.set(4, height)

capture = cv2.VideoCapture('Videos/dog.mp4')

while True:
    isTrue, frame = capture.read()

    frame_resized = rescaleFrame(frame)
    cv2.imshow('Video', frame)
    cv2.imshow('Video Resized', frame_resized)

    if cv2.waitKey(20) & 0xFF==ord('d'):
        break

capture.release()
cv2.destroyAllWindows()

cv2.waitKey(0)