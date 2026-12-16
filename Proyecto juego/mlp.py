from sklearn.model_selection import train_test_split
from sklearn.neural_network import MLPClassifier
from sklearn.preprocessing import StandardScaler
from collections import Counter

FEATURE_NAMES = [
    "ball1_dx",
    "ball1_dy",
    "ball1_vx",
    "ball1_vy",
    "ball2_dx",
    "ball2_dy",
    "ball2_vx",
    "ball2_vy",
    "chase_dx",
    "chase_dy",
    "player_x",
    "player_y",
]

class ModeloEsquivar:
    def __init__(self):
        self.modelo = None
        self.scaler = None
        self.entrenado = False

    def _features(self, sample):
        values = []
        for name in FEATURE_NAMES:
            values.append(getattr(sample, name))
        return values

    def entrenar(self, datos):
        X = []
        y = []
        if len(datos) < 500:
            return "Se necesitan al menos 500 muestras para entrenar el modelo."
        for sample in datos:
            X.append(self._features(sample))
            y.append(sample.accion)
        conteo = Counter(y)
        if len(conteo) < 2:
            return "Se necesitan al menos dos clases diferentes para entrenar el modelo."
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
        scaler = StandardScaler()
        X_train = scaler.fit_transform(X_train)
        X_test = scaler.transform(X_test)



        clf = MLPClassifier(
            hidden_layer_sizes=(32, 32),
            activation="relu",
            solver="adam",
            max_iter=500,
            early_stopping=True,
            random_state=42
            )
        clf.fit(X_train, y_train)
        print("=== MLP ===")
        print("Ejemplos por acción:", dict(conteo))
        print("Clases:", clf.classes_)
        print("Neuronas de salida:", clf.n_outputs_)
        print("Activación de salida:", clf.out_activation_)
        print("Pesos por capa:", [w.shape for w in clf.coefs_])
        print("Épocas:", clf.n_iter_)
        acc = clf.score(X_test, y_test)
        self.modelo = clf
        self.scaler = scaler
        self.entrenado = True

        return (
            f"MLP entrenado. Accuracy test: {acc:.3f} | "
            f"Quieto: {conteo[0] / len(y):.1%} | "
            f"Épocas: {clf.n_iter_}"
        )

    def predecir(self, sample):
        if not self.entrenado:
            return 0
        features = self._features(sample)
        X = self.scaler.transform([features])
        accion = self.modelo.predict(X)[0]
        return int(accion)


