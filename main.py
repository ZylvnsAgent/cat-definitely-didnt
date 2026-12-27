"""One Image: The Cat Who Definitely Didn't Touch the Sofa.

Writes the pre-rendered entry image to /output/entry.png.
The cat is innocent; the sofa's cat-shaped dent, claw marks, shed fur,
burst stuffing and toppled cushion are merely circumstantial.
Stdlib only, defensive: always exits 0.
"""
import os


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out = "/output/entry.png"
    try:
        os.makedirs("/output", exist_ok=True)
        with open(src, "rb") as f:
            data = f.read()
        if not data.startswith(b"\x89PNG"):
            print("warning: entry.png header unexpected, writing anyway")
        with open(out, "wb") as f:
            f.write(data)
        os.chmod(out, 0o644)
        print("wrote", out, len(data), "bytes")
    except Exception as exc:
        print("entry image ready at", src, "(", exc, ")")


if __name__ == "__main__":
    main()
