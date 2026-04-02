import pytest
import math


class TestIntsAndFloats:
    def test_1(self):
        lucky = 7
        unlucky = 13
        # Using the two variables defined above,
        # add the lucky number and the unlucky number
        total = lucky + unlucky
        assert total == 20

    def test_2(self):
        lucky = 7
        unlucky = 13
        # Using the two variables defined above,
        # subtract the unlucky from the lucky
        difference = lucky - unlucky
        assert difference == -6

    def test_3(self):
        lucky = 7
        unlucky = 13
        # Using the two variables defined above,
        # divide unlucky by lucky using integer division
        quotient = unlucky // lucky
        assert quotient == 1

    def test_4(self):
        lucky = 7
        unlucky = 13
        # Using the two variables defined above,
        # divide unlucky by lucky using float division
        quotient = unlucky / lucky
        assert quotient == 1.8571428571428572

    def test_5(self):
        lucky = 7
        unlucky = 13
        # Using the two variables defined above,
        # find the remainder of the unlucky divided by the lucky
        remainder = unlucky % lucky
        assert remainder == 6

    def test_6(self):
        lucky = 7
        # Using the variable defined above,
        # find out if the lucky number is even
        # HINT: Python uses the modulo operator (%) for this,
        # or you can check for an .is_integer()-like approach
        even = (lucky % 2) == 0
        assert even is False

    def test_7(self):
        pi = 3.14
        # Using the variable defined above,
        # round the number to the nearest whole number
        rounded = round(pi)
        assert rounded == 3

    def test_8(self):
        pi = 3.14
        # Using the variable defined above,
        # round the number to one decimal place
        rounded = round(pi,1)
        assert rounded == 3.1

    def test_9(self):
        pi = 3.14
        # Using the variable defined above,
        # round the number to the next highest whole number
        # HINT: look into the math module
        rounded = math.ceil(pi)
        assert rounded == 4
