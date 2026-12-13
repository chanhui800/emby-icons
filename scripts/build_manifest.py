#!/usr/bin/env python3
"""Rebuild icons.json from image files in icons/."""

from __future__ import annotations

import json
from pathlib import Path
from urllib.parse import quote

REPO_OWNER = "chanhui800"
REPO_NAME = "emby-icons"
BRANCH = "main"
PACK_NAME = "自建 Emby 图标包"
PACK_DESCRIPTION = "个人自建 Emby 服专用图标包，支持 Meridian、Fileball 等客户端通过 HTTPS 链接直接导入与刷新。"

ALLOWED_EXTS = {".png", ".webp", ".jpg", ".jpeg"}


def main() -> None:
    root = Path(__file__).resolve().parent.parent
    icons_dir = root / "icons"
    entries = []
    for path in sorted(icons_dir.iterdir(), key=lambda p: p.name.lower()):
        if not path.is_file() or path.suffix.lower() not in ALLOWED_EXTS:
            continue
        encoded = quote(path.name)
        entries.append(
            {
                "name": path.stem,
                "url": f"https://raw.githubusercontent.com/{REPO_OWNER}/{REPO_NAME}/{BRANCH}/icons/{encoded}",
            }
        )

    payload = {
        "name": PACK_NAME,
        "description": PACK_DESCRIPTION,
        "icons": entries,
    }
    (root / "icons.json").write_text(
        json.dumps(payload, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    print(f"Wrote {len(entries)} icon(s) to icons.json")


if __name__ == "__main__":
    main()
