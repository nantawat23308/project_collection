import cv2
import numpy as np
from PIL import Image
import os

# Path for face image database


PATH = 'dataset'
FACE_CASCADE = 'haarcascades/haarcascade_frontalface_default.xml'
detector = cv2.CascadeClassifier(FACE_CASCADE)
# need pip install opencv-contrib-python
recognizer = cv2.face.LBPHFaceRecognizer_create()
# function to get the images and label data


def _get_images_and_labels(path=PATH):
    image_paths = [os.path.join(path, f) for f in os.listdir(path)]
    face_samples = []
    id_faces_list = []
    for imagePath in image_paths:
        pil_img = Image.open(imagePath).convert('L')  # grayscale
        img_numpy = np.array(pil_img, 'uint8')
        id_face = int(os.path.split(imagePath)[-1].split(".")[1])
        face = detector.detectMultiScale(img_numpy)
        for (x, y, w, h) in face:
            face_samples.append(img_numpy[y:y+h, x:x+w])
            id_faces_list.append(id_face)
    return face_samples, id_faces_list


def create_train_file():
    print("\n [INFO] Training faces. It will take a few seconds. Wait ...")
    face, id_faces_list = _get_images_and_labels(path=PATH)
    recognizer.train(face, np.array(id_faces_list))
    # Save the model into trainer/trainer.yml
    recognizer.write('trainer/trainer.yml')
    # Print the numer of faces trained and end program
    print("\n [INFO] {0} faces trained. Exiting Program".format(len(np.unique(id_faces_list))))

