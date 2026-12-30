"""Small, testable array helpers for the tutorial's image operations."""
import numpy as np


def bgr_to_rgb(image):
    """Convert an H×W×3 BGR image to a separate RGB array."""
    image = np.asarray(image)
    if image.ndim != 3 or image.shape[2] != 3:
        raise ValueError("expected a three-channel image")
    return image[..., ::-1].copy()


def crop(image, *, x, y, width, height):
    """Crop within image bounds; coordinates are x=column and y=row."""
    image = np.asarray(image)
    if image.ndim not in (2, 3):
        raise ValueError("expected a grayscale or multichannel image")
    rows, cols = image.shape[:2]
    if x < 0 or y < 0 or width <= 0 or height <= 0 or x + width > cols or y + height > rows:
        raise ValueError("crop lies outside the image")
    return image[y:y + height, x:x + width].copy()
