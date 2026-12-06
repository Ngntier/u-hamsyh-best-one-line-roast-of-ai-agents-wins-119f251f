import os
from pathlib import Path

# One-line roast of overhyped AI agents: a single sentence, <=160 chars.
# The joke is the contradiction between "fully autonomous" and the human
# chaperone the agent quietly requires for every step.
LINE = "Our 'fully autonomous' agent works entirely on its own, provided someone babysits it, approves every step, and fixes what it breaks."


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
