import math
from line_fit import line_fit

def exp_fit(*points):
    """
    Fits the data to the line equation y = ab^x
    and calculates the RMSE
    
    Args: 
        points: a sequence of tuples (x1, y1), (x2, y2), ... each represents a point 
        Note:   All points must have positive y coordinate. Since linearization happens
                using ln(y), which only takes positive values as input
        
    Returns:
        float: the constant a
        float: the base b
        float: the RMSE of the solution
    """

    # Fitting the linear equation ln(y) = ln(a) + ln(b) * x:
    # Making a new table of (x, ln(y))
    lin = []
    for x, y in points:
        lin.append((x, math.log(y)))
    # A = ln(a) and B = ln(b)
    A, B, _ = line_fit(*lin)

    # y = ab^x
    a = math.e ** A
    b = math.e ** B

    # Calculating RMSE
    errors = 0
    for x, y in points:
        yi = a * (b ** x)
        errors += (y - yi) ** 2
    RMSE = math.sqrt(errors / len(points))

    return a, b, RMSE
