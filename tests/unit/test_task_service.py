from src.models.task import TaskCreate, TaskUpdate, TaskStatus, TaskPriority
from src.services.task_service import TaskService


def test_create_task():
    service = TaskService()
    task = service.create(TaskCreate(title="Write unit tests", priority=TaskPriority.HIGH))
    assert task.id == 1
    assert task.title == "Write unit tests"
    assert task.status == TaskStatus.TODO
    assert task.priority == TaskPriority.HIGH


def test_create_multiple_tasks():
    service = TaskService()
    t1 = service.create(TaskCreate(title="Task 1"))
    t2 = service.create(TaskCreate(title="Task 2"))
    assert t1.id == 1
    assert t2.id == 2


def test_get_task():
    service = TaskService()
    created = service.create(TaskCreate(title="Find me"))
    found = service.get(created.id)
    assert found is not None
    assert found.title == "Find me"


def test_get_nonexistent_task():
    service = TaskService()
    assert service.get(999) is None


def test_list_all_tasks():
    service = TaskService()
    service.create(TaskCreate(title="Task 1"))
    service.create(TaskCreate(title="Task 2"))
    service.create(TaskCreate(title="Task 3"))
    assert len(service.list_all()) == 3


def test_list_tasks_by_status():
    service = TaskService()
    service.create(TaskCreate(title="Todo task"))
    t2 = service.create(TaskCreate(title="Done task"))
    service.update(t2.id, TaskUpdate(status=TaskStatus.DONE))

    todo_tasks = service.list_all(status=TaskStatus.TODO)
    done_tasks = service.list_all(status=TaskStatus.DONE)
    assert len(todo_tasks) == 1
    assert len(done_tasks) == 1


def test_update_task():
    service = TaskService()
    task = service.create(TaskCreate(title="Original"))
    updated = service.update(task.id, TaskUpdate(title="Updated", status=TaskStatus.IN_PROGRESS))
    assert updated is not None
    assert updated.title == "Updated"
    assert updated.status == TaskStatus.IN_PROGRESS


def test_update_nonexistent_task():
    service = TaskService()
    assert service.update(999, TaskUpdate(title="Nope")) is None


def test_delete_task():
    service = TaskService()
    task = service.create(TaskCreate(title="Delete me"))
    assert service.delete(task.id) is True
    assert service.get(task.id) is None


def test_delete_nonexistent_task():
    service = TaskService()
    assert service.delete(999) is False


def test_get_stats():
    service = TaskService()
    service.create(TaskCreate(title="T1", story_points=3, assignee="alice"))
    service.create(TaskCreate(title="T2", story_points=5))
    t3 = service.create(TaskCreate(title="T3", story_points=8, assignee="bob"))
    service.update(t3.id, TaskUpdate(status=TaskStatus.DONE))

    stats = service.get_stats()
    assert stats["total"] == 3
    assert stats["total_story_points"] == 16
    assert stats["assigned"] == 2
    assert stats["unassigned"] == 1
    assert stats["by_status"]["todo"] == 2
    assert stats["by_status"]["done"] == 1
