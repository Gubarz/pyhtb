from enum import Enum


class GetReviewPaginatedProduct(str, Enum):
    CHALLENGE = "challenge"
    MACHINE = "machine"
    PROLAB = "prolab"
    SHERLOCK = "sherlock"

    def __str__(self) -> str:
        return str(self.value)
