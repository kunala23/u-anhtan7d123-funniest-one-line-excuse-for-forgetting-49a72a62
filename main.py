import os
import stat
from pathlib import Path

EXCUSE = (
    "Sorry, I read your text, composed a brilliant reply in my head, "
    "and my brain marked it sent - it is still sitting in drafts up there."
)


def main() -> None:
    assert 1 <= len(EXCUSE) <= 200, len(EXCUSE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    for child in out_dir.iterdir():
        if child.is_file():
            child.unlink()
    target = out_dir / "entry.txt"
    target.write_text(EXCUSE, encoding="utf-8")
    os.chmod(target, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
