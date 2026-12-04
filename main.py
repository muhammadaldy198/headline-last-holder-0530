HEADLINE = "Crypto's Last Holder Sells to Himself at 3:12 A.M., Still Books a Loss"


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(HEADLINE)


if __name__ == "__main__":
    main()
