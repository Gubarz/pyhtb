from enum import Enum


class GetAccountXpEarnedPeriod(str, Enum):
    VALUE_0 = "1w"
    VALUE_1 = "1m"
    VALUE_2 = "3m"
    VALUE_3 = "1y"

    def __str__(self) -> str:
        return str(self.value)
