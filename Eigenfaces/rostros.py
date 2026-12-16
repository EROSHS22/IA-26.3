"""Lectura de imágenes de rostros, compartida por fit.py y predict.py."""
from pathlib import Path

import cv2
import numpy as np

FACE_SIZE = (64, 64)
# Mismo margen con el que se recortó dataset_caras; si difiere, las caras nuevas no se parecen a las del entrenamiento.
CROP_MARGIN = 0.15
IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png", ".bmp"}
DETECTOR = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")


def load_dataset(dataset_folder):
    """Una subcarpeta por persona. Devuelve (matriz de rostros aplanados, etiquetas, nombres)."""
    names = sorted(folder.name for folder in Path(dataset_folder).iterdir() if folder.is_dir())
    faces, labels = [], []
    for label, name in enumerate(names):
        for path in sorted((Path(dataset_folder) / name).iterdir()):
            if path.suffix.lower() in IMAGE_EXTENSIONS:
                faces.append(prepare_face(cv2.imread(str(path), cv2.IMREAD_GRAYSCALE)))
                labels.append(label)
    return np.array(faces), np.array(labels), names


def load_face_from_photo(path):
    """Recorta el rostro más grande de la foto; si no detecta ninguno usa la imagen completa."""
    gray = cv2.imread(str(path), cv2.IMREAD_GRAYSCALE)
    detections = DETECTOR.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5, minSize=(40, 40))
    if len(detections) > 0:
        gray = crop_with_margin(gray, max(detections, key=lambda box: box[2] * box[3]))
    return prepare_face(gray)


def crop_with_margin(image, box):
    x, y, width, height = box
    margin_x, margin_y = int(width * CROP_MARGIN), int(height * CROP_MARGIN)
    top, left = max(y - margin_y, 0), max(x - margin_x, 0)
    return image[top:y + height + margin_y, left:x + width + margin_x]


def prepare_face(gray_image):
    # Ecualizar reduce el peso de la iluminación, que de otro modo domina las primeras eigenfaces.
    face = cv2.equalizeHist(cv2.resize(gray_image, FACE_SIZE))
    return face.flatten().astype("float32") / 255.0
