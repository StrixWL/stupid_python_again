import matplotlib.pyplot as plt
from load_image import ft_load


def zoom(path: str):
    """Load an image, crop a zoom region, and display it as grayscale.

    Args:
        path: File path to the image.

    Raises:
        ValueError: If the cropped image region is too small.
    """
    im1 = ft_load(path)
    print("The shape of image is:", im1.shape)
    print(im1)
    im3 = im1[100:500, 450:850, 0:1]
    if im3.shape[0] < 400 or im3.shape[1] < 400:
        raise ValueError("Image shape too small")
    print("New shape after slicing:", im3.shape, "or", im3.shape[:2])
    print(im3)
    plt.imshow(im3, cmap="gray")
    plt.show()


def main():
    """Run the zoom example and print any errors encountered."""
    try:
        zoom("animal.jpeg")
    except BaseException as e:
        print(e)


if __name__ == "__main__":
    main()
