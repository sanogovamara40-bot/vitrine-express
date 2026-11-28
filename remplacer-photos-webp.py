#!/usr/bin/env python3
"""Remplace les photos de restaurant.html par 6 WebP Pexels sans visages.

Sources : Pexels (licence gratuite), 1200x800, WebP < 200 Ko.
"""
import os
import subprocess
import urllib.request

BASE = os.path.dirname(os.path.abspath(__file__))
PHOTOS = os.path.join(BASE, "photos")
UA = {"User-Agent": "Mozilla/5.0"}

# (id Pexels, nom local, description)
IMAGES = [
    ("20303261", "terrasse-maquis.webp", "terrasse vide, tables et chaises"),
    ("18823963", "terrasse-galerie.webp", "tables vides de terrasse"),
    ("7900353", "poulet-braise.webp", "poulet braisé en gros plan"),
    ("21531369", "attieke.webp", "attiéké (couscous de manioc)"),
    ("8352777", "poisson-grille.webp", "poisson grillé en gros plan"),
    ("27556971", "alloco.webp", "alloco / banane plantain frite"),
    ("19352808", "bissap.webp", "bissap / jus d'hibiscus"),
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
