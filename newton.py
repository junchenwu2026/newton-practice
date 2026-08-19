def first_derivative(f, x, h=1e-5):
    return (f(x + h) - f(x)) / h
def second_derivative(f, x, h=1e-5):
    return (first_derivative(f, x + h, h)
            - first_derivative(f, x, h)) / h
def optimize(start, fun, tol=1e-6, max_iter=100):
    x = start

    for i in range(max_iter):

        first = first_derivative(fun, x)
        second = second_derivative(fun, x)

        x_new = x - first / second

        # stopping criterion
        if abs(x_new - x) < tol:
            return x_new

        x = x_new

    return x