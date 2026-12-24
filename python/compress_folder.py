"""Shrink every PDF of a folder below a size limit, for example the 5 MB limit of an upload form.

    export RAPIDAPI_KEY=...
    python compress_folder.py scans/ 5000        # target size in KB, results go to scans/small/

Files that are already small enough are skipped and cost no request.
"""
import base64
import os
import sys
from pathlib import Path

import requests

HOST = "pdf-compressor-target-file-size-sharp-text.p.rapidapi.com"
HEADERS = {"x-rapidapi-host": HOST, "x-rapidapi-key": os.environ["RAPIDAPI_KEY"]}


def main(folder, target_kb):
    out = Path(folder) / "small"
    out.mkdir(exist_ok=True)
    for p in sorted(Path(folder).glob("*.pdf")):
        size = p.stat().st_size
        if size <= target_kb * 1024:
            print(f"{p.name}: already {size // 1024:,} KB, skipped")
            continue
        r = requests.post(f"https://{HOST}/pdf-compress", headers=HEADERS, data={"target_kb": target_kb}, timeout=170,
                          files={"file": (p.name, p.read_bytes(), "application/pdf")})
        if r.status_code != 200:
            print(f"{p.name}: HTTP {r.status_code} {r.text[:200]}")
            continue
        d = r.json()
        (out / p.name).write_bytes(base64.b64decode(d["pdf"].split(",", 1)[1]))
        note = "" if d.get("reached_target", True) else "  (target not reached, this is the smallest version)"
        print(f"{p.name}: {d['original_size'] // 1024:,} KB -> {d['size'] // 1024:,} KB, {d['saved_percent']}% smaller{note}")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], int(sys.argv[2]))
