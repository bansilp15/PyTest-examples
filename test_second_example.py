import pytest

class TestSecondExample:
    # Assertions related to integer
    def test_first_in_second_example(self):
        input1 = 5
        input2 = 4

        sum = input1 + input2
        assert sum == 9
        print("Addition of input1 and input2 is correct.")

        assert sum.is_integer
        print("Sum is an integer.")

    # Assertion for text in array
    def test_second_in_second_example(self):
        heroes = ["Batman", "Superman", "Ironman", "Thor"]
        assert "Batman" in heroes
        print("Heroes contains Batman.")

    # Assert key & value pair
    def test_third_in_second_example(self):
        powers = {"Batman": "70%", "Superman": "100%", "Ironman": "80%", "Thor": "90%"}
        assert powers.get("Batman") == "70%"
        print("Batman's power is matching with what we have defined.")

    # Assert string
    def test_string_comparison(self):
        name = "StePHenson"
        assert name.endswith("son")
        assert name.startswith("Ste")
        assert name.lower() == "stephenson"
        print("String assertions for name completed")

    # Assert floating point
    def test_floating_pointer(self):
        num = 0.125 + 0.15
        assert pytest.approx(num) == 0.275
        print("Floating point assertion is completed")