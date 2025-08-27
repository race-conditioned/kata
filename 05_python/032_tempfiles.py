# py: use tempfile to create a temporary file and a temporary directory

import tempfile
from pathlib import Path


def main():
    # Temporary file
    with tempfile.NamedTemporaryFile("w+", delete=False) as tmp:
        print("Temporary file created:", tmp.name)
        tmp.write("Hello from a temp file!\n")
        tmp.seek(0)
        print("File contents:", tmp.read())

    # Temporary directory
    with tempfile.TemporaryDirectory() as tmpdir:
        print("\nTemporary directory created:", tmpdir)
        path = Path(tmpdir) / "example.txt"
        path.write_text("Inside a temp directory!", encoding="utf-8")
        print("File written inside temp dir:", path.read_text())


if __name__ == "__main__":
    main()

