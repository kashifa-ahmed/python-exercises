import pytest


class TestNestedCollections:
    def test_1(self):
        coordinates = [[2, 5], [87, 2], [56, 39], [3, 46]]
        # Using the coordinates variable defined above,
        # retrieve the second element
        second = coordinates[1]

        assert second == [87, 2]

    @pytest.mark.skip
    def test_2(self):
        coordinates = [[2, 5], [87, 2], [56, 39], [3, 46]]
        # Using the coordinates variable defined above,
        # retrieve the value 39
        thirty_nine = ______
        assert thirty_nine == 39

    @pytest.mark.skip
    def test_3(self):
        coordinates = [[2, 5], [87, 2], [56, 39], [3, 46]]
        # Using the coordinates variable defined above,
        # set the last coordinates to [6, 55]
        ______

        expected = [[2, 5], [87, 2], [56, 39], [6, 55]]
        assert coordinates == expected

    @pytest.mark.skip
    def test_4(self):
        coordinates = [[2, 5], [87, 2], [56, 39], [3, 46]]
        # Using the coordinates variable defined above,
        # set the second element of the last coordinates to 0
        ______

        expected = [[2, 5], [87, 2], [56, 39], [3, 0]]
        assert coordinates == expected

    @pytest.mark.skip
    def test_5(self):
        coordinates = [[2, 5], [87, 2], [56, 39], [3, 46]]
        # Using the coordinates variable defined above,
        # add the coordinate [4, 14]
        ______

        expected = [[2, 5], [87, 2], [56, 39], [3, 46], [4, 14]]
        assert coordinates == expected

    @pytest.mark.skip
    def test_6(self):
        team = {
            "pitchers": ["Kenny", "Joan", "Shabaz"],
            "fielders": ["Luke", "Chris", "Megan", "Mark", "Mackenzie"],
            "catchers": ["Johnny"],
        }
        # Using the team variable defined above,
        # retrieve all of the pitchers
        pitchers = ______
        expected = ["Kenny", "Joan", "Shabaz"]
        assert pitchers == expected

    @pytest.mark.skip
    def test_7(self):
        team = {
            "pitchers": ["Kenny", "Joan", "Shabaz"],
            "fielders": ["Luke", "Chris", "Megan", "Mark", "Mackenzie"],
            "catchers": ["Johnny"],
        }
        # Using the team variable defined above,
        # add "Phil" as a pitcher
        ______

        expected = {
            "pitchers": ["Kenny", "Joan", "Shabaz", "Phil"],
            "fielders": ["Luke", "Chris", "Megan", "Mark", "Mackenzie"],
            "catchers": ["Johnny"],
        }
        assert team == expected

    @pytest.mark.skip
    def test_8(self):
        team = {
            "pitchers": ["Kenny", "Joan", "Shabaz"],
            "fielders": ["Luke", "Chris", "Megan", "Mark", "Mackenzie"],
            "catchers": ["Johnny"],
        }
        # Using the team variable defined above,
        # create a new key "coaches" with the value of an empty list
        ______

        expected = {
            "pitchers": ["Kenny", "Joan", "Shabaz"],
            "fielders": ["Luke", "Chris", "Megan", "Mark", "Mackenzie"],
            "catchers": ["Johnny"],
            "coaches": [],
        }
        assert team == expected

    @pytest.mark.skip
    def test_9(self):
        team = {
            "pitchers": ["Kenny", "Joan", "Shabaz"],
            "fielders": ["Luke", "Chris", "Megan", "Mark", "Mackenzie"],
            "catchers": ["Johnny"],
        }
        # Using the team variable defined above,
        # find out how many fielders there are
        num_fielders = ______
        assert num_fielders == 5

    @pytest.mark.skip
    def test_10(self):
        team = {
            "pitchers": ["Kenny", "Joan", "Shabaz"],
            "fielders": ["Luke", "Chris", "Megan", "Mark", "Mackenzie"],
            "catchers": ["Johnny"],
        }
        # Using the team variable defined above,
        # find out if "Kenny" is a pitcher
        kenny_is_pitcher = ______
        assert kenny_is_pitcher is True

    @pytest.mark.skip
    def test_11(self):
        # HINT: You may find it valuable to break the three_day_forecast variable
        # into multiple lines to make it more readable

        three_day_forecast = {
            "days": [
                {"high": 70, "low": 63, "summary": "Mostly Sunny"},
                {"high": 55, "low": 47, "summary": "Partly Cloudy"},
                {"high": 77, "low": 64, "summary": "Sunny"},
            ],
            "date": "6-21-18",
            "ref_num": 3456789765456787656,
        }
        # Using the three_day_forecast variable defined above,
        # retrieve the expected piece of information

        actual = ______
        expected = 3456789765456787656
        assert actual == expected

    @pytest.mark.skip
    def test_12(self):
        three_day_forecast = {
            "days": [
                {"high": 70, "low": 63, "summary": "Mostly Sunny"},
                {"high": 55, "low": 47, "summary": "Partly Cloudy"},
                {"high": 77, "low": 64, "summary": "Sunny"},
            ],
            "date": "6-21-18",
            "ref_num": 3456789765456787656,
        }
        # Using the three_day_forecast variable defined above,
        # retrieve the list of days

        actual = ______
        expected = [
            {"high": 70, "low": 63, "summary": "Mostly Sunny"},
            {"high": 55, "low": 47, "summary": "Partly Cloudy"},
            {"high": 77, "low": 64, "summary": "Sunny"},
        ]
        assert actual == expected

    @pytest.mark.skip
    def test_13(self):
        three_day_forecast = {
            "days": [
                {"high": 70, "low": 63, "summary": "Mostly Sunny"},
                {"high": 55, "low": 47, "summary": "Partly Cloudy"},
                {"high": 77, "low": 64, "summary": "Sunny"},
            ],
            "date": "6-21-18",
            "ref_num": 3456789765456787656,
        }
        # Retrieve the date

        actual = ______
        expected = "6-21-18"
        assert actual == expected

    @pytest.mark.skip
    def test_14(self):
        three_day_forecast = {
            "days": [
                {"high": 70, "low": 63, "summary": "Mostly Sunny"},
                {"high": 55, "low": 47, "summary": "Partly Cloudy"},
                {"high": 77, "low": 64, "summary": "Sunny"},
            ],
            "date": "6-21-18",
            "ref_num": 3456789765456787656,
        }
        # Retrieve a list of the keys

        actual = ______
        expected = ["days", "date", "ref_num"]
        assert actual == expected

    @pytest.mark.skip
    def test_15(self):
        three_day_forecast = {
            "days": [
                {"high": 70, "low": 63, "summary": "Mostly Sunny"},
                {"high": 55, "low": 47, "summary": "Partly Cloudy"},
                {"high": 77, "low": 64, "summary": "Sunny"},
            ],
            "date": "6-21-18",
            "ref_num": 3456789765456787656,
        }
        # Retrieve the high temperature on the second day

        actual = ______
        expected = 55
        assert actual == expected

    @pytest.mark.skip
    def test_16(self):
        three_day_forecast = {
            "days": [
                {"high": 70, "low": 63, "summary": "Mostly Sunny"},
                {"high": 55, "low": 47, "summary": "Partly Cloudy"},
                {"high": 77, "low": 64, "summary": "Sunny"},
            ],
            "date": "6-21-18",
            "ref_num": 3456789765456787656,
        }
        # Retrieve the keys of the first day's forecast

        actual = ______
        expected = ["high", "low", "summary"]
        assert actual == expected

    @pytest.mark.skip
    def test_17(self):
        three_day_forecast = {
            "days": [
                {"high": 70, "low": 63, "summary": "Mostly Sunny"},
                {"high": 55, "low": 47, "summary": "Partly Cloudy"},
                {"high": 77, "low": 64, "summary": "Sunny"},
            ],
            "date": "6-21-18",
            "ref_num": 3456789765456787656,
        }
        # Retrieve the values of the third day's forecast

        actual = ______
        expected = [77, 64, "Sunny"]
        assert actual == expected

    @pytest.mark.skip
    def test_18(self):
        three_day_forecast = {
            "days": [
                {"high": 70, "low": 63, "summary": "Mostly Sunny"},
                {"high": 55, "low": 47, "summary": "Partly Cloudy"},
                {"high": 77, "low": 64, "summary": "Sunny"},
            ],
            "date": "6-21-18",
            "ref_num": 3456789765456787656,
        }
        # Retrieve the second key of the forecast dictionary

        actual = ______
        expected = "date"
        assert actual == expected

    @pytest.mark.skip
    def test_19(self):
        three_day_forecast = {
            "days": [
                {"high": 70, "low": 63, "summary": "Mostly Sunny"},
                {"high": 55, "low": 47, "summary": "Partly Cloudy"},
                {"high": 77, "low": 64, "summary": "Sunny"},
            ],
            "date": "6-21-18",
            "ref_num": 3456789765456787656,
        }
        # Change the high on the first day to 99
        ______
        expected = {
            "days": [
                {"high": 99, "low": 63, "summary": "Mostly Sunny"},
                {"high": 55, "low": 47, "summary": "Partly Cloudy"},
                {"high": 77, "low": 64, "summary": "Sunny"},
            ],
            "date": "6-21-18",
            "ref_num": 3456789765456787656,
        }
        assert three_day_forecast == expected

    @pytest.mark.skip
    def test_20(self):
        three_day_forecast = {
            "days": [
                {"high": 70, "low": 63, "summary": "Mostly Sunny"},
                {"high": 55, "low": 47, "summary": "Partly Cloudy"},
                {"high": 77, "low": 64, "summary": "Sunny"},
            ],
            "date": "6-21-18",
            "ref_num": 3456789765456787656,
        }
        # Add a new key "time" with the value "12:30"
        ______
        assert three_day_forecast["time"] == "12:30"
