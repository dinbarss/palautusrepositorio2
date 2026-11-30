PLAYER_1 = "player1"
PLAYER_2 = "player2"

LOVE_SCORE = 0
FIFTEEN_SCORE = 1
THIRTY_SCORE = 2
FORTY_SCORE = 3
POINTS_TO_WIN = 4
POINTS_TO_WIN_BY = 2
ADVANTAGE_MARGIN = 1

SCORE_NAMES = {
    LOVE_SCORE: "Love",
    FIFTEEN_SCORE: "Fifteen",
    THIRTY_SCORE: "Thirty",
    FORTY_SCORE: "Forty",
}


class TennisGame:
    def __init__(self, player1_name, player2_name):
        self.player1_name = player1_name
        self.player2_name = player2_name
        self._player1_score = LOVE_SCORE
        self._player2_score = LOVE_SCORE

    def won_point(self, player_name):
        if player_name == PLAYER_1:
            self._player1_score += 1
        else:
            self._player2_score += 1

    def get_score(self):
        if self._player1_score == self._player2_score:
            return self._get_tied_score()
        if self._is_game_point_score():
            return self._get_advantage_or_winner_score()
        return self._get_regular_score()

    def _get_tied_score(self):
        if self._player1_score < FORTY_SCORE:
            score_name = SCORE_NAMES[self._player1_score]
            return f"{score_name}-All"
        return "Deuce"

    def _is_game_point_score(self):
        return (
            self._player1_score >= POINTS_TO_WIN
            or self._player2_score >= POINTS_TO_WIN
        )

    def _get_advantage_or_winner_score(self):
        score_difference = self._player1_score - self._player2_score

        if score_difference == ADVANTAGE_MARGIN:
            return f"Advantage {PLAYER_1}"
        if score_difference == -ADVANTAGE_MARGIN:
            return f"Advantage {PLAYER_2}"
        if score_difference >= POINTS_TO_WIN_BY:
            return f"Win for {PLAYER_1}"
        return f"Win for {PLAYER_2}"

    def _get_regular_score(self):
        player1_score_name = SCORE_NAMES[self._player1_score]
        player2_score_name = SCORE_NAMES[self._player2_score]
        return f"{player1_score_name}-{player2_score_name}"
