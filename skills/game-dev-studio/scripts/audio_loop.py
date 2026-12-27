"""Prepara áudio para o jogo com ffmpeg: corta silêncio das pontas, iguala o volume e, com --loop, fecha a emenda.

  python audio_loop.py musica.mp3 saida.ogg [--loop 3] [--lufs -16]

--loop N mistura os últimos N segundos com o começo, para repetir sem estalo. Sem --loop serve para efeitos."""
import argparse, subprocess, tempfile, os
p = argparse.ArgumentParser(); p.add_argument("src"); p.add_argument("out"); p.add_argument("--loop", type=float, default=0); p.add_argument("--lufs", type=float, default=-16); a = p.parse_args()
def ff(*x): subprocess.run(["ffmpeg", "-v", "error", "-y", *x], check=True)
def dur(f): return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f]))
with tempfile.TemporaryDirectory() as t:
    w = os.path.join(t, "a.wav"); cut = "silenceremove=start_periods=1:start_threshold=-50dB"
    ff("-i", a.src, "-af", f"{cut},areverse,{cut},areverse,loudnorm=I={a.lufs}:TP=-1.5:LRA=11", "-ar", "48000", w); d = dur(w)
    if a.loop:
        n = a.loop
        if d < 3 * n: raise SystemExit(f"curto demais ({d:.1f}s) para emenda de {n:g}s")
        x = os.path.join(t, "b.wav")   # corpo sem o começo, e o fim dissolvendo no começo: a última amostra encosta na primeira
        body = d - 2 * n
        ff("-i", w, "-filter_complex", f"[0]asplit=3[p][q][r];[p]atrim={n}:{n + body},asetpts=PTS-STARTPTS[m];"
           f"[q]atrim={n + body}:{d},asetpts=PTS-STARTPTS,afade=t=out:d={n}:curve=qsin[fim];[r]atrim=0:{n},asetpts=PTS-STARTPTS,afade=t=in:d={n}:curve=qsin[ini];"
           f"[fim][ini]amix=inputs=2:normalize=0[x];[m][x]concat=n=2:v=0:a=1", x); w = x
    enc = ["-c:a", "libvorbis", "-q:a", "5"] if a.out.endswith(".ogg") else []; ff("-i", w, *enc, a.out)
print(f"OK {a.out}: {dur(a.out):.2f}s" + (", em laço" if a.loop else ""))
