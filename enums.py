from enum import Enum

class Category(Enum):
    FREETIME = "freetime"
    STUDY = "study"
    SPORT= "sport"
    WORK= "work"
    OTHER= "other"

class Priority(Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"

class Status(Enum):
    TODO = "todo"
    INPROGRESS = "inprogress"
    DONE = "done"

