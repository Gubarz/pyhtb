from enum import Enum


class GetUserProfileContentType(str, Enum):
    CHALLENGE = "challenge"
    MACHINE = "machine"
    SHERLOCK = "sherlock"
    WRITEUP = "writeup"

    def __str__(self) -> str:
        return str(self.value)
