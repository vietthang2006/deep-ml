import numpy as np

def flip_image(image, direction):
    """
    Flip an image horizontally or vertically.
    
    Args:
        image: 2D or 3D list/array representing a grayscale or RGB image
        direction: string, either 'horizontal' or 'vertical'
    
    Returns:
        Flipped image as a nested list, or -1 if input is invalid
    """
    # Your code here
    img = np.array(image)
    if img.ndim not in (2,3) or img.size == 0:
        return -1
    if direction not in ('horizontal', 'vertical'):
        return -1
    return img[:, ::-1] if direction == 'horizontal' else img[::-1]