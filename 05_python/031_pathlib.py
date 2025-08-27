# py: use pathlib to create directories, list files, and join/manipulate paths

from pathlib import Path


def main():
    base = Path("example_031_dir")

    # Create a directory
    base.mkdir(exist_ok=True)
    print("Created directory:", base.resolve())

    # Create some files
    for i in range(3):
        file = base / f"file{i}.txt"
        file.write_text(f"This is file {i}\n", encoding="utf-8")

    # List files
    print("\nListing files in directory:")
    for f in base.iterdir():
        print("-", f.name)

    # Glob for .txt files
    print("\nGlob for .txt files:")
    for f in base.glob("*.txt"):
        print("-", f)

    # Path manipulation
    file_path = base / "file0.txt"
    print("\nPath parts:")
    print("Parent:", file_path.parent)
    print("Name:", file_path.name)
    print("Stem:", file_path.stem)
    print("Suffix:", file_path.suffix)

    # Cleanup (optional)
    for f in base.iterdir():
        f.unlink()
    base.rmdir()
    print("\nCleaned up.")


if __name__ == "__main__":
    main()

