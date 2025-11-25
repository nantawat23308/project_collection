import numpy
import cv2
from PIL import Image
import os
from pathlib import Path


cap = cv2.VideoCapture(0)
cap.set(3, 640)  # set Width
cap.set(4, 480)  # set Height

faceCascade = cv2.CascadeClassifier('haarcascades/haarcascade_frontalface_default.xml')

# Initialize individual sampling face count
count = 0

while True:
    ret, frame = cap.read()  # read webcam cap
    # convert to gray scale
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    # detect face from haar cascade
    faces = faceCascade.detectMultiScale(
        gray,
        scaleFactor=1.2,
        minNeighbors=5,
        minSize=(20, 20)
    )
    # create box
    for (x, y, w, h) in faces:

        # cv2.rectangle(image, start_point, end_point, color, thickness)
        cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 0, 255), 2)

        roi_gray = gray[y:y + h, x:x + w]
        roi_color = frame[y:y + h, x:x + w]
        count += 1
        # Save the captured image into the datasets folder
        cv2.imshow('frame', frame)
        # cv2.imshow('gray', gray)

    k = cv2.waitKey(30) & 0xff
    if k == 27:  # press 'ESC' to quit
        break

cap.release()
cv2.destroyAllWindows()
