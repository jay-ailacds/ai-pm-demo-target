from fastapi import APIRouter, HTTPException
from src.models.task import Task, TaskCreate, TaskUpdate, TaskStatus
from src.services.task_service import TaskService

router = APIRouter(prefix="/tasks", tags=["tasks"])
service = TaskService()


@router.post("/", response_model=Task, status_code=201)
def create_task(task_data: TaskCreate) -> Task:
    return service.create(task_data)


@router.get("/", response_model=list[Task])
def list_tasks(status: TaskStatus | None = None) -> list[Task]:
    return service.list_all(status=status)


@router.get("/{task_id}", response_model=Task)
def get_task(task_id: int) -> Task:
    task = service.get(task_id)
    if not task:
        raise HTTPException(status_code=404, detail=f"Task {task_id} not found")
    return task


@router.patch("/{task_id}", response_model=Task)
def update_task(task_id: int, updates: TaskUpdate) -> Task:
    task = service.update(task_id, updates)
    if not task:
        raise HTTPException(status_code=404, detail=f"Task {task_id} not found")
    return task


@router.delete("/{task_id}", status_code=204)
def delete_task(task_id: int) -> None:
    if not service.delete(task_id):
        raise HTTPException(status_code=404, detail=f"Task {task_id} not found")


@router.get("/stats/summary")
def get_stats() -> dict:
    return service.get_stats()
