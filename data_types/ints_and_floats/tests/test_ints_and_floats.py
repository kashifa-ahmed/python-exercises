import pytest
import math


class TestIntsAndFloats:
    def test_1(self):
        lucky = 7
        unlucky = 13
        # Using the two variables defined above,
        # add the lucky number and the unlucky number
        total = ______
        assert total == 20

    @pytest.mark.skip
    def test_2(self):
        lucky = 7
        unlucky = 13
        # Using the two variables defined above,
        # subtract the unlucky from the lucky
        difference = ______
        assert difference == -6

    @pytest.mark.skip
    def test_3(self):
        lucky = 7
        unlucky = 13
        # Using the two variables defined above,
        # divide unlucky by lucky using integer division
        quotient = ______
        assert quotient == 1

    @pytest.mark.skip
    def test_4(self):
        lucky = 7
        unlucky = 13
        # Using the two variables defined above,
        # divide unlucky by lucky using float division
        quotient = ______
        assert quotient == 1.8571428571428572

    @pytest.mark.skip
    def test_5(self):
        lucky = 7
        unlucky = 13
        # Using the two variables defined above,
        # find the remainder of the unlucky divided by the lucky
        remainder = ______
        assert remainder == 6

    @pytest.mark.skip
    def test_6(self):
        lucky = 7
        # Using the variable defined above,
        # find out if the lucky number is even
        # HINT: Python uses the modulo operator (%) for this,
        # or you can check for an .is_integer()-like approach
        even = ______
        assert even is False

    @pytest.mark.skip
    def test_7(self):
        pi = 3.14
        # Using the variable defined above,
        # round the number to the nearest whole number
        rounded = ______
        assert rounded == 3

    @pytest.mark.skip
    def test_8(self):
        pi = 3.14
        # Using the variable defined above,
        # round the number to one decimal place
        rounded = ______
        assert rounded == 3.1

    @pytest.mark.skip
    def test_9(self):
        pi = 3.14
        # Using the variable defined above,
        # round the number to the next highest whole number
        # HINT: look into the math module
        rounded = ______
        assert rounded == 4
