from lagrange import lagrange

def inv_lagrange(y, *points):
    """
    Uses lagrange interpolation to find a polynomial that interpolates the 
    inverse of the given points.
    Note: Any two points must not have the same y coordinates

    Args: 
        y (float): The value of y to calculate the polynomial at 
        points: a sequence of tuples (x1, y1), (x2, y2), ... each representing a point

    Returns:
        float: the value of inverse lagrange interpolation polynomial at y
    """
    inv_points = []
    for xi, yi in points:
        inv_points.append((yi, xi))

    return lagrange(y, *inv_points)
