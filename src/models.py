from dataclasses import dataclass


@dataclass
class Task:
    title: str
    completed: bool = False

    def validate(self):
        if not self.title:
            raise ValueError("Title cannot be empty")

        if len(self.title.strip()) < 3:
            raise ValueError("Title too short")

        return True
