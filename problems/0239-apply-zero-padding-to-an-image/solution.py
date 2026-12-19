import numpy as np

def zero_pad_image(img, pad_width):
    """
    Add zero padding around a grayscale image.
    
    Args:
        img: 2D list or numpy array of pixel values
        pad_width: integer number of pixels to pad on each side
    
    Returns:
        Padded image as 2D list with integer values,
        or -1 if input is invalid
    """
    # Write your code here
    image = np.array(img)
    if image.ndim != 2 or image.size == 0:
        return -1
    if pad_width == 0: 
        return image
    if pad_width < 0:
        return -1
    h, w = image.shape
    padded = np.zeros((h + 2*pad_width, w + 2*pad_width), dtype=int)
    padded[pad_width:-pad_width, pad_width:-pad_width] = image
    return padded