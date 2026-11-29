#!/usr/bin/env python3
"""Registro de los sellos de autoría en la blockchain de Bitcoin (OpenTimestamps).

Cada vez que corre:
  1. Lee los sellos del servicio de sellos (sellos.json).
  2. Para cada sello nuevo escribe una constancia (texto corto con la ruta, la huella
     SHA-384 del artículo, la firma del autor y la fecha) y la envía a los servidores
     gratuitos de OpenTimestamps. Solo viaja la huella de la constancia, nunca el texto.
  3. Para cada prueba pendiente pregunta si Bitcoin ya la confirmó y, si es así,
     guarda la prueba completa con su número de bloque y su fecha.
  4. Escribe sellos/ots/estado.json, que lee la ventana del sello en el blog.

Cualquiera puede comprobar una constancia en https://opentimestamps.org subiendo el
archivo .txt y su prueba .ots.
"""
import hashlib
import json
import os
import re
import subprocess
import sys
import time
import urllib.request

SELLOS = os.environ.get('EEDH_SELLOS', 'https://eedh-sellador.espectador-historias.workers.dev/sellos.json')
SITIO = 'https://www.eedh.us'
CARPETA = os.path.join('sellos', 'ots')
ESTADO = os.path.join(CARPETA, 'estado.json')


def leer_json(url):
    req = urllib.request.Request(url, headers={'User-Agent': 'eedh-ots/1.0'})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.load(r)


def ident(huella):
    """Nombre de archivo estable para un sello: depende solo de su huella."""
    return hashlib.sha256(huella.encode()).hexdigest()[:24]


def constancia(ruta, s):
    return (
        'El Espectador de historias\n'
        'Constancia de sello de autoría\n'
        '\n'
        f'Artículo: {SITIO}{ruta}\n'
        f'Huella SHA-384 del texto: {s["h"]}\n'
        f'Firma digital Ed25519 del autor: {s.get("f", "")}\n'
        f'Fecha del sello: {s.get("t", "")}\n'
        '\n'
        'Esta constancia está registrada en la blockchain de Bitcoin mediante OpenTimestamps.\n'
        'Para comprobarla, sube este archivo y su prueba (.ots) a https://opentimestamps.org\n'
    )


def bloque_bitcoin(ots_path):
    """Número de bloque de Bitcoin si la prueba ya está confirmada; None si sigue pendiente."""
    info = subprocess.run(['ots', 'info', ots_path], capture_output=True, text=True).stdout
    alturas = [int(x) for x in re.findall(r'BitcoinBlockHeaderAttestation\((\d+)\)', info)]
    return min(alturas) if alturas else None


def fecha_bloque(altura):
    """Fecha del bloque (UTC) según mempool.space; vacía si no responde."""
    try:
        req = urllib.request.Request(f'https://mempool.space/api/block-height/{altura}',
                                     headers={'User-Agent': 'eedh-ots/1.0'})
        with urllib.request.urlopen(req, timeout=30) as r:
            h = r.read().decode().strip()
        b = leer_json(f'https://mempool.space/api/block/{h}')
        return time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(b['timestamp']))
    except Exception:
        return ''


def main():
    os.makedirs(CARPETA, exist_ok=True)
    try:
        sellos = leer_json(SELLOS)
    except Exception as e:
        print('No se pudo leer sellos.json:', e)
        return 1
    estado = {}
    if os.path.exists(ESTADO):
        with open(ESTADO, encoding='utf-8') as f:
            estado = json.load(f)
    nuevos = confirmados = 0
    for ruta, s in sorted(sellos.items()):
        if not isinstance(s, dict) or not s.get('h'):
            continue
        i = ident(s['h'])
        txt = os.path.join(CARPETA, i + '.txt')
        ots = txt + '.ots'
        e = estado.get(ruta)
        if not e or e.get('h') != s['h']:
            e = {'h': s['h'], 'id': i, 'sello': s.get('t', ''), 'estado': 'pendiente'}
        if not os.path.exists(ots):
            with open(txt, 'w', encoding='utf-8', newline='\n') as f:
                f.write(constancia(ruta, s))
            r = subprocess.run(['ots', 'stamp', txt], capture_output=True, text=True)
            if r.returncode != 0 or not os.path.exists(ots):
                print('No se pudo registrar', ruta, r.stderr.strip()[:200])
                os.remove(txt)
                continue
            e['enviado'] = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())
            nuevos += 1
        if e.get('estado') != 'bitcoin':
            subprocess.run(['ots', 'upgrade', '--timeout', '20', ots], capture_output=True, text=True)
            if os.path.exists(ots + '.bak'):
                os.remove(ots + '.bak')  # el cliente guarda una copia de la prueba vieja
            altura = bloque_bitcoin(ots)
            if altura:
                e.update({'estado': 'bitcoin', 'bloque': altura, 'fecha': fecha_bloque(altura)})
                confirmados += 1
        estado[ruta] = e
    with open(ESTADO, 'w', encoding='utf-8', newline='\n') as f:
        json.dump(estado, f, ensure_ascii=False, indent=1, sort_keys=True)
        f.write('\n')
    print(f'{len(estado)} sellos · {nuevos} enviados ahora · {confirmados} confirmados ahora · '
          f'{sum(1 for v in estado.values() if v.get("estado") == "bitcoin")} en Bitcoin')
    return 0


if __name__ == '__main__':
    sys.exit(main())
