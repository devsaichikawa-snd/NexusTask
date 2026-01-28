from fastapi import FastAPI

from backend.api.task_api import router as task_router

app = FastAPI()

app.include_router(task_router)
