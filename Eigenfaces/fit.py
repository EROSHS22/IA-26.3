"""Entrena el reconocedor Eigenfaces: PCA para obtener las caras propias y SVM para clasificar.

Uso: python fit.py <carpeta_dataset> [modelo.joblib]
"""
import sys

import joblib
from sklearn.decomposition import PCA
from sklearn.metrics import classification_report
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.svm import SVC

from rostros import load_dataset

NUMBER_OF_EIGENFACES = 50
SEED = 42


def main():
    if len(sys.argv) not in (2, 3):
        sys.exit(__doc__)
    model_path = sys.argv[2] if len(sys.argv) == 3 else "eigenfaces.joblib"

    faces, labels, names = load_dataset(sys.argv[1])
    train_faces, test_faces, train_labels, test_labels = train_test_split(
        faces, labels, test_size=0.2, stratify=labels, random_state=SEED
    )
    model = build_model().fit(train_faces, train_labels)

    report_variance(model)
    print(classification_report(test_labels, model.predict(test_faces), target_names=names))
    joblib.dump({"model": model, "names": names}, model_path)
    print(f"Modelo guardado en {model_path}")


def build_model():
    # whiten iguala la escala de cada componente para que la SVM no la dominen las primeras.
    return make_pipeline(
        PCA(n_components=NUMBER_OF_EIGENFACES, whiten=True, random_state=SEED),
        SVC(kernel="rbf", class_weight="balanced", random_state=SEED),
    )


def report_variance(model):
    explained = model.named_steps["pca"].explained_variance_ratio_.sum()
    print(f"{NUMBER_OF_EIGENFACES} eigenfaces explican {explained:.0%} de la varianza")


if __name__ == "__main__":
    main()
