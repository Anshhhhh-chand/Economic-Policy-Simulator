from fastapi import FastAPI
from contextlib import asynccontextmanager
from .core.database import db_handler
from .api.endpoints import simulations, policies

@asynccontextmanager
async def lifespan(app: FastAPI):
    await db_handler.connect()
    yield
    await db_handler.disconnect()

app = FastAPI(
    title="Economic Policy Simulator",
    description="A webapp for running agent based economic simulations.",
    version="0.1.0",
    lifespan=lifespan
)

app.include_router(simulations.router, prefix="/api/simulations", tags=["Simulations"])
app.include_router(policies.router, prefix="/api/policies", tags=["Policies"])

@app.get("/")
async def root():
    return {"message": "Welcome to the Economic Policy Simulator Webapp"}
