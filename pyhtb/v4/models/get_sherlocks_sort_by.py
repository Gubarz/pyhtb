from enum import Enum


class GetSherlocksSortBy(str, Enum):
    CATEGORY_NAME = "category_name"
    NAME = "name"
    RATING = "rating"
    RELEASE_DATE = "release_date"
    SOLVES = "solves"

    def __str__(self) -> str:
        return str(self.value)
