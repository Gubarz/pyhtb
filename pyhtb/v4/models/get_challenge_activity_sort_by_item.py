from enum import Enum


class GetChallengeActivitySortByItem(str, Enum):
    CREATED_AT = "created_at"
    HELPFUL_REVIEWS_COUNT = "helpful_reviews_count"
    STARS = "stars"

    def __str__(self) -> str:
        return str(self.value)
