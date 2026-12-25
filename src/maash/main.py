import os
import logging
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from .helper.config import get_settings
from .endpoint import base,documents,rag

logger = logging.getLogger(__name__)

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