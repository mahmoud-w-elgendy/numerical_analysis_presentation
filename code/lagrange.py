def lagrange(x, *points):
    """
    Uses lagrange interpolation to find a polynomial of degree n - 1,
    where n is the number of points, and then returns the value of this
    polynomial at x.
    Note: Any two points must not have the same x coordinate

    Args:
        x (float): The value of x to calculate the polynomial at 
        points: a sequence of tuples (x1, y1), (x2, y2), ... each representing a point
        
    Returns:
        float: the value of lagrange interpolation polynomial at x
    """
    p = 0
    Lk = 1

    for xk, yk in points:
        for xi, _ in points:
            if xi != xk:
                Lk *= (x - xi) / (xk - xi)
        p += yk * Lk
        Lk = 1
    
    return p
