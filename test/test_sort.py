import pytest

from algo.sort import bubble_sort, quick_sort


def test_bubble_sort_one_el():
    assert bubble_sort([12]) == [12]
    assert bubble_sort([0]) == [0]

def test_bubble_sort_empty():
    assert bubble_sort([]) == []

def test_bubble_sort_numbers():
    numbers1 = [99, 1012, 13, 11, 1, 5]
    numbers2 = [1, 1, 2]
    numbers3 = [0, -1, -2, -2, 9, -5]
    assert bubble_sort(numbers1) == [1, 5, 11, 13, 99, 1012]
    assert bubble_sort(numbers2) == [1, 1, 2]
    assert bubble_sort(numbers3) == [-5, -2, -2, -1, 0, 9]

def test_bubble_sort_reverse():
    assert bubble_sort([5, 4, 3, 2, 1]) == [1, 2, 3, 4, 5]
    assert bubble_sort([-1, -2, -3, -4, -5]) == [-5, -4, -3, -2, -1]
    assert bubble_sort([-5.5, -2, -23.2]) == [-23.2, -5.5, -2]

def test_bubble_sort_original():
    numbers = [99, 1012, 13, 11, 1, 5]
    bubble_sort(numbers)
    assert numbers == [99, 1012, 13, 11, 1, 5]

def test_bubble_sort_incorrected_type():
    with pytest.raises(TypeError):
        bubble_sort("hello my friend")

    with pytest.raises(TypeError):
        bubble_sort((12, 13, 14))

    with pytest.raises(TypeError):
        bubble_sort([18, "me", 3, "five"])

    with pytest.raises(TypeError):
        bubble_sort([1, True, 3, False])

    with pytest.raises(TypeError):
        bubble_sort({})

    with pytest.raises(TypeError):
        bubble_sort(("hello", "my"))
    
    with pytest.raises(TypeError):
        bubble_sort({1, 2, 3})

    with pytest.raises(TypeError):
        bubble_sort([7, [1, 2, 3], 6, [4, 5, 6]])




def test_quick_sort_one_el():
    assert quick_sort([13]) == [13]
    assert quick_sort([0]) == [0]

def test_quick_sort_empty():
    assert quick_sort([]) == []

def test_quick_sort_copy_el():
    numbers = [111, -19, 111, 0, 7, 7]
    assert quick_sort(numbers) == [-19, 0, 7, 7, 111, 111]

def test_quick_sort():
    numbers1 = [99, 1012, 13, 11, 1, 5]
    numbers2 = [1, 1, 2, 6, 2]
    assert quick_sort(numbers1) == [1, 5, 11, 13, 99, 1012]
    assert quick_sort(numbers2) == [1, 1, 2, 2, 6]


def test_quick_sort_reverse():
    assert quick_sort([5, 4, 3, 2, 1, 0, -1, -2]) == [-2, -1, 0, 1, 2, 3, 4, 5]
    assert quick_sort([-1, -2, -3, -4, -5.5]) == [-5.5, -4, -3, -2, -1]
    assert quick_sort([-5.5, -2, -23.2, -11.1111]) == [-23.2, -11.1111, -5.5, -2]


def test_quick_sort_original():
    numbers = [5, 3, 1, 3, 4, 1]
    quick_sort(numbers)
    assert numbers == [5, 3, 1, 3, 4, 1]

def test_quick_sort_incorrected_type():
    with pytest.raises(TypeError):
        quick_sort("quick sort")

    with pytest.raises(TypeError):
        quick_sort((21, 34, 56))

    with pytest.raises(TypeError):
        quick_sort([25, "hello", 8, "world"])

    with pytest.raises(TypeError):
        quick_sort([2, False, 7, True])

    with pytest.raises(TypeError):
        quick_sort({})

    with pytest.raises(TypeError):
        quick_sort(("quick", "sort"))

    with pytest.raises(TypeError):
        quick_sort({4, 5, 6, 7})

    with pytest.raises(TypeError):
        quick_sort([9, [2, 4], 1, [6, 8]])
    
