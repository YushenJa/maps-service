from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from config import settings
from schemas import MapRequest
from services.google_maps import search_place

app= FastAPI()


app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.ALLOWED_ORIGINS, # <--- DAS IST JETZT DYNAMISCH
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/map")
async def map_data(request: MapRequest):
    google_data = await search_place(request.query)

    if not google_data or google_data.get("status") == "ZERO_RESULTS":
        raise HTTPException(status_code=404, detail="Nichts gefunden")
    
    return google_data["results"][0]