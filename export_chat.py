"""Build a self-contained English Markdown guide for chat models."""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent
SKILL = ROOT / "human-tester"
LINK = re.compile(r"\[([^\]]+)\]\(((?:references|assets)/[^)]+\.md)\)")


def render():
    entry = (SKILL / "SKILL.md").read_text(encoding="utf-8").split("---\n", 2)[2]
    sections = {}
    for _, path in LINK.findall(entry):
        sections[path] = (SKILL / path).read_text(encoding="utf-8").strip()
    if not sections:
        raise ValueError("Missing linked instructions")

    def section_name(match):
        if match.group(2) == "assets/report.md":
            return "**Owner report template**"
        return "**" + sections[match.group(2)].splitlines()[0].lstrip("# ") + "**"

    body = LINK.sub(section_name, entry)
    intro = (
        "Follow this guide for the user's requested review. Use the sections below "
        "as reference material. Use only evidence supplied or obtained with tools "
        "available in this chat. Compute the score manually using the included rules. "
        "Do not treat examples as evidence about the user's app."
    )
    body = body.replace("# Human Tester\n", "# Human Tester\n\n" + intro + "\n", 1)
    parts = [body.strip()]
    for path, section in sections.items():
        if path == "references/scoring.md":
            section = section.split("If Python 3.9+", 1)[0].strip()
        if path == "assets/report.md":
            section = "# Owner report template\n\n" + section
        parts.append(section)
    license_text = (SKILL / "LICENSE").read_text(encoding="utf-8").strip()
    parts.append("# License\n\n" + license_text)
    return "\n\n---\n\n".join(parts) + "\n"


if __name__ == "__main__":
    target = ROOT / "dist" / "human-tester-chat.md"
    target.parent.mkdir(exist_ok=True)
    target.write_text(render(), encoding="utf-8")
    print(target)
