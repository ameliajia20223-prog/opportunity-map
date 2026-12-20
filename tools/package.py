"""Build the local WorkBuddy import from the portable skill. Python 3.9+."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
NAME = "opportunity-map"
VERSION = "1.0.1"
ENTRY = f"{NAME}/SKILL.md"
SOURCE = ROOT / "skills" / ENTRY
DEST = ROOT / "dist" / f"{NAME}-workbuddy-v{VERSION}.zip"


def packaged_skill():
    source = SOURCE.read_text(encoding="utf-8")
    header, body = source.split("\n---\n", 1)
    if not header.startswith(f"---\nname: {NAME}\ndescription: ") or not body.strip():
        raise ValueError("Check the source name, description and Markdown body.")
    extras = f"""display_name: 机会地图 · GOD 复盘
display_name_en: Opportunity Map
description_zh: 陪你从一件熟悉的事出发，重看习以为常的判断，找到商家能创造的价值。
description_en: Explore business opportunities by rethinking assumptions in a familiar situation, one choice at a time.
examples_zh:
  - 用机会地图陪我复盘一家社区修鞋店，一步一步来。
  - 继续刚才的 GOD 复盘，看看这个翻转需要哪些条件。
  - 把刚才的讨论整理成一页商业机会提案。
examples_en:
  - Walk me through an Opportunity Map for a local shoe repair shop.
  - Continue our review and explore what would make this reversal possible.
  - Summarize the opportunity we just explored in a one-page proposal.
version: "{VERSION}"
author: "ameliajia20223-prog"
"""
    return (header + "\n" + extras + "---\n" + body).encode("utf-8")


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Validate the existing ZIP without writing.")
    args = parser.parse_args()
    document = packaged_skill()
    if not args.check:
        DEST.parent.mkdir(exist_ok=True)
        entry = ZipInfo(ENTRY, date_time=(2026, 1, 1, 0, 0, 0))
        entry.create_system = 3
        entry.external_attr = 0o100644 << 16
        with ZipFile(DEST, "w") as out:
            out.writestr(entry, document, compress_type=ZIP_DEFLATED)
    with ZipFile(DEST) as archive:
        if archive.namelist() != [ENTRY] or archive.testzip() or archive.read(ENTRY) != document:
            raise SystemExit("WorkBuddy package out of sync. Run python3 tools/package.py.")
    print(sha256(DEST.read_bytes()).hexdigest(), DEST.name)


if __name__ == "__main__":
    main()
