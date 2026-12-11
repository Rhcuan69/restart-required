import os
from pathlib import Path

LINE = (
    "Restart required. Your options: now, in 10 minutes, or "
    "mid-screen-share with your boss — 'Later' just means I'll ask "
    "again, louder, while Q4_final_REAL_v7.xlsx sits unsaved since Tuesday."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
