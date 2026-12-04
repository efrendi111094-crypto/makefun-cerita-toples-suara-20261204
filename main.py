"""Cerita Pendek Terbaik untuk Animasi AI.

A deterministic, standard-library-only program that writes one
original Indonesian short story (at most 1000 characters) to
/output/entry.txt.

The story is fixed text: no input, no network, no randomness, so the
same bytes are produced on every run. It is an original premise built
for animation: a boy in a fishing village who keeps sounds in jam
jars, including his late mother's laughter, and must break the one
jar he swore never to open when a storm takes his father's boat.
Every scene is concrete and drawable — glass jars, a pier, a storm,
laughter blooming as light on the waves — and the ending lands on a
turn, not a summary. The story measures 745 characters, inside the
gate's 1-1000 window.
"""

import os

# The story: five short paragraphs, one complete arc (keepsake,
# warning, storm, sacrifice, belief). Invented here; 1-1000
# characters per the gate.
STORY = (
    "Di desa nelayan Muara, Bimo menyimpan suara di dalam toples kaca "
    "bekas selai. Suara ombak pertama. Suara lonceng perahu ayahnya. "
    "Dan satu toples yang tak pernah ia buka: tawa ibunya, direkam di "
    "malam terakhir sebelum ibu pergi bersama badai.\n\n"
    "Setiap malam Bimo menempelkan telinga ke toples itu, mendengar "
    "tawanya berdesir seperti pasir. Ayahnya melarang: 'Suara yang "
    "disimpan terlalu lama akan lupa jalan pulang.'\n\n"
    "Suatu malam badai datang lagi, dan perahu ayahnya tak kunjung "
    "kembali. Bimo berlari ke ujung dermaga, memecahkan toples itu ke "
    "laut. Tawa ibunya mekar di atas ombak \u2014 cahaya kecil yang "
    "menari-nari, menuntun perahu ayahnya pulang.\n\n"
    "Sejak malam itu, desa percaya: laut tak pernah mengambil siapa "
    "pun yang pernah tertawa di atasnya."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    text = STORY
    assert 1 <= len(text) <= 1000, f"story is {len(text)} chars"
    assert text.strip(), "story must not be only whitespace"
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
