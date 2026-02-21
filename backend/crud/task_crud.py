from sqlalchemy.orm import Session

from backend.const import TaskStatus
from backend.dependency import has_circular_dependency
from backend.models.task_model import Task
from backend.schemas.task_schema import TaskCreate, TaskUpdate


def get_task(db: Session, task_id: int):
    """特定のタスクをIDで取得"""
    return db.query(Task).filter(Task.id == task_id).first()


def get_tasks(db: Session, skip: int = 0, limit: int = 100):
    """タスク一覧を取得"""
    return db.query(Task).order_by(Task.id).offset(skip).limit(limit).all()


def create_task(db: Session, task: TaskCreate):
    db_task = Task(**task.model_dump())
    try:
        db.add(db_task)
        db.commit()
        db.refresh(db_task)
        return db_task
    except Exception:
        db.rollback()
        raise


def update_task(db: Session, task_id: int, task_update: TaskUpdate):
    task = db.query(Task).filter(Task.id == task_id).first()
    if not task:
        return None

    for key, value in task_update.model_dump(exclude_unset=True).items():
        setattr(task, key, value)

    db.commit()
    db.refresh(task)
    return task


def delete_task(db: Session, task_id: int):
    """タスクを削除"""
    db_task = db.query(Task).filter(Task.id == task_id).first()
    if db_task:
        db.delete(db_task)
        db.commit()
    return db_task


def create_task_dependency(db: Session, task_id: int, depends_on_id: int):
    """
    task_id: 後続タスク
    depends_on_id: 先行タスク
    """
    if task_id == depends_on_id:
        raise ValueError("task cannot depend on itself")

    task = db.get(Task, task_id)
    prerequisite = db.get(Task, depends_on_id)

    if not task or not prerequisite:
        return None

    # すでに登録済み
    if prerequisite in task.dependencies:
        return task

    # 循環依存チェック
    if has_circular_dependency(
        db=db,
        start_task_id=depends_on_id,
        target_task_id=task_id,
    ):
        raise ValueError("circular dependency detected")

    try:
        task.dependencies.append(prerequisite)
        db.commit()
        db.refresh(task)
        return task
    except Exception:
        db.rollback()
        raise


def get_available_tasks(db: Session):
    """
    【応用】現在着手可能なタスク（依存しているタスクがすべて完了しているもの）を取得
    """
    all_tasks = db.query(Task).all()
    available = [
        task
        for task in all_tasks
        if all(dep.status == TaskStatus.DONE for dep in task.dependencies)
        and task.status != TaskStatus.DONE
    ]
    return available
