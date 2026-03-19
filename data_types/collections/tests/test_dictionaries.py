import pytest


class TestDictionaries:
    def test_1(self):
        # In the line below, create a new empty dictionary called empty
        empty = ______
        assert empty == {}

    @pytest.mark.skip
    def test_2(self):
        # In the line below, create a defaultdict (or use dict.get) with a default value of 0
        # HINT: look into collections.defaultdict or the dict.get() method
        from collections import defaultdict
        empty = ______
        assert empty["not_found"] == 0

    @pytest.mark.skip
    def test_3(self):
        # In the line below, create a dictionary called ages. The dictionary should
        # have a key of "ben" with a value of 4 and a key of "kelly" with
        # a value of 6
        ages = ______
        assert len(ages) == 2
        assert ages["ben"] == 4
        assert ages["kelly"] == 6

    @pytest.mark.skip
    def test_4(self):
        # In the line below, create a dictionary called ages. The dictionary should
        # have a key of "ben" with a value of 4 and a key of "kelly" with
        # a value of 6. Use the dict() constructor syntax.
        ages = ______
        assert len(ages) == 2
        assert ages["ben"] == 4
        assert ages["kelly"] == 6

    @pytest.mark.skip
    def test_5(self):
        books = {
            "John Steinbeck": "Grapes of Wrath",
            "Harper Lee": "To Kill a Mockingbird",
        }
        # Using the books dictionary defined above,
        # access the value "Grapes of Wrath" in the line below
        grapes = ______
        assert grapes == "Grapes of Wrath"

    @pytest.mark.skip
    def test_6(self):
        books = {
            "John Steinbeck": "Grapes of Wrath",
            "Harper Lee": "To Kill a Mockingbird",
        }
        # Using the books dictionary defined above,
        # add a new key of "Ernest Hemmingway"
        # with a value of "For Whom the Bell Tolls"
        ______
        expected = {
            "John Steinbeck": "Grapes of Wrath",
            "Harper Lee": "To Kill a Mockingbird",
            "Ernest Hemmingway": "For Whom the Bell Tolls",
        }
        assert books == expected

    @pytest.mark.skip
    def test_7(self):
        books = {
            "John Steinbeck": "Grapes of Wrath",
            "Harper Lee": "To Kill a Mockingbird",
        }
        # Using the books dictionary defined above,
        # change the value associated with
        # "John Steinbeck" to "Of Mice and Men"
        ______
        expected = {
            "John Steinbeck": "Of Mice and Men",
            "Harper Lee": "To Kill a Mockingbird",
        }
        assert books == expected

    @pytest.mark.skip
    def test_8(self):
        books = {
            "John Steinbeck": "Grapes of Wrath",
            "Harper Lee": "To Kill a Mockingbird",
        }
        # Using the books dictionary defined above,
        # delete the key "Harper Lee"
        ______
        expected = {
            "John Steinbeck": "Grapes of Wrath",
        }
        assert books == expected

    @pytest.mark.skip
    def test_9(self):
        ages = {
            "Jimmy": 4,
            "Julio": 8,
            "Juliet": 9,
        }
        # Using the ages dictionary defined above,
        # increment Julio's age by one
        ______
        assert ages["Julio"] == 9

    @pytest.mark.skip
    def test_10(self):
        ages = {
            "Jimmy": 4,
            "Julio": 8,
            "Juliet": 9,
        }
        # Using the ages dictionary defined above,
        # get a list of all the names (keys)
        names = ______
        assert names == ["Jimmy", "Julio", "Juliet"]

    @pytest.mark.skip
    def test_11(self):
        ages = {
            "Jimmy": 4,
            "Julio": 8,
            "Juliet": 9,
        }
        # Using the ages dictionary defined above,
        # get a list of all the ages (values)
        age_list = ______
        assert age_list == [4, 8, 9]

    @pytest.mark.skip
    def test_12(self):
        ages = {
            "Jimmy": 4,
            "Julio": 8,
            "Juliet": 9,
        }
        # Using the ages dictionary defined above,
        # find the number of key/value pairs
        num_pairs = ______
        assert num_pairs == 3

    @pytest.mark.skip
    def test_13(self):
        ages = {
            "Jimmy": 4,
            "Julio": 8,
            "Juliet": 9,
        }
        # Use the `in` operator on the ages dictionary defined above
        # to figure out if "Jimmy" is a key
        jimmy_in_dict = ______
        assert jimmy_in_dict is True

        # Now figure out if "Jackie" is in the dictionary
        jackie_in_dict = ______
        assert jackie_in_dict is False

    @pytest.mark.skip
    def test_14(self):
        ages = {
            "Jimmy": 4,
            "Julio": 8,
            "Juliet": 9,
        }
        # Write an expression to swap the keys and values
        # HINT: use a dictionary comprehension
        opposite = ______
        expected = {
            4: "Jimmy",
            8: "Julio",
            9: "Juliet",
        }
        assert opposite == expected
