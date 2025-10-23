from fastapi import FastAPI
from routers import auth
from routers import ingest_files
from middleware.auth_middleware import jwt_auth_middleware

app = FastAPI(title="Multimodal Agent System")
app.middleware("http")(jwt_auth_middleware)

app.include_router(auth.router, prefix="/auth")
app.include_router(ingest_files.router, prefix="/ingest")
# app.include_router(video_ingest.router, prefix="/ingest/video")
# app.include_router(slides_ingest.router, prefix="/ingest/slides")