import random


def generate_random(length: int, seed=None) -> list:
    if not isinstance(length, int) or isinstance(length, bool) or length < 0:
        raise ValueError("The length must be a natural number")
    rng_obj = random.Random(seed)

    return [rng_obj.randint(-997, 1001) for _ in range(length)]


def generate_sorted(length: int) -> list:
    if not isinstance(length, int) or isinstance(length, bool) or length < 0:
        raise ValueError("The length must be a natural number")
    
    return list(range(length))


def generate_reverse(length: int) -> list:
    if not isinstance(length, int) or isinstance(length, bool) or length < 0:
        raise ValueError("The length must be a natural number")
    
    return list(range(length - 1, -1, -1))


def generate_almost_sorted(length: int, seed=None) -> list:
    if not isinstance(length, int) or isinstance(length, bool) or length < 0:
        raise ValueError("The length must be a natural number")
    
    rng_obj = random.Random(seed)
    numbers = list(range(length))
    if length > 1:
        for i in range(length // 6 + 1):
            left_ind_el = rng_obj.randint(0, length - 1)
            right_ind_el = rng_obj.randint(0, length - 1)

            numbers[left_ind_el], numbers[right_ind_el] = numbers[right_ind_el], numbers[left_ind_el]

    return numbers

def generate_duplicates(length: int, seed=None) -> list:
    if not isinstance(length, int) or isinstance(length, bool) or length < 0:
        raise ValueError("The length must be a natural number")
    
    rng_obj = random.Random(seed)
    if length > 1:    
        numbers = [rng_obj.randint(0, 10) for _ in range(length - 1)]
        numbers.append(numbers[-1])
    else:
        numbers = [rng_obj.randint(0, 10) for _ in range(length)]
    return numbers