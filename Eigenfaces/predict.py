"""Reconoce a la persona en una o varias fotos con el modelo entrenado por fit.py.

Uso: python predict.py <modelo.joblib> <foto> [foto ...]
"""
import sys

import joblib

from rostros import load_face_from_photo


def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    saved = joblib.load(sys.argv[1])
    model, names = saved["model"], saved["names"]

    for photo in sys.argv[2:]:
        label = model.predict([load_face_from_photo(photo)])[0]
        print(f"{photo}: {names[label]}")


if __name__ == "__main__":
    main()
