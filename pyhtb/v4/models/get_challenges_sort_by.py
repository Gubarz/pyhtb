from enum import Enum


class GetChallengesSortBy(str, Enum):
    CATEGORY_NAME = "category_name"
    NAME = "name"
    RATING = "rating"
    RELEASE_DATE = "release_date"
    SOLVES = "solves"
    USER_DIFFICULTY = "user_difficulty"

    def __str__(self) -> str:
        return str(self.value)
