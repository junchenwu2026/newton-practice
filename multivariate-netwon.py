import numpy as np

def newton_multivariate(grad, hessian, x0, tol=1e-6, max_iter=100):
    """
    Multivariate Newton's Method

    grad: gradient function
    hessian: Hessian matrix function
    x0: starting point
    tol: stopping tolerance
    max_iter: maximum number of iterations
    """

    x = np.array(x0, dtype=float)

    for i in range(max_iter):

        # calculate gradient and Hessian at current x
        g = grad(x)
        H = hessian(x)

        # Newton update:
        # x_new = x - H^(-1) @ gradient
        step = np.linalg.solve(H, g)
        x_new = x - step

        # stopping condition
        if np.linalg.norm(x_new - x) < tol:
            return x_new

        x = x_new

    return x