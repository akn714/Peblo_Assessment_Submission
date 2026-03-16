from pathlib import Path

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from app.api import ingestion_routes, quiz_routes, student_routes
from app.database import Base, engine


def create_app() -> FastAPI:
    app = FastAPI(title="Peblo AI Quiz Engine")

    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    app.include_router(ingestion_routes.router)
    app.include_router(quiz_routes.router)
    app.include_router(student_routes.router)

    # Serve a minimal frontend for simple testing
    frontend_dir = Path(__file__).resolve().parent.parent / "frontend"
    app.mount("/", StaticFiles(directory=str(frontend_dir), html=True), name="frontend")

    return app


app = create_app()


@app.on_event("startup")
def startup_event():
    # Create tables on startup (simple for a prototype)
    Base.metadata.create_all(engine)
