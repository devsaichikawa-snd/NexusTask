from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from backend.api.task_api import router as task_router

app = FastAPI()

# routing
app.include_router(task_router)

# CORSの設定
origins = [
    "http://localhost",
    "http://localhost:3000",
]
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
