# Inteligencia Artificial

Prácticas y proyectos de la materia. Cada carpeta es independiente y trae su `requirements.txt`:

```bash
cd <carpeta>
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
```

| Carpeta | Tema | Cómo correrlo |
|---|---|---|
| `AEstrella/` | Búsqueda A* en cuadrícula con menú en terminal (solo librería estándar) | `python astar.py` |
| `Evaluacion-A.xlsx`, `evalucion}/` | Evaluación de A* resuelta a mano | — |
| `Perceptron/` | Perceptrón de Rosenblatt en C: aprende AND y OR, falla con XOR | `gcc perceptron.c -o perceptron && ./perceptron` |
| `XOR_Keras/` | XOR: perceptrón de una capa contra MLP en Keras | `python xor.py` |
| `Iris_MLP/` | Clasificación de iris: MLP en Keras contra árbol de decisión | `python iris_mlp.py` |
| `Haarcascade/` | Detección y recorte de rostros con clasificador Haar | `python detectar_rostros.py <fotos> <salida>` |
| `Eigenfaces/` | Reconocimiento facial con PCA (eigenfaces) y SVM | `python fit.py <dataset>` y `python predict.py eigenfaces.joblib <foto>` |
| `CNN/` | CNN de futbolistas y comparación de arquitecturas ([Resultados](CNN/Resultados.md)) | `python descargar_dataset.py`, el notebook y `python experimentos.py <dataset>` |
| `Proyecto juego/` | Juego en pygame controlado por un MLP y un árbol de decisión | `python juego_pygame_esquivar_centro.py` |
| `Proyecto clasificacion de desastres/` | CNN que clasifica desastres naturales en video o webcam | notebook y `python ver_video.py [video]` |
| `Proyecto clasificacion de rostros/` | CNN de reconocimiento facial en vivo | notebook, `capturar.py` y `en_vivo.py` |
| `LoRA/` | Fine-tuning LoRA de Stable Diffusion 1.5 con un dataset pixel art generado | `python generate_dataset.py` y el notebook en Colab con GPU |

Los datasets, videos y entornos virtuales no se suben (ver `.gitignore`).
