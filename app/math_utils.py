def add(a, b):
    return a + b

def div(a, b):
    if b == 0:
        raise ValueError("b cannot be zero")
    return a / b

# Intentionally naive for mutation testing demo
def is_even(n):
    return n % 2 == 0
