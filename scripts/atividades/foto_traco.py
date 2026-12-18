#!/usr/bin/env python3
"""Desenhos de linha para pintar tirados das FOTOS do acervo (bichos e plantas com forma natural).

Recorta o bicho ou a planta da foto (rembg, modelo isnet-general-use), desenha o contorno com traço
firme e os detalhes de dentro (olho, focinho, pelo, manchas) com traço fino. Grava
scripts/atividades/tracos/<palavra>.png, que gerar_caderno.py usa no lugar do contorno da imagem.
Os PNG ficam no repositório: só é preciso rodar de novo para trocar uma foto.

Uso:  pip install rembg onnxruntime opencv-python-headless
      python3 scripts/atividades/foto_traco.py [palavra ...]
"""
import os, sys
import cv2
import numpy as np
from PIL import Image

RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
IMG = os.path.join(RAIZ, "static", "atividades", "img")
TRACOS = os.path.join(RAIZ, "scripts", "atividades", "tracos")

# Só os que ficaram bons: nas fotos de plantas (urucum, cará, algodão, feijão, pequi) o recorte não
# sai limpo, e elas continuam com o desenho de linha em SVG.
# palavra: (foto em static/atividades/img/, limiar dos detalhes: mais negativo = menos detalhe)
FOTOS = {
    "txini": ("txini.jpg", -2.0),
    "kotyoi": ("kotyoi.jpg", -1.5),
    "hawaretse": ("hawaretse.jpg", -2.0),
    "oli": ("oli.jpg", -1.5),
}


def traco(src, dst, limiar, tam=900, minimo=40):
    from rembg import remove, new_session
    sess = traco.sess = getattr(traco, "sess", None) or new_session("isnet-general-use")
    im = Image.open(src).convert("RGB")
    m = np.array(remove(im, session=sess, only_mask=True))
    a = np.array(im)
    n, lab, st, _ = cv2.connectedComponentsWithStats((m > 128).astype(np.uint8), 8)
    maior = 1 + np.argmax(st[1:, cv2.CC_STAT_AREA])
    m = ((lab == maior) * 255).astype(np.uint8)
    ys, xs = np.where(m > 128)
    y0, y1, x0, x1 = max(ys.min() - 12, 0), ys.max() + 12, max(xs.min() - 12, 0), xs.max() + 12
    a, m = a[y0:y1, x0:x1], m[y0:y1, x0:x1]
    h, w = m.shape
    k = tam * 0.86 / max(h, w)
    W, H = int(w * k), int(h * k)
    a = cv2.resize(a, (W, H), interpolation=cv2.INTER_CUBIC)
    m = (cv2.GaussianBlur(cv2.resize(m, (W, H)), (0, 0), 3) > 128).astype(np.uint8)
    # detalhes: imagem simplificada + diferença de gaussianas (XDoG)
    g = cv2.cvtColor(cv2.pyrMeanShiftFiltering(a, 10, 25), cv2.COLOR_RGB2GRAY).astype(np.float32)
    d = cv2.GaussianBlur(g, (0, 0), 1.4) - 0.98 * cv2.GaussianBlur(g, (0, 0), 1.4 * 1.6)
    linhas = (d < limiar).astype(np.uint8) * cv2.erode(m, np.ones((9, 9), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(linhas, 8)
    ok = np.isin(lab, [i for i in range(1, n) if st[i, cv2.CC_STAT_AREA] >= minimo])
    tela = np.full((tam, tam), 255, np.uint8)
    oy, ox = (tam - H) // 2, (tam - W) // 2
    sub = tela[oy:oy + H, ox:ox + W]
    sub[ok] = 0
    cs, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    cv2.drawContours(sub, [cv2.approxPolyDP(c, 1.2, True) for c in cs], -1, 0, 5, lineType=cv2.LINE_AA)
    Image.fromarray(tela).save(dst)


if __name__ == "__main__":
    for p in sys.argv[1:] or FOTOS:
        foto, limiar = FOTOS[p]
        traco(os.path.join(IMG, foto), os.path.join(TRACOS, p + ".png"), limiar)
        print("ok", p)
