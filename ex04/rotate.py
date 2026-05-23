import matplotlib.pyplot as plt
from load_image import ft_load


def rotate(path: str):
    """Crop, transpose, and display a grayscale image subregion.

    Args:
        path: File path to the image.

    Raises:
        ValueError: If the cropped image region is too small.
    """
    im1 = ft_load(path)
    im3 = im1[100:500, 450:850, 0:1]
    print("The shape of image is:", im3.shape, "or", im3.shape[:2])
    print(im3)
    if im3.shape[0] < 400 or im3.shape[1] < 400:
        raise ValueError("Image shape too small")
    for i in range(400):
        for j in range(i + 1, 400):
            im3[i][j][0], im3[j][i][0] = im3[j][i][0], im3[i][j][0]
    im3 = im3[:, :, 0]
    print("New shape after Transpose:", im3.shape)
    print(im3)
    plt.imshow(im3, cmap="gray")
    plt.show()


def main():
    """Run the rotate example and print any errors encountered."""
    try:
        rotate("animal.jpeg")
    except BaseException as e:
        print(e)


if __name__ == "__main__":
    main()
