from src.models.task import Task, TaskCreate, TaskUpdate, TaskStatus
from datetime import datetime


class TaskService:
    """In-memory task store for demo purposes."""

    def __init__(self) -> None:
        self._tasks: dict[int, Task] = {}
        self._next_id: int = 1

    def create(self, task_data: TaskCreate) -> Task:
        task = Task(id=self._next_id, **task_data.model_dump())
        self._tasks[self._next_id] = task
        self._next_id += 1
        return task

    def get(self, task_id: int) -> Task | None:
        return self._tasks.get(task_id)

    def list_all(self, status: TaskStatus | None = None) -> list[Task]:
        tasks = list(self._tasks.values())
        if status:
            tasks = [t for t in tasks if t.status == status]
        return tasks

    def update(self, task_id: int, updates: TaskUpdate) -> Task | None:
        task = self._tasks.get(task_id)
        if not task:
            return None
        update_data = updates.model_dump(exclude_unset=True)
        update_data["updated_at"] = datetime.now()
        updated = task.model_copy(update=update_data)
        self._tasks[task_id] = updated
        return updated

    def delete(self, task_id: int) -> bool:
        return self._tasks.pop(task_id, None) is not None

    def get_stats(self) -> dict:
        tasks = list(self._tasks.values())
        return {
            "total": len(tasks),
            "by_status": {s.value: len([t for t in tasks if t.status == s]) for s in TaskStatus},
            "total_story_points": sum(t.story_points or 0 for t in tasks),
            "assigned": len([t for t in tasks if t.assignee]),
            "unassigned": len([t for t in tasks if not t.assignee]),
        }
