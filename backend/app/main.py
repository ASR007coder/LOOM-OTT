from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.auth import routes
from app.db.sqlite import engine
from app.db import models

# This replaces the "init_db" call. 
# It tells the database: "If these tables don't exist, create them now."
models.Base.metadata.create_all(bind=engine)

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(routes.router)