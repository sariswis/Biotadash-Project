from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager

from controllers import plot_controller, database_controller, user_controller
from services import database_service, variables_service, env_variables_service
from services.logger_service import get_configured_logger

logger = get_configured_logger(__name__)

@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Startup and shutdown events for the FastAPI app.
    This function initializes the environment variables, database, and loads the necessary configurations.
    """
    env_variables_service.load_env_variables()
    try:
        database_service.initialize_database()
        variables_service.load_variables()
        plot_controller.load_plots()
    except Exception as e:
        logger.error(f"Error during startup: {e}")
    finally:
        yield
        pass

# FastAPI app instance

app = FastAPI(lifespan=lifespan)

# Add CORS middleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",  # React default port
        "http://127.0.0.1:3000",
        "http://localhost:5173",  # Vite default port
        "http://127.0.0.1:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers

app.include_router(plot_controller.router)
app.include_router(database_controller.router)
app.include_router(user_controller.router)

# Main route

@app.get("/")
def read_root():
    return {"working": True}
    