from calc.ops import mul


def square(x):
    return mul(x, x)


def rect(w, h):
    return mul(w, h) * 1


def cube(x):
    return mul(mul(x, x), x)
