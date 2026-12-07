import unittest

from parser import parse
from player import Player
from statistics import Statistics


class PlayerReaderStub:
    def __init__(self, players):
        self._players = players

    def get_players(self):
        return self._players


class TestParser(unittest.TestCase):
    def test_team_condition(self):
        self.assertTrue(parse("team = NYR").test(Player("A", "NYR", 0, 0)))
        self.assertFalse(parse("team = NYR").test(Player("A", "EDM", 0, 0)))

    def test_at_least_condition_includes_boundary(self):
        self.assertTrue(parse("goals >= 10").test(Player("A", "NYR", 10, 0)))
        self.assertFalse(parse("goals >= 10").test(Player("A", "NYR", 9, 0)))

    def test_fewer_than_condition_excludes_boundary(self):
        self.assertTrue(parse("goals < 10").test(Player("A", "NYR", 9, 0)))
        self.assertFalse(parse("goals < 10").test(Player("A", "NYR", 10, 0)))

    def test_and_binds_more_tightly_than_or(self):
        players = [
            Player("NYR qualifying", "NYR", 10, 0),
            Player("EDM qualifying", "EDM", 20, 30),
            Player("EDM not qualifying", "EDM", 40, 0),
            Player("NYR not qualifying", "NYR", 9, 0),
        ]
        stats = Statistics(PlayerReaderStub(players))

        matches = stats.matches(
            parse("team = NYR and goals >= 10 or team = EDM and points >= 50")
        )

        self.assertEqual(
            [player.name for player in matches],
            ["NYR qualifying", "EDM qualifying"],
        )

    def test_exercise_query_returns_expected_players(self):
        players = [
            Player("Alexis Lafrenière", "NYR", 17, 28),
            Player("Jonny Brodzinski", "NYR", 12, 7),
            Player("Adam Fox", "NYR", 10, 51),
            Player("Artemi Panarin", "NYR", 9, 52),
            Player("Connor McDavid", "EDM", 32, 100),
        ]
        stats = Statistics(PlayerReaderStub(players))

        matches = stats.matches(
            parse("team = NYR and goals >= 10 and goals < 20")
        )

        self.assertEqual(
            [str(player) for player in matches],
            [
                "Alexis Lafrenière    NYR          17 + 28 = 45",
                "Jonny Brodzinski     NYR          12 + 7  = 19",
                "Adam Fox             NYR          10 + 51 = 61",
            ],
        )

    def test_malformed_queries_raise_value_error(self):
        for query in (
            "",
            "team NYR",
            "goals > 10",
            "goals >= 10 and",
            "team = NYR goals >= 10",
            "team = NYR @",
        ):
            with self.subTest(query=query):
                with self.assertRaises(ValueError):
                    parse(query)


if __name__ == "__main__":
    unittest.main()
