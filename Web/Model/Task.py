from dataclasses import dataclass

@dataclass
class Task:
    task_id: str | None
    title: str
    descr: str | None
    owner: str