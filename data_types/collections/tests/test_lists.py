import pytest
import random


class TestLists:
    def test_0(self):
        # In the line below, create a new empty list
        empty = ______
        assert empty == []

    @pytest.mark.skip
    def test_1(self):
        # In the line below, create a list with the numbers 1 through 5
        nums = ______
        assert nums == [1, 2, 3, 4, 5]

    @pytest.mark.skip
    def test_2(self):
        # In the line below, access the second element of the list
        nums = [1, 2, 3]
        actual = nums______
        expected = 2
        assert actual == expected

    @pytest.mark.skip
    def test_2_2(self):
        # In the line below, access the last element of the list
        nums = [1, 2, 3]
        actual = nums______
        expected = 3
        assert actual == expected

        # Now try to find another way to achieve the same effect
        nums = [1, 2, 3]
        actual = nums______
        expected = 3
        assert actual == expected

    @pytest.mark.skip
    def test_3(self):
        hummus = ["tahini", "chickpeas", "lemons"]
        # Call a function on the hummus variable that will
        # tell us how many elements there are in the list
        assert ______ == 3

    @pytest.mark.skip
    def test_4(self):
        world_cup = ["Germany", "Mexico", "Iceland", "Portugal"]
        # In the line below, add the element "Brazil" to the end of the list
        world_cup.______
        assert world_cup[-1] == "Brazil"

    @pytest.mark.skip
    def test_5(self):
        world_cup = ["Germany", "Mexico", "Iceland", "Portugal"]
        # Call a method on the world_cup variable to remove and return
        # the last element of the list
        last_element = world_cup.______
        assert last_element == "Portugal"
        assert world_cup == ["Germany", "Mexico", "Iceland"]

    @pytest.mark.skip
    def test_6(self):
        karaoke = ["Shake it Off", "Dancing Queen", "Bohemian Rhapsody"]
        # Use the `in` operator to check whether "Toxic" is in the list
        toxic_in_list = ______
        assert toxic_in_list is False

        # Now check whether "Dancing Queen" is in the list
        dancing_queen_in_list = ______
        assert dancing_queen_in_list is True

    @pytest.mark.skip
    def test_7(self):
        band = ["Guitar", "Drums", "Bass"]
        # Call a method on the band variable to add the element "Vocals"
        # to the beginning of the list
        band.______
        assert band == ["Vocals", "Guitar", "Drums", "Bass"]

    @pytest.mark.skip
    def test_8(self):
        garden = ["Tulips", "Tomatoes", "Basil", "Peppers"]
        # Call a method to remove and return the first element from the list
        first_element = garden.______
        assert garden == ["Tomatoes", "Basil", "Peppers"]
        assert first_element == "Tulips"

    @pytest.mark.skip
    def test_9(self):
        teams = ["Rockies", "Avalanche", "Nuggets", "Broncos", "Rapids"]
        # Use slicing on the teams variable to get the second, third, and fourth teams
        some_teams = teams______
        assert some_teams == ["Avalanche", "Nuggets", "Broncos"]

        # Now use slicing to get the first and second teams
        some_teams = teams______
        assert some_teams == ["Rockies", "Avalanche"]

    @pytest.mark.skip
    def test_10(self):
        fourteeners = ["Pikes Peak", None, "Mount Elbert", None, "Mount Evans"]
        # Write an expression to remove the None values from the list
        # HINT: use a list comprehension
        fourteeners = ______
        assert fourteeners == ["Pikes Peak", "Mount Elbert", "Mount Evans"]

    @pytest.mark.skip
    def test_11(self):
        pokemon = [["Squirtle", "Charmander", "Bulbasaur"], ["Pikachu"], "Staryu"]
        # Write an expression to flatten the nested list into a single list
        # HINT: Python doesn't have a built-in flatten, but you can write
        # a list comprehension or use itertools
        pokemon = ______
        assert pokemon == ["Squirtle", "Charmander", "Bulbasaur", "Pikachu", "Staryu"]

    @pytest.mark.skip
    def test_12(self):
        scores = [23, 56, 34, 29, 48]
        # Write an expression to move the elements two spots to the left
        # (wrapping around). HINT: use slicing and concatenation
        new_scores = ______
        assert new_scores == [34, 29, 48, 23, 56]

        # Now move the original scores one spot to the right (wrapping around)
        new_scores = ______
        assert new_scores == [48, 23, 56, 34, 29]

    @pytest.mark.skip
    def test_13(self):
        vowels = ["a", "e", "y", "i", "o", "u", "y"]
        # Remove all occurrences of "y" from the list
        # HINT: use a list comprehension or a while loop with remove()
        ______
        assert vowels == ["a", "e", "i", "o", "u"]

    @pytest.mark.skip
    def test_14(self):
        furniture = ["couch", "bed", "table"]
        # Call a method on the furniture variable to add the element
        # "dresser" in between the elements "couch" and "bed"
        furniture.______
        assert furniture == ["couch", "dresser", "bed", "table"]

    @pytest.mark.skip
    def test_15(self):
        children = ["Sarah", "Owen", "Peter"]
        # Write an expression to combine them into
        # one string like this: "Sarah, Owen, Peter"
        one_string = ______
        assert one_string == "Sarah, Owen, Peter"

    @pytest.mark.skip
    def test_16(self):
        ascending = [1, 2, 3, 4, 5]
        # Write an expression to create a list
        # with the elements in the opposite order
        descending = ______
        assert descending == [5, 4, 3, 2, 1]

    @pytest.mark.skip
    def test_17(self):
        dice = [1, 2, 3, 4, 5, 6]
        # Use a method or function to get a random element from the list
        # HINT: look into the random module
        roll = ______
        assert 1 <= roll <= 6
        assert isinstance(roll, int)
