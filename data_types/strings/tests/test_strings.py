import pytest


class TestStrings:
    def test_1(self):
        name = "alice"
        # In place of the line below, call a method on the name variable
        # defined above to achieve the expected output.
        actual = name.capitalize()
        expected = "Alice"

        assert actual == expected

    @pytest.mark.skip
    def test_2(self):
        name = "aLiCe"
        # In place of the line below, call a method to achieve the expected output.
        actual = name.______
        expected = "ALICE"

        assert actual == expected

    @pytest.mark.skip
    def test_3(self):
        name = "AlIcE"
        # In place of the line below, call a method to achieve the expected output.
        actual = name.______
        expected = "alice"

        assert actual == expected

    @pytest.mark.skip
    def test_4(self):
        rhyme = "peter piper picked a peck of picked peppers"
        # In place of the line below, call a method to achieve the expected output.
        actual = rhyme.______
        expected = "sreppep dekcip fo kcep a dekcip repip retep"

        assert actual == expected

    @pytest.mark.skip
    def test_5(self):
        word = "ticking"
        # In place of the line below, call a method to achieve the expected output.
        # HINT: look into Python's str.replace() method
        actual = word.______
        expected = "kicking"

        assert actual == expected

    @pytest.mark.skip
    def test_6(self):
        word = "ticking"
        # In place of the line below, call a method to achieve the expected output.
        actual = word.______
        expected = "clocking"

        assert actual == expected

    @pytest.mark.skip
    def test_7(self):
        words = "five sleepy kittens"
        # In place of the line below, use a method or expression to achieve the
        # expected output. Replace all 'e' characters with '*'.
        actual = words.______
        expected = "fiv* sl**py kitt*ns"

        assert actual == expected

    @pytest.mark.skip
    def test_8(self):
        greeting = "Hello!!"
        # In place of the line below, call a method to remove duplicate
        # consecutive characters from the end.
        # HINT: Python doesn't have squeeze, but you can use rstrip or slicing
        actual = greeting.______
        expected = "Hello!"

        assert actual == expected

    @pytest.mark.skip
    def test_9(self):
        greeting = "Hello!!\n"
        # In place of the line below, call a method to remove trailing whitespace
        actual = greeting.______
        expected = "Hello!!"

        assert actual == expected

    @pytest.mark.skip
    def test_10(self):
        greeting = "Hello!!\n\n"
        # In place of the line below, remove only the last trailing newline
        # HINT: rstrip removes ALL trailing matches; consider using removesuffix
        # or slicing to remove just one
        actual = greeting.______
        expected = "Hello!!\n"

        assert actual == expected

    @pytest.mark.skip
    def test_11(self):
        rhyme = "eeny, meeny, miny, moe"
        # In place of the line below, call a method to remove all occurrences
        # of the character 'e'
        actual = rhyme.______
        expected = "ny, mny, miny, mo"

        assert actual == expected

    @pytest.mark.skip
    def test_12(self):
        rhyme = "eeny, meeny, miny, moe"
        # In place of the line below, call a method to remove all occurrences
        # of the characters 'e' and 'o'
        # HINT: you can chain replace calls
        actual = rhyme.______
        expected = "ny, mny, mny, m"

        assert actual == expected

    @pytest.mark.skip
    def test_13(self):
        greeting = "Hello World!"
        # In place of the line below, call a method to get the number
        # of characters in the string
        actual = ______
        expected = 12

        assert actual == expected

    @pytest.mark.skip
    def test_14(self):
        greeting = "Hello World!\n"
        # In place of the line below, call a method to get the number
        # of characters in the string (including the newline)
        actual = ______
        expected = 13

        assert actual == expected

    @pytest.mark.skip
    def test_15(self):
        greeting = "Hello       World!"
        # In place of the line below, call a method to get the number
        # of characters in the string
        actual = ______
        expected = 18

        assert actual == expected

    @pytest.mark.skip
    def test_16(self):
        greeting = "Hello World!"
        # In place of the line below, call a method to get the number
        # of 'o' in the string
        actual = greeting.______
        expected = 2

        assert actual == expected

    @pytest.mark.skip
    def test_17(self):
        greeting = "Hello World!"
        # In place of the line below, write an expression to get the number
        # of vowels (a, e, i, o, u) in the string
        # HINT: Python's str.count() only counts one substring at a time,
        # so you may need to sum multiple counts or use a different approach
        actual = ______
        expected = 3

        assert actual == expected

    @pytest.mark.skip
    def test_18(self):
        greeting = "Hello World!"
        # In place of the line below, use the `in` operator or a string method
        # to check if the string includes 'llo'
        actual = ______
        expected = True

        assert actual == expected

    @pytest.mark.skip
    def test_19(self):
        greeting = "Hello World!"
        # In place of the line below, use the `in` operator or a string method
        # to check if the string includes 'lol'
        actual = ______
        expected = False

        assert actual == expected

    @pytest.mark.skip
    def test_20(self):
        greeting = "Hello World, my name is"
        name = "Harry Potter"
        # In place of the line below, use string concatenation to combine the
        # greeting and name variables to achieve the expected outcome
        actual = ______
        expected = "Hello World, my name is Harry Potter"

        assert actual == expected

    @pytest.mark.skip
    def test_21(self):
        # See if you can use another method than the last test to achieve the same goal:
        greeting = "Hello World, my name is"
        name = "Harry Potter"
        # HINT: try using an f-string
        actual = ______
        expected = "Hello World, my name is Harry Potter"

        assert actual == expected

    @pytest.mark.skip
    def test_22(self):
        greeting = "Hello World, my name is"
        name = "Harry Potter"
        # HINT: try using str.join() or str.format()
        actual = ______
        expected = "Hello World, my name is Harry Potter"

        assert actual == expected

    @pytest.mark.skip
    def test_23(self):
        phrase = "  \n\t to the moon\n\n\t    "
        # In place of the line below, call a method to achieve the expected outcome
        actual = ______
        expected = "to the moon"

        assert actual == expected
