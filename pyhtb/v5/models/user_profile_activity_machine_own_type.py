from enum import Enum


class UserProfileActivityMachineOwnType(str, Enum):
    ROOT = "root"
    USER = "user"

    def __str__(self) -> str:
        return str(self.value)
