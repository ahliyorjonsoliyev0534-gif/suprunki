#!/usr/bin/env python3
"""Kompilyatsiya uchun ~54 ta sahnani (CREW_OUTRO=0) ketma-ket render qiladi, so'ng compile.sh bilan 16:9 video yig'adi.
Ishlatish: python3 scripts/compilation_scenes.py <N> <scratchpad> [--newyear]
Natija: <scratchpad>/ready/compilation_<N>.mp4 va <scratchpad>/comp<N>/ (sahnalar, muqova uchun)."""
import glob, os, random, subprocess, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
N, SP = sys.argv[1], sys.argv[2]
NY = "--newyear" in sys.argv
CREW = ["coree", "zappi", "moxi", "leafy", "bloop", "rexo", "tiko", "pluma", "nova", "grimm", "mintz", "bongo", "saxo", "uku", "barky", "brie"]
CAPS = [c for c in CREW if c not in ("saxo", "uku", "barky", "brie", "bongo")]
rnd = random.Random(int(N) * 7919)
party = rnd.sample(CREW, 16)
hero = rnd.sample(CREW, 15)
jobs = [["--style", "party", "--featured", c] for c in party] + [["--style", "hero", "--featured", c] for c in hero]
jobs += [["--style", "game", "--first", ",".join(rnd.sample(CREW, 7))] for _ in range(4)]
jobs += [["--style", "mix", "--first", ",".join(rnd.sample(CREW, 5))] for _ in range(4)]
jobs += [["--style", "band", "--first", ",".join(rnd.sample(CREW, 6))] for _ in range(3)]
jobs += [["--style", "shadow", "--featured", c] for c in rnd.sample(CREW, 4)]
jobs += [["--style", "odd", "--featured", c] for c in rnd.sample(CAPS, 8)]
if int(N) >= 5:
    # #5 dan: kuchsiz hero kamroq, yangi trend formatlar (sleepy, baby, dizzy, ...) qo'shiladi
    jobs = [j for j in jobs if j[1] != "hero"] + [["--style", "hero", "--featured", c] for c in hero[:8]]
    jobs += [["--style", m, "--first", ",".join(rnd.sample(CAPS, 8))] for m in ("sleepy", "baby", "dizzy", "upside", "sad", "happy", "tiny", "giant")]
# boshi kuchli bo'lsin: birinchi 3 ta party, qolgani aralash
head, rest = jobs[:3], jobs[3:]
rnd.shuffle(rest)
jobs = head + rest
out = os.path.join(SP, f"comp{N}")
os.makedirs(out, exist_ok=True)
done = len(glob.glob(out + "/2*/video.mp4"))
B = glob.glob("/opt/pw-browsers/chromium_headless_shell-*/chrome-headless-shell-linux64/chrome-headless-shell")[0]
env = dict(os.environ, REMOTION_BROWSER_EXECUTABLE=B, OUTPUT_DIR=out, CREW_OUTRO="0")
if NY:
    env["CREW_THEME"] = "newyear"
for i, j in enumerate(jobs[done:], start=done):
    r = subprocess.run(["npm", "run", "make", "--", "--format", "crew"] + j, cwd=ROOT, env=env, capture_output=True, text=True)
    print(i + 1, " ".join(j), "OK" if r.returncode == 0 else "FAIL", flush=True)
    for f in glob.glob(out + "/*/music.wav"):
        os.remove(f)
    try:
        os.remove(os.path.join(ROOT, "data/history.json"))
    except FileNotFoundError:
        pass
os.makedirs(os.path.join(SP, "ready"), exist_ok=True)
dst = os.path.join(SP, "ready", f"compilation_{N}.mp4")
subprocess.run(["bash", os.path.join(ROOT, "scripts/compile.sh"), out, dst], check=True)
print("COMPILED", dst, flush=True)
