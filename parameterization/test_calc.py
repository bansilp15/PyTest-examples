import pytest;
from calc import add, sub, mul, div;

class TestCalc:

    # Test case to validate addition
    @pytest.mark.parametrize("a,b,expected", [
        (5, 10, 15),
        (10, 15, 25)
    ])
    def test_addition(self, a, b, expected):
        assert add(a, b) == expected
        print (f"Test case passed. The addition of {a} & {b} is {expected}")

    # Test case to validate subtraction
    @pytest.mark.parametrize("a,b,expected", [
        (10, 5, 5),
        (15, 10, 5)
    ])
    def test_subtraction(self, a, b, expected):
        assert sub(a, b) == expected
        print (f"Test case passed. The subtraction of {a} & {b} is {expected}")

    # Test case to validate multiplication
    @pytest.mark.parametrize("a,b,expected", [
        (5, 10, 50),
        (10, 15, 150)
    ])
    def test_multiplication(self, a, b, expected):
        assert mul(a, b) == expected
        print (f"Test case passed. The multiplication of {a} & {b} is {expected}")

    # Test case to validate division
    @pytest.mark.parametrize("a,b,expected", [
        (10, 5, 2),
        (15, 3, 5)
    ])
    def test_division(self, a, b, expected):
        assert div(a, b) == expected
        print (f"Test case passed. The division of {a} & {b} is {expected}")