import math

def Std(x):
    if len(x) < 2:
        return 0

    mean = sum(x) / len(x)
    var = sum((value - mean) ** 2 for value in x) / (len(x) - 1)
    std = math.sqrt(var)

    return std


def Most(x):
    if len(x) == 0:
        return None

    most_variable = max(x, key=x.get)

    return most_variable