# mParticle Challenge

def multiply(a, b, bound):
    result = a * b
    if result <= bound:
        return result
    else:
        raise ValueError(f"multiplication of {a} and {b} with bound {bound} not possible")

try:
    print(multiply(2,5,8))
except ValueError as e:
    print(e)
