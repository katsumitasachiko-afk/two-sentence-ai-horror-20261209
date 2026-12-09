from pathlib import Path
import re


def main():
    repo_dir = Path(__file__).resolve().parent
    story = (repo_dir / "horror.txt").read_text(encoding="utf-8")
    if story.endswith("\n"):
        story = story[:-1]

    sentence_count = len(re.findall(r"[.!?]", story))
    if sentence_count != 2:
        raise ValueError(
            f"expected exactly 2 sentence-ending marks (. ! ?), found {sentence_count}"
        )

    character_count = len(story)
    if not 1 <= character_count <= 280:
        raise ValueError(
            f"story must contain 1–280 characters, found {character_count}"
        )

    output_path = Path("/output") / "entry.txt"
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(story, encoding="utf-8")


if __name__ == "__main__":
    main()
