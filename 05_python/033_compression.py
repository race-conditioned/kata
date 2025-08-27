# py: compress and decompress files using gzip and zipfile

import gzip
import zipfile
from pathlib import Path


def gzip_example():
    text = b"Hello, gzip compression!\n" * 3
    gz_file = "example_033.txt.gz"

    # Write compressed
    with gzip.open(gz_file, "wb") as f:
        f.write(text)
    print("Wrote gzip file:", gz_file)

    # Read decompressed
    with gzip.open(gz_file, "rb") as f:
        content = f.read()
    print("Read from gzip:", content.decode("utf-8"))


def zipfile_example():
    zip_name = "example_033.zip"
    files = ["file1.txt", "file2.txt"]

    # Create some sample files
    for fname in files:
        Path(fname).write_text(f"Contents of {fname}\n", encoding="utf-8")

    # Write to zip
    with zipfile.ZipFile(zip_name, "w") as z:
        for fname in files:
            z.write(fname)
    print("Created zip file:", zip_name)

    # Read from zip
    with zipfile.ZipFile(zip_name, "r") as z:
        print("Zip contents:", z.namelist())
        for fname in z.namelist():
            with z.open(fname) as f:
                print(fname, "=>", f.read().decode("utf-8"))


def main():
    gzip_example()
    print()
    zipfile_example()


if __name__ == "__main__":
    main()

