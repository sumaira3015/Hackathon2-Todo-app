from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from contextlib import asynccontextmanager
from src.config import APP_NAME, APP_VERSION, CORS_ORIGINS, API_VERSION
from src.utils.logging import logger
from src.utils.errors import create_error_response
from src.database import init_db
from src.api.v1 import tasks
from src.api.v1 import auth

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    logger.info("Application starting up...")
    init_db()
    yield
    # Shutdown
    logger.info("Application shutting down...")

app = FastAPI(
    title=APP_NAME,
    version=APP_VERSION,
    lifespan=lifespan
)

# CORS Middleware
origins = CORS_ORIGINS.split(",")
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Global Error Handler
@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    logger.error(f"Global exception: {str(exc)}", exc_info=True)
    return JSONResponse(
        status_code=500,
        content=create_error_response("SERVER_ERROR", "Internal server error")
    )

# Root Endpoint
@app.get("/")
async def root():
    return {"message": f"Welcome to {APP_NAME} {APP_VERSION}"}

app.include_router(tasks.router, prefix=f"/api/{API_VERSION}/tasks", tags=["tasks"])
app.include_router(auth.router, prefix=f"/api/{API_VERSION}", tags=["auth"])
