import pytest
from .nesting import stores

# The intent of this exercise is to practice working with nested collections.
# Some tests will be able to pass without any enumeration, and others will require
# more complex iteration over multiple portions of the nested collection.
#
# All tests can be completed without using any tool other than for loops.
# My suggestion would be to complete all tests using only for loops, and then
# to go back over each test and refactor using list comprehensions or other approaches.
#
# The collection you're going to be using lives in ./nesting.py and is called stores.
# If you spot an error or want to make this exercise better, please let us know!


class TestAdvancedNestedCollections:
    def test_1(self):
        # EXAMPLE
        employees = stores()["olive_garden"]["employees"]

        expected = ["Jeff", "Zach", "Samantha"]
        assert employees == expected

    @pytest.mark.skip
    def test_2(self):
        # Find the ingredients for pancakes
        pancake_ingredients = ______

        expected = ["Flour", "Eggs", "Milk", "Syrup"]
        assert pancake_ingredients == expected

    @pytest.mark.skip
    def test_3(self):
        # Find the price of risotto
        risotto_price = ______

        assert risotto_price == 12

    @pytest.mark.skip
    def test_4(self):
        # Find the ingredients for a Big Mac
        big_mac_ingredients = ______

        expected = ["Bun", "Hamburger", "Ketchup", "pickles"]
        assert big_mac_ingredients == expected

    @pytest.mark.skip
    def test_5(self):
        # Find a list of restaurant names
        store_names = ______

        expected = ["olive_garden", "dennys", "macdonalds"]
        assert store_names == expected

    @pytest.mark.skip
    def test_6(self):
        # Find dish names for Olive Garden
        dish_names = ______

        assert dish_names == ["Risotto", "Steak"]

    @pytest.mark.skip
    def test_7(self):
        # Return a list of employees across all restaurants
        employee_names = ______

        expected = ["Jeff", "Zach", "Samantha", "Bob", "Sue", "James", "Alvin", "Simon", "Theodore"]
        assert employee_names == expected

    @pytest.mark.skip
    def test_8(self):
        # Return a list of all ingredients across all restaurants
        ingredients = ______

        expected = [
            "Rice",
            "Cheese",
            "Butter",
            "Beef",
            "Garlic",
            "Flour",
            "Eggs",
            "Milk",
            "Syrup",
            "Flour",
            "Eggs",
            "Syrup",
            "Bun",
            "Hamburger",
            "Ketchup",
            "pickles",
            "Potatoes",
            "Salt",
        ]
        assert ingredients == expected

    @pytest.mark.skip
    def test_9(self):
        # Return the full menu price for Olive Garden
        full_menu_price = ______

        assert full_menu_price == 27

    @pytest.mark.skip
    def test_10(self):
        # Return the full menu for Olive Garden

        olive_garden_menu = ______

        expected = {
            "Risotto": {
                "name": "Risotto",
                "ingredients": ["Rice", "Cheese", "Butter"],
                "price": 12,
            },
            "Steak": {
                "name": "Steak",
                "ingredients": ["Beef", "Garlic"],
                "price": 15,
            },
        }
        assert olive_garden_menu == expected

    @pytest.mark.skip
    def test_11(self):
        # Return a full menu across all restaurants
        full_menu = ______

        expected = {
            "Risotto": {
                "name": "Risotto",
                "ingredients": ["Rice", "Cheese", "Butter"],
                "price": 12,
            },
            "Steak": {
                "name": "Steak",
                "ingredients": ["Beef", "Garlic"],
                "price": 15,
            },
            "Pancakes": {
                "name": "Pancakes",
                "ingredients": ["Flour", "Eggs", "Milk", "Syrup"],
                "price": 10,
            },
            "Waffles": {
                "name": "Waffles",
                "ingredients": ["Flour", "Eggs", "Syrup"],
                "price": 7,
            },
            "Big Mac": {
                "name": "Big Mac",
                "ingredients": ["Bun", "Hamburger", "Ketchup", "pickles"],
                "price": 5,
            },
            "Fries": {
                "name": "Fries",
                "ingredients": ["Potatoes", "Salt"],
                "price": 2,
            },
        }
        assert full_menu == expected
