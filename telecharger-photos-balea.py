#!/usr/bin/env python3
"""Télécharge les 12 visuels Balea de la maquette CHIVAM'S."""
import os
import subprocess
import urllib.request

BASE = os.path.dirname(os.path.abspath(__file__))
PHOTOS = os.path.join(BASE, "photos")
UA = {"User-Agent": "Mozilla/5.0"}
CDN = "https://jeven.ci"

IMAGES = [
    ("/cdn/shop/files/RAS-MM-JVCI-NEW-PROD.jpg?v=1708539639", "balea-01-rasoirs.webp", "Rasoirs jetables Balea"),
    ("/cdn/shop/files/TCLAIR--JVCI-NEW-PROD.jpg?v=1708538105", "balea-02-bb-cream.webp", "Crème Balea BB teint clair"),
    ("/cdn/shop/files/CRM-VITA-C-JVCI-NEW-PROD.jpg?v=1708537391", "balea-03-vitamine-c.webp", "Crème visage Balea vitamine C"),
    ("/cdn/shop/files/demaq-JVCI-NEW-PROD.jpg?v=1708531076", "balea-04-lingettes.webp", "Lingettes démaquillantes Balea"),
    ("/cdn/shop/files/crmdch-sensJVCI-NEW-PROD.jpg?v=1708528448", "balea-05-douche-sensitive.webp", "Crème de douche Balea Sensitive"),
    ("/cdn/shop/files/lotion-q10-JVCI-NEW-PROD.jpg?v=1708489522", "balea-06-lotion-q10.webp", "Lotion corporelle Balea Q10"),
    ("/cdn/shop/files/gel-gouche-fam-500m-1JVCI-NEW-PROD.jpg?v=1687282004", "balea-07-gel-douche-famille.webp", "Gel douche Balea Famille"),
    ("/cdn/shop/files/crm--sn-JVCI-NEW-PROD.jpg?v=1708007424", "balea-08-karite.webp", "Crème de soin Balea karité"),
    ("/cdn/shop/products/coco500ml.jpg?v=1680711869", "balea-09-vanille-coco.webp", "Crème corporelle Balea Vanille & coco"),
    ("/cdn/shop/files/fresh-bal-JVCI-NEW-PROD.jpg?v=1708487908", "balea-10-deodorant.webp", "Déodorant Balea Fresh homme"),
    ("/cdn/shop/files/bdyml-JVCI-NEW-PROD.jpg?v=1708007111", "balea-11-lait-riche.webp", "Lait corporel Balea riche"),
    ("/cdn/shop/products/masque-charb-100ml-JVCI-NEW-PROD.jpg?v=1679540246", "balea-12-masque-charbon.webp", "Masque peel-off Balea charbon"),
]

for path, name, desc in IMAGES:
    raw = os.path.join(PHOTOS, "tmp-" + name.replace(".webp", ".jpg"))
    out = os.path.join(PHOTOS, name)
    req = urllib.request.Request(CDN + path, headers=UA)
    with urllib.request.urlopen(req, timeout=90) as r, open(raw, "wb") as f:
        f.write(r.read())
    subprocess.run([
        "ffmpeg", "-y", "-loglevel", "error", "-i", raw,
        "-vf", "scale=800:800:force_original_aspect_ratio=decrease,pad=800:800:(ow-iw)/2:(oh-ih)/2:color=white",
        "-c:v", "libwebp", "-q:v", "80", out,
    ], check=True)
    os.remove(raw)
    ko = os.path.getsize(out) // 1024
    print(name, "|", desc, "|", ko, "Ko")
    if ko >= 200:
        raise SystemExit("Image trop lourde : " + name)

print("TERMINE")
