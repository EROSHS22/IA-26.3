"""XOR con Keras: un perceptrón de una capa no puede resolverlo, un MLP con capa oculta sí."""
import os

os.environ["TF_CPP_MIN_LOG_LEVEL"] = "3"

import numpy as np
from tensorflow import keras

INPUTS = np.array([[0, 0], [0, 1], [1, 0], [1, 1]], dtype="float32")
EXPECTED = np.array([0, 1, 1, 0], dtype="float32")
EPOCHS = 2000


def main():
    keras.utils.set_random_seed(42)
    evaluate("Perceptrón (sin capa oculta)", build_perceptron())
    evaluate("MLP (capa oculta de 4 neuronas)", build_mlp())


def build_perceptron():
    return keras.Sequential([
        keras.Input(shape=(2,)),
        keras.layers.Dense(1, activation="sigmoid"),
    ])


def build_mlp():
    return keras.Sequential([
        keras.Input(shape=(2,)),
        keras.layers.Dense(4, activation="tanh"),
        keras.layers.Dense(1, activation="sigmoid"),
    ])


def evaluate(name, model):
    model.compile(optimizer=keras.optimizers.Adam(0.05), loss="binary_crossentropy", metrics=["accuracy"])
    model.fit(INPUTS, EXPECTED, epochs=EPOCHS, verbose=0)
    loss, accuracy = model.evaluate(INPUTS, EXPECTED, verbose=0)
    predictions = model.predict(INPUTS, verbose=0).ravel()

    print(f"== {name}")
    print(f"pérdida={loss:.3f} exactitud={accuracy:.0%}")
    for sample, probability in zip(INPUTS, predictions):
        print(f"  {sample.astype(int)} -> {probability:.2f} (redondeado {round(probability)})")
    print()


if __name__ == "__main__":
    main()
