"""Exits with an error when a binary PNM image is black."""

import sys

import numpy as np

DARK = 8


def pixels(path):
    with open(path, "rb") as image:
        magic, width, height, maximum = image.readline().split() + image.readline().split() + image.readline().split()
        if magic != b"P6" or maximum != b"255":
            raise ValueError(f"{path}: not an 8-bit P6 image")
        return np.frombuffer(image.read(), np.uint8, int(width) * int(height) * 3)


if __name__ == "__main__":
    if pixels(sys.argv[1]).mean() < DARK:
        sys.exit(f"{sys.argv[1]}: the render is black")
