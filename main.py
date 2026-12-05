import os

# One word, left to stand on its own.


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write("eucatastrophe\n")


if __name__ == "__main__":
    main()
