#!/usr/bin/env python3
"""Copia de cada artículo en la Wayback Machine (Internet Archive), un testigo independiente.

Cada vez que corre (después del registro en Bitcoin):
  1. Lee los sellos (sellos.json) y el estado de los sellos (sellos/ots/estado.json).
  2. Para cada artículo o página cuyo texto sellado todavía no tiene copia, pide a la
     Wayback Machine que guarde la página y también su entrada del feed de Blogger
     (que lleva el texto completo). Va despacio y con pocas por vuelta, para no abusar
     de un servicio público y gratuito.
  3. Apunta en el estado la fecha y la dirección de la copia, para la ventana del sello.

Si el artículo cambia y se vuelve a sellar, el registro en Bitcoin empieza de nuevo y esta
copia también se repite, para que el testigo corresponda siempre al texto sellado.
"""
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

SELLOS = os.environ.get('EEDH_SELLOS', 'https://eedh-sellador.espectador-historias.workers.dev/sellos.json')
SITIO = 'https://www.eedh.us'
ESTADO = os.path.join('sellos', 'ots', 'estado.json')
POR_VUELTA = int(os.environ.get('EEDH_WAYBACK_POR_VUELTA', '8'))
PAUSA = 20
PRESUPUESTO = int(os.environ.get('EEDH_WAYBACK_SEGUNDOS', str(20 * 60)))  # tiempo máximo por vuelta
UA = 'eedh-archivo/1.0 (+https://www.eedh.us)'


def pedir(url, timeout=60):
    req = urllib.request.Request(url, headers={'User-Agent': UA})
    return urllib.request.urlopen(req, timeout=timeout)


def leer_json(url):
    with pedir(url) as r:
        return json.load(r)


def ids_de_blogger():
    """Ruta -> URL de su entrada en el feed (posts y páginas), leyendo por tandas."""
    rutas = {}
    for tipo in ('posts', 'pages'):
        inicio = 1
        for _ in range(60):
            j = leer_json(f'{SITIO}/feeds/{tipo}/summary?alt=json&max-results=25&start-index={inicio}')
            es = j.get('feed', {}).get('entry', [])
            if not es:
                break
            for e in es:
                alt = next((l['href'] for l in e.get('link', []) if l.get('rel') == 'alternate'), '')
                m = re.search(r'\.(?:post|page)-(\d+)$', e.get('id', {}).get('$t', ''))
                if alt and m:
                    ruta = re.sub(r'^https?://[^/]+', '', alt)
                    rutas[ruta] = f'{SITIO}/feeds/{tipo}/default/{m.group(1)}?alt=json'
            inicio += len(es)
    return rutas


def guardar(url):
    """Pide la copia. Devuelve (marca de tiempo AAAAMMDDhhmmss, dirección de la copia) o (None, motivo)."""
    try:
        with pedir('https://web.archive.org/save/' + url, timeout=300) as r:
            final = r.geturl()
            cab = r.headers.get('Content-Location', '') or ''
    except urllib.error.HTTPError as e:
        return None, f'HTTP {e.code}'
    except Exception as e:
        return None, type(e).__name__
    for x in (final, cab):
        m = re.search(r'/web/(\d{14})/', x)
        if m:
            return m.group(1), 'https://web.archive.org/web/' + m.group(1) + '/' + url
    # Si no vino la dirección, buscarla en el índice (puede tardar unos minutos en aparecer).
    try:
        q = urllib.parse.quote(url, safe='')
        filas = leer_json(f'https://web.archive.org/cdx/search/cdx?url={q}&output=json&fl=timestamp&limit=-1')
        if len(filas) > 1:
            ts = filas[-1][0]
            return ts, 'https://web.archive.org/web/' + ts + '/' + url
    except Exception:
        pass
    return None, 'sin dirección todavía'


def iso(ts):
    return f'{ts[0:4]}-{ts[4:6]}-{ts[6:8]}T{ts[8:10]}:{ts[10:12]}:{ts[12:14]}Z'


def escribir(estado):
    with open(ESTADO, 'w', encoding='utf-8', newline='\n') as f:
        json.dump(estado, f, ensure_ascii=False, indent=1, sort_keys=True)
        f.write('\n')


def main():
    comienzo = time.time()
    if not os.path.exists(ESTADO):
        print('Todavía no hay estado de los sellos.')
        return 0
    with open(ESTADO, encoding='utf-8') as f:
        estado = json.load(f)
    try:
        feeds = ids_de_blogger()
    except Exception as e:
        print('No se pudo leer el feed de Blogger:', e)
        feeds = {}
    hechos = 0
    for ruta, e in sorted(estado.items()):
        if hechos >= POR_VUELTA or time.time() - comienzo > PRESUPUESTO:
            break
        w = e.get('wayback') or {}
        igual = w.get('h') == e.get('h') and w.get('url')
        if igual and (w.get('feed') or ruta not in feeds):
            continue
        if igual:
            # La página ya tiene copia; falta la del texto (el feed), que es la que prueba el contenido.
            ts2, url2 = guardar(feeds[ruta])
            hechos += 1
            if ts2:
                w['feed'] = url2
                e['wayback'] = w
                escribir(estado)
                print('Copia del texto:', ruta, flush=True)
            time.sleep(PAUSA)
            continue
        ts, url = guardar(SITIO + ruta)
        hechos += 1
        if not ts:
            print('Sin copia todavía:', ruta, url, flush=True)
            time.sleep(PAUSA)
            continue
        nuevo = {'h': e.get('h'), 'fecha': iso(ts), 'url': url}
        if ruta in feeds:
            time.sleep(PAUSA)
            ts2, url2 = guardar(feeds[ruta])
            if ts2:
                nuevo['feed'] = url2
        e['wayback'] = nuevo
        escribir(estado)  # se guarda tras cada copia, por si la vuelta se corta
        print('Copia:', ruta, nuevo['fecha'], flush=True)
        time.sleep(PAUSA)
    escribir(estado)
    con = sum(1 for v in estado.values() if (v.get('wayback') or {}).get('h') == v.get('h'))
    print(f'{con} de {len(estado)} sellos con copia en la Wayback Machine')
    return 0


if __name__ == '__main__':
    sys.exit(main())
