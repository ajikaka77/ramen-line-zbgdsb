"""Generate the one-line ramen recipe entry for the make.fun competition."""

import os
from pathlib import Path

LINE = "Simmer pork neck bones 5 hrs, add kombu only the last 10 min off the boil; boil thin noodles 90 sec; season 2 tbsp shoyu tare; top torched belly; trick: torch 3 scallions black, whisk into the tare."


def main() -> None:
    assert isinstance(LINE, str) and LINE
    assert "\n" not in LINE and "\r" not in LINE
    assert 1 <= len(LINE) <= 200

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"

    data = LINE.encode("utf-8")
    tmp_path = out_path.with_suffix(".txt.tmp")
    tmp_path.write_bytes(data)
    os.replace(tmp_path, out_path)


if __name__ == "__main__":
    main()
