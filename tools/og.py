#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Génère assets/img/og.png (1200x630) et l'icône 512. Exécuté à la demande."""
import os
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAPER, INK, BRASS, NAVY, MUTED = "#f6f4ef", "#12161d", "#8a6b2f", "#16223d", "#74798a"

def font(paths, size):
    for p in paths:
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default(size)

SERIF = ["/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"]
SERIF_I = ["/usr/share/fonts/truetype/dejavu/DejaVuSerif-Italic.ttf"] + SERIF
SANS = ["/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"]
SANS_B = ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"] + SANS

def og():
    W, H = 1200, 630
    im = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W, 10], fill=NAVY)
    d.text((72, 74), "L E   C A B I N E T", font=font(SANS_B, 20), fill=BRASS)
    d.text((72, 112), "Ingénierie de l’acceptabilité politique", font=font(SANS, 20), fill=MUTED)
    d.line([(72, 168), (W - 72, 168)], fill="#d8d3c6", width=1)
    d.text((72, 208), "Nous ne changeons pas", font=font(SERIF, 62), fill=INK)
    d.text((72, 284), "le système.", font=font(SERIF, 62), fill=INK)
    d.text((72, 360), "Nous le rendons supportable.", font=font(SERIF, 62), fill=NAVY)
    d.line([(72, 468), (W - 72, 468)], fill="#d8d3c6", width=1)
    lignes = [
        ("Éteindre un dossier pénal", "522 500 €"),
        ("Solder un dossier de blanchiment", "1 600 000 €"),
        ("Asphyxier un contre-pouvoir", "0 €"),
    ]
    y = 496
    f, fb = font(SANS, 21), font(SANS_B, 21)
    for gauche, droite in lignes:
        d.text((72, y), gauche, font=f, fill=MUTED)
        w = d.textlength(droite, font=fb)
        d.text((W - 72 - w, y), droite, font=fb, fill=INK)
        y += 34
    d.rectangle([0, H - 8, W, H], fill=BRASS)
    im.save(os.path.join(ROOT, "assets/img/og.png"), optimize=True)
    print("  ✓ assets/img/og.png")

def icone():
    S = 512
    im = Image.new("RGB", (S, S), NAVY)
    d = ImageDraw.Draw(im)
    for i, largeur in enumerate([300, 300, 170]):
        y = 150 + i * 106
        d.rectangle([106, y, 106 + largeur, y + 34], fill="#b99a5b")
    im.save(os.path.join(ROOT, "assets/img/icon-512.png"), optimize=True)
    im.resize((180, 180)).save(os.path.join(ROOT, "assets/img/icon-180.png"), optimize=True)
    print("  ✓ assets/img/icon-512.png, icon-180.png")

if __name__ == "__main__":
    og(); icone()
