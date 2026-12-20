"""Gera os loops de vídeo do site a partir dos originais (trechos escolhidos por cena)."""
import subprocess, sys, os

FF = r"C:\Users\Kaua Duarte\AppData\Local\Programs\Python\Python312\Lib\site-packages\imageio_ffmpeg\binaries\ffmpeg-win-x86_64-v9.0.2.exe"
SRC = r"C:\Users\Kaua Duarte\Desktop\Mana site"
OUT = os.path.join(SRC, "videos")
PAD = 0.15  # afasta das bordas do corte

def seg(f, a, b):
    return (f, a + PAD, b - PAD)

# formatos: (largura, altura)
H = (1920, 1080)
M = (1080, 1920)
C = (720, 1080)  # card 2:3

JOBS = {
    "hero-desktop": (H, [seg("IMG_8932", 3.5, 5.7), seg("IMG_8932", 52.0, 53.5), seg("IMG_8932", 42.0, 44.0),
                         seg("IMG_8932", 25.2, 27.2), seg("IMG_8932", 57.5, 58.5), seg("IMG_8932", 50.5, 52.0),
                         seg("IMG_8932", 1.8, 3.5)], 22),
    "hero-mobile":  (M, [seg("IMG_8932", 3.5, 5.7), seg("IMG_8932", 52.0, 53.5), seg("IMG_8932", 42.0, 44.0),
                         seg("IMG_8932", 25.2, 27.2), seg("IMG_8932", 57.5, 58.5), seg("IMG_8932", 50.5, 52.0),
                         seg("IMG_8932", 1.8, 3.5)], 23),
    "fundo-desktop": (H, [seg("IMG_8930", 34.8, 40.5), seg("IMG_8930", 42.8, 44.3), seg("IMG_8930", 44.3, 48.4),
                          seg("IMG_8930", 58.9, 61.2)], 22),
    "fundo-mobile":  (M, [seg("IMG_3006", 8.6, 15.6), seg("IMG_3006", 19.4, 23.7)], 23),
    "terra-desktop": ((1280, 720), [seg("IMG_6951", 36.5, 38.5), seg("IMG_6951", 32.0, 35.0), seg("IMG_6951", 43.0, 46.0),
                                    seg("IMG_6951", 50.0, 52.5), seg("IMG_6951", 58.5, 59.6)], 20),
    "terra-mobile":  ((720, 1280), [seg("IMG_6951", 36.5, 38.5), seg("IMG_6951", 43.0, 46.0),
                                   seg("IMG_6951", 50.0, 52.5), seg("IMG_6951", 58.5, 59.6)], 20),
    "card-barco":    (C, [seg("IMG_8932", 52.0, 53.5), seg("IMG_8932", 25.2, 27.2), seg("IMG_8932", 50.5, 52.0),
                          seg("IMG_8932", 57.5, 58.5)], 22),
    "card-cilindro": (C, [seg("IMG_8930", 44.3, 48.4), seg("IMG_8930", 58.9, 61.2), seg("IMG_8930", 42.8, 44.3)], 22),
    "card-snorkel":  (C, [seg("IMG_3006", 8.6, 15.6)], 22),
    "card-bugre":    (C, [seg("IMG_6287", 6.0, 7.0), seg("IMG_6287", 1.0, 2.0), seg("IMG_6287", 27.0, 29.0),
                          seg("IMG_6287", 21.0, 23.0)], 22),
    "card-arubinha": (C, [seg("IMG_6287", 17.0, 19.0), seg("IMG_6287", 29.0, 31.0), seg("IMG_6287", 37.0, 39.5),
                          seg("IMG_6287", 34.0, 36.0)], 22),
    "card-quadri":   (C, [seg("IMG_3719", 14.4, 15.9), seg("IMG_3719", 17.5, 18.8), seg("IMG_3719", 44.1, 48.1)], 22),
    "card-paramotor": (C, [seg("IMG_4649.MOV", 15.0, 16.05), seg("IMG_4649.MOV", 25.0, 27.4),
                           seg("IMG_4649.MOV", 13.4, 15.0), seg("IMG_4649.MOV", 23.6, 25.0)], 22),
    "loja":          ((1080, 1080), [seg("IMG_8930", 3.6, 5.9)], 22),
}

PINGPONG = {"loja"}

# Teto de bitrate (equilíbrio entre nitidez e tempo de carregamento no 4G)
def teto(name):
    if name.endswith("-desktop") and name.split("-")[0] in ("hero", "fundo"): return "5500k"
    if name.endswith("-mobile") and name.split("-")[0] in ("hero", "fundo"): return "3800k"
    if name.startswith("terra"): return "3000k"
    if name.startswith("card") or name == "loja": return "2200k"
    return None

def run(name, size, segs, crf):
    w, h = size
    args = [FF, "-hide_banner", "-loglevel", "error", "-y"]
    for f, a, b in segs:
        args += ["-ss", f"{a:.2f}", "-t", f"{b - a:.2f}", "-i", os.path.join(SRC, f if "." in f else f + ".MP4")]
    chains = []
    for i in range(len(segs)):
        chains.append(
            f"[{i}:v:0]fps=24,scale={w}:{h}:force_original_aspect_ratio=increase:flags=lanczos,"
            f"crop={w}:{h},setsar=1,format=yuv420p[v{i}]"
        )
    joined = "".join(f"[v{i}]" for i in range(len(segs)))
    chains.append(f"{joined}concat=n={len(segs)}:v=1:a=0[cat]")
    last = "cat"
    if name in PINGPONG:
        chains.append("[cat]split[f][r0];[r0]reverse[r];[f][r]concat=n=2:v=1:a=0[pp]")
        last = "pp"
    args += ["-filter_complex", ";".join(chains), "-map", f"[{last}]", "-an",
             "-c:v", "libx264", "-preset", "slow", "-crf", str(crf), "-profile:v", "high", "-tune", "film", "-aq-mode", "3",
             *(["-maxrate", teto(name), "-bufsize", str(int(teto(name)[:-1]) * 2) + "k"] if teto(name) else []),
             "-pix_fmt", "yuv420p", "-movflags", "+faststart", os.path.join(OUT, name + ".mp4")]
    subprocess.run(args, check=True)
    # poster (primeiro quadro)
    subprocess.run([FF, "-hide_banner", "-loglevel", "error", "-y", "-i", os.path.join(OUT, name + ".mp4"),
                    "-frames:v", "1", "-q:v", "2", os.path.join(OUT, name + ".jpg")], check=True)
    mb = os.path.getsize(os.path.join(OUT, name + ".mp4")) / 1e6
    print(f"{name}: {mb:.2f} MB", flush=True)

only = sys.argv[1:]
for name, (size, segs, crf) in JOBS.items():
    if only and name not in only:
        continue
    run(name, size, segs, crf)
