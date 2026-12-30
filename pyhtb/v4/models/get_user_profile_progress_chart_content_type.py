from enum import Enum


class GetUserProfileProgressChartContentType(str, Enum):
    CHALLENGES = "challenges"
    MACHINES = "machines"
    SHERLOCKS = "sherlocks"

    def __str__(self) -> str:
        return str(self.value)
