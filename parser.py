try:
    import cv2
except ImportError:
    cv2 = None
import numpy as np
import argparse


def main():
    parser = argparse.ArgumentParser(
        description='Parse a Danganronpa V3 Treasure Hunter Monolith screenshot and output a CSV file representing the board. For mean difficulty boards (22x11)')
    parser.add_argument('image', type=str,
                        help='Screenshot file in 16:9 aspect ratio, without black bars (jpg, png, bmp...)')
    parser.add_argument('-o', '--out', type=str, default='out.csv',
                        help='Output file name (default out.csv)')

    args = parser.parse_args()

    parse_image(args.image, args.out)


def parse_image(filename, output):
    # Dominant colors, in BGR order
    colors = np.array([
        [0xc7, 0xc6, 0xc8],  # 1 - gray
        [0xc6, 0x9a, 0xf1],  # 2 - pink
        [0x6e, 0xb7, 0xdd],  # 3 - orange
        [0xc3, 0xb1, 0x5f],  # 4 - blue
    ])

    cSize = 32
    width = 24 * cSize
    if cv2 is not None:
        image = cv2.imread(str(filename))
        if image is None:
            raise ValueError(f"Could not read image {filename}")
        downsampled = image_resize(image, width=width)
    else:
        from PIL import Image
        with Image.open(filename) as source:
            size = (width, int(source.height * width / source.width))
            downsampled = np.asarray(source.convert("RGB").resize(size, getattr(Image, "Resampling", Image).BOX))[:, :, ::-1]

    csvMap = np.zeros((11, 22))

    for y in range(11):
        for x in range(22):
            px = int((x + 1) * cSize + cSize / 6)
            py = int((y + 1) * cSize + cSize / 6)
            w = int(cSize * 4 / 6)
            cell = downsampled[py:py+w, px:px+w]

            # A single k-means cluster has the pixel mean as its center.
            dominant = cell.mean(axis=(0, 1))

            # Quantize into known colors
            diffs = np.linalg.norm(dominant - colors, axis=1)
            nearest = np.argmin(diffs)
            if diffs[nearest] < 50:
                csvMap[y, x] = nearest + 1  # colors are 1,2,3,4

    np.savetxt(output, csvMap, fmt='%d', delimiter=',')


def image_resize(image, width=None, height=None, inter=None):
    '''
    Resize image and keep aspect ratio
    Ref: https://stackoverflow.com/a/44659589
    '''
    if inter is None:
        inter = cv2.INTER_AREA
    # initialize the dimensions of the image to be resized and
    # grab the image size
    dim = None
    (h, w) = image.shape[:2]

    # if both the width and height are None, then return the
    # original image
    if width is None and height is None:
        return image

    # check to see if the width is None
    if width is None:
        # calculate the ratio of the height and construct the
        # dimensions
        r = height / float(h)
        dim = (int(w * r), height)

    # otherwise, the height is None
    else:
        # calculate the ratio of the width and construct the
        # dimensions
        r = width / float(w)
        dim = (width, int(h * r))

    # resize the image
    resized = cv2.resize(image, dim, interpolation=inter)

    # return the resized image
    return resized


if __name__ == '__main__':
    main()
