#!/usr/bin/env python3
"""Archive an existing playable before a new one is written over it."""
from __future__ import annotations

import shutil
import sys
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

TZ = ZoneInfo("Africa/Windhoek")


def archive_if_exists(dest_path: Path) -> Path | None:
    """If dest_path exists, move it to dest_path.parent/archive/<stem>-<mtime>.mp4 and return that path."""
    dest_path = Path(dest_path)
    if not dest_path.exists():
        print(f"archive_if_exists: no-op (missing) {dest_path}", flush=True)
        return None

    mtime = datetime.fromtimestamp(dest_path.stat().st_mtime, TZ)
    stamp = mtime.strftime("%Y%m%d-%H%M%S")
    archive_dir = dest_path.parent / "archive"
    archive_dir.mkdir(parents=True, exist_ok=True)
    archived = archive_dir / f"{dest_path.stem}-{stamp}.mp4"
    if archived.exists():
        n = 2
        while True:
            candidate = archive_dir / f"{dest_path.stem}-{stamp}-{n}.mp4"
            if not candidate.exists():
                archived = candidate
                break
            n += 1
    shutil.move(str(dest_path), str(archived))
    print(f"archived {dest_path} -> {archived}", flush=True)
    return archived


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("usage: archive_playable.py <dest_path>", file=sys.stderr)
        raise SystemExit(2)
    archive_if_exists(Path(sys.argv[1]))
