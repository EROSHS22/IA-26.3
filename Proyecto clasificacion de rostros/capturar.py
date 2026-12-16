"""Toma fotos de una persona con la webcam y las guarda en raw_caras/<nombre>/ para entrenar.

Uso: python capturar.py   (pide el nombre; la tecla q termina antes)
Muévete mientras corre: gira la cabeza, cambia de expresión, acércate y aléjate.
"""
import os
import time

import cv2

CARPETA = os.path.dirname(os.path.abspath(__file__))
TOTAL_FOTOS = 300
SEGUNDOS_ENTRE_FOTOS = 0.2  # separadas para que no salgan casi idénticas


def main():
    nombre = input('¿De quién son las fotos? (ej. pindaro, rafa): ').strip().lower()
    destino = os.path.join(CARPETA, 'raw_caras', nombre)
    os.makedirs(destino, exist_ok=True)
    detector = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')

    camara = cv2.VideoCapture(0)
    if not camara.isOpened():
        raise SystemExit('No se pudo abrir la webcam')

    guardadas = 0
    ultima_foto = 0.0
    while guardadas < TOTAL_FOTOS:
        ok, frame = camara.read()
        if not ok:
            break
        caras = detectar_caras(detector, frame)
        # Solo con una cara en cuadro, para no meter a otra persona en la carpeta
        if len(caras) == 1 and time.time() - ultima_foto >= SEGUNDOS_ENTRE_FOTOS:
            cv2.imwrite(os.path.join(destino, f'webcam_{int(time.time() * 1000)}.jpg'), frame)
            guardadas += 1
            ultima_foto = time.time()
        mostrar(frame, caras, guardadas)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    camara.release()
    cv2.destroyAllWindows()
    print(f'{guardadas} fotos guardadas en {destino}')


def detectar_caras(detector, frame):
    gris = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    return detector.detectMultiScale(gris, scaleFactor=1.1, minNeighbors=5, minSize=(60, 60))


def mostrar(frame, caras, guardadas):
    vista = frame.copy()
    color = (0, 200, 0) if len(caras) == 1 else (0, 0, 255)
    for x, y, w, h in caras:
        cv2.rectangle(vista, (x, y), (x + w, y + h), color, 2)
    cv2.putText(vista, f'{guardadas}/{TOTAL_FOTOS}  muevete!', (10, 30),
                cv2.FONT_HERSHEY_SIMPLEX, 0.9, color, 2)
    cv2.imshow('Capturando (q para terminar)', vista)


if __name__ == '__main__':
    main()
