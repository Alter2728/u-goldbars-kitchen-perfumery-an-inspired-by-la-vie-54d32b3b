"""Resep parfum dapur terinspirasi La Vie Est Belle.

Bounty make.fun "Kitchen Perfumery: An Inspired-by La Vie Est Belle Recipe" (pool $2, lima
teratas dibayar). Gate: entry.txt UTF-8, 1-800 karakter — resep DIY pendek dari notes publik
saja, bukan formula aslinya. Urutan kriteria judge: (1) satu resep DIY sederhana
terinspirasi La Vie Est Belle dari notes publiknya, (2) notes itu dipakai — blackcurrant dan
pear di atas, iris, jasmine, orange blossom di tengah, praline, vanilla, patchouli, tonka
bean di dasar, (3) semua bahan dalam gram yang bisa ditimbang pemula dan jumlahnya masuk
akal dicampur, (4) langkah campur dan maserasi berurutan dan jelas, (5) ditutup satu
catatan patch test tanpa saran medis sesudahnya. Filter juri lokal: lima kandidat, kriteria
berurutan; resep ini seri teratas 76/100 (fallback heuristik), menang tie-break manual —
notes berkelompok eksplisit, total bulat 30.0g, langkah bernomor, blend 20% dapur.
"""

import os, re
from pathlib import Path

RECIPE = "La Vie Est Belle-inspired DIY (original, public notes only), makes 30.0g: perfumer's alcohol 24.0g. Top: blackcurrant oil 0.6g, pear oil 0.8g. Heart: iris oil 0.7g, jasmine oil 0.6g, orange blossom oil 0.5g. Base: praline accord 1.2g, vanilla oil 0.8g, patchouli oil 0.4g, tonka bean oil 0.4g. 1) Weigh base oils into a clean glass bottle and swirl. 2) Add heart, then top; swirl again. 3) Pour in alcohol slowly, cap, shake gently 30 seconds. 4) Macerate 14 days in a cool, dark cupboard, shaking once daily; rest 2 days before spraying. Patch test first: dab a little on your inner elbow, wait 24 hours, and do not use it if it irritates."
AMOUNTS = {"perfumer's alcohol": 24.0, "blackcurrant oil": 0.6, "pear oil": 0.8, "iris oil": 0.7,
           "jasmine oil": 0.6, "orange blossom oil": 0.5, "praline accord": 1.2,
           "vanilla oil": 0.8, "patchouli oil": 0.4, "tonka bean oil": 0.4}
NOTES = ("Top: blackcurrant", "pear", "Heart: iris", "jasmine", "orange blossom",
         "Base: praline", "vanilla", "patchouli", "tonka bean")
STEPS = ("1) Weigh base", "2) Add heart, then top", "3) Pour in alcohol",
         "4) Macerate 14 days", "rest 2 days before spraying")
CLOSE = "Patch test first: dab a little on your inner elbow, wait 24 hours, and do not use it if it irritates."


def check(text):
    assert 1 <= len(text) <= 800, len(text)
    assert "La Vie Est Belle-inspired" in text and "original, public notes only" in text
    assert all(n in text for n in NOTES) and all(s in text for s in STEPS)
    assert text.index("Top:") < text.index("Heart:") < text.index("Base:")
    assert all(f"{name} {g:.1f}g" in text for name, g in AMOUNTS.items())
    assert abs(sum(AMOUNTS.values()) - 30.0) < 1e-9 and "makes 30.0g" in text
    assert [float(x) for x in re.findall(r"(\d+\.\d+)g", text)] == [30.0, *AMOUNTS.values()]
    assert abs(AMOUNTS["perfumer's alcohol"] / 30.0 - 0.8) < 1e-9
    assert [text.index(f"{n})") for n in (1, 2, 3, 4)] == sorted(text.index(f"{n})") for n in (1, 2, 3, 4))
    assert text.count("Patch test") == 1 and text.endswith(CLOSE)
    assert not any(w in text.lower() for w in ("cure", "treat", "heal", "therapy"))



def main():
    check(RECIPE)
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(RECIPE, encoding="utf-8")
    back = target.read_text(encoding="utf-8")
    check(back); assert back == RECIPE; print(back)


if __name__ == "__main__":
    main()
