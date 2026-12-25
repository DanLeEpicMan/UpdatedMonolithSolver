from pathlib import Path
import sys

from parser import parse_image
from THM import THM

# Now my critics can't say this is a lazy script >:)

def main():
    if len(sys.argv) < 2:
        sys.exit("Please provide a reference image")

    name = sys.argv[1]
    if not name.endswith((".png", ".jpg")):
        name += ".png"
    image = Path("screenshots") / name
    if not image.exists():
        print("Image not found. Did you input the correct name? Try copying the name (with extention) and pasting it here. Right click to paste.")
        return

    try:
        parse_image(image, Path("boards") / "out.csv")
    except Exception as error:
        print(error, file=sys.stderr)
        print("Something went wrong in the automatic conversion process. Try running the script again, and if the problem persists you may have to manually create the board. Contact danleman1337 (Discord) for any assistance.")
        return
    THM("out")


if __name__ == "__main__":
    main()
