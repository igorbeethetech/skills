"""Resume tempos de quadro e compara versões. Entrada: um número por linha (ms), ou CSV com --column.

  python frame_stats.py nova.txt [--base antiga.txt] [--target 60] [--skip 60] [--column frame_ms]

Mostra mediana, 2% piores e quantos quadros estouram a meta. --skip descarta o aquecimento.
Uma rodada só não prova diferença: repita em pares, alternando a ordem."""
import argparse, csv
import numpy as np
p = argparse.ArgumentParser(); p.add_argument("file"); p.add_argument("--base"); p.add_argument("--target", type=float, default=60); p.add_argument("--skip", type=int, default=60); p.add_argument("--column"); a = p.parse_args()
def load(f):
    v = [float(r[a.column]) for r in csv.DictReader(open(f))] if a.column else [float(x.split(",")[0]) for x in open(f) if x.strip() and x.strip()[0].isdigit()]
    if len(v) <= a.skip + 30: raise SystemExit(f"{f}: poucos quadros ({len(v)}); grave pelo menos {a.skip + 30}")
    return np.array(v[a.skip:])
def show(n, v):
    lim = 1000 / a.target; m, q = np.median(v), np.percentile(v, 98)
    print(f"{n}: {len(v)} quadros | mediana {m:.1f} ms ({1000 / m:.0f} fps) | 2% piores {q:.1f} ms | acima de {lim:.1f} ms: {(v > lim * 1.02).mean() * 100:.1f}% | pior {v.max():.0f} ms"); return m, q
r = show(a.file, load(a.file))
if a.base: b = show(a.base, load(a.base)); print(f"diferença: mediana {r[0] - b[0]:+.1f} ms, 2% piores {r[1] - b[1]:+.1f} ms")
