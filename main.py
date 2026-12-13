import os

ENTRY = "Your meeting invites say 'optional,' but your face when I decline says 'noted for review season,' so congratulations on inventing compulsory freedom."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
