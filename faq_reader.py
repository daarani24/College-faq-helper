from pathlib import Path


def read_faq(path):
    """Read '## ' sections from a Markdown FAQ file into title/text dicts."""
    sections = []
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        if line.startswith("## "):
            sections.append({"title": line[3:].strip(), "text": ""})
        elif sections and line.strip():
            old = sections[-1]["text"]
            sections[-1]["text"] = (old + " " + line.strip()).strip()
    return sections


if __name__ == "__main__":
    faq_path = Path(__file__).resolve().parent / "data" / "faq.md"
    sections = read_faq(faq_path)

    for number, section in enumerate(sections, start=1):
        print(number, section["title"])

    if sections:
        print()
        print("First answer:", sections[0]["text"])
