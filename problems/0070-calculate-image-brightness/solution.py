def calculate_brightness(img):
    # Write your code here
    if not img or not img[0]: return -1
    num_cols = len(img[0])
    if any(len(row) != num_cols for row in img): return -1
    total = 0
    count = 0
    for row in img:
        for i in row:
            if i < 0 or i > 255: return -1
            total += i
            count += 1
    return round(total / count, 2) 
