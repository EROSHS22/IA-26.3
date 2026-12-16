# Resultados: cambios a la arquitectura de la CNN

Se compara la CNN original del notebook con 4 variantes. Los datos y la división son los mismos en todas
las pruebas: `dataset_caras`, con 5 clases (desconocido, pindaro, rafa, rubius y vegetta) y 1237 rostros
de 64×64. Se separa 80/20 entre train y test, y del train se toma un 20 % para validación. Cada prueba
entrena 20 épocas con batch de 64 y semilla fija. Se reproduce con:

```bash
python experimentos.py ../ruta/a/dataset_caras
```

| Prueba | Cambio | Parámetros | Exactitud train | Exactitud val | Exactitud test |
|---|---|---|---|---|---|
| 1 | Original: 1 conv de 32, Dense 32, dropout 0.5, SGD | 1,049,669 | 61% | 76% | 73% |
| 2 | Adam en lugar de SGD | 1,049,669 | 100% | 98% | 100% |
| 3 | Sin dropout, Adam | 1,049,669 | 100% | 99% | 99% |
| 4 | Dos bloques conv (32 y 64), Adam | 543,877 | 98% | 97% | 99% |
| 5 | Dos bloques conv, dropout 0.25, Adam | 543,877 | 100% | 98% | 99% |

## Observaciones

- **El optimizador es lo que más pesa.** Con SGD y lr 0.001, en 20 épocas la red apenas empieza a
  aprender: se queda en 73 %. Con Adam y el mismo lr llega casi al 100 %, porque Adam ajusta el paso
  de cada peso por separado y converge mucho más rápido.
- **En la prueba 1 la exactitud de train sale más baja que la de validación.** Es por el dropout de
  0.5: se aplica mientras entrena y no mientras valida, así que la red entrena "con la mitad apagada".
- **Quitar el dropout (prueba 3) no cambió casi nada.** Con estos datos no hay un sobreajuste visible
  que el dropout tenga que frenar.
- **El segundo bloque convolucional reduce los parámetros a la mitad** (de 1.05 M a 0.54 M) con la
  misma exactitud. La mayoría de los parámetros están en la `Dense` que sigue al `Flatten`, y un
  segundo pooling hace más chico ese vector.
- **Los resultados son optimistas.** Muchos rostros vienen de cuadros consecutivos del mismo video,
  así que hay caras casi idénticas en train y en test. Para medir la generalización real habría que
  separar por video o probar con fotos nuevas.

## Conclusión

La prueba 4 es el mejor equilibrio: tiene la mitad de parámetros que la original y da la misma
exactitud. El cambio que más impacto tuvo fue pasar de SGD a Adam.
