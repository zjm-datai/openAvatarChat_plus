
from enum import Enum

class ChatSignalType(str, Enum):
    BEGIN = "begin"
    END = "end"
    INTERRUPT = "interrupt"

class ChatSignalSourceType(str, Enum):
    CLIENT = "client" 