"""Render the TikZ route map as the README's small PNG export."""
from __future__ import annotations

import os
from pathlib import Path
import shutil
import subprocess
import tempfile

import pymupdf


FIGURES = Path(__file__).resolve().parent
TECTONIC = os.environ.get("TECTONIC") or shutil.which("tectonic")
if not TECTONIC:
    raise SystemExit("Set TECTONIC or put tectonic on PATH.")

with tempfile.TemporaryDirectory(prefix="linear-ceiling-route-map-") as temp_name:
    temp = Path(temp_name)
    (temp / "route-map.tex").write_bytes((FIGURES / "route-map.tex").read_bytes())
    (temp / "main.tex").write_text(
        r"""\documentclass[tikz,border=6pt]{standalone}
\usepackage{amsmath}
\usetikzlibrary{backgrounds}
\begin{document}
\input{route-map.tex}
\end{document}
""",
        encoding="utf-8",
    )
    output = temp / "out"
    output.mkdir()
    env = os.environ.copy()
    env.setdefault("SOURCE_DATE_EPOCH", "1795132800")
    subprocess.run(
        [TECTONIC, "-X", "compile", "main.tex", "--keep-logs", "--outdir", str(output)],
        cwd=temp,
        env=env,
        check=True,
    )
    document = pymupdf.open(output / "main.pdf")
    page = document[0]
    scale = 1400 / page.rect.width
    page.get_pixmap(matrix=pymupdf.Matrix(scale, scale), alpha=False).save(FIGURES / "route-map.png")
    document.close()
