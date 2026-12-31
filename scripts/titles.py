#!/usr/bin/env python3
"""Sarlavha tanlovchi: data/titles.json dan, oxirgi ishlatilganlarni takrorlamasdan.

  python3 scripts/titles.py party --name Grimm
  python3 scripts/titles.py race --n 15 --colors "🔴 vs 🟢 vs ⚪ vs 🩵"
  python3 scripts/titles.py compilation --n 2
"""
import argparse, json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BANK = json.load(open(os.path.join(ROOT, "data/titles.json"), encoding="utf-8"))
PUB = json.load(open(os.path.join(ROOT, "data/published.json"), encoding="utf-8"))


def used_titles():
    out = []
    for ch in ("sprunki_core", "hopnova"):
        c = PUB.get(ch, {})
        out += [v.get("title", "") for v in c.get("videos", [])]
        out += [v.get("title", "") for v in c.get("ready_videos", [])]
    return out


def skeleton(t: str) -> str:
    """Raqam/ism/ranglarni olib tashlab, shablon 'skeletini' qaytaradi."""
    t = re.sub(r"#shorts", "", t)
    t = re.sub(r"#?\d+", "", t)
    t = re.sub(r"[^A-Za-z ]", "", t)
    return " ".join(w for w in t.lower().split() if len(w) > 2)


def pick(kind: str, name: str = "", n: int = 0, colors: str = "") -> str:
    templates = BANK[kind]
    recent = [skeleton(t) for t in used_titles()]
    names = {m.lower() for m in ["coree", "zappi", "moxi", "leafy", "bloop", "rexo", "tiko", "pluma", "nova", "grimm", "mintz", "bongo", "saxo", "uku", "barky", "brie"]}

    def sk(t):
        return " ".join(w for w in skeleton(re.sub(r"\{\w+\}", "", t)).split() if w not in names)

    def last_use(t):
        s = sk(t)
        for i in range(len(recent) - 1, -1, -1):
            if " ".join(w for w in recent[i].split() if w not in names) == s:
                return i
        return -1

    best = min(templates, key=last_use)  # eng uzoq vaqt ishlatilmagan shablon
    title = best.replace("{Name}", name).replace("{N}", str(n)).replace("{colors}", colors)
    return title


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("kind")
    ap.add_argument("--name", default="")
    ap.add_argument("--n", type=int, default=0)
    ap.add_argument("--colors", default="")
    a = ap.parse_args()
    t = pick(a.kind, a.name, a.n, a.colors)
    if a.kind not in ("race", "compilation"):
        t += " #shorts"
    print(t)
