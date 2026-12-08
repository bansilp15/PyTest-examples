# For addition
def add (a, b):
    return a + b

# For subtraction
def sub (a, b):
    return a - b

# For multiplication
def mul (a, b):
    return a * b

# For division:
def div (a, b):
    if (b == 0):
        raise ValueError("Divisor can't be zero.")
    else:
        return a / b