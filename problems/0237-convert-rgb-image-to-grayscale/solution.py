import numpy as np

def rgb_to_grayscale(image):
    """
    Convert an RGB image to grayscale using luminosity method.
    
    Args:
        image: RGB image as list or numpy array of shape (H, W, 3)
               with values in range [0, 255]
    
    Returns:
        Grayscale image as 2D list with integer values,
        or -1 if input is invalid
    """
    # Write your code here
    arr = np.array(image)
    if arr.ndim != 3 or arr.shape[2] != 3 or arr.shape[0] == 0 or arr.shape[1] == 0:
        return -1
    
    if np.any((arr < 0) | (arr > 255)):
        return -1

    red, green, blue = arr[:,:,0], arr[:,:,1], arr[:,:,2]
    gray = red * 0.299 + green * 0.587 + blue * 0.114
    return np.round(gray).tolist()