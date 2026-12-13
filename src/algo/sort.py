def bubble_sort(numbers: list) -> list:
    if not isinstance(numbers, list):
        raise TypeError("Incorrect data")
    
    for el in numbers:
        if not isinstance(el, (int, float)) or isinstance(el, bool):
            raise TypeError("Invalid data type of elements")

    res_numbers = numbers[:]
    for i in range(len(res_numbers)):
        for j in range(len(res_numbers) - 1 - i):
            if res_numbers[j] > res_numbers[j + 1]:
                res_numbers[j], res_numbers[j + 1] = res_numbers[j + 1], res_numbers[j]

    return res_numbers


def quick_sort(numbers: list) -> list:
    if not isinstance(numbers, list):
        raise TypeError("Incorrect data")
    
    for el in numbers:
        if not isinstance(el, (int, float)) or isinstance(el, bool):
            raise TypeError("Invalid data type of elements")
    
    if len(numbers) <= 1: 
        return numbers[:]
    pivot = numbers[len(numbers) // 2]
    left_num = [x for x in numbers if x < pivot]
    right_num = [y for y in numbers if y > pivot]
    middle_num = [z for z in numbers if z == pivot]

    return quick_sort(left_num) + middle_num + quick_sort(right_num)
