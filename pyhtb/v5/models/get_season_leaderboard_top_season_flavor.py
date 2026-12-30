from enum import Enum


class GetSeasonLeaderboardTopSeasonFlavor(str, Enum):
    BLUE = "blue"
    PURPLE = "purple"
    RED = "red"

    def __str__(self) -> str:
        return str(self.value)
