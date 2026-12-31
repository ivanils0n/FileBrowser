#!/usr/bin/env python3
"""Gera os icones da aba a partir do mesmo desenho do logo da tela de login.

Uso: python3 scripts/gerar-icones.py
Requer Pillow (pip install Pillow).
"""
import pathlib
import shutil

from PIL import Image, ImageDraw

RAIZ = pathlib.Path(__file__).resolve().parent.parent
ICONES = RAIZ / "frontend" / "public" / "img" / "icons"
LOGO = RAIZ / "frontend" / "public" / "img" / "logo.svg"


def desenhar(tamanho):
    ss = 4
    s = tamanho * ss
    img = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    k = s / 560.0

    def pontos(lista):
        return [(x * k, y * k) for x, y in lista]

    # Circulo azul do logo
    d.ellipse([0, 0, s - 1, s - 1], fill=(41, 121, 255, 255))
    # Aba traseira da pasta
    d.rounded_rectangle(
        [130 * k, 168 * k, 430 * k, 258 * k], radius=22 * k, fill=(189, 234, 255, 255)
    )
    d.polygon(
        pontos([(130, 190), (247, 190), (273, 216), (430, 216), (430, 258), (130, 258)]),
        fill=(189, 234, 255, 255),
    )
    # Frente da pasta
    d.polygon(
        pontos(
            [
                (130, 232),
                (430, 232),
                (451, 257),
                (432, 375),
                (410, 394),
                (150, 394),
                (128, 375),
                (109, 257),
            ]
        ),
        fill=(254, 254, 254, 255),
    )
    return img.resize((tamanho, tamanho), Image.LANCZOS)


def main():
    ICONES.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(LOGO, ICONES / "favicon.svg")
    desenhar(192).save(ICONES / "android-chrome-192x192.png")
    desenhar(512).save(ICONES / "android-chrome-512x512.png")
    desenhar(180).save(ICONES / "apple-touch-icon.png")
    desenhar(256).save(
        ICONES / "favicon.ico",
        sizes=[(16, 16), (32, 32), (48, 48), (64, 64), (128, 128), (256, 256)],
    )
    print("Icones gerados a partir do logo da tela de login.")


if __name__ == "__main__":
    main()
