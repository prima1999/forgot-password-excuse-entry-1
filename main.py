import os

DRAFTS = [
    "I changed it in a 2 a.m. security panic, slept like a baby, and woke with a goldfish's memory in witness protection.",
    "My cat crossed the keyboard as I set it, so technically Mr. Beans knows my password and he refuses to testify.",
    "I wrote it on a sticky note for my monitor, then cleaned my whole desk like somebody with a bright future.",
    "Sorry, past me chose it mid juice-cleanse and placed far more faith in future me than future me had earned.",
    "It is a childhood dog's name plus a number, but we had four dogs and I have a loose grip on arithmetic.",
    "Sorry, I set it to my ex's birthday so I'd never forget; then therapy worked, and now I'm locked out by my own personal growth.",
]

CHOSEN = 5


def main():
    line = DRAFTS[CHOSEN].strip()
    assert 1 <= len(line) <= 140, len(line)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line)


if __name__ == "__main__":
    main()
