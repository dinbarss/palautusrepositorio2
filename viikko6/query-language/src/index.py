from statistics import Statistics
from player_reader import PlayerReader
from query_builder import QueryBuilder


def main():
    url = "https://studies.cs.helsinki.fi/nhlstats/2024-25/players.txt"
    reader = PlayerReader(url)
    stats = Statistics(reader)

    all_players_query = QueryBuilder()
    all_players_matcher = all_players_query.build()

    for player in stats.matches(all_players_matcher):
        print(player)
    print(len(stats.matches(all_players_matcher)))

    team_query = QueryBuilder()
    team_matcher = team_query.plays_in("NYR").build()

    for player in stats.matches(team_matcher):
        print(player)

    goals_query = (
        QueryBuilder()
        .plays_in("NYR")
        .has_at_least(10, "goals")
        .has_fewer_than(20, "goals")
    )
    goals_matcher = goals_query.build()

    for player in stats.matches(goals_matcher):
        print(player)

    query = QueryBuilder()
    one_of_matcher = (
        query
        .one_of(
            query
            .plays_in("PHI")
            .has_at_least(10, "assists")
            .has_fewer_than(10, "goals"),
            query
            .plays_in("EDM")
            .has_at_least(50, "points")
        )
        .build()
    )

    for player in stats.matches(one_of_matcher):
        print(player)


if __name__ == "__main__":
    main()
