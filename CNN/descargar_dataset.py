"""Descarga fotos de futbolistas desde Wikimedia Commons a dataset/<jugador>/.

Uso: python3 descargar_dataset.py
Solo usa la librería estándar (sin dependencias extra).
"""
import json
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

JUGADORES = {
    'messi': 'Lionel Messi',
    'cristiano': 'Cristiano Ronaldo',
    'neymar': 'Neymar',
    'mbappe': 'Kylian Mbappé',
}
IMAGENES_POR_JUGADOR = 150
PROFUNDIDAD_DE_SUBCATEGORIAS = 2
ANCHO_DE_MINIATURA = 400
CARPETA_DATASET = Path(__file__).parent / 'dataset'
API_COMMONS = 'https://commons.wikimedia.org/w/api.php'
# Wikimedia pide un User-Agent que identifique al script
CABECERAS = {'User-Agent': 'IA-CNN2-dataset-script/1.0 (school project)'}
# Subcategorías que no son fotos de la cara del jugador
PALABRAS_A_EVITAR = ('statue', 'mural', 'art', 'signature', 'logo', 'stamp', 'wax', 'graffiti',
                     'shirt', 'jersey', 'drawing', 'painting', 'video', 'cartoon', 'family')


def main():
    for carpeta, categoria in JUGADORES.items():
        destino = CARPETA_DATASET / carpeta
        destino.mkdir(parents=True, exist_ok=True)
        urls = urls_de_fotos(f'Category:{categoria}', PROFUNDIDAD_DE_SUBCATEGORIAS)
        guardadas = descargar_fotos(urls[:IMAGENES_POR_JUGADOR], destino)
        print(f'{carpeta}: {guardadas} imágenes (de {len(urls)} encontradas)')


def urls_de_fotos(categoria, profundidad):
    urls = fotos_de_categoria(categoria)
    if profundidad > 0:
        for subcategoria in subcategorias_utiles(categoria):
            urls += urls_de_fotos(subcategoria, profundidad - 1)
    return list(dict.fromkeys(urls))  # sin repetidas, conservando el orden


def fotos_de_categoria(categoria):
    respuesta = consultar_api(generator='categorymembers', gcmtitle=categoria, gcmtype='file',
                              gcmlimit=500, prop='imageinfo', iiprop='url|mime',
                              iiurlwidth=ANCHO_DE_MINIATURA)
    paginas = respuesta.get('query', {}).get('pages', {}).values()
    # Con más de 50 archivos la API solo trae imageinfo de algunos; el resto se omite
    informacion = [pagina['imageinfo'][0] for pagina in paginas if 'imageinfo' in pagina]
    return [info['thumburl'] for info in informacion if info['mime'] == 'image/jpeg']


def subcategorias_utiles(categoria):
    respuesta = consultar_api(list='categorymembers', cmtitle=categoria, cmtype='subcat', cmlimit=500)
    nombres = [miembro['title'] for miembro in respuesta['query']['categorymembers']]
    return [nombre for nombre in nombres if not any(palabra in nombre.lower() for palabra in PALABRAS_A_EVITAR)]


def consultar_api(**parametros):
    consulta = urllib.parse.urlencode({'action': 'query', 'format': 'json', **parametros})
    time.sleep(1)  # no saturar la API
    return json.loads(leer_url(f'{API_COMMONS}?{consulta}'))


def descargar_fotos(urls, destino):
    guardadas = 0
    for url in urls:
        try:
            (destino / f'{guardadas:03d}.jpg').write_bytes(leer_url(url))
            guardadas += 1
        except Exception:
            continue  # una foto que falle no detiene la descarga
        time.sleep(0.5)  # no saturar a Wikimedia
    return guardadas


def leer_url(url, intentos=5):
    peticion = urllib.request.Request(url, headers=CABECERAS)
    for intento in range(intentos):
        try:
            with urllib.request.urlopen(peticion, timeout=20) as respuesta:
                return respuesta.read()
        except urllib.error.HTTPError as error:
            # 429 = Wikimedia pide bajar el ritmo y dice cuántos segundos esperar
            if error.code != 429 or intento == intentos - 1:
                raise
            time.sleep(int(error.headers.get('Retry-After', 2 ** intento)) + 1)


if __name__ == '__main__':
    main()
