import os


def main():
    text = "I can't hold on; I'm at 1% and your last app was a 47-minute video about saving battery."

    # Assert text constraints
    assert 1 <= len(text) <= 140, f"text length {len(text)} out of [1,140]"
    assert text.strip(), "text must not be whitespace-only"

    # Try /output first; fall back to ./output
    for path in ("/output/entry.txt", "./output/entry.txt"):
        try:
            d = os.path.dirname(path)
            os.makedirs(d, exist_ok=True)
            with open(path, "w") as fh:
                fh.write(text + "\n")
            print(f"Wrote to {path}")
            return
        except OSError:
            continue

    raise RuntimeError("could not write to /output or ./output")


if __name__ == "__main__":
    main()
