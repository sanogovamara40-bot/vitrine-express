#!/usr/bin/env python3
"""Télécharge les photos Pexels de la maquette CHIVAM'S MULTI-SERVICES."""
import os
import subprocess
import urllib.request

BASE = os.path.dirname(os.path.abspath(__file__))
PHOTOS = os.path.join(BASE, "photos")
UA = {"User-Agent": "Mozilla/5.0"}

# (id Pexels, nom local, description)
# Les visuels d'accueil et du centre de services sont désormais des
# illustrations SVG locales : photos/chivams-accueil.svg et chivams-centre.svg.
IMAGES = [
    ("34444234", "chivams-telephonie.webp", "coques et accessoires de téléphone"),
    ("18071814", "chivams-maison.webp", "cafetière et bouilloire"),
    ("11833899", "chivams-bureau.webp", "imprimante moderne sur un bureau"),
    ("6169055", "chivams-livraison.webp", "cartons sur un diable de livraison"),
]

for pid, name, desc in IMAGES:
    url = (
        "https://images.pexels.com/photos/%s/pexels-photo-%s.jpeg"
        "?auto=compress&cs=tinysrgb&w=1600&h=1067&fit=crop" % (pid, pid)
    )
    raw = os.path.join(PHOTOS, "tmp-" + name.replace(".webp", ".jpg"))
    out = os.path.join(PHOTOS, name)
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=90) as r, open(raw, "wb") as f:
        f.write(r.read())
    subprocess.run([
        "ffmpeg", "-y", "-loglevel", "error", "-i", raw,
        "-vf", "scale=1200:800:force_original_aspect_ratio=increase,crop=1200:800",
        "-c:v", "libwebp", "-q:v", "76", out,
    ], check=True)
    os.remove(raw)
    ko = os.path.getsize(out) // 1024
    print(name, "|", desc, "|", ko, "Ko")
    if ko >= 200:
        raise SystemExit("Image trop lourde : " + name)

print("TERMINE")
