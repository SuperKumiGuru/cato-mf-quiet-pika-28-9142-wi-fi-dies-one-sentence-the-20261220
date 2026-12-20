"""Writes one funny sentence about what to do when Wi-Fi dies completely."""
"""Produce the Wi-Fi-death backup plan joke."""

import os


def main():
    path = "/output/entry.txt"
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write("I carry the Wi-Fi router overhead from room to room like a dying phone, hoping for more signal bars.\n")


if __name__ == "__main__":
    main()
