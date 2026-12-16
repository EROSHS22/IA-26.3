"""Clasificación del dataset iris con un MLP en Keras, comparado con un árbol de decisión."""
import os

os.environ["TF_CPP_MIN_LOG_LEVEL"] = "3"

from sklearn.datasets import load_iris
from sklearn.metrics import classification_report, confusion_matrix
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.tree import DecisionTreeClassifier, export_text
from tensorflow import keras

SEED = 42


def main():
    keras.utils.set_random_seed(SEED)
    iris = load_iris()
    train_features, test_features, train_labels, test_labels = train_test_split(
        iris.data, iris.target, test_size=0.2, stratify=iris.target, random_state=SEED
    )

    mlp_predictions = train_mlp(train_features, train_labels, test_features)
    show_results("MLP (Keras)", test_labels, mlp_predictions, iris.target_names)

    tree = DecisionTreeClassifier(max_depth=3, random_state=SEED).fit(train_features, train_labels)
    show_results("Árbol de decisión", test_labels, tree.predict(test_features), iris.target_names)
    print(export_text(tree, feature_names=list(iris.feature_names)))


def train_mlp(train_features, train_labels, test_features):
    # Las redes aprenden mejor con entradas en la misma escala; el árbol no lo necesita.
    scaler = StandardScaler().fit(train_features)
    model = keras.Sequential([
        keras.Input(shape=(4,)),
        keras.layers.Dense(8, activation="relu"),
        keras.layers.Dense(3, activation="softmax"),
    ])
    model.compile(optimizer="adam", loss="sparse_categorical_crossentropy", metrics=["accuracy"])
    model.fit(scaler.transform(train_features), train_labels, epochs=200, verbose=0)
    return model.predict(scaler.transform(test_features), verbose=0).argmax(axis=1)


def show_results(name, expected, predicted, class_names):
    print(f"== {name}")
    print(confusion_matrix(expected, predicted))
    print(classification_report(expected, predicted, target_names=class_names))


if __name__ == "__main__":
    main()
