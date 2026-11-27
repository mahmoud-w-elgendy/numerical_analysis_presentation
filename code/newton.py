def newton(x, *points):
  """
  Uses Newton's Divided Difference Intepolation to calculate the value of
  the polynomial of minimal degree that covers all the given points at x.

  Args:
    - x (float): the value of x to calculate the polynomial at
    - points: a sequence of tuples (x1, y1), (x2, y2), ... 

  Returns:
    - float: the value of the polynomial at x 
  """

    n = len(points)

    coef = [yk for _, yk in points]

    for j in range(1, n):
        for i in range(n - 1, j - 1, -1):
            coef[i] = (coef[i] - coef[i - 1]) / (points[i][0] - points[i - j][0])

    p = 0
    term = 1

    for k in range(n):
        p += coef[k] * term
        term *= (x - points[k][0])

    return p
