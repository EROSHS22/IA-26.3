"""Clasifica en tiempo real un video o la webcam con el modelo entrenado en CNNriesgobueno.ipynb.

Uso (desde Windows, donde están la cámara y la pantalla):
    python ver_video.py              -> webcam
    python ver_video.py video.mp4    -> archivo de video
Presiona q o Esc para salir.
"""
import os
import sys
from collections import deque
from pathlib import Path

# Windows no puede bloquear archivos que viven en WSL (\\wsl.localhost\...); sin esto puede fallar al abrir el modelo
os.environ.setdefault("HDF5_USE_FILE_LOCKING", "FALSE")

import cv2
import numpy as np
from tensorflow.keras.models import load_model

MODEL_PATH = Path(__file__).with_name("riesgo.keras")
# Mismo orden en que el notebook leyó las carpetas (Tornado, Flood, Earthquake, Wildfire);
# si reentrenas y cambia, actualízalo. Sin acentos porque la fuente de OpenCV no los dibuja.
CLASS_NAMES = ["Tornado", "Inundacion", "Terremoto", "Incendio"]
IMG_H, IMG_W = 64, 64
# Promediar varios frames evita que la etiqueta brinque de una clase a otra en cada frame
FRAMES_TO_AVERAGE = 10
WEBCAM_INDEX = 0


def main():
    model = load_model(MODEL_PATH)
    video = open_video_source(sys.argv[1] if len(sys.argv) > 1 else None)
    recent_probabilities = deque(maxlen=FRAMES_TO_AVERAGE)

    while True:
        frame_was_read, frame = video.read()
        if not frame_was_read:
            break
        recent_probabilities.append(predict_probabilities(model, frame))
        draw_prediction(frame, np.mean(recent_probabilities, axis=0))
        cv2.imshow("Riesgos - q para salir", frame)
        if user_wants_to_quit():
            break

    video.release()
    cv2.destroyAllWindows()


def open_video_source(video_path):
    video = cv2.VideoCapture(WEBCAM_INDEX if video_path is None else video_path)
    if not video.isOpened():
        sys.exit(f"No se pudo abrir: {video_path or 'la webcam'}")
    return video


def predict_probabilities(model, frame):
    # OpenCV entrega BGR; el modelo se entrenó con RGB normalizado a [0, 1]
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    small = cv2.resize(rgb, (IMG_W, IMG_H), interpolation=cv2.INTER_AREA)
    batch = small[np.newaxis].astype(np.float32) / 255.0
    return model.predict(batch, verbose=0)[0]


def draw_prediction(frame, probabilities):
    best = int(np.argmax(probabilities))
    text = f"{CLASS_NAMES[best]} {probabilities[best]:.0%}"
    cv2.putText(frame, text, (15, 40), cv2.FONT_HERSHEY_SIMPLEX, 1.2, (0, 0, 0), 5)
    cv2.putText(frame, text, (15, 40), cv2.FONT_HERSHEY_SIMPLEX, 1.2, (255, 255, 255), 2)


def user_wants_to_quit():
    key = cv2.waitKey(1) & 0xFF
    return key in (ord("q"), 27)


if __name__ == "__main__":
    main()
