from fastapi import APIRouter, Request, UploadFile, File
from utils.pdf_utils import extract_text_from_pdf
from core.embeddings import embed_texts
from core.vector_store import store_embeddings
from utils.video_utils import extract_audio, transcribe_audio
from fastapi.responses import JSONResponse
import os
from utils.chunk import chunk_text

router = APIRouter()

@router.post("/pdf")
async def ingest_pdf(request: Request,file: UploadFile = File(...), notebook_id: str = ""):
    user_id = request.state.user_id
    text = extract_text_from_pdf(await file.read())
    chunks = chunk_text(text, chunk_size=500, overlap=50)
    embeddings = embed_texts(chunks)
    store_embeddings(user_id, notebook_id, embeddings, chunks, source_type="pdf")
    return {"status": "PDF ingested successfully", "chunks": len(chunks)}

@router.post("/video")
async def ingest_video(request: Request, file: UploadFile = File(...), notebook_id: str = ""):
    try:
        video_bytes = await file.read()
        audio_path = extract_audio(video_bytes)
        result = transcribe_audio(audio_path)
        os.remove(audio_path)
        print(result)
    except Exception as e:
        return JSONResponse(content={"error": str(e)}, status_code=500)
    
    user_id = request.state.user_id
    chunks = chunk_text(result, chunk_size=500, overlap=50)
    embeddings = embed_texts(chunks)
    store_embeddings(user_id, notebook_id, embeddings, chunks, source_type="video")
    return {"status": "Video ingested successfully", "chunks": len(chunks)}

