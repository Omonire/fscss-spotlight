# Engineered by Omonire (github.com/omonire)
# Build script: compile FSCSS into normal CSS.

from pathlib import Path
import fscss

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "src" / "style.fscss"
OUTPUT = HERE / "style.css"


def main():
    # compile_file() turns FSCSS syntax into browser-ready CSS.
    result = fscss.compile_file(SOURCE, OUTPUT)
    print(result)


if __name__ == "__main__":
    main()
