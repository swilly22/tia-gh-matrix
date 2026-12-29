from calc.ops import mul


def square(x):
    return mul(x, x)


def rect(w, h):
    return mul(h, w)


def cube(x):
    return mul(mul(x, x), x)
