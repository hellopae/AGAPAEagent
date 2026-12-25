#!/usr/bin/env python3
"""Download the CC0 packs used by effects.py into $SFX1_WORK/dl (nothing in there is ever executed)."""
import urllib.request, zipfile
from common import WORK
BASE = 'https://opengameart.org/sites/default/files/'
FILES = ['sword_-_starninjas_1.zip', 'sword_clash_-_starninjas_0.zip', 'swishes.zip', 'sci-fi_sounds.zip',
         'explosion.wav', 'sfx_100_v2.zip']
dl = WORK / 'dl'; dl.mkdir(parents=True, exist_ok=True)
for name in FILES:
    path = dl / name
    if not path.exists():
        urllib.request.urlretrieve(BASE + name, path)
    if name.endswith('.zip'):
        zipfile.ZipFile(path).extractall(dl / ('x_' + name[:-4]))
    print('ok', name)
