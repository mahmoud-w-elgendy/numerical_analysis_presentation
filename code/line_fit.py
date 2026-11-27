import math

def line_fit(*points):
    """
    Fits the data to the line equation y = a + bx
    and calculates the RMSE
    
    Args: 
        points: a sequence of tuples (x1, y1), (x2, y2), ... each representing a point 
        
    Returns:
        float: the line equation constant a
        float: the line equation slop b
        float: the RMSE of the solution
    """

    # Calculating the values in the equations
    sum_y = sum_x = sum_xy = sum_xx = 0
    n = len(points)

    for x, y in points:
        sum_y  += y
        sum_x  += x
        sum_xy += x * y
        sum_xx += x * x

    # Solving the equations using Cramer's rule
    # sum_y  = a * n + b * sum_x
    # sum_xy = a * sum_x + b * sum_xx
    deter   = n * sum_xx - sum_x * sum_x
    if deter == 0:
        raise ValueError("All points have the same x value. There are infinite solutions or no solution at all.")
        # infinite solutions when all the input points are the same point
        # no solution when the input points make a vertical line (infinite slop)
    deter_a = sum_y * sum_xx - sum_x * sum_xy
    deter_b = n * sum_xy - sum_x * sum_y

    a = deter_a / deter
    b = deter_b / deter

    # calculating RMSE
    errors = 0
    for x, y in points:
        yi = a + b * x
        errors += (y - yi) ** 2
    RMSE = math.sqrt(errors / n)

    return a, b, RMSE
