#!/usr/bin/env python3
"""Nota de um render contra uma imagem de referencia.

Compara quatro aspectos e devolve nota de 0 a 100 para cada um:
  cor       - distribuicao de cores (histograma RGB)
  luz       - distribuicao de luminancia
  contraste - desvio-padrao da luminancia
  detalhe   - quantidade de bordas (gradiente medio)

Uso:
  python score_render.py --render captura.png --referencia alvo.png
  python score_render.py --render captura.png --referencia alvo.png --lado-a-lado comp.png

A nota serve para saber se uma mudanca aproximou ou afastou o render do alvo.
Nao mede composicao nem conteudo: olhe sempre a comparacao lado a lado.
Requer: numpy, Pillow.
"""
import argparse
import json
import sys

import numpy as np
from PIL import Image

TAMANHO = 256  # lado maior usado na comparacao


def carregar(caminho, tamanho=None):
    img = Image.open(caminho).convert("RGB")
    if tamanho is None:
        escala = TAMANHO / max(img.size)
        tamanho = (max(1, round(img.width * escala)), max(1, round(img.height * escala)))
    return img.resize(tamanho, Image.LANCZOS)


def luminancia(arr):
    return 0.2126 * arr[..., 0] + 0.7152 * arr[..., 1] + 0.0722 * arr[..., 2]


def intersecao(h1, h2):
    h1 = h1 / max(h1.sum(), 1e-9)
    h2 = h2 / max(h2.sum(), 1e-9)
    return float(np.minimum(h1, h2).sum())


def nota_cor(a, b, bins=8):
    ha, _ = np.histogramdd(a.reshape(-1, 3), bins=(bins,) * 3, range=((0, 256),) * 3)
    hb, _ = np.histogramdd(b.reshape(-1, 3), bins=(bins,) * 3, range=((0, 256),) * 3)
    return 100.0 * intersecao(ha, hb)


def nota_luz(la, lb, bins=32):
    ha, _ = np.histogram(la, bins=bins, range=(0, 256))
    hb, _ = np.histogram(lb, bins=bins, range=(0, 256))
    return 100.0 * intersecao(ha.astype(float), hb.astype(float))


def razao(x, y):
    maior = max(x, y)
    if maior < 1e-9:
        return 100.0
    return 100.0 * min(x, y) / maior


def gradiente_medio(lum):
    gx = np.abs(np.diff(lum, axis=1)).mean()
    gy = np.abs(np.diff(lum, axis=0)).mean()
    return float(gx + gy)


def comparar(render, referencia):
    ref = carregar(referencia)
    ren = carregar(render, ref.size)
    a = np.asarray(ren, dtype=np.float64)
    b = np.asarray(ref, dtype=np.float64)
    la, lb = luminancia(a), luminancia(b)
    notas = {
        "cor": nota_cor(a, b),
        "luz": nota_luz(la, lb),
        "contraste": razao(float(la.std()), float(lb.std())),
        "detalhe": razao(gradiente_medio(la), gradiente_medio(lb)),
    }
    notas = {k: round(v, 1) for k, v in notas.items()}
    geral = round(sum(notas.values()) / len(notas), 1)
    pior = min(notas, key=notas.get)
    dicas = {
        "cor": "paleta distante do alvo: ajuste cores de luz e materiais; LUT so no fim",
        "luz": "claro/escuro distribuido diferente: ajuste intensidade, exposicao e nevoa",
        "contraste": "contraste diferente: reveja luz-chave, sombras e tone mapping",
        "detalhe": "quantidade de detalhe diferente: reveja densidade de objetos, texturas e desfoque",
    }
    medias = {
        "luminancia_render": round(float(la.mean()), 1),
        "luminancia_referencia": round(float(lb.mean()), 1),
    }
    return {"notas": notas, "geral": geral, "mais_baixa": pior, "dica": dicas[pior], "medias": medias}, ren, ref


def lado_a_lado(ren, ref, saida):
    folga = 8
    tela = Image.new("RGB", (ren.width + ref.width + folga, max(ren.height, ref.height)), (24, 24, 24))
    tela.paste(ren, (0, 0))
    tela.paste(ref, (ren.width + folga, 0))
    tela.save(saida)


def main():
    p = argparse.ArgumentParser(description="Nota de um render contra uma referencia (0 a 100).")
    p.add_argument("--render", required=True, help="captura do jogo")
    p.add_argument("--referencia", required=True, help="imagem-alvo")
    p.add_argument("--lado-a-lado", dest="lado", help="salva render (esquerda) e referencia (direita)")
    args = p.parse_args()
    try:
        resultado, ren, ref = comparar(args.render, args.referencia)
    except (FileNotFoundError, OSError) as erro:
        print(f"erro ao abrir imagem: {erro}", file=sys.stderr)
        return 2
    if args.lado:
        lado_a_lado(ren, ref, args.lado)
        resultado["lado_a_lado"] = args.lado
    print(json.dumps(resultado, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
