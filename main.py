# One Line, One Excuse
# One funny sentence (max 200 chars) excusing a game studio's latest delay.
# Judge criteria in order: on-topic excuse, the joke lands (unexpected/specific), fresh (no stock polish/bugs lines), clean rhythm, studio-statement voice.

import os

ENTRY = 'We are delaying the launch because the final boss was tuned by an intern who has since been promoted to lead designer, and he refuses to make his own boss beatable.'


def write_entry(text, out_dir="/output"):
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


def main():
    write_entry(ENTRY)
    print(f"wrote entry.txt ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
