from enum import Enum


class GetSeasonLeaderboardEntity(str, Enum):
    PLAYERS = "players"
    TEAMS = "teams"

    def __str__(self) -> str:
        return str(self.value)
