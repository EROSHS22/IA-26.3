"""Entrena la CNN original del notebook y 4 variantes con los mismos datos, para comparar arquitecturas.

Uso: python experimentos.py <carpeta_dataset>
Imprime una tabla en Markdown con la exactitud en test de cada prueba.
"""
import os
import sys
from pathlib import Path

os.environ["TF_CPP_MIN_LOG_LEVEL"] = "3"

import cv2
import numpy as np
from sklearn.model_selection import train_test_split
from tensorflow import keras
from tensorflow.keras import layers

IMAGE_SIZE = (64, 64)
EPOCHS = 20
BATCH_SIZE = 64
SEED = 42


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    images, labels, number_of_classes = load_dataset(sys.argv[1])
    train_images, test_images, train_labels, test_labels = train_test_split(
        images, labels, test_size=0.2, stratify=labels, random_state=SEED
    )

    print("| Prueba | Cambio | Parámetros | Exactitud train | Exactitud val | Exactitud test |")
    print("|---|---|---|---|---|---|")
    for name, change, build, optimizer in experiments():
        keras.utils.set_random_seed(SEED)
        model = build(number_of_classes)
        model.compile(optimizer=optimizer(), loss="sparse_categorical_crossentropy", metrics=["accuracy"])
        history = model.fit(train_images, train_labels, epochs=EPOCHS, batch_size=BATCH_SIZE,
                            validation_split=0.2, verbose=0)
        _, test_accuracy = model.evaluate(test_images, test_labels, verbose=0)
        print(f"| {name} | {change} | {model.count_params():,} | {history.history['accuracy'][-1]:.0%} "
              f"| {history.history['val_accuracy'][-1]:.0%} | {test_accuracy:.0%} |")


def experiments():
    sgd = lambda: keras.optimizers.SGD(learning_rate=1e-3)
    adam = lambda: keras.optimizers.Adam(learning_rate=1e-3)
    return [
        ("1", "Original: 1 conv de 32, Dense 32, dropout 0.5, SGD", lambda n: original(n, dropout=0.5), sgd),
        ("2", "Adam en lugar de SGD", lambda n: original(n, dropout=0.5), adam),
        ("3", "Sin dropout, Adam", lambda n: original(n, dropout=0.0), adam),
        ("4", "Dos bloques conv (32 y 64), Adam", lambda n: two_blocks(n, dropout=0.5), adam),
        ("5", "Dos bloques conv, dropout 0.25, Adam", lambda n: two_blocks(n, dropout=0.25), adam),
    ]


def original(number_of_classes, dropout):
    return keras.Sequential([
        keras.Input(shape=(*IMAGE_SIZE, 3)),
        layers.Conv2D(32, 3, padding="same"), layers.LeakyReLU(0.1), layers.MaxPooling2D(),
        layers.Dropout(dropout),
        layers.Flatten(),
        layers.Dense(32), layers.LeakyReLU(0.1), layers.Dropout(dropout),
        layers.Dense(number_of_classes, activation="softmax"),
    ])


def two_blocks(number_of_classes, dropout):
    return keras.Sequential([
        keras.Input(shape=(*IMAGE_SIZE, 3)),
        layers.Conv2D(32, 3, padding="same"), layers.LeakyReLU(0.1), layers.MaxPooling2D(),
        layers.Conv2D(64, 3, padding="same"), layers.LeakyReLU(0.1), layers.MaxPooling2D(),
        layers.Dropout(dropout),
        layers.Flatten(),
        layers.Dense(32), layers.LeakyReLU(0.1), layers.Dropout(dropout),
        layers.Dense(number_of_classes, activation="softmax"),
    ])


def load_dataset(dataset_folder):
    """Una subcarpeta por clase; las imágenes ya deben estar recortadas a la cara."""
    class_folders = sorted(folder for folder in Path(dataset_folder).iterdir() if folder.is_dir())
    images, labels = [], []
    for label, folder in enumerate(class_folders):
        for path in sorted(folder.glob("*.jpg")):
            image = cv2.cvtColor(cv2.imread(str(path)), cv2.COLOR_BGR2RGB)
            images.append(cv2.resize(image, IMAGE_SIZE))
            labels.append(label)
    print(f"Clases: {[folder.name for folder in class_folders]}, {len(images)} imágenes\n")
    return np.array(images, dtype="float32") / 255.0, np.array(labels), len(class_folders)


if __name__ == "__main__":
    main()
