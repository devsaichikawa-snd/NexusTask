from sqlalchemy.orm import Session

from backend.models.task_model import Task


def has_circular_dependency(
    db: Session,
    start_task_id: int,
    target_task_id: int,
    visited: set[int] | None = None,
) -> bool:
    """
    循環依存が発生するかをチェックする

    start_task_id:
        新しく依存を追加しようとしている先行タスク（depends_on_id）
    target_task_id:
        依存を追加する元のタスク（task_id）

    判定ロジック:
        start_task_id から依存関係を辿って
        target_task_id に戻れたら循環
    """
    if visited is None:
        visited = set()

    if start_task_id == target_task_id:
        return True

    if start_task_id in visited:
        return False

    visited.add(start_task_id)

    task = db.get(Task, start_task_id)
    if not task:
        return False

    for dep in task.dependencies:
        if has_circular_dependency(db, dep.id, target_task_id, visited):
            return True

    return False
