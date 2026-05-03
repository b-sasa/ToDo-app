from dataclasses import dataclass, field
from datetime import datetime
from enums import Category, Priority, Status
@dataclass
class ToDo:
    id: int
    title: str
    description: str
    category: Category
    due_date: datetime 
    priority: Priority
    created_date: datetime = field(default_factory=datetime.now)
    status: Status = Status.TODO

    def mark_done(self):
        self.status = Status.DONE

    def start(self):
        self.status = Status.INPROGRESS

    def is_overdue(self) -> bool:
        return datetime.now() > self.due_date and self.status != Status.DONE
    
    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "category": self.category.value,
            "due_date": self.due_date.isoformat(),
            "created_date": self.created_date.isoformat(),
            "priority": self.priority.value,
            "status": self.status.value
        }

    @staticmethod
    def from_dict(data):
        return ToDo(
            id=data["id"],
            title=data["title"],
            description=data["description"],
            category=Category(data["category"]),
            due_date=datetime.fromisoformat(data["due_date"]),
            created_date=datetime.fromisoformat(data["created_date"]),
            priority=Priority(data["priority"]),
            status=Status(data["status"])
        )