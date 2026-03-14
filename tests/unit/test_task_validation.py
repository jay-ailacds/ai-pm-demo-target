"""Task validation tests.

NOTE: This file contains a deliberately failing test (test_story_points_max_validation).
This is intentional — it gives the CI monitor agent a real test failure to detect,
diagnose, and create a bug issue + fix PR for during the demo.
"""

from src.models.task import TaskCreate, TaskPriority


def test_task_create_defaults():
    task = TaskCreate(title="Minimal task")
    assert task.description == ""
    assert task.priority == TaskPriority.MEDIUM
    assert task.assignee is None
    assert task.story_points is None


def test_task_create_full():
    task = TaskCreate(
        title="Full task",
        description="With all fields",
        priority=TaskPriority.CRITICAL,
        assignee="alice",
        story_points=8,
    )
    assert task.title == "Full task"
    assert task.story_points == 8


def test_story_points_max_validation():
    """BUG: Story points should be capped at 13 (Fibonacci) but the model
    doesn't enforce this constraint. This test will FAIL until the validation
    is added to TaskCreate.

    The CI monitor agent should detect this failure and create a bug issue.
    """
    task = TaskCreate(title="Oversized task", story_points=100)
    # This assertion will fail because the model accepts any int
    assert task.story_points <= 13, (
        f"Story points {task.story_points} exceeds max Fibonacci value 13"
    )
