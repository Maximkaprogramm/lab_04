def gcd_iter(a: int, b: int) -> int:
    if not isinstance(a, int) or isinstance(a, bool):
        raise TypeError("Incorrect data type")
    if not isinstance(b, int) or isinstance(b, bool):
        raise TypeError("Incorrect data type")
    while b != 0: 
        r = a % b
        a = b
        b = r
    return (a if a > 0 else -a)

def gcd_recursion(a: int, b: int) -> int:
    if not isinstance(a, int) or isinstance(a, bool):
        raise TypeError("Incorrect data type")
    if not isinstance(b, int) or isinstance(b, bool):
        raise TypeError("Incorrect data type")

    return gcd_recursion_start(a, b)

def gcd_recursion_start(a: int, b: int) -> int:
    if b == 0:
        return (a if a > 0 else -a)
    return gcd_recursion_start(b, a % b)