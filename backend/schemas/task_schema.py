from datetime import date, datetime, timedelta, timezone

from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
    field_serializer,
    model_validator,
)

from backend.const import TaskStatus

JST = timezone(timedelta(hours=9))


class TaskBase(BaseModel):
    title: str
    description: str | None = None
    status: TaskStatus = TaskStatus.TODO
    priority: int = Field(1, ge=1, le=5)
    due_date: date | None = None


class TaskCreate(TaskBase):
    """Taskの登録"""

    pass


class TaskUpdate(TaskBase):
    """Taskの更新"""

    pass


class TaskRead(TaskBase):
    """Taskの読み取り"""

    id: int
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)

    @field_serializer("created_at", "updated_at")
    def serialize_datetime(self, value: datetime):
        return value.replace(tzinfo=timezone.utc).astimezone(JST)


class DependencyCreate(BaseModel):
    """TaskDependencyの登録・更新"""

    task_id: int
    depends_on_id: int

    @model_validator(mode="after")
    def validate_dependency(self):
        if self.task_id == self.depends_on_id:
            raise ValueError("task cannot depend on itself")
        return self
