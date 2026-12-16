from collections import Counter

from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier

from mlp import FEATURE_NAMES


class ArbolEsquivar:
    def __init__(self):
        self.modelo = None
        self.entrenado = False

    def _features(self, sample):
        values = []
        for name in FEATURE_NAMES:
            values.append(getattr(sample, name))
        return values

    def entrenar(self, datos):
        if len(datos) < 500:
            return "Se necesitan al menos 500 muestras para entrenar el modelo."
        X = []
        y = []
        for sample in datos:
            X.append(self._features(sample))
            y.append(sample.accion)
        conteo = Counter(y)
        if len(conteo) < 2:
            return "Se necesitan al menos dos clases diferentes para entrenar el modelo."
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=0.2, random_state=42, stratify=y
        )

        clf = DecisionTreeClassifier(
            criterion="gini",
            max_depth=8,
            min_samples_leaf=5,
            random_state=42,
        )
        clf.fit(X_train, y_train)
        acc = clf.score(X_test, y_test)
        self.modelo = clf
        self.entrenado = True

        return (
            f"Árbol entrenado. Accuracy test: {acc:.3f} | "
            f"Quieto: {conteo[0] / len(y):.1%} | "
            f"Profundidad: {clf.get_depth()} | Hojas: {clf.get_n_leaves()}"
        )

    def predecir(self, sample):
        if not self.entrenado:
            return 0
        X = [self._features(sample)]
        return int(self.modelo.predict(X)[0])
