"""Reconoce caras en vivo con la webcam usando el modelo entrenado en CNN_caras.ipynb.

Uso: python en_vivo.py   (la tecla q cierra la ventana)
"""
import json
import os

import cv2
import numpy as np
from tensorflow.keras.models import load_model

CARPETA = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(CARPETA, 'modelo_caras.keras')
CLASES_PATH = os.path.join(CARPETA, 'clases_caras.json')
IMG_SIZE = 64
UMBRAL = 0.6  # debajo de esta confianza se muestra 'desconocido'

VERDE = (0, 200, 0)
NARANJA = (0, 165, 255)


def main():
    model = load_model(MODEL_PATH)
    with open(CLASES_PATH) as archivo:
        clases = json.load(archivo)
    detector = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')

    camara = cv2.VideoCapture(0)
    if not camara.isOpened():
        raise SystemExit('No se pudo abrir la webcam')

    while True:
        ok, frame = camara.read()
        if not ok:
            break
        for caja in detectar_caras(detector, frame):
            nombre, confianza = clasificar(model, clases, recortar(frame, caja))
            dibujar(frame, caja, nombre, confianza)
        cv2.imshow('Reconocimiento de caras (q para salir)', frame)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    camara.release()
    cv2.destroyAllWindows()


def detectar_caras(detector, frame):
    gris = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    return detector.detectMultiScale(gris, scaleFactor=1.1, minNeighbors=5, minSize=(60, 60))


def recortar(img, caja, margen=0.15):
    # Mismo margen que al armar el dataset, para que la red vea caras encuadradas igual
    x, y, w, h = caja
    mx, my = int(w * margen), int(h * margen)
    return img[max(0, y - my):y + h + my, max(0, x - mx):x + w + mx]


def clasificar(model, clases, cara_bgr):
    cara = cv2.cvtColor(cara_bgr, cv2.COLOR_BGR2RGB)
    cara = cv2.resize(cara, (IMG_SIZE, IMG_SIZE), interpolation=cv2.INTER_AREA)
    # Llamar al modelo directo es mucho más rápido que predict() para una sola imagen por frame
    probabilidades = model(cara[np.newaxis].astype('float32') / 255.0, training=False).numpy()[0]
    indice = int(np.argmax(probabilidades))
    confianza = float(probabilidades[indice])
    nombre = clases[indice] if confianza >= UMBRAL else 'desconocido'
    return nombre, confianza


def dibujar(frame, caja, nombre, confianza):
    x, y, w, h = caja
    color = NARANJA if nombre == 'desconocido' else VERDE
    cv2.rectangle(frame, (x, y), (x + w, y + h), color, 2)
    cv2.putText(frame, f'{nombre} {confianza:.0%}', (x, max(25, y - 10)),
                cv2.FONT_HERSHEY_SIMPLEX, 0.8, color, 2)


if __name__ == '__main__':
    main()
