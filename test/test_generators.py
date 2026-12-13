import pytest

from algo.generators import (
    generate_almost_sorted,
    generate_duplicates,
    generate_random,
    generate_reverse,
    generate_sorted,
)


def test_generate_random_seed():
    numbers1 = generate_random(10, seed=10191)
    numbers2 = generate_random(10, seed=10191)
    numbers3 = generate_random(10, seed=10191)
    assert numbers1 == numbers2 == numbers3

def test_generate_random_zero_length():
    assert generate_random(0) == []

def test_generate_random_length():
    assert len(generate_random(7)) == 7
    assert len(generate_random(1)) == 1

def test_generate_sorted():
    assert generate_sorted(2) == [0, 1]
    assert generate_sorted(7) == [0, 1, 2, 3, 4, 5, 6]
    assert generate_sorted(0) == []

def test_generate_reverse():
    assert generate_reverse(0) == []
    assert generate_reverse(5) == [4, 3, 2, 1, 0]
    assert generate_reverse(1) == [0]


def test_generate_almost_sorted_empty_one_el():
    assert generate_almost_sorted(0) == []
    assert generate_almost_sorted(1) == [0]


def test_generate_almost_sorted_length():
    numbers = generate_almost_sorted(67)
    assert sorted(numbers) == list(range(67))
    assert len(numbers) == 67


def test_generate_almost_sorted_seed():
    numbers1 = generate_almost_sorted(20, seed=113)
    numbers2 = generate_almost_sorted(20, seed=113)
    numbers3 = generate_almost_sorted(20, seed=113)
    assert numbers1 == numbers2 == numbers3


def test_generate_duplicate_empty_one_el():
    assert len(generate_duplicates(1)) == 1
    assert generate_duplicates(0) == []
    

def test_if_generate_duplicate():
    numbers = generate_duplicates(12)
    assert len(set(numbers)) < len(numbers)


def test_generate_duplicate_seed():
    numbers1 = generate_duplicates(8, seed=52)
    numbers2 = generate_duplicates(8, seed=52)
    assert numbers1 == numbers2


def test_generators_invalid_length():
    generators = (
        generate_random,
        generate_sorted,
        generate_reverse,
        generate_almost_sorted,
        generate_duplicates
    )

    for func in generators:
        with pytest.raises(ValueError):
            func(-12)

        with pytest.raises(ValueError):
            func(False)

        with pytest.raises(ValueError):
            func(True)

        with pytest.raises(ValueError):
            func(13.1)