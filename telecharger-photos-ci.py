#!/usr/bin/env python3
"""Télécharge et compresse 6 photos de cuisine ivoirienne (Wikimedia Commons)."""
import json
import os
import subprocess
import urllib.parse
import urllib.request

BASE = os.path.dirname(os.path.abspath(__file__))
PHOTOS = os.path.join(BASE, "photos")

# title Wikimedia -> nom de fichier local
IMAGES = [
    ("File:Poulet braisé attieké.JPG", "poulet-braise.jpg"),
    ("File:Attiéké au poulet.jpg", "attieke.jpg"),
    ("File:Attieke poisson in Abidjan Côte d'Ivoire.JPG", "poisson-grille.jpg"),
    ("File:Aloko.jpg", "alloco.jpg"),
    ("File:Jus de bouye, gingembre et bissap 01.jpg", "bissap.jpg"),
    ("File:Dans un maquis a Abidjan.jpg", "terrasse-maquis.jpg"),
]

UA = {"User-Agent": "VitrineExpressMaquette/1.0 (demo locale)"}


def thumburl(title):
    q = urllib.parse.urlencode({
        "action": "query", "titles": title, "prop": "imageinfo",
        "iiprop": "url", "iiurlwidth": 900, "format": "json",
    })
    req = urllib.request.Request("https://commons.wikimedia.org/w/api.php?" + q, headers=UA)
    data = json.load(urllib.request.urlopen(req, timeout=30))
    for p in data["query"]["pages"].values():
        ii = p.get("imageinfo", [{}])[0]
        return ii.get("thumburl") or ii.get("url")
    raise RuntimeError("introuvable: " + title)


for title, name in IMAGES:
    url = thumburl(title)
    raw = os.path.join(PHOTOS, "tmp-" + name)
    out = os.path.join(PHOTOS, name)
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=60) as r, open(raw, "wb") as f:
        f.write(r.read())
    subprocess.run([
        "ffmpeg", "-y", "-loglevel", "error", "-i", raw,
        "-vf", "scale='min(900,iw)':-2", "-q:v", "7", out,
    ], check=True)
    os.remove(raw)
    ko = os.path.getsize(out) // 1024
    print(name, "->", ko, "Ko")

print("TERMINE")
