from enum import Enum


class UserProfileActivityChallengeType(str, Enum):
    CHALLENGE = "challenge"

    def __str__(self) -> str:
        return str(self.value)
