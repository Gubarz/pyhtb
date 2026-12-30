from enum import Enum


class GetUserProfileProgressChartDuration(str, Enum):
    VALUE_0 = "1W"
    VALUE_1 = "1M"
    VALUE_2 = "3M"
    VALUE_3 = "1Y"

    def __str__(self) -> str:
        return str(self.value)
