# An image is a grid of pixel values (0 = dark ... 9 = bright)
image = [
    [0, 0, 0, 0, 0, 0, 0],
    [0, 9, 9, 9, 9, 9, 0],
    [0, 9, 0, 0, 0, 9, 0],
    [0, 9, 0, 0, 0, 9, 0],
    [0, 9, 9, 9, 9, 9, 0],
    [0, 0, 0, 0, 0, 0, 0],
]

def show(img, title):
    print(title)
    shades = " .:-=+*#%@"
    for row in img:
        print("".join(shades[v] * 2 for v in row))

def invert(img):
    return [[9 - v for v in row] for row in img]

def edges(img):
    # A pixel is an edge if it differs from its right or lower neighbor
    h, w = len(img), len(img[0])
    out = [[0] * w for _ in range(h)]
    for y in range(h - 1):
        for x in range(w - 1):
            if img[y][x] != img[y][x + 1] or img[y][x] != img[y + 1][x]:
                out[y][x] = 9
    return out

show(image, "Original:")
show(invert(image), "Inverted:")
show(edges(image), "Edges:")
