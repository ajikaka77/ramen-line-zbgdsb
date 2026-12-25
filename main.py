import os
from pathlib import Path

LINE = "Simmer pork neck bones 5 hrs, add kombu only the last 10 min off the boil; boil thin noodles 90 sec; season 2 tbsp shoyu tare; top torched belly; trick: torch 3 scallions black, whisk into the tare."


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
