ENTRY = """Late, Explained turns being late to work into a boss-ready excuse in one tap.
- Pick how late you are and how scary your boss is
- Get a polished line: "I arrived at 8:59, but my dignity needed a moment to find parking."
- Tune the tone from sheepish to shameless, save favourites, and copy instantly
Download Late, Explained—arrive late, never speechless."""

def main() -> None:
    from pathlib import Path

    output = Path("/output/entry.txt")
    try:
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(ENTRY, encoding="utf-8")
    except OSError:
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()
