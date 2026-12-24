"""Makes the downloads and the daily report's paste version from the skills.

    python3 scripts/build.py           write them
    python3 scripts/build.py --check   fail if any is out of date

paste/one-do-a-day.txt is a shorter version kept by hand.
"""
import io
import pathlib
import re
import sys
import zipfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
PASTE = {
    "daily-report": "You write my daily report. Follow these instructions. "
    "If I haven't given you my settings, start with the set-up questions.\n\n",
}


def make_zip(skill: pathlib.Path) -> bytes:
    out = io.BytesIO()
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as archive:
        for path in sorted(p for p in skill.rglob("*") if p.is_file()):
            # A fixed date keeps the zip the same until the skill changes.
            info = zipfile.ZipInfo(f"{skill.name}/{path.relative_to(skill).as_posix()}", (2027, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            archive.writestr(info, path.read_bytes())
    return out.getvalue()


def contents(data: bytes) -> dict:
    with zipfile.ZipFile(io.BytesIO(data)) as archive:
        return {name: archive.read(name) for name in archive.namelist()}


def main() -> int:
    check = "--check" in sys.argv
    problems = []
    for manifest in sorted(ROOT.glob("plugins/*/skills/*/SKILL.md")):
        skill, text = manifest.parent, manifest.read_text("utf-8")
        front = re.match(r"---\nname: (\S+)\ndescription: (.+)\n---\n", text)
        if not front or front[1] != skill.name:
            problems.append(f"{skill.name}: the name in SKILL.md must match its folder")
            continue
        if len(front[2]) > 1024 or re.search("[<>]", front[2]):
            problems.append(f"{skill.name}: description is too long or has angle brackets")

        target, data = ROOT / f"downloads/{skill.name}.zip", make_zip(skill)
        if not check:
            target.write_bytes(data)
        elif not target.exists() or contents(target.read_bytes()) != contents(data):
            problems.append(f"{target.name} is out of date: run python3 scripts/build.py")

        paste = ROOT / f"paste/{skill.name}.txt"
        if skill.name in PASTE:
            wanted = PASTE[skill.name] + text[front.end():].lstrip()
            if not check:
                paste.write_text(wanted, "utf-8", newline="\n")
            elif not paste.exists() or paste.read_text("utf-8") != wanted:
                problems.append(f"{paste.name} is out of date: run python3 scripts/build.py")
        elif not paste.exists():
            problems.append(f"{skill.name} has no paste version")
    print("\n".join(problems) or "All skills are in order.")
    return bool(problems)


if __name__ == "__main__":
    sys.exit(main())
