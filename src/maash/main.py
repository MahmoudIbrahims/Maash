import os
import logging
from pathlib import Path
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from .helper.config import get_settings
from .endpoint import base,documents,rag

logger = logging.getLogger(__name__)

FRONTEND_FILE = Path(__file__).resolve().parents[2] / "frontend" / "index.html"

app = FastAPI()

async def startup_span():
    settings = get_settings()
    pass


async def shutdown_span():
    pass

app.on_event("startup")(startup_span)
app.on_event("shutdown")(shutdown_span)

app.include_router(base.base_router)
app.include_router(documents.router)
app.include_router(rag.router)


@app.get("/", include_in_schema=False)
def frontend():
    return FileResponse(FRONTEND_FILE)
