"""Detecta rostros con el clasificador Haar de OpenCV y guarda cada uno recortado.

Uso: python detectar_rostros.py <carpeta_de_imagenes> <carpeta_de_salida>
Respeta las subcarpetas, así que sirve para preparar un dataset por clase.
"""
import sys
from pathlib import Path

import cv2

FACE_SIZE = (128, 128)
IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png", ".bmp"}
DETECTOR = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    source, destination = Path(sys.argv[1]), Path(sys.argv[2])

    images = [path for path in sorted(source.rglob("*")) if path.suffix.lower() in IMAGE_EXTENSIONS]
    saved_faces = sum(save_faces(path, source, destination) for path in images)
    print(f"{len(images)} imágenes revisadas, {saved_faces} rostros guardados en {destination}")


def save_faces(image_path, source, destination):
    image = cv2.imread(str(image_path))
    if image is None:
        return 0

    output_folder = destination / image_path.parent.relative_to(source)
    output_folder.mkdir(parents=True, exist_ok=True)
    faces = detect_faces(image)
    for index, (x, y, width, height) in enumerate(faces):
        face = cv2.resize(image[y:y + height, x:x + width], FACE_SIZE)
        cv2.imwrite(str(output_folder / f"{image_path.stem}_{index}.jpg"), face)
    return len(faces)


def detect_faces(image):
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    # Ecualizar compensa fotos oscuras o con poco contraste, que el detector suele perder.
    gray = cv2.equalizeHist(gray)
    return DETECTOR.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5, minSize=(60, 60))


if __name__ == "__main__":
    main()
