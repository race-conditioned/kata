# py: read from a text file, then write to another file in both text and binary mode

def write_text_file(filename: str):
    with open(filename, "w", encoding="utf-8") as f:
        f.write("Hello, Python file I/O!\n")
        f.write("This is a second line.\n")


def read_text_file(filename: str):
    with open(filename, "r", encoding="utf-8") as f:
        print("Reading text file:")
        for line in f:
            print(line.strip())


def write_binary_file(filename: str):
    data = bytes([65, 66, 67, 68])  # ABCD
    with open(filename, "wb") as f:
        f.write(data)


def read_binary_file(filename: str):
    with open(filename, "rb") as f:
        data = f.read()
        print("Reading binary file:", data)


def main():
    text_file = "example_028.txt"
    bin_file = "example_028.bin"

    write_text_file(text_file)
    read_text_file(text_file)

    write_binary_file(bin_file)
    read_binary_file(bin_file)


if __name__ == "__main__":
    main()

