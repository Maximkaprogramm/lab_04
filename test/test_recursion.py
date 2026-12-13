import pytest

from algo.recursion_gcd import gcd_iter, gcd_recursion


def test_gcd_iter_recursion():
    assert gcd_iter(48, 18) == 6
    assert gcd_recursion(48, 18) == 6
    assert gcd_iter(7, 2) == gcd_recursion(7, 2) == 1
    assert gcd_iter(7, 49) == gcd_recursion(7, 49) == 7

def test_gcd_zero_arg():
    assert gcd_iter(0, 0) == 0
    assert gcd_recursion(0, 0) == 0
    assert gcd_iter(23, 0) == gcd_recursion(23, 0) == 23

def test_gcd_negative():
    assert gcd_iter(-48, -18) == 6
    assert gcd_recursion(-48, -18) == 6
    assert gcd_iter(-7, 14) == gcd_recursion(14, -7) == 7

def test_gcd_error():

    with pytest.raises(TypeError):
        gcd_recursion(11.2, 12.1)
    
    with pytest.raises(TypeError):
        gcd_recursion(7, "12.1")

    with pytest.raises(TypeError):
        gcd_iter(12, 12.001)

    with pytest.raises(TypeError):
        gcd_iter(7.5, 12)


def test_gcd_big_number():
    assert gcd_iter(3**100, 3**75) == 3**75
    assert gcd_recursion(2**1000, 2**8) == 2**8
    assert gcd_iter(10**86, 10**80) == 10**80
    assert gcd_recursion(11**305, 11**300) == 11**300