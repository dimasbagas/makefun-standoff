import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    src = os.path.join(HERE, "art.jpg")
    # Gate: whole JPEG/PNG, 1024x1024, at most 1 MiB at /output/entry.png.
    with open(src, "rb") as fh:
        assert fh.read(2) == b"\xff\xd8"
    assert os.path.getsize(src) <= 1048576
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(src, "/output/entry.png")  # wordless standoff picture


if __name__ == "__main__":
    main()
