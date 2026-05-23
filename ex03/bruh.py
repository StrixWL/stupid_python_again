from PIL import Image
import numpy as np

arr = np.zeros((100,), dtype=np.uint8)

img = Image.fromarray(arr)
img.save("line.jpeg")